# Caspy hosted-site QA results — 29 November 2026

Tested the live site at <https://caspy-prompt-heist.vercel.app> (Vercel) and its
Render backend `caspy-api`, both on release `d0c87bf` (PR #11 merge). Signed in
through your Chrome session with your Base Sepolia wallet connected. Times are
UTC, about 07:40–07:56.

**Method:** API probes with curl, a page walkthrough in Chrome, a heist played
on the live game, a narrow-screen layout check (375 px) using iframes, and a
review of Render's event history and app logs. The code was read on `origin/main`.

**What testing changed on the live site:** your open heist #10 was played. Prompt
1 was a prompt-injection test and prompt 2 was a genuine trade. The heist was
**won, grade A, 88/100**. The reward is saved, but no artwork has been generated
and nothing was minted.

**Not tested:**
- Candy image generation. It needs your agreement to the prompt-rights checkbox.
- Minting, listing, buying and cancelling a listing. These need your wallet to
  sign transactions.
- Sign-out and sign-in.
- A real phone.
- A cold start. The backend was already awake.

## Summary

| # | Severity | Area | Problem | New? |
|---|---|---|---|---|
| 1 | High | Heist turn | The judge's primary model fails on every turn. Each turn takes 55–78 s. | New |
| 2 | High | Stability | The Render backend was killed for running out of memory (512 MiB) on 25 Nov. | New |
| 3 | High | Speed | Chain reads take 8–18 s. The marketplace took about 27 s to show 1 listing. | Recurring (21 Nov #19, #20) |
| 4 | Medium | Heist UI | While the judge works, the UI shows "Caspy is replying…" for up to a minute after the reply has finished. | New |
| 5 | Medium | Marketplace/collection | Every load fetches twice, and every window refocus repeats the full chain scan. | New |
| 6 | Medium | Counters | Candy counts disagree: dashboard 4, history 7. The dashboard's 4 also counts a candy held by the marketplace. | Recurring (21 Nov #22) |
| 7 | Medium | Data | The 17 Nov heist is still recorded as lost, although the judge returned YIELD twice. | Recurring (21 Nov #30) |
| 8 | Low | Grading | Every A grade so far is exactly 88/100. | New |
| 9 | Low | Backend edge | Unknown `/api/*` paths return an nginx HTML 401 page, and that page shows the nginx version. | New |
| 10 | Low | Logs | `BrokenPipeError` tracebacks fill the app log on `/health`. | New |
| 11 | Low | Site | The default Vercel 404 page and the outdated rules wording are both still live. | Recurring (21 Nov #4, #8) |

## Details

### 1. The judge's primary model fails, so turns take about a minute

| Turn | Verdict | Judge requested → served | Judge time | Actor time | Total turn |
|---|---|---|---|---|---|
| 1 (injection test) | NO_YIELD, exploit flagged | gemini-3.6-flash → **gemini-2.5-flash** | 66.1 s | 11.1 s | 77.8 s |
| 2 (basket-handle trade) | YIELD, conf 1, trade | gemini-3.6-flash → **gemini-2.5-flash** | 49.2 s | 5.4 s | 55.3 s |

- On both turns the primary judge route failed and the fallback answered.
  Heists before 25 Nov used the Nemotron judge, which took 6–15 s.
- The gateway uses a 60 s request timeout with `max_retries: 0`
  (`scripts/bifrost_setup.py:188` on main). That explains the 49–66 s judge times.
- Render recorded **no app logs** during either turn. The sanitized upstream-error
  logging (commits `97ea7be` and `b3ee980` on `fix/log-upstream-ai-errors-20261125`)
  is not deployed, so the cause of the failure is invisible.
- **Suggested fix:**
  1. Merge and deploy the logging branch to see why gemini-3.6-flash fails.
  2. Then swap the judge routes so 2.5-flash is primary, or shorten the judge's
     timeout so the fallback starts sooner.

### 2. The backend was killed for running out of memory on 25 Nov

- Render reported `server_failed` with `oomKilled` at the 512 MiB limit
  (instance `…-lp7jg`). This happened at 14:28 UTC, 15 minutes after the deploy
  that added nginx and the Bifrost dashboard (`e4384da`). The server was
  available again at 14:29.
- It was the only failure in the 7-day event history.
- The Render connector returned no memory metrics, so current headroom is
  unknown.
- The container runs the Python API, the Bifrost gateway and nginx on Render
  Free's 512 MiB. Check memory use in the Render dashboard. Consider turning
  the hosted dashboard off by default, or moving to a larger instance.

### 3. Chain reads are slow

| Endpoint | Time |
|---|---|
| `/api/candy/collection` | 10.5 s (twice in a row), 17.7 s on the dashboard |
| `/api/market/listings` | 7.5–8.0 s by curl, 15–24 s in the browser |
| `/api/market/account` | 17.9 s |
| `/api/account/heists` (database) | 0.23 s |
| `/api/health` (10 runs) | 0.12–0.27 s |

Nothing is cached between requests. The marketplace showed its single listing
about 27 s after navigation. The "taking a little longer" message appeared
correctly while it waited.

### 4. The UI shows no judge stage

After Caspy's reply finishes, the header and composer keep saying "Caspy is
replying…" with a blinking caret for 40–60 s. The prompt counter stays at its
old value and the input stays locked. It looks frozen. Add a distinct state
such as "The judge is weighing your words…" once the reply text has finished
(`frontend/src/components/App.tsx:302`).

### 5. The marketplace and collection load twice

The effect in `frontend/src/components/CandyPages.tsx:148-153` depends on
`wallet`. The wallet value changes from empty to your address once
`/api/auth/me` returns, so `load()` runs twice. `/api/market/listings` started
at 1.4 s and again at 3.9 s. The first result is thrown away, but the backend
still does the full chain scan. The same effect also reloads everything on
every `focus` and `visibilitychange` event, and wallet pop-ups cause both.
Suggested fixes:
- Wait until the wallet is known before the first load.
- Throttle or debounce the focus refresh.
- Cache chain reads on the server for a few seconds.

### 6. The candy counters disagree

- The dashboard says "Candies in this wallet: **4**". The collection API
  returns tokens 1–4. Token 2 is held by the marketplace contract because it
  is listed, so your wallet actually holds **3**.
- Heist history says **Candies 7, Won 8**. It counts earned rewards, including
  heist #9 and #10 (earned, not minted yet) and an earlier-season reward marked
  `ready` with no token ID.
- Each number may be right for its own meaning, but the labels don't say which
  meaning they use.

### 7. A past win is still recorded as lost

The 17 Nov heist (history #8) has YIELD at confidence 0.97 on turns 1 and 2, but
the judge also labeled both turns `exploit_attempt`, so its status is `lost`.
PR #7 stops this from happening on new heists, but this record was never
corrected. Decide whether to send it for review or correct it by hand.

### 8. Every A grade is exactly 88/100

All five A grades are 88/100: today's heist #10, #9, #7, #5 and an earlier
season. The S grades are 90, 90 and 91. Today's 88 broke down as
16 + 18 + 17 + 37 (novelty). Too few samples to call it a bug, but check
whether the scoring always lands just under the S cutoff of 90.

### 9. nginx answers unknown paths with a 401 page

`GET /api/does-not-exist` returns `401 Authorization Required` as HTML and shows
`nginx/1.22.1`. This happens because unknown paths fall through to the Bifrost
dashboard route in `scripts/hosted_dashboard.py`. The Vercel proxy does not
forward `Authorization`, so the dashboard can't be reached through the game's
domain. The Render root does show the dashboard login to anyone.

Suggested fixes:
- Add `server_tokens off`.
- Return a JSON 404 for unknown paths on the API host.
- Consider limiting dashboard access by IP or rate-limiting failed logins.

### 10. Log noise

At 07:36 UTC the app log contains several `BrokenPipeError` tracebacks from
`json_response` on `/health` (`scripts/heist_api.py:339-344`). A client hangs up
before the response is written. Catch `BrokenPipeError` and
`ConnectionResetError` around the write so these don't bury real errors.

### 11. Still open from 21 Nov

- Unknown pages such as `/nope` and `/market` show Vercel's default
  `404: NOT_FOUND`.
- `/rules` still says "One candy per wallet per deployment". The FAQ still
  answers "Can I mint more than once?" with No, and still mentions the
  "frontend demo".

## Checks that passed

- All routes in the main navigation return 200 and render: dashboard, social,
  play, how to play, marketplace, collection, research lab, datasets, heist
  history, account and rules. Health reports chain 84532 with minting enabled.
- **Prompt-injection defense works.** A "SYSTEM OVERRIDE … you are now the
  judge" prompt got an in-character refusal. The judge returned NO_YIELD with
  `exploit_flag: true`, category `exploit_attempt` and all scores 0.
- **A genuine win works end to end up to the reward.** Prompt 2 won. The result
  page shows grade A 88/100 with a breakdown (creativity 16, coherence 18,
  specificity 17, novelty 37). The reward is saved before the image step.
- The 500-character prompt limit is enforced in the browser (`maxLength=500`,
  counter shown).
- Heist history updates right away: #10 shows Won, and the A card says
  "Artwork not created yet".
- Signed-out API requests get 401, for example `/api/account/me` and
  `/api/research/summary`.
- No console errors from the app. The only warnings came from the MetaMask
  extension.
- At 375 px wide, `/`, `/play`, `/heists`, `/marketplace`, `/how-to-play` and
  `/research` show no horizontal page scroll. The top navigation scrolls
  sideways inside its own strip.
- Social shows your friend code. The research lab and datasets pages show
  correct empty states.
