"""Container supervisor: private Bifrost and the public Caspy API.

One replica required. Game snapshots/artwork persist in private PostgreSQL.
Does not deploy contracts, fund accounts, copy local data or enable paid AI.
"""
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time
import urllib.request

from bifrost_setup import ROOT, environment, private_write, check, ensure_gemini_routes, load_config
from database import database_url
from hosted_dashboard import CASPY_PORT, GATEWAY_PORT, dashboard_origin, prepare_proxy
from runtime_config import server_settings


class SupervisorError(RuntimeError):
    """Raised only with this module's own fixed messages, which are safe to log."""


def signal_child_group(child, sig):
    # The npm gateway launcher spawns a native server. Signal both together,
    # even when the launcher has already exited, so restarts cannot orphan it.
    try:
        os.killpg(child.pid, sig)
    except ProcessLookupError:
        pass


def wait_until_ready(port, label, stopped):
    deadline = time.monotonic() + 120
    while time.monotonic() < deadline:
        if stopped():
            raise SupervisorError(f'{label} stopped during startup.')
        if healthy(port):
            return
        time.sleep(1)
    raise SupervisorError(f'{label} readiness timed out.')


LOOPBACK = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def healthy(port, timeout=1):
    try:
        with LOOPBACK.open(f'http://127.0.0.1:{port}/health', timeout=timeout) as response:
            return json.load(response).get('status') == 'ok'
    except (OSError, ValueError):
        return False


def prepare(env, dashboard=None):
    settings = server_settings(env)
    if not settings['production'] or env.get('CASPY_NFT_ENABLED') != 'true':
        raise ValueError('Cloud startup requires production mode and full NFT gameplay.')
    if env.get('CASPY_IMAGE_BACKEND') not in ('hf-space-schnell', 'hf-dev'):
        raise ValueError('Choose a cloud-compatible image backend.')
    database_url(env)
    for name in ('BIFROST_SETUP_TOKEN', 'BIFROST_ADMIN_PASSWORD', 'BIFROST_CASPY_VK', 'BIFROST_JUDGE_VK', 'CASPY_NFT_SIGNER_PRIVATE_KEY'):
        if not env.get(name): raise ValueError('Missing server environment variable: ' + name)
    data=ROOT/'data'
    data.mkdir(parents=True,exist_ok=True)
    target=Path(env.get('CASPY_NFT_CONFIG',str(data/'nft-sepolia.json')))
    if env.get('CASPY_NFT_CONFIG_JSON'):
        config=json.loads(env['CASPY_NFT_CONFIG_JSON'])
        if config.get('chain_id')!=84532: raise ValueError('Only Base Sepolia is supported for the public preview.')
        private_write(target,json.dumps(config))
    if not target.is_file(): raise ValueError('Supply confirmed CASPY_NFT_CONFIG_JSON for Base Sepolia.')
    config=json.loads(target.read_text())
    if config.get('chain_id')!=84532: raise ValueError('Do not expose the local Anvil configuration.')
    if not (data/'config.json').exists():
        private_write(data/'config.json',(ROOT/'bifrost.config.example.json').read_text())
    if dashboard:
        config = load_config(ROOT)
        origins = config['client'].setdefault('allowed_origins', [])
        if dashboard not in origins:
            origins.append(dashboard)
            private_write(data/'config.json', json.dumps(config, indent=2) + '\n')
    # Model names only; never credentials. Visible in the host's startup logs.
    print(ensure_gemini_routes(ROOT), flush=True)
    check(ROOT)


def main():
    env=environment(ROOT)
    dashboard = dashboard_origin(env)
    prepare(env, dashboard)
    proxy = prepare_proxy(env, dashboard, server_settings(env)['address'][1]) if dashboard else None
    subprocess.run([sys.executable,str(ROOT/'scripts/check_supabase.py')],env=env,check=True)
    children={}
    stopping=False
    def stop(*_):
        nonlocal stopping
        stopping=True
        for child in children.values():
            signal_child_group(child, signal.SIGTERM)
    def stopped():
        return stopping or any(child.poll() is not None for name, child in children.items()
                               if name != 'AI gateway')
    signal.signal(signal.SIGTERM,stop);signal.signal(signal.SIGINT,stop)
    gateway_command = ['bifrost','--app-dir',str(ROOT/'data'),'--host','127.0.0.1',
                       '--port',str(GATEWAY_PORT),'--log-style','json','--log-level','warn']
    try:
        api_env = {**env, 'CASPY_CLOUD_SUPERVISED': 'true'}
        if proxy:
            api_env.update(CASPY_API_HOST='127.0.0.1', PORT=str(CASPY_PORT))
        children['Caspy API'] = subprocess.Popen(
            [sys.executable, str(ROOT/'scripts/heist_api.py')], env=api_env, start_new_session=True)
        if proxy:
            wait_until_ready(CASPY_PORT, 'Caspy API', stopped)
            children['HTTPS proxy'] = subprocess.Popen(
                proxy, env={'PATH': env['PATH']}, start_new_session=True)
        while not stopped():
            print('Starting AI gateway.', flush=True)
            gateway = children['AI gateway'] = subprocess.Popen(
                gateway_command, env=env, start_new_session=True)
            healthy_at = time.monotonic()
            was_ready = False
            while not stopped() and gateway.poll() is None:
                if healthy(GATEWAY_PORT):
                    healthy_at = time.monotonic()
                    if not was_ready:
                        print('AI gateway ready.', flush=True)
                        was_ready = True
                if time.monotonic() - healthy_at >= 120:
                    break
                time.sleep(5)
            if stopped():
                break
            status = gateway.poll()
            if status is None:
                print('AI gateway health timed out. Retrying independently of the API.', flush=True)
            else:
                print(f'AI gateway exited with status {status}. Retrying independently of the API.', flush=True)
            stop_child(gateway)
            retry_at = time.monotonic() + 15
            while not stopped() and time.monotonic() < retry_at:
                time.sleep(1)
        if not stopping:
            failed = [name for name, child in children.items()
                      if name != 'AI gateway' and child.poll() is not None]
            raise SupervisorError('Required process exited: ' + ', '.join(failed))
    finally:
        stop()
        for child in children.values():
            stop_child(child)


def stop_child(child):
    signal_child_group(child, signal.SIGTERM)
    try:
        child.wait(timeout=30)
    except subprocess.TimeoutExpired:
        signal_child_group(child, signal.SIGKILL)
        child.wait()


if __name__=='__main__':
    try: main()
    except Exception as error:
        # Provider/DB errors can contain credentials; do not echo their bodies.
        detail = str(error) if isinstance(error, SupervisorError) else type(error).__name__ + ' (details hidden)'
        print('Cloud supervisor stopped: ' + detail, file=sys.stderr)
        sys.exit(1)
