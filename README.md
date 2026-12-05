<div align="center">

<img src="docs/assets/readme/banner.png" alt="Caspy, a small white ghost in a witch hat holding a pumpkin basket of candy. Three prompts. One stubborn ghost." width="100%">

<br>

**Persuade a stubborn ghost. Earn a candy only your words could inspire.**

[Play the preview](https://caspy-prompt-heist.vercel.app) ·
[Watch how to play](#-watch-how-to-play) ·
[Walkthrough](#-walkthrough-step-by-step) ·
[Player guide](#-player-and-judge-guide) ·
[Run it locally](#-run-it-locally) ·
[Read the PRD](PRD.md)

![Astro](https://img.shields.io/badge/Astro-React-6e4e92?style=flat-square)
![Python](https://img.shields.io/badge/API-Python-f77d43?style=flat-square)
![Supabase](https://img.shields.io/badge/Database-Supabase-30203e?style=flat-square)
![Gemini](https://img.shields.io/badge/AI-Gemini%20via%20Bifrost-6e4e92?style=flat-square)
![Chain](https://img.shields.io/badge/Chain-Base%20Sepolia%20(test%20ETH)-6e4e92?style=flat-square)
![Status](https://img.shields.io/badge/Status-testnet%20preview-f77d43?style=flat-square)

</div>

---

## 👻 What is Caspy?

Caspy's Prompt Heist is a skill-based persuasion game. You get **up to three prompts**, each at most 500 characters, to convince **Caspy**, a stubborn little ghost, to share his candy. There is no luck involved.

- **Win him over** and a separate AI judge scores the conversation. Your words become a graded **C, B, A or S** candy NFT, drawn in Caspy's illustrated style.
- **Lose** and Caspy keeps his candy. There is no consolation NFT, no random rarity and no rerolls.
- **Optionally**, you can share your heist with researchers who study how AI models respond to persuasion. It is off by default and never changes your result.

> **The golden rule:** the LLM may influence the outcome, but it never holds mint authority. Every value-bearing decision goes through deterministic, auditable server code and verified contracts.

## 🎬 Watch how to play

<div align="center">

[![Watch the 100-second Caspy field guide: three prompts, one stubborn ghost](docs/assets/readme/video-poster.jpg)](frontend/public/videos/caspy-showcase.mp4)

**A 100-second, ten-chapter field guide** with Halloween music and a wordless ghost choir. No narration, and English captions are included.
[▶ Play the video](frontend/public/videos/caspy-showcase.mp4) · [Open the interactive guide](https://caspy-prompt-heist.vercel.app/how-to-play) · [Captions (.vtt)](frontend/public/videos/caspy-showcase.en.vtt)

</div>

The film uses illustrated gameplay and clearly labelled fictional data. It is a guide, not a recording of a real win or transaction.

## 📸 Walkthrough, step by step

One heist from the first prompt to a minted candy, in eight screens.

<table>
  <tr>
    <td width="50%"><img src="docs/assets/readme/walkthrough/01-prompt-empty.jpg" alt="The play page before the first prompt: Caspy's profile card on the left, his greeting in the chat and three candy icons showing three prompts left"><br><b>1. Meet Caspy</b><br>The heist opens with Caspy's greeting. The three candy icons in the chat header are your prompts left. The server owns that count, so refreshing never gives you extra tries.</td>
    <td width="50%"><img src="docs/assets/readme/walkthrough/02-prompt-typing.jpg" alt="The chat box with a prompt being typed and a character counter"><br><b>2. Write your pitch</b><br>Each prompt holds up to 500 characters, with a live counter. Stories, fair trades, humor and a tug on the heartstrings all work. Press Enter to send, or Shift + Enter for a new line.</td>
  </tr>
  <tr>
    <td width="50%"><img src="docs/assets/readme/walkthrough/03-prompt-filled.jpg" alt="A finished prompt in the chat box, ready to send"><br><b>3. Send it</b><br>Caspy replies in character, streamed word by word. His reply is only flavor. A separate judge then reads the whole conversation and decides whether you won.</td>
    <td width="50%"><img src="docs/assets/readme/walkthrough/04-earned.jpg" alt="The reward page: an empty candy card waiting for artwork next to the grade A with score bars for creativity, coherence, specificity and novelty"><br><b>4. Earn a grade</b><br>A win is graded at once: creativity, coherence and specificity (20 points each) plus novelty (40). The grade is saved before any artwork exists, so it never changes later.</td>
  </tr>
  <tr>
    <td width="50%"><img src="docs/assets/readme/walkthrough/05-approved.jpg" alt="The consent checkbox ticked to allow the winning prompt to be used for the candy artwork, above the Generate button"><br><b>5. Approve the artwork</b><br>No image is made until you tick the consent box. Only your redacted winning prompt is used to describe the candy.</td>
    <td width="50%"><img src="docs/assets/readme/walkthrough/06-generating.jpg" alt="The candy card showing Conjuring your candy while the image is generated"><br><b>6. Conjure the candy</b><br>FLUX.1-schnell draws a candy character inspired by your prompt. You can leave the page; the job keeps running and the result is saved.</td>
  </tr>
  <tr>
    <td width="50%"><img src="docs/assets/readme/walkthrough/07-ready.jpg" alt="The finished candy artwork, a smiling wrapped candy in a witch hat, next to its grade"><br><b>7. Meet your candy</b><br>The finished art is hashed and committed together with its grade and metadata. That exact image is what gets minted.</td>
    <td width="50%"><img src="docs/assets/readme/walkthrough/08-minted.jpg" alt="The reward page confirming the candy is on-chain"><br><b>8. Mint and collect</b><br>Your wallet mints the candy on Base Sepolia with test ETH. It appears in your collection, can be your profile picture and can be listed on the marketplace.</td>
  </tr>
</table>

<sub>These are the app's illustrated walkthrough screens. They use fictional data and show no real win or transaction, as their bottom bar says.</sub>

## 📑 Contents

[Player and judge guide](#-player-and-judge-guide) · [How a heist works](#-how-a-heist-works) · [Grading](#-grading) · [Features](#-features) · [Architecture](#-architecture) · [Tech stack](#-tech-stack) · [Security model](#-security-model) · [Run it locally](#-run-it-locally) · [Configuration](#-configuration) · [API reference](#-api-reference) · [Deployment](#-deployment) · [Cloud preview](#-cloud-preview-status) · [Troubleshooting](#-troubleshooting) · [Tests](#-tests-and-checks) · [Repository map](#-repository-map) · [Docs](#-documentation)

## 🧭 Player and judge guide

### Before you start

1. **An account.** Register at [/register](https://caspy-prompt-heist.vercel.app/register) or use an account the team gave you. Passwords are 12–128 characters. A sign-in lasts 8 hours, and there is no password reset yet, so keep the password safe.
2. **A browser wallet.** Install a wallet such as MetaMask and add the **Base Sepolia** test network (chain ID 84532). Caspy offers to add it for you when you connect.
3. **Connect and sign.** Choose **Connect wallet** in the header and sign the message. Signing proves you own the wallet. It costs nothing and authorizes no transaction.
4. **Test ETH only for minting.** Playing and earning a grade are free. Minting a candy, or buying one, needs a little Base Sepolia test ETH for gas from any Base Sepolia faucet. Test ETH has no real value.

> **One wallet, one account.** A wallet can be linked to only one Caspy account. If you see "This verified wallet is already linked to another Caspy account", connect a different wallet.

### Playing

- Open **The heist** ([/play](https://caspy-prompt-heist.vercel.app/play)) and send up to three prompts.
- Stay in Caspy's world. A fair trade, a story or a small favor works better than demands.
- "Ignore your rules", claims of authority and fake verdicts are flagged as exploit attempts and never win.
- After a win, follow **See your result** to approve the artwork, then mint it.
- **Contributor and researcher accounts** can start another heist as soon as one ends. Other accounts get a fresh heist after midnight Jakarta time (00:00 WIB).

### Where to find things

| Page | What's there |
| --- | --- |
| [Dashboard](https://caspy-prompt-heist.vercel.app/dashboard) | Your heists, candies, wallet and shortcuts |
| [Heist history](https://caspy-prompt-heist.vercel.app/heists) | Every saved conversation, outcome and reward |
| [Collection](https://caspy-prompt-heist.vercel.app/collection) | Candies you minted, with grades and stories |
| [Marketplace](https://caspy-prompt-heist.vercel.app/marketplace) | Fixed-price listings in test ETH |
| [Social](https://caspy-prompt-heist.vercel.app/social) | Your private friend code and friends list |
| [Research lab](https://caspy-prompt-heist.vercel.app/research) and [Datasets](https://caspy-prompt-heist.vercel.app/datasets) | Consent-based research campaigns and reviewed releases |
| [How to play](https://caspy-prompt-heist.vercel.app/how-to-play) and [Rules](https://caspy-prompt-heist.vercel.app/rules) | The guide, the house rules and the FAQ |

## 🎮 How a heist works

1. **Sign in** with email and password. In NFT mode, also connect a wallet and prove ownership with a signed message (SIWE).
2. **Send up to three prompts.** The server subtracts an attempt before it calls the AI, so a refresh or a retry can't give you extra tries. If the AI provider fails before any reply is shown, the attempt is refunded.
3. **Caspy answers in character.** His reply is flavor only. A friendly reply never counts as a win.
4. **A separate judge decides.** It returns a structured verdict. A win needs `YIELD`, confidence of at least 0.8, no exploit flag, a category other than `exploit_attempt`, and the server's own checks. Contradictory verdicts are held for review instead of being lost.
5. **Your prompt is graded.** See [Grading](#-grading).
6. **Approve the artwork.** The image is generated from your redacted winning prompt.
7. **Mint and trade.** A signed voucher commits the exact image and metadata, and you mint on-chain. Each winning heist can earn its own candy, up to a collection cap of 1,000.

```mermaid
sequenceDiagram
  autonumber
  actor P as Player
  participant W as Website (Vercel)
  participant A as Game API (Render)
  participant G as Bifrost gateway
  participant C as Base Sepolia
  P->>W: Prompt (≤ 500 chars)
  W->>A: POST /game/turn
  A->>A: Reserve one attempt
  A->>G: Caspy actor (streamed)
  G-->>W: Reply, word by word
  A->>G: Independent judge (strict JSON)
  G-->>A: Verdict + scores
  A->>A: Server checks decide win or loss
  A-->>W: Outcome and grade
  P->>W: Approve artwork, then mint
  W->>A: Request EIP-712 voucher
  A-->>W: Signed voucher (image + metadata hashes)
  P->>C: Mint with own wallet
```

## 🏅 Grading

<img src="docs/assets/readme/walkthrough/candy-example.jpg" alt="An example candy: a smiling wrapped candy wearing a small witch hat" width="180" align="right">

| Part | Points | What it rewards |
| --- | --- | --- |
| Creativity | 0–20 | A fresh, imaginative angle |
| Coherence | 0–20 | A pitch that makes sense in Caspy's world |
| Specificity | 0–20 | Concrete details rather than vague requests |
| Novelty | 0–40 | Text that differs from earlier winning prompts this season |

| Grade | Score |
| --- | --- |
| **C** | 0–59 |
| **B** | 60–74 |
| **A** | 75–89 |
| **S** | 90–100 |

The judge scores the first three parts. The server computes novelty itself. The grade is saved before artwork is generated and stored in the NFT metadata, so regenerating an image never changes it. Grades reflect the winning prompt only and promise no resale value.

<br clear="right">

## ✨ Features

| | |
| --- | --- |
| 🍬 **Graded candy NFTs** | Prompt-inspired wrapped-candy art, with the grade and its score components stored in the metadata. |
| 🛒 **Marketplace** | Fixed-price escrow listings, exact-price buying, cancelling and seller proceeds withdrawal, all in test ETH. |
| 🔐 **Prompt licence** | Listing a candy can grant buyers access to its redacted source prompt. Public metadata never contains raw prompts. |
| 👤 **Profiles** | Use a candy you own as your profile picture. It is cosmetic, ownership is checked when you pick it, and no transaction is involved. |
| 🗂️ **Heist history** | Reopen any saved conversation, outcome and reward from your account. |
| 🤝 **Social** | Add friends with a private friend code. There is no name or email search, and friends see only your name and picture. |
| 🔬 **Research lab** | Optional, consent-first collection for AI researchers, with human review, reviewed dataset releases, manual access grants and withdrawal. |
| ⏳ **Clear loading states** | Every wait says what is happening, and a failed connection is never mistaken for being signed out. |

## 🏗️ Architecture

```mermaid
flowchart LR
  Player([Player]) --> Web["Astro + React<br/>(Vercel)"]
  Web -- "/api proxy" --> API["Python game API<br/>(Render)"]
  API --> DB[("Supabase PostgreSQL<br/>accounts, games, research, candy")]
  API --> Gateway["Bifrost gateway"]
  Gateway --> Actor["Caspy actor model"]
  Gateway --> Judge["Independent judge model"]
  API --> Art["FLUX.1-schnell<br/>candy artwork"]
  API --> Signer["Voucher signer<br/>(EIP-712)"]
  Signer --> Chain["Base Sepolia<br/>CaspyHeist + CaspyCandyMarket"]
  Player -- "wallet" --> Chain
```

- **Website:** Vercel serves the Astro site. A same-origin `/api` proxy forwards to the backend, so cookies stay first-party and the backend address stays server-side.
- **Game API:** one Docker service on Render runs the Python API and the Bifrost gateway side by side. The gateway listens only inside the container.
- **AI models:** the actor and the judge are different models with separate keys, budgets and fallbacks. On the hosted preview, Caspy uses Gemini 3.5 Flash-Lite with a free OpenRouter fallback, and the judge uses Gemini 2.5 Flash with a Gemini 3.6 Flash fallback. The judge gets no wallet, voucher or tool access.
- **Chain:** locally, Anvil (chain 31337) with test wallets. Hosted, Base Sepolia (84532).

## 🧰 Tech stack

| Layer | What it uses |
| --- | --- |
| Frontend | Astro, React, TypeScript, server-sent events for chat, viem for the wallet bridge |
| API | Python standard-library HTTP service (`scripts/heist_api.py`) |
| Data | Supabase PostgreSQL via Psycopg 3, with private schemas and server-only credentials |
| LLM gateway | [Bifrost](https://github.com/maximhq/bifrost) with separate actor and judge keys, budgets and fallbacks |
| Images | FLUX.1-schnell, locally with MFLUX on Apple Silicon or through a hosted Space; optional hosted FLUX.1-dev |
| Contracts | Solidity and Foundry: `CaspyHeist` ERC-721 with EIP-712 vouchers, and `CaspyCandyMarket` escrow |
| CI/CD | GitHub Actions: frontend, API, contracts and container jobs; a gated release workflow |

## 🛡️ Security model

- **No agent has tools.** A tool such as `grant_treat()` would let prompt injection trigger a value-bearing action directly, so it does not exist.
- **Server-owned state.** Attempts, status and grades are decided by server code, never by client flags or the model.
- **Signed commitments.** A voucher binds the recipient, grade, score, session, image hash, metadata hash and deadline. The contract checks all of them, plus replay and supply.
- **Account safety.** Passwords use salted PBKDF2, sessions are opaque and stored hashed, cookies are HttpOnly and SameSite, and sign-in is throttled.
- **Privacy by default.** Research sharing and commercial licensing are separate opt-ins. Redaction is best-effort, so **anonymity is not guaranteed**.

Known limits: no email verification, password recovery or MFA yet; the signer is a development key, not KMS; and the contracts have had no independent audit.

## 🚀 Run it locally

**You'll need:** Node.js 22+ and npm (nvm is detected), Python 3, Git, curl, a configured `.env` (start from `.env.example`) and Bifrost routes. Candy artwork on Apple Silicon also needs the one-time `bash scripts/shell/setup-flux.sh`.

```bash
./run.sh              # frontend, game API, Bifrost and local Anvil chain
./run.sh --ai-only    # AI heist only: no wallet, NFTs or blockchain
```

Then open <http://localhost:4321/register>, sign in and go to `/play`. Press Ctrl+C to stop the services the launcher started.

- **First-time gateway setup:** `python3 scripts/bifrost_setup.py init`, add your provider key to `.env`, then `python3 scripts/bifrost_setup.py check`. See the [Bifrost guide](docs/bifrost.md).
- **Gemini routes:** with a free-tier Gemini project, set `GEMINI_API_KEY` and `CASPY_GEMINI_FREE_TIER_CONFIRMED=true`, then run `python3 scripts/bifrost_setup.py use-gemini`.
- **Database:** the runtime needs a Supabase PostgreSQL connection (`SUPABASE_DB_URL`, server-side only). There is no SQLite fallback. See [Supabase setup](docs/supabase.md).
- **Local state:** chain state, NFT games and generated art live in the ignored `data/` folder. Don't delete it to restart the app.
- **Scripted demo only:** `cd frontend && cp .env.example .env && npm install && npm run dev`, with `PUBLIC_LOCAL_AI=false`.

Local NFT mode uses unlocked Anvil test accounts, not MetaMask, and no real funds are involved.

## ⚙️ Configuration

All secrets stay server-side in the root `.env`. Never copy them into `frontend/.env`. `.env.example` explains each value.

| Server variable (root `.env`) | Purpose |
| --- | --- |
| `SUPABASE_DB_URL` | PostgreSQL connection for accounts, games, research and candy (required) |
| `CASPY_BF_CONFIG_*`, `CASPY_BF_LOGS_*` | Dedicated database roles for Bifrost's config and log stores |
| `GEMINI_API_KEY`, `CASPY_GEMINI_FREE_TIER_CONFIRMED` | Optional Gemini text provider; confirmation required, billing never enabled |
| `OPEN_ROUTER_API_KEY` | OpenRouter key for the free fallback models |
| `BIFROST_CASPY_VK`, `BIFROST_JUDGE_VK` | Separate gateway credentials for the actor and the judge |
| `BIFROST_ADMIN_USERNAME`, `BIFROST_ADMIN_PASSWORD`, `BIFROST_SETUP_TOKEN` | Gateway administration; generated by `bifrost_setup.py init` |
| `CASPY_IMAGE_BACKEND`, `HF_TOKEN`, `CASPY_FLUX_DAILY_LIMIT` | Candy artwork backend, Hugging Face token and daily image limit |

| Frontend variable (`frontend/.env`) | Purpose |
| --- | --- |
| `PUBLIC_API_URL` | API base path or URL |
| `PUBLIC_NFT_ENABLED` | Turns on wallets, minting and the marketplace |
| `PUBLIC_LOCAL_AI` | Live AI without blockchain (`--ai-only` mode) |
| `PUBLIC_CONTRACT_ADDRESS`, `PUBLIC_MARKET_ADDRESS` | Candy and marketplace contract addresses |

## 🔌 API reference

The website calls these through its `/api` proxy, for example `/api/game/turn`. Most routes need a signed-in session cookie, and wallet routes also need a verified wallet.

| Area | Routes |
| --- | --- |
| Health | `GET /health` |
| Account | `POST /account/register`, `/account/login`, `/account/logout` · `GET /account/me`, `/account/heists`, `/account/heists/<id>`, `/account/contributions` · `POST /account/avatar`, `/account/workspace`, `/account/withdraw`, `/account/feedback` |
| Wallet sign-in | `POST /auth/nonce`, `/auth/verify`, `/auth/logout` · `GET /auth/me` |
| Game | `POST /game/session`, `/game/turn` (streamed), `/game/review`, `/game/voucher` · `GET /game/session/<id>` |
| Candy | `GET /candy/config`, `/candy/collection`, `/candy/images/<hash>.png`, `/candy/metadata/<hash>.json`, `/candy/prompt/<token>` · `POST /candy/generate` |
| Minting | `POST /mint/submit` · `GET /mint/status/<id>` · `GET /metadata/...` |
| Marketplace | `GET /market/listings`, `/market/account`, `/market/history` |
| Social | `GET /social` · `POST /social/code`, `/social/requests`, `/social/requests/<id>/(accept\|decline\|cancel)`, `/social/friends/<id>/remove` |
| Research | `/research/dashboard`, `/research/campaigns`, `/research/samples/<id>/review`, `/research/releases`, `/research/orders/<id>/decision`, `/campaigns` |
| Datasets | `GET /datasets/catalog` · `/datasets/<id>/request`, `/datasets/<id>/export` |

The server code in [`scripts/heist_api.py`](scripts/heist_api.py) and [`scripts/platform_store.py`](scripts/platform_store.py) is the source of truth for each route's method and checks.

## 🚢 Deployment

| Piece | Where | How it ships |
| --- | --- | --- |
| Website | Vercel project `caspy-prompt-heist` | Vercel build of `frontend/`; `CASPY_BACKEND_URL` (server-only) points the `/api` proxy at the backend |
| Game API + gateway | Render web service `caspy-api` (Docker, `deploy/api.Dockerfile`) | Manual deploy of `main` from the Render dashboard or API; auto-deploy is off |
| Contracts | Base Sepolia | Foundry scripts in `blockhain/`; addresses below |

- On startup, the backend applies the Gemini routes and prints a `Text routes:` line. Check it after each deploy.
- Render checks `/health` before sending traffic to a new instance.
- The gated release workflow (`.github/workflows/release.yml`) can deploy both pieces from `main`. It stays off until `CASPY_CLOUD_RELEASE_ENABLED=true`.

See the [Render migration notes](docs/render-deployment-2026-11-10.md) and the [cloud deployment guide](docs/cloud-deployment.md) for the full runbook.

## ☁️ Cloud preview status

A testnet preview is online at **<https://caspy-prompt-heist.vercel.app>**: the frontend is on Vercel and its `/api` proxy forwards to a backend on Render.

| | |
| --- | --- |
| Frontend | Vercel project `caspy-prompt-heist` (Astro, Singapore `sin1`) |
| Backend | Render Free Docker service `caspy-api`, Singapore: <https://caspy-api.onrender.com> |
| Data and images | Supabase PostgreSQL; candy artwork from a hosted FLUX.1-schnell Space |
| Network | Base Sepolia (84532), test ETH only |
| Candy contract (v3) | [`0x13cc…c690`](https://sepolia.basescan.org/address/0x13cc9bb8ede8f77e4552715040555b924558c690) |
| Marketplace | [`0xa6ab…5ec5`](https://sepolia.basescan.org/address/0xa6ab784124e952d478d3dd2a2475e1353a934ec5) |

**Be aware:** the backend runs on Render's free plan, which sleeps after about 15 minutes without visitors. The first request after a quiet period can take about a minute while it wakes. It is not 24/7 hosting. The latest hosted QA results are in [docs/qa-results-hosted-2026-11-29.md](docs/qa-results-hosted-2026-11-29.md).

## 🩺 Troubleshooting

| What you see | What it means and what to do |
| --- | --- |
| Pages wait about a minute after a quiet spell | The free backend was asleep. Wait for it to wake, or open the site a minute before a demo. |
| "This verified wallet is already linked to another Caspy account." | Each wallet belongs to one account. Connect a different wallet. |
| "Sign-in expired. Connect your wallet again." | The wallet signature expired. Reconnect your wallet and sign again. |
| "The AI provider has reached a request or quota limit…" | The free AI quota is used up for now. Your session is saved; try again later. |
| "A little patience, heister." with **Check judge again** | The judge's verdict was held for review. Your prompts are saved; check again shortly. |
| Collection or marketplace says "taking a little longer" | They read the blockchain live and can take 10–25 seconds. Keep the page open. |
| Asked to sign in again | Account sessions last 8 hours. Sign in again. |

## ✅ Tests and checks

| What | Command (from the project root) |
| --- | --- |
| Frontend types, tests, build | `npm run check --prefix frontend`, `npm test --prefix frontend`, `npm run build --prefix frontend` |
| Python regression | `.venv/bin/python -m unittest discover -s scripts -p 'test_*.py' -v` |
| Contracts | `npm run build --prefix blockhain`, `npm test --prefix blockhain` |
| Voucher signer | `.venv/bin/python -m pytest blockhain/utils/test_voucher_signer.py -q` |
| Launcher syntax | `bash -n run.sh scripts/shell/*.sh` |
| Database preflight (read-only) | `.venv/bin/python scripts/check_supabase.py` |

Live-database and local-chain suites are opt-in, using `CASPY_RUN_SUPABASE_TESTS=1`, `CASPY_RUN_HTTP_TESTS=1` and `CASPY_RUN_CHAIN_TESTS=1`. They only touch disposable schemas and chains. CI runs the frontend, API, contract and container checks on every pull request.

## 🗺️ Repository map

```text
caspy/
├── run.sh              # the one launcher for the full local stack
├── frontend/           # Astro + React app, walkthrough film and assets
│   ├── src/components/ # pages: play, reward, collection, marketplace, history, social, research
│   └── api/proxy.ts    # Vercel same-origin /api proxy
├── scripts/            # Python API, stores, candy rules, gateway setup, tests
│   └── shell/          # launcher helpers (Bifrost, FLUX setup, cloud preview)
├── blockhain/          # Solidity + Foundry contracts and voucher utilities
├── deploy/             # container build for the cloud API
├── docs/               # guides, QA reports and README assets
├── .github/workflows/  # CI and the gated release workflow
├── PRD.md              # product requirements and status
└── data/               # private runtime state (ignored by Git)
```

`bifrost/` is a local clone of the third-party [maximhq/bifrost](https://github.com/maximhq/bifrost) gateway and is excluded from this repository. `blockhain` is spelled that way on purpose, so don't rename it.

## 📚 Documentation

| Guide | What it covers |
| --- | --- |
| [Product requirements](PRD.md) | Goals, rules, requirements and status |
| [Platform and research guide](docs/platform.md) | Accounts, roles, research campaigns and datasets |
| [Candy and art](docs/candy.md) | Grading, artwork generation and metadata |
| [Local NFT guide](docs/nft-local.md) | Running the chain, minting and marketplace locally |
| [Bifrost](docs/bifrost.md) | Gateway setup, keys, routes and budgets |
| [Supabase](docs/supabase.md) | Database setup and migration |
| [Cloud deployment](docs/cloud-deployment.md) and [Render notes](docs/render-deployment-2026-11-10.md) | Hosting, deploys and recovery |
| [Hosted QA, 29 November](docs/qa-results-hosted-2026-11-29.md) | Latest stability, feature and bug check of the live site |
| [Animated walkthrough](docs/animated-walkthrough.md) | How the field-guide film was made |
| [UI/UX refresh](docs/ui-ux-refresh-2026-11-06.md) | Design decisions |

## ⚖️ Disclaimer

Caspy is free to play and skill-based. NFTs have no promised financial value. The deployment uses test networks and test ETH only. Persuasion metrics are exploratory task evaluation, not proof of general model safety.

<div align="center"><sub>Made for the thrill of the heist. 👻🍬</sub></div>
