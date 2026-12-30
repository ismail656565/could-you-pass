# TikTok cross-posting via Buffer

Every Short that the YouTube autopilot renders, and that passes its quality check, is also posted to TikTok
through the Buffer API. TikTok publishes in three daily slots: **12:00, 17:00 and 21:00 Europe/Berlin**.
The YouTube pipeline stays unchanged. TikTok runs as its own step with its own status and can never block
a YouTube upload.

```
render → qa_check ──► YouTube upload (unchanged)
              └──► stash → autopilot/tiktok/pending/   (only if TIKTOK_MODE ≠ off)
                     └──► python -m autopilot.tiktok run
                          intake: SHA-256 dedupe, vertical?, QA passed?, Short?
                          → tus upload to uploads.buffer.com → wait until asset "ready"
                          → createPost(customScheduled, dueAt = next free slot)   max. 10 queued
                          → SQLite history autopilot/tiktok/state/tiktok_publish.sqlite3
```

## 1. API key (never commit it)

1. Buffer → https://publish.buffer.com/settings/api → create a key. It must be allowed to post and to
   upload media (scope `assets:write`).
2. **GitHub Actions:** Repository → Settings → Secrets and variables → Actions → *New repository secret*.
   Name it `BUFFER_API_KEY`.
3. **Local (optional):** add the line `BUFFER_API_KEY=...` to `autopilot/.env`. That file is already in
   `.gitignore`.

The key is only ever sent in the `Authorization` header. It never appears in logs, reports, the database
or exception messages, and a unit test checks this.

## 2. Connect TikTok in Buffer
In Buffer, connect the TikTok account as a channel. The code finds the organization and the TikTok channel
by itself. If there are several TikTok channels, set the repository variable `BUFFER_TIKTOK_CHANNEL_ID`.

## 3. Modes
The mode comes from the repository variable `TIKTOK_MODE` if it is set. Otherwise it comes from the
committed file `autopilot/tiktok/mode.txt`, which currently says **`dryrun`**.

| value | what happens |
|---|---|
| `off` | Nothing happens; the pipeline behaves exactly as before. |
| `dryrun` | New Shorts are collected and checked, and read-only API calls plan their slots (`reports/last-run.json`). **Nothing is created on Buffer.** A dry-run Short is final (`dryrun`) and is never posted later. |
| `draft` | Shorts are uploaded and saved as Buffer **drafts**. Drafts are never published. |
| `live` | Shorts are uploaded and scheduled into the free slots, then published automatically. |

**Only newly produced Shorts.** The module never scans old videos. It only takes Shorts that the
production run hands over right after their QA, and only if that was **no more than 2 days ago**
(`TIKTOK_MAX_AGE_DAYS`). Anything older is marked `skipped – no backfill`.

**Exception: channel backfill (owner, 30.12.2026).** `python -m autopilot.tiktok.sync` (workflow "TikTok – Kanalabgleich")
also takes the older public Shorts of the channel: at most 2 a day (`TIKTOK_BACKFILL_PER_DAY`), most viewed first, in two
extra slots (09:00 and 14:30 next to 12:00, 17:00, 21:00). Quiz Shorts are re-rendered from the repository; the old music
`sfx/music-tension.wav` (no proof of origin) is replaced by the licensed bed of the same format (only in the CI checkout),
and the guard's rights and statistics checks must pass. Shorts that cannot follow (no file, unproven sound, unsupported
claim such as "90% get wrong") get a `skipped` row in `state/sync/` with the reason and are listed under `backfillSkipped`
in `reports/sync.json`; they are not tried again. Backfill pauses while fewer than 150 Buffer requests are left in
30 days, so new Shorts always have room. Set `TIKTOK_BACKFILL_PER_DAY: '0'` in the workflow to stop it.

**Frequency = production.** Production uploads 3 Shorts a day, and TikTok has 3 slots a day (12:00,
17:00, 21:00). Each new Short takes the next free slot. Nothing is ever repeated or filled in, so on a
day with fewer Shorts TikTok simply gets fewer posts.

## 4. Emergency stop and cancelling scheduled posts
**Stop new scheduling.** Any one of these stops every write immediately:
- set the repository variable `TIKTOK_STOP=1` (Settings → Secrets and variables → Actions → Variables)
- create the file `autopilot/tiktok/STOP` (`python -m autopilot.tiktok stop`; undo with `resume`)
- set `TIKTOK_MODE=off`

Tested on 2026-12-15 with the real key in `live` mode with one eligible Short waiting: no new post, no
upload, no draft, no test post, and **0 HTTP requests to Buffer** (`reports/stop-test.json`).

**Posts that are already scheduled are NOT removed by the stop.** Buffer still publishes them on time.
To cancel them:
1. **Buffer website (fastest):** publish.buffer.com → TikTok channel → Queue → each post → Delete. Or use
   the channel menu → "Pause queue": nothing goes out until you resume it.
2. **Command line:** `python -m autopilot.tiktok cancel-scheduled --yes` (needs `BUFFER_API_KEY`). It
   deletes only the posts this module created (`deletePost`, verified in the schema). The history row goes
   back to `uploaded`, so the video is scheduled again only after you lift the stop.
3. **GitHub:** Actions → "TikTok Buffer – Test" → Run workflow → action `cancel` (available once the
   workflow is on main).

Turn the stop on first, then cancel. Otherwise the next run refills the queue.

## 5. Commands
```
python -m autopilot.tiktok check        # read-only: key, organization, TikTok channel, schema, queue, rate limits
python -m autopilot.tiktok plan         # dry run: which Short goes into which slot
python -m autopilot.tiktok run          # one pass in TIKTOK_MODE
python -m autopilot.tiktok draft --item autopilot/queue/done/2026-12-15-flag-duel-21.json --mp4 out/flag-duel-21.mp4
python -m autopilot.tiktok status       # YouTube and TikTok status side by side
python -m unittest autopilot.tiktok.tests.test_tiktok   # mocked tests, no network
```
Reports without secrets are written to `autopilot/tiktok/reports/` (`check.json`, `plan.json`,
`last-run.json`, `draft-test.json`).

## 6. Rules built in
- **Eligibility:** only `format != long`, a QA result without `blocked`, an audio track, vertical video
  (height > width) and a duration of 180 s or less. Anything else is marked `skipped` with the reason.
- **Duplicates:** the SHA-256 of the MP4 is unique in SQLite. A second render of the same queue item is
  skipped too, once the first one reached Buffer.
- **Queue:** at most 10 scheduled posts on the TikTok channel. Buffer's own queue is counted, including
  posts added by hand. Each run refills free places with the oldest waiting Shorts. A slot counts as taken
  if any post is due within ±10 minutes of it. The earliest slot is 20 minutes after "now".
- **Retries:** read queries are retried on network errors, 5xx and `UNEXPECTED`. Uploads are retried too:
  an unattached asset is deleted by Buffer after 7 days, so a retry is harmless. `createPost` is **never**
  retried blindly.
- **Uncertain responses:** after a timeout, 5xx or `UNEXPECTED` on `createPost`, the row is marked
  `uncertain`. The run then searches the channel's posts for the exact caption. If the post exists, its ID
  is saved; only if it doesn't is it created again. This happens immediately and again on every run.
- **Rate limits:** the `RateLimit` header is tracked and the run stops while 10 or more requests are still
  left in the 15-minute window. On a 429 the run waits for `Retry-After` if that is 90 s or less. A longer
  wait ends the run, and the next scheduled run continues.
- **Rejected posts:** a typed `MutationError` (for example "TikTok needs notification scheduling") is
  logged and retried on later runs, at most 3 attempts. After that the status is `failed`.
- **Status:** `pending → uploading → uploaded → scheduled|draft → sent|error`, plus `uncertain`,
  `skipped` and `failed`. YouTube status (`youtube_video_id`) is copied read-only from `queue/done`.
- **Log:** lines prefixed `TikTok:` in `autopilot/log.txt`, and per-video events in the SQLite `events`
  table.

## 7. GitHub Actions
- `autopilot.yml` (only when `TIKTOK_MODE` ≠ off):
  1. Waiting MP4s are restored from the Actions cache (`tiktok-pending-*`).
  2. `autopilot.py` stashes each new Short after QA.
  3. The step `python -m autopilot.tiktok run` runs with `continue-on-error`, so it can never turn the
     YouTube run red.
  4. The pending MP4s are saved back to the cache. The SQLite history is committed together with the
     other autopilot results.

  TikTok runs only in the `all` runs (main run 08:15 and backup 12:00 Berlin, plus manual dispatches).
  The 10-post queue covers about 3 days, so two runs a day keep it full while staying inside the
  free plan's 30-day request limit.
- `tiktok-buffer.yml` (test branch only): write `{"action": "check"}` or
  `{"action": "draft", "item": "2026-12-15-flag-duel-21"}` to `autopilot/tiktok/ci_request.json` and push.
  The workflow runs the mocked tests and the read-only check. For `draft` it also renders that existing
  Short, runs the production QA and saves it as a Buffer draft. The reports are committed back to the
  branch.

## 8. History and recovery
- **History** lives in the repository, not in a cache:
  - `state/tiktok_publish.sqlite3`
  - `state/tiktok_history.json`, a readable mirror that is rewritten on every change
  Both are committed by the autopilot after each run. If the database is ever missing or empty, it is
  rebuilt automatically from the JSON mirror.
- **Second safety net:** before creating any post, the run lists the channel's scheduled, sent and draft
  posts on Buffer. A Short whose exact caption is already there is adopted, not created again. Even a lost
  history cannot produce a duplicate.
- **Missing cached videos** (Actions cache evicted):
  1. If the row already has a Buffer asset that Buffer still holds, the post is created from that asset:
     no upload, no render.
  2. Otherwise the Short is re-rendered from the committed story and audio (no new voice, no cost) and
     goes through the same `qa_check` as production. The new SHA-256 is stored on the **same** history
     row (`recovered_from_sha`), so it can't become a second post.
  3. If neither works, the row becomes `failed` with the reason. It is never posted blindly.
- A queue item is matched with and without its date prefix (`2026-12-15-flag-duel-21` = `flag-duel-21`).

## 9. Production readiness test (2026-12-15)
| check | result |
|---|---|
| Draft content | The downloaded Buffer asset is byte-identical to the render (same SHA-256): H.264 1080×1920, 25.3 s, AAC 48 kHz stereo, −14.3 LUFS, no silent or black stretch, exact caption |
| Single test post | `editPost` turned that same draft into a scheduled post (same post id, same asset: no new post, no new upload) |
| Publishing type | `schedulingType: automatic`, `notificationStatus: null`; the channel holds TikTok's `video.publish` scope and has no member device |
| Result | `sent` at 2026-12-15 13:30:33 UTC → https://tiktok.com/@couldyoupass.quiz/video/7719522479479459105 (TikTok id 7719522479479459105) |
| Day count after the test | 1 sent, 0 scheduled (Buffer `dailyPostingLimits`, limit 30/day) |
| Emergency stop | 0 requests with the real key in `live` mode |
| Capacity | 3 Shorts uploaded every day for the last 14 days, and 3/day queued through 26.12. → matches 3 TikTok slots/day |

`publish-test` can only run once. A lock in the history (`test_publication_post_id`) refuses a second
test publication, even after an unclear API answer.

## 10. Known limitations
- Buffer's API documents no idempotency key. Reconciliation relies on the exact caption text, which is
  unique because YouTube titles are unique.
- The `schedulingType` is `automatic`. If Buffer requires `notification` for this TikTok account (a
  personal profile), `createPost` is rejected with a clear message. Switch the TikTok account to a
  business account in Buffer, or adapt `build_post_input`.
- The `deletePost` result type (`DeletePostSuccess`) is not shown in the docs. `check` verifies the
  mutation through introspection before `cancel-scheduled` is ever needed.
- Waiting MP4s live in the Actions cache. GitHub evicts caches unused for 7 days; with 3 Shorts per day
  and 3 slots per day the backlog stays small. Evicted files are logged as missing (`NO_FILE`), never posted.
- Free Buffer plan: 1 API key; 150 requests per 15 minutes, 600 per 24 hours, 1,000 per channel per
  30 days. An idle run uses about 3 requests and each published Short about 5 (upload, asset polls,
  createPost). With 2 runs a day and 3 Shorts a day that is about 20 requests a day, or 600 a month.

## Kanalabgleich (seit 26.12.2026)
Die Quiz-Automatik merkt nur Shorts vor, die sie selbst rendert. Filme aus „Film upload“ oder von Hand hochgeladene Shorts kamen deshalb nie auf TikTok.
`.github/workflows/tiktok-sync.yml` (7× täglich, `python -m autopilot.tiktok.sync`) geht vom YouTube-Kanal aus: jedes öffentliche Hochformat-Video bis 3 Minuten
aus den letzten 7 Tagen, das weder in der Historie der Automatik noch in `state/sync/` steht, kommt in den nächsten freien TikTok-Platz.
- **Datei:** Entwurfs-Release `tiktok-inbox` (`<YouTube-ID>.mp4`) → Entwurfs-Releases der Film-Uploads (mit Prüfsumme) → neu rendern aus dem Repo.
- **Von Hand hochgeladenes Short:** `gh release upload tiktok-inbox <YouTube-ID>.mp4`. Fehlt die Datei, wird der Lauf einmal rot (GitHub-Mail) und `reports/sync.json` nennt die ID.
- **Fehler:** bis zu 3 Versuche, immer dieselbe Zeile, nie ein zweiter Post. **Nachweis:** `reports/sync.json` → `live` (TikTok-ID, Link, `public` laut TikTok-Videoseite).
- **Von Hand:** Workflow mit `plan`, `sync` oder `now` + YouTube-ID starten. Not-Aus und `mode.txt` gelten auch hier.
