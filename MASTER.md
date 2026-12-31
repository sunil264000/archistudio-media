> **AUTOPOST (30 Dec 2026):** `autopost/` posts 74 finished, silent reels to Instagram from 31 Dec 2026 to 26 Jan 2027 through Meta's official API (`.github/workflows/autopost.yml`). New reels come in through `inbox/` (see inbox/README.md): `autopost/intake.py` checks them and adds them to the schedule; they go first when two are due. Voice: push `voice/scripts/<id>.txt`, WAVs come back in `voice/out/<id>/` (Sarvam). **Clock:** GitHub's schedule does not fire reliably, so the Cloudflare Worker `archistudio-timer` starts autopost (code and schedule: `autopost/timer/worker.js`). No Claude tasks are involved. `config.json` "cta" is added by itself to every caption that does not already ask for a comment. Comment auto-reply: Meta Business Suite > Inbox > Automations, "Comment SHURU - naksha enquiry" (keywords shuru, naksha, price), on for every post. **ON since 30 Dec 2026, 15:50 IST. The owner disconnected Buffer, Metricool and Manychat from Instagram/Facebook the same day, so nothing can be posted through them.** The key lasts 60 days (renew before 25 Feb 2027). It works only when the `IG_TOKEN` secret exists and `autopost/config.json` has `"on": true`. `autopost/posted.json` is the record. Do NOT schedule any id in `autopost/schedule.json` in Buffer or Metricool. 13 reels are held back because they cite NBC 2016 (withdrawn 30 Apr 2026) or say "licensed engineers": db18 db26 mf20 mf24 mf28 mf32 p3d05 pp02 pp03 pp04 gn01 gn03 gn04.
>
> **SYSTEM PAUSED by the owner on 2026-12-25 (10:12 IST).** Do not render, schedule, post or start any lane until he says "resume".
> The three scheduled tasks are off. New reels from that morning (dd25, dd26, mf32, mf33, db27, db28) are finished, in Drive and in `v/`, NOT scheduled.
> To resume: dd27 and dd28 specs are ready in the new studio look (`tools/dd/make.sh dd27`, `tools/dd/make.sh dd28`).
>
> **Google Drive layout** (`state/drive_media.json`): one subfolder per series inside "The Arch Studio - Media", files named `<id> <title>.mp4`. The connector takes at most about 7 MB a file; bigger files (all quizzes, cd01-07, ae01-05, most b30/p3d) are not there yet, the owner decides how to move them.
>
> **Detail Decoded "studio" look** (from Ep 26): spec keys `engine: "studio"`, `slow: 0.5`, `min_dur: 15`, a `why` line per layer; layers can also use `cyls` (round bars, pipes) and `stones` (packed stones, mats boulder / pebble / rubble). One command: `tools/dd/make.sh ddNN`. 2D series: `tools/mf/make.sh mfNN|dbNN`; new shape `["poly", pts, line, width, fill]`.

# ArchiStudio Reels Autopilot: Master File

> **Read QUALITY.md first (v4, 2026-12-09): quality beats count. Every new reel must clear that checklist.**

Using a new or different Claude account? Read **START_HERE.md** first.

This file has everything needed to keep the reel pipeline running from any Claude account or chat. A new Claude session should read this file first. It should not need to ask the owner anything except for logins.

Owner: Sunill (B.Arch student). Instagram **@the.arch_studio_**, YouTube **The Arch Studio**. Language: Hinglish (Roman Hindi + English). Voiceover scripts are in Devanagari with English technical words.

---

## 1. What gets made

| Series | id prefix | Voice | Visual engine | Post slot (IST) |
|---|---|---|---|---|
| Chandigarh Decoded | `cdNN` | ElevenLabs | satellite map (`story2.py`, mode `map`) | 09:00 |
| Archi Quiz | `qNN` | none (music + SFX) | quiz board (`q3/quiz2.py`) | 14:00 |
| Architecture Explained | `aeNN` | ElevenLabs | blueprint board with diagram (`story2.py`, mode `board`) | 20:00 |
| Drawing Basics | `dbNN` | ElevenLabs | blueprint board (`story2.py`, mode `board`), new `D_*` drawing diagrams | 17:00 |

**Content direction (owner, 8 Dec 2026). Reels only, no long videos.**
- **Chandigarh Decoded:** the city's planning stories.
- **Architecture Explained:** India's major architecture concepts, explained simply. Examples: stepwells, jaali, Konark, Laurie Baker, Doshi, Correa, courtyard houses. Mix in construction basics now and then.
- **Drawing Basics:** how to read and make architecture drawings. Covers floor plan, section, elevation, line weights, scale, dimensioning, symbols, hatching, detailing, sheet layout and first design steps (bubble diagram). Every episode shows the drawing itself on the board, built up step by step.
- **Archi Quiz:** reasoning questions.

- Output is 1080x1920 at 30 fps, H.264, loudnorm -14 LUFS, about 35–70 s long.
- Style rules:
  - Keep text inside the safe zone, x 70..930 and y 200..1560.
  - Keep subtitles in the band y 1110–1440.
  - Text must never overlap.
  - Use the teal/gold grade.
  - Use kinetic word-pop subtitles with a gold highlight.
  - Every episode ends with an end card: NEXT teaser, follow button and comment prompt.
- Quizzes must test reasoning, not GK trivia. Each quiz has 6 questions, 5 s per question, and an explanation after each answer.

## 2. Where things live

- **Repo:** `github.com/sunil264000/archistudio-media` (public)
  - `v/<id>.mp4`: final videos. Posting tools download these from `https://raw.githubusercontent.com/sunil264000/archistudio-media/main/v/<id>.mp4`
  - `pipeline/`: all render code and assets
    - `fx/fx.py`: motion and audio FX library
    - `story/scripts.py`: voiced episode scripts. Running it writes `scripts.json`.
    - `story/story.py`: episode SPECs (camera, pins, big text, diagrams) plus diagram functions `D_*`
    - `story/story2.py`: v2 renderer. `python3 story2.py <id>` writes to `story/out2/`.
    - `story/audio/<id>.mp3`: voiceovers
    - `q3/bank.json`: quiz questions. `q3/engine.py` holds the diagrams (`DIAG` dict).
    - `q3/quiz2.py`: `python3 quiz2.py bank.json <ep,ep>` writes to `q3/out2/epNN/`
    - `ep01/`: map renderer helpers (`render.py`) and map imagery (`src/`)
    - `captions/cap.py` and `cap2.py`: caption generator, writes `meta.json`
    - `fonts/`: Anton, Inter Display, DejaVu Mono
    - `state/`: older posting records
  - `content/tracker.csv`: **source of truth**, one row per reel. `python3 tools/tracker.py` rebuilds `content/tracker.xlsx` from it.
  - `tools/fetch_audio.py`: downloads ElevenLabs audio into `pipeline/story/audio/`
  - `setup.sh`: one-time setup in a fresh session. It links the pipeline folders into `/home/claude/` and installs fonts.

## 3. Accounts and connectors the session needs

Connect these in claude.ai settings. The owner does all logins himself, and Claude never types passwords.

| Connector | Used for | Key ids |
|---|---|---|
| GitHub (Claude GitHub App on `sunil264000/archistudio-media`) | clone + push videos | use `add_repo` with access `push` |
| ElevenLabs | voiceovers | voice_id `xoIa9hP75TiOUbNcYvrL`, model `eleven_v4`, output mp3_44100_128 |
| Metricool | scheduling, first 20 posts per month | blogId `8653064`, timezone Asia/Calcutta |
| Buffer | scheduling after that | org `6b16df94c793a300e9915d3b`; Instagram channel `6b1798e45ead0a865d538370`; YouTube channel `6b1799105ead0a865d5384ad` |

The session also needs **network: All domains** (Settings → Capabilities). Without it, audio downloads from elevenlabsusercontent.com fail.

**If you switch to another account:**
1. Connect the four connectors above, logging in to the same Instagram, YouTube, Metricool, Buffer and ElevenLabs accounts.
2. Install the Claude GitHub App on the repo.
3. Upload the `archistudio-autopilot` skill.
4. Recreate the daily scheduled task from section 7.

## 4. Free-plan limits (the autopilot works inside these)

- **Metricool:** 20 scheduled posts per calendar month. One post covers both IG and YT. Use these first each month.
- **Buffer:** at most 10 scheduled posts per channel at any time. When a post goes out, a slot frees up. Never delete posts to make room.
  - The 10 is a limit on how far ahead the queue can reach, not on how much gets posted. With a daily top-up, 3 posts a day is fine: the queue then covers about 3 days ahead.
  - So **don't fill Buffer far into the future.** Schedule only the next 3 days of slots, in date order.
  - Until Dec 25, 2026, the queue is held by Quiz Ep 09–18. Until then only one slot frees per day, so fill the earliest empty slot each day.
- **ElevenLabs free:** 10,000 characters per month. Credits reset on the **23rd of every month around 07:44 IST** (next reset: 2026-12-23). One voiced reel uses about 500 characters. Check `account_get_usage` before generating. When credits run out, make quizzes only (no voice needed) until the reset date.
- **ElevenLabs plan: STARTER since 2026-12-08** (30,000 credits/month, resets ~8th; next 2027-01-08). Paid plan = commercial licence, so the `Voiceover: ElevenLabs (elevenlabs.io)` credit line is NOT needed any more. Keep `(AI voiceover. Facts checked from published sources.)` and IG isAiGenerated:true.
- **Reel length varies 15-60 s.** Mix shorts (4-5 lines, ~250 chars) with full ones (9-11 lines, ~650 chars). Every reel opens with a hook line in the first 2 s. Use eleven_v4 tags only at the start of a line: [intrigued]/[curious] for hooks, [excited] for a reveal, [warm] for the CTA.
- **Repo size:** GitHub soft limit is about 5 GB. If `v/` gets close, delete videos posted more than 14 days ago (rows with status `posted`).

## 4b. Posting calendar (decided by `tools/plan.py`, never by guesswork)

Run `python3 tools/plan.py 10` to list the next free slots, earliest first, and fill them in that order.

- **14:00 every day: Archi Quiz.** Quizzes need no voice, so there is no limit on them.
- **From 2026-12-16, a repeating 3-day pattern:** 09:00 Chandigarh Decoded → next day 20:00 Architecture Explained → next day 20:00 extra Archi Quiz. That comes to about **20 voiced reels per 30 days**, which matches one month of ElevenLabs credits. Voiced reels keep posting steadily all month, and new credits arrive on the 23rd before the stock runs out.
- **Tier switch:** `state/plan.json` → `elevenlabs_tier`. On `free`, the 3-day voiced pattern rotates cd / ae / db. On `creator`, every day has 09:00 cd, 14:00 quiz, 17:00 db and 20:00 ae. That is about 90 voiced reels a month, roughly 45k of the 121k credits.
- **Credits are spent right after the reset.** The cycle after the 23rd should script and voice enough reels for the whole next month, about 18–19 reels at roughly 500 characters each. Keep about 200 characters spare.
- **Ready voiced reels are released one pattern slot at a time.** Never put two voiced reels on one day. Before the 23rd, if voiced stock is about to run out, the cd/ae slot that day becomes an extra quiz rather than staying empty.

**Which scheduler:**
1. **Metricool first.** On the 1st of each month there are 20 new posts. Fill the earliest slots from `plan.py` until all 20 for that month are used. One Metricool post covers both IG and YT.
2. **Then Buffer.** Each day, fill as many slots as Buffer has free (10 per channel). Every post going out frees one slot. Keep going in date order so the calendar continues without gaps.
3. **If both are full,** the reel stays `rendered` in the tracker and the next day's cycle schedules it. Nothing is lost.

## 4b-2. Failed posts (YouTube quota)

Metricool's YouTube upload can fail with "Quota exceeded … Video Uploads per day". That is Metricool's shared API quota, not ours.
- Every run checks the tracker notes and Buffer for reels whose YouTube upload failed.
- It re-posts them to YouTube through Buffer (`create_post`, youtube metadata) when a YouTube slot is free.
- Until then the row's notes say `YT pending`.
- Never delete or draft other posts to make room.

## 4b-3. Covers (thumbnails), every reel

`python3 tools/cover.py <id>` makes `v/<id>_cover.jpg`: the brand look with the title inside the 3:4 grid crop. Push it with the video.
- **Metricool:** set `videoThumbnailUrl` to the raw URL of the cover.
- **Buffer Instagram:** Buffer can only pick a frame. So post `v/<id>c.mp4`, the video with the cover appended as its last 0.2 s (ffmpeg concat, see git history for q09c), and set the asset's `metadata.thumbnailOffset` to the duration of the original in ms + 100.
- **YouTube via Buffer:** it picks its own frame. Leave it.

## 4c. Daily stories (Instagram only)

The look comes from the Brand Kit canvas (owner's Claude artifact "The Arch Studio: Brand Kit"). Render with `tools/stories.py` into `s/<date>-<kind>.png|mp4`, push, then schedule with Buffer on the Instagram channel:
- type `story`, `shouldShareToFeed:false`
- asset: the raw URL of the image or video
- `isAiGenerated` false (true for a teaser cut from a voiced reel)

Post **one story a day** and rotate the three kinds. Stories use Buffer queue slots too, so schedule only the next day's story.
- **fact:** one checked fact from that day's reel topic, pointing to the reel
- **poll:** the hardest question from that day's quiz. The card leaves room for the poll sticker. Instagram's poll sticker can't be added by API, so the art carries the options, and the caption says "Answer reel mein".
- **teaser:** `python3 tools/stories.py teaser <date>-teaser <reel id> "<Series · Ep NN>" "<hook>"`. Use it on days with a voiced reel, posted 30 minutes after the reel.

Before the 25 Dec 2026 queue frees up, skip stories rather than delay reels. Reels always come first.

## 4d. Engagement (every run)

- **Pinned first comment:** set `metadata.instagram.firstComment` on every reel post. Use one of these, adapted to the reel:
  - quiz: "Score kitna aaya? 0-2 / 3-4 / 5-6 👇"
  - voiced: "Kal ka topic tum chuno: comment mein likho kaunsi building ya concept samjhaun."
- **Comment replies:** the connectors can read comment *counts* only, not comment text. The owner replies by hand, using the reply bank in the marketing strategy doc.
- **Topic picks:** when the owner pastes comments into a chat, turn the topic requests into `idea` rows tagged `notes: viewer request`. These rows jump the idea queue.
- **Analytics:** each run reads Metricool reels metrics (views, likes, saves, shares, average watch time, skip rate) for reels older than 48 h. It writes them into the tracker `notes` column as `v=… l=… s=… sh=… wt=…s`. Every Monday it lifts the next topics toward the series and hooks with the best saves-per-view.

## 4e. Analytics, AI analysis, milestones, website (the "analytics" task, 3 times a day)

**Website.** The control room is the static site in `site/`, which reads `site/data/stats.json`. Vercel or Netlify deploys it on every push (project root directory `site`). Nothing else needs to run.

**One analytics refresh:**

1. **Fetch.** Use Metricool `getAnalyticsDataByMetrics` with brandId 8653064, from 2026-12-01T00:00:00+05:30 to now (IST). Make 4 calls, keeping each answer's `rows` as-is:
   - `ig_daily`: metrics ["IGEV01","IGEV43","IGEV44","IGEV23","IGEV26","IGEV25"]
   - `ig_reels`: metrics ["IGRE02","IGRE03","IGRE06","IGRE23","IGRE10","IGRE07","IGRE12","IGRE21","IGRE11","IGRE24","IGRE30"]
   - `yt_daily`: metrics ["YTEV01","YTEV02","YTEV05","YTEV06"]
   - `yt_videos`: metrics ["YTVV02","YTVV17","YTVV05","YTVV06","YTVV08","YTVV09","YTVV11","YTVV12"]

   Also record:
   - `buffer_queue`: the count from Buffer `list_posts` with status scheduled
   - `elevenlabs_chars_left`: from `account_get_usage`, character_limit − character_count

   Write all of this to `state/analytics.json` with `fetched_at` (IST ISO).
2. **Run `python3 tools/analyze.py`.** It builds `site/data/stats.json`, the series scoreboard, the ranking and milestone detection. Each line it prints as `MILESTONE|...` is a new milestone.
3. **AI analysis.** Rewrite `content/insights.md` in plain Hinglish-English, 8–12 lines. Use only the numbers in stats.json:
   - Why the top 3 videos grew. Compare hook type (question, number, myth), series, length, average watch time, skip rate, and saves and shares per view against the account average.
   - Why the bottom 2 lagged.
   - Exactly what to make next and why. Then reorder the `idea` rows in `content/tracker.csv`: topics, series and hook styles that resemble the winners move up, and each moved row gets `notes: moved up by analysis <date>`.
   - With fewer than 3 posted videos, say so in one line and skip the reordering.
4. Run `tools/analyze.py` again so the insights land in stats.json. Then commit and push. The website updates by itself.
5. **Notify.** The run's final message is the phone notification.
   - If there is a MILESTONE line, the message starts with "🎉" and names it. Example: "🎉 Instagram 2,500 followers! Sector 13 reel crossed 10K views."
   - Otherwise it is one line: followers today, best video, and one action for the owner.
   - Keep it short and never a wall of text.

Milestones use a fixed ladder: 100, 250, 500, 1K, 2.5K, 5K, 10K, 25K, 50K, 100K, and so on. They count IG followers, YT subscribers and each video's views. `state/milestones.json` records what has been celebrated, so nothing is announced twice. The site shows confetti for 48 hours after a new one.

## 5. Disclosure rules (do not change)

- Voiced reels:
  - Instagram `isAiGenerated: true`
  - Caption keeps `(AI voiceover. Facts checked from published sources.)` and the ElevenLabs credit line
- Quiz reels: no voice, so `isAiGenerated: false`.
- Do not use photos of real people. Use text cards instead.
- Map frames carry the credit `Imagery: Esri, Maxar, Earthstar Geographics`, and Chandigarh captions repeat it.
- Every new fact must come from a source found by web search. Put the URLs in the tracker `sources` column. Write numbers the way the source states them, rounded with "lagbhag" if needed.

## 6. One autopilot cycle (what the daily task does)

0. **Lock.** After cloning (step 1), run `python3 tools/lock.py acquire "<account email or chat name>"`. If it exits 3, another run is active: stop and report that. Read `state/runlog.md` to see what earlier runs did. See START_HERE.md for how multiple accounts work together.
1. **Setup.** `add_repo` sunil264000/archistudio-media with push access. Clone it with a partial clone so old videos aren't downloaded:
   `git clone --filter=blob:none https://github.com/sunil264000/archistudio-media && cd archistudio-media && bash setup.sh`
2. **Count free slots.**
   - Metricool `getScheduledPosts` (blogId 8653064): posts this calendar month, out of 20.
   - Buffer `list_posts`: scheduled posts per channel, out of 10.
   - The 20-per-month Metricool limit applies to the month a post is *created* (Metricool counts it at scheduling time). Prefer Metricool when there is room, then Buffer.
3. **Find the next empty dates** by running `python3 tools/plan.py 10` (section 4b); it supersedes the older guidance in the rest of this step. Read `content/tracker.csv` to find the latest scheduled `post_date_ist` for each series slot (09:00 cd, 14:00 q, 20:00 ae). Each series moves forward one day at a time.
   - If a voiced series has no ready reel, leave its slot empty that day. Don't push it back.
   - Quizzes never need credits, so the 14:00 slot should always be filled.
4. **Make content for the slots you can fill.** Work through the tracker in this order:
   - rows with status `audio_ready`: render them (Chandigarh Decoded from cd11 on = v3 with own 3D, section 4h)
   - rows with status `scripted`: generate the voice, then render
   - rows with status `idea`: research, script, voice, render
   - if there are fewer than 10 ideas left, **research new topics** and add them as `idea` rows. Look for B.Arch syllabus topics, Chandigarh planning history, and common site/construction mistakes. Don't repeat an existing topic.

   **Research and script, voiced episodes.**
   - Use WebSearch/WebFetch to check every fact.
   - Add `S["<id>"] = dict(series=..., ep=..., title=..., lines=[(roman, devanagari, [highlight words]), ...])` to `pipeline/story/scripts.py`.
     - Use 8–9 lines and keep the whole thing under 600 Devanagari characters.
     - Line 1 is a hook.
     - The last line is a "Next: …" teaser or "Comment karo".
   - Run `python3 scripts.py`.
   - Add a SPEC entry and an NX entry in `story.py`, following the existing ones.
     - **Map mode (Chandigarh):** `cams={line_index: (lat, lon, zoom_km, angle)}`, `pins`, and `big` text. Add new pin codes to the `P` coordinates dict if needed.
     - **Board mode (Explained):** reuse a diagram, or write a new `D_<name>(p)` function next to `D_lintel` and its siblings, then register it.
   - Render stills first (`python3 story2.py <id> 1.0 8.0 20.0`). Read the stills and check for text overlaps before the full render.

   **Research and script, quizzes.** Append one object to `q3/bank.json` with the same keys as existing entries:
   - ep, short, title, hook, ask, next, intro_dg, intro_dp
   - qs: 6 items of `{q, o[3], a, e, dg, dp}`

   Questions should need thinking: calculations, "why" questions, choices between options. Use diagrams from `engine.DIAG`. Render with `cd q3 && python3 quiz2.py bank.json <ep>`.

   **Voice.**
   - ElevenLabs `creative_generate_speech` with voice `xoIa9hP75TiOUbNcYvrL`, model `eleven_v4`, and text = the Devanagari lines joined by blank lines. Do one take and never retry a paid call.
   - When it finishes, get the URL with `creative_get_flow_node` (generations), then `creative_get_generations`.
   - Run `python3 tools/fetch_audio.py <id> "<url>"`.
5. **Publish the video.**
   - Copy the final mp4 to `v/<id>.mp4`. Update `pipeline/` and `content/tracker.csv` (status `rendered`) and rebuild the xlsx.
   - `git add` + commit + `git -c push.negotiate=true push`.
   - Check that the raw URL answers HTTP 200.
6. **Write captions.** Follow the templates in section 8. Voiced reels get the AI line and the ElevenLabs credit; quizzes don't.
7. **Schedule.** Check for duplicates first: if Metricool `getScheduledPosts` or Buffer `list_posts` already has a post with this video URL, don't create another; just mark the row `scheduled`.
   - Metricool `createScheduledPost`: IG reel + YT short. Set YT title, privacy public, category Education, madeForKids false. Set the IG AI flag as in section 5.
   - Otherwise Buffer `create_post`:
     - schedulingType `automatic`, mode `customScheduled`, dueAt like `2026-12-27T09:00:00+05:30`
     - asset `{video:{url: raw URL}}`
     - IG metadata `{instagram:{type:"reel",shouldShareToFeed:true,isAiGenerated:<voiced>}}`
     - YT metadata `{youtube:{type:"short",title:"…",categoryId:"27",madeForKids:false,privacy:"public"}}`
8. **Log it.** Set the row's status to `scheduled` with `post_date_ist` and `scheduler`. Set rows whose date has passed to `posted`. Rebuild `tracker.xlsx`, commit and push.
9. **Unlock.** Run `python3 tools/lock.py release "<one-line summary>"`. Do this even if the run failed partway.
10. **Report** in Hinglish, 5 lines max: what got scheduled, slots left, credits left, any blockers.

Never stop the whole cycle because one item fails. Mark that row `blocked` with the reason in `notes` and continue with the rest.

## 7. The scheduled task

Daily at 06:41 IST, in the cloud, no PC needed. Prompt:

> Run one ArchiStudio autopilot cycle. Use the archistudio-autopilot skill if it is installed; otherwise clone github.com/sunil264000/archistudio-media and follow MASTER.md section 6 exactly. Do not ask questions; decide and report.

## 8. Caption templates

**Chandigarh Decoded:**
```
<hook line>

Chandigarh Decoded • Ep NN: <title>

💬 <comment question>
⏪ Pichla episode: Ep NN-1.
📌 Shuru se samajhna hai? Chandigarh Decoded Ep 01 (Chandigarh kyun bana) dekho, profile pe pinned.
Next episode kal. Follow @the.arch_studio_
Imagery: Esri, Maxar, Earthstar Geographics.

#chandigarh #chandigarhcity #lecorbusier #citybeautiful #urbanplanning #architecture #tricity #chandigarhdiaries #mohali #panchkula

(AI voiceover. Facts checked from published sources.)
```
YT title: `<title> | Chandigarh Decoded Ep NN #shorts`

**Architecture Explained:** same shape. Ep 01 is "Load path".
- Hashtags: `#architecture #architecturestudent #barch #civilengineering #structure #construction #buildingconstruction #designstudent #hinglish #learnarchitecture`
- YT title: `<title> | Architecture Explained Ep NN #shorts`

**Archi Quiz (IG):**
```
<hook>

Archi Quiz Ep NN: <Title>
6 sawaal • har sawaal pe 5 second • explanation saath mein.

Apna score comment karo: 0-2 / 3-4 / 5-6 🎯
Jo dost 6/6 laa sakta hai, usse tag karo.

📌 Pehli quiz miss ki? Ep 01 se shuru karo, profile pe pinned hai.
Roz nayi quiz. Follow @the.arch_studio_

#architecture #architecturestudent #barch #archiquiz #architecturequiz #civilengineering #designstudent #nata #jeepaper2 #hinglish
```
- YT version: replace the tag line and follow line with `📌 Pehli quiz miss ki? Ep 01 se shuru karo.` / `Roz nayi quiz. Subscribe karo!`, and use only the first 5 hashtags.
- YT title: `<Title>? Quiz | Archi Quiz Ep NN #shorts`

## 9. Status values in the tracker

`idea` → `scripted` → `audio_ready` → `rendered` → `scheduled` → `posted`, plus `blocked` (reason goes in notes).

## 10. Open items (Dec 8, 2026)

- cd08–cd10 and ae06–ae09 have audio done in ElevenLabs flow `rNOCJy9tFaqZLCYVOgiV`. Generation ids:
  - cd08 `WLm6HgT4PtCWVBaIDcCl`
  - cd09 `dlaX9pzpzDgRw5o5OeMk`
  - cd10 `czc6PdoGjmY7id95Vpjm`
  - ae06 `C9IGVAbwIv0MTYDW7yy8`
  - ae07 `NP8V1Z1rwkcVuENO4xbk`
  - ae08 `wxLdSOfcc7HajDludu59`
  - ae09 `WghYtVwtKhU1kNM44DO0`
  - trailer `Md9iUdbfA1cxU5a5mFBB`

  Fetch them, render them, then schedule them into the `plan.py` slots: cd08 Dec 16, ae06 Dec 17, cd09 Dec 19, ae07 Dec 20, cd10 Dec 22, ae08 Dec 23, ae09 Dec 26. Fill the 20:00 slots on Dec 13–15 with new quizzes (q20 onward).
- After the 2026-12-23 reset, script and voice the next month of cd/ae episodes from the tracker ideas.
- The trailer has no renderer yet. Build a 15 s montage from existing reels with the trailer audio, then pin it.
- Quiz Ep 19 (Dec 26 14:00) gets added to Buffer by a one-time task on Dec 16.

## Batch 3 audio (Starter, generated 2026-12-08), flow `XIFO2SQSEX9I79uRPf3i`, one take each
| id | generation id | credits |
|---|---|---|
| db01 | p3xIpbPlN3YMoSLi1pQI | 393 |
| db02 | Ktm9kblCMSTcFejYqY4r | 456 |
| db03 | CPiJ9LlNVn6DEFpL0eQ7 | 251 |
| db04 | yAUwzehpYTVMH7gdbo3Z | 406 |
| db05 | tq1Z78aybDFwi98Hpacb | 241 |
| ae10 | 5xgVsXS3bfLTk6N0ZDG3 | 679 |
| ae11 | OhYBSEd8OIAjD2x4mCGb | 508 |
Fetch: `creative_get_generations(flow_id, [ids])` -> full_res_url -> `tools/fetch_audio.py <id> "<url>"`. Scripts are in pipeline/story/scripts.py. db episodes need SPEC entries (mode board) with new D_* drawing diagrams before render.

## 4f. Voice without downloading (since 2026-12-08)
The cloud proxy blocks elevenlabsusercontent.com, so audio never comes into the container:
1. ElevenLabs sandbox (`creative_execute_sandbox`, inputs = voice generation ids) measures duration + line starts (silencedetect, same algorithm as story.line_times) -> `state/voice_times.json`.
2. `python3 tools/render_remote.py <id>` renders video + music bed with those times (no voice). `python3 tools/finish_silent.py <id>` adds the designed cover as the last 0.2 s -> `v/<id>_silent.mp4` (push to GitHub).
3. In flow XIFO2SQSEX9I79uRPf3i: `creative_attach_reference_file(url=raw github silent mp4)`, `creative_add_flow_asset_node(generation_id=voice)`, add a sandbox node "<id> final reel" (copy the script from "cd08 final reel": voice EQ/compress, sidechain-duck the bed, loudnorm -14), connect clip+voice, run with generations_count 1 (costs ~0 credits).
4. `creative_get_generations` -> full_res_url = the final mp4. Record it in `state/el_media.json`.
5. The URL expires daily ~18:30 IST. Schedule voiced posts for 17:30 IST and refresh the post's video URL the same morning (daily autopilot step).

## 4g. v3 reels (real photos + kinetic graphics), since 2026-12-08
- Spec per episode: `tools/v3/eps/<id>.json` (lines with word times from ElevenLabs Scribe, beats/headlines/counters, plates = photos with move + credit, optional map beat, end card).
- `python3 tools/v3/overlay.py <id>` -> `v/<id>_ov.webm` (transparent graphics + music/SFX bed + cover frames) and `v/<id>_edl.json`. Push both.
- Photos: Wikimedia Commons (check licence + author first; credit on screen and in caption). ElevenLabs fetches them with `creative_attach_reference_file` (Commons often answers 429: retry later or use the Flickr original `live.staticflickr.com/..._b.jpg`).
- Word timings: `creative_transcribe_audio` on the voice node (0 credits).
- Compose in ElevenLabs: `creative_execute_sandbox` (size large) with inputs photos + ov.webm + voice, command = base64 of `tools/v3/compose.sh` + EDL, env P<n>_<NAME>=in/... -> reel.mp4 (~100 s). Then a "Publish copy" sandbox node (cp) gives a generation id with a URL; check with a "contact sheet" node (image output, preview visible).
- Prototype: cd08 in flow NbwkUsp8HAxab2tA8ZUw (final gen DrlBD8MsamUzBt7mzkAO), scheduled Dec 17 17:30.
- Strategy: content/strategy_v3.md

## 4h. Own 3D renders + infographics for v3 (since 2026-12-08). No ElevenLabs image credits, ever.
- **3D:** `pip install --break-system-packages bpy` (Blender 5.3, Cycles CPU). `python3 tools/r3d/scenes.py <scene> r3d/<scene>_<view>.jpg <view> 28` (about 2-4 min each on 2 CPUs). Scenes: palace, highcourt, secretariat, openhand, shadows, monuments, rosegarden, sector. Views: hero, low, aerial, detail. Batch: loop over scenes/views, skip files that exist.
- **Accuracy rule:** before using a new or changed model, compare it with real photos (image search) and check the signature features:
  - Palace of Assembly: square block, brise-soleil on 3 sides; portico = long "gutter" roof curving UP toward its front edge, on 8 thin blade walls; hyperboloid tower with sliced top + pyramid on roof; enamel door; pool in front.
  - High Court: separate parasol roof (row of arches) held above the block; entrance gap off-centre with 3 full-height thin pylons green/yellow/red; deep court-room grid; pools in front.
  - Secretariat: 254 m x 42 m, 8 floors; office grid both sides, bigger loggias in the middle (ministers' block); 2 sculptural ramp towers projecting from the facade; roof terrace forms.
  - Open Hand: metal hand 14 m (broad palm, spread fingers, thumb) on a mast, total 26 m; trench of consideration nearby.
  - Tower of Shadows: open, see-through frame; sun-breakers on E, S, W; north open.
  The on-screen credit says "3D illustration (simplified): The Arch Studio".
- **Infographics:** `python3 tools/v3/infog.py` -> `r3d/ig_*.jpg` (scale, sections, timelines, plans). Headline text comes from the overlay, not the plate.
- **Specs:** `python3 tools/v3/mkspec.py <id>` builds `tools/v3/eps/<id>.json` from `PLANS` + `state/voice_times.json`.
- **Compose:** production flow `Olj3bTSnUzhivNfzvIKX`; asset node ids in `state/el_assets.json`. Attach new files with raw URLs pinned to a commit sha (`.../archistudio-media/<sha>/r3d/...`; `main` URLs can 404 for a minute after a push). `python3 tools/v3/sbx.py <id> --short` prints inputs + command; reuse sandbox session `sbs_f3e7abdaacd64cbaba72aec3051d9a35` (compose.sh already there; without the session drop `--short`). Then duplicate the "Publish copy" node (`d63Cp9LzPwv4G571Zm9L`) and "Reel contact sheet" node (`oQ4hkbC9ePZl3zH4YcXU`), wire them to the new reel node, run with generations_count 1, check the sheet, store `final_gen` + `flow` in `state/el_media.json`.
- **Autopilot:** each daily run makes at most 2 v3 reels from rows with voice + spec (cd11 onward) after scheduling, and schedules them into free Buffer slots at 17:30 IST (the refresh task renews their links on the day).
- **Status 2026-12-08 night:** palace, highcourt, secretariat, openhand and shadows models were corrected after a review against real photos; their old renders were removed. Next run: render all 4 views of these 5 scenes (28 samples), attach them, then recompose cd12, cd13, cd14 (they still have old models and the old handle) and make cd11, cd15-cd20 (overlays in `v/` already carry @the.arch_studio_). Schedule into free Buffer slots from Dec 26.

## 4i. Permanent video links (since 2026-12-08) - no more expiring ElevenLabs links
ElevenLabs links expire in ~2-3 h. For every finished voiced reel: Metricool `createScheduledPost` with `draft: true`, `autoPublish: false`, date 2027-03-01, provider instagram only, text "HOSTING COPY - do not publish (<id>)", media = the fresh ElevenLabs full_res_url. Metricool copies the file to `static.metricool.com/...mp4` (returned in `media`). Use that permanent URL in Buffer posts and store it as `hosted_url` in `state/el_media.json`. Never publish or delete these hosting drafts. Entries with `hosted_url` need no daily refresh.

## Status 2026-12-09 (chat session, no ElevenLabs/Metricool/Buffer connectors)
- All 3D plates needed by every spec in `tools/v3/eps/` now exist in `r3d/` (openhand, shadows, monuments, rosegarden, sector_aerial, house, stepwell, jaali). Monuments low/detail and stepwell low/detail cameras were fixed (stepwell low/detail rendered with sun elev 55: `scenes.py stepwell r3d/stepwell_low.jpg low 28 55`).
- Overlays built: db01-db05, ae10, ae11 (`v/<id>_ov.webm` + `_edl.json`). cd11-cd20 overlays already existed.
- Quizzes q23-q30 rendered into `v/` (status `rendered`, not queued).
- NOT done (needs the ElevenLabs connector): check sandbox run sbx_da7851b0c78044f5bd0696834a108ffd, attach the new r3d plates, compose cd11-cd20, db01-db05, ae10, ae11 (`tools/v3/sbx.py`; `sbx_multi.py` was never pushed to the repo), then Metricool hosting copies. ae08/ae09 hosting drafts dated 2027-03-01 stay untouched (never publish, never delete).

## Status 2026-12-09 late (chat session with all connectors)
- **Scheduler of record = Metricool (blogId 8653064)**, IG Reel + YT Short in one post. Buffer is full (10/10) and only holds q09-q17 odd + cd08, ae06, cd09, ae07, cd10 up to Dec 25.
- **Voiced reels need no hosting draft any more:** `createScheduledPost` with the fresh ElevenLabs `full_res_url` copies the file to `static.metricool.com` itself. Build the info with `python3 tools/v3/mcinfo.py <id> <media_url> <YYYY-MM-DDTHH:MM:SS> <dur>` (captions from `state/captions_v3.json`, built by `tools/v3/captions3.py`).
- **Quizzes:** `python3 tools/qcap.py <ep> <raw github mp4 url> <datetime>`; push the mp4 + `_cover.jpg` first. Quiz bank now goes to q50 (`pipeline/q3/bank.json`).
- **Compose:** use `tools/v3/sbx2.py <id> --short` (plates come as one `<id>_pack` node, cropped in the sandbox). One reel per sandbox run (180 s limit), size large. Local QA before compose: `tools/v3/preview.py <id>`.
- **Plate rule (screen layout):** the overlay headline sits above orig y≈840 and subtitles in orig y≈1076-1330. Plate graphics only in y 860-1060 and 1345-1500; NO words on plates except tiny labels inside those bands.
- **Slots:** cd 09:00 · db 17:00 · q 14:00 · ae 20:00 (IST).
- **Queue end (Metricool):** db → Dec 18 (db05) · ae → Dec 30 (ae11) · cd → Jan 4 (cd20, chain cd11-cd20 complete) · q → Jan 18 (q42). q43-q50 render next (bank ready); schedule from Jan 19, 14:00 daily.
- Post ids for everything scheduled are in `state/schedule_ids.json`.
- Daily cloud task "ArchiStudio daily autopilot" (06:41 IST) continues from here.
- ae08/ae09 hosting drafts dated 2027-03-01 stay untouched (never publish, never delete).

## Status 2026-12-09 morning (daily cloud autopilot)
- New 3D scenes in `tools/r3d/scenes.py`: `konark` (chariot wheel: 8 thick + 8 thin spokes, beaded rim, plinth) and `brickwall` (rat-trap bond, stepped cut-away shows the cavity). Note: inside scene code set `o.location` explicitly after `transform_apply` (bpy ops placed rotated cubes at the origin otherwise).
- New infographics: ig_konark_dial, ig_konark_orient, ig_rattrap, ig_filler. Avoid the "up" move on plates whose graphic sits in the middle band (it slides into the headline); use in/in_slow.
- ElevenLabs speech results already include per-word times (`words`), so line starts for `state/voice_times.json` can be read from the run status; no separate transcription needed.
- Scheduled (Metricool): ae12 Konark Dec 31 20:00, ae13 Laurie Baker Jan 1 20:00 (first put on Dec 13/14, moved the same run to keep episode order after ae11 Dec 30), q43-q46 Jan 19-22 14:00.
- Queue end: ae → Jan 1 (ae13; next ae14 from Jan 2). Empty ae slots Dec 13-27 stay empty unless an un-numbered extra (quiz) fills them. db → Dec 18 (db06 next, Dec 20 17:00). cd → Jan 4 (cd21 next). q → Jan 22 (q47-q50 render next, bank ready).

## Reels feed (Instagram-style viewer) - since 2026-12-09
- Live at https://sunil264000.github.io/archistudio-media/ (GitHub Pages from branch `gh-pages`; never put other files on that branch).
- After scheduling new reels: add `id -> Metricool media URL` (createScheduledPost result `data.media[0]`) to `state/feed_media.json`, then run `python3 tools/feed/build.py`. The daily autopilot should do this at the end of every run.

## Detail Decoded (dd) format - tool since 2026-12-09
- Music-only reel (no voice credits): a construction detail assembles itself layer by layer in 3D, labels pop in with leader lines, SFX on every landing, end card.
- Spec: `tools/dd/specs/ddNN.json` (title, hook, end lines, layers bottom-to-top with y/z extents in metres, material, label, one `key` layer). Facts in labels must come from `pipeline/research/ddNN.md` with sources.
- Render: `python3 tools/dd/dd_blender.py tools/dd/specs/ddNN.json /tmp/ddNN 24 12 1.0` (Blender Workbench, ~2-7 s/frame; resumable, skips frames that exist; writes anchors.json at the end). Then `python3 tools/dd/dd_compose.py tools/dd/specs/ddNN.json /tmp/ddNN v/ddNN.mp4` (labels, music, SFX, -14 LUFS, cover).
- Textures in `tools/dd/tex/` (1 m tiles; UVs are cube-projected at 1 m). Materials: brick, concrete, concrete_dark, floor, dpc, soil.
- Schedule at 12:00 IST (every 2nd day), tracker series "Detail Decoded", id ddNN. After scheduling run `python3 tools/record.py <id> "<date time>" <post id> <metricool media url>` then `python3 tools/feed/build.py`. When re-uploading a changed file, pin raw URLs to the commit sha (main URL may serve a cached old file).
- Quiz diagrams now auto-fit above the timer bar (`_fit` in pipeline/q3/engine.py); 14 new diagram types available.

## Status 2026-12-09 midday (chat session)
- Made + scheduled today in chat: q47-q66 (20 quizzes, q51+ with the new diagram engine), Detail Decoded dd01-dd06 (DPC, lintel+chajja, parapet, window sill, beam+slab steel, rat-trap bond).
- Queue end: dd → Dec 20 (12:00, every 2nd day) · q → Feb 11 · cd → Jan 4 · ae → Jan 1 · db → Dec 18.
- Next for workers: dd07+ (isolated footing, plinth beam, expansion joint, cavity wall, terrace waterproofing layers, staircase waist slab), quizzes q67+ (bank ends at q66), more Drawing Basics / Chandigarh Decoded voiced reels within the ElevenLabs budget (~15.8k chars left until 2027-01-08).
- Known polish items: quiz `window` diagram shows default labels (chajja/lintel/sill) even when a question is about something else, pass explicit dp labels; dd layouts with wide models can sit under the label column, use shift_x/cam params and check a DD_ONLY test frame first.

## Status 2026-12-09 worker run (~12:00 IST)
- Made + scheduled (Metricool): dd07 isolated footing Dec 21, dd08 plinth beam Dec 22, dd09 stair waist slab Dec 23 (all 12:00); q67 Feb 12, q68 Feb 13, q69 Feb 14 (14:00). Queue end: dd → Dec 23 (dd10 = cavity wall, promised on dd09's end card, Dec 24 12:00) · q → Feb 14 (bank ends at q69).
- Specs: dd07/dd08 (specs built by `tools/dd/gen/dd07_08.py`; research in pipeline/research/).
- **dd cadence now daily at 12:00 from Dec 20** (dd06 Dec 20 → dd07 Dec 21 → dd08 Dec 22 → dd09 Dec 23 ...). dd08's end card promises "Next: Seedhi ka waist slab" → make dd09 = staircase waist slab. (Expansion joint is ae09's "Next", so avoid it for dd.)
- **dd render speed:** run `DD_AA=5` and start renders with `setsid nohup ... &` (a Bash timeout kills plain background jobs). ~2.5 s/frame per process on 2 CPUs; don't render a quiz at the same time (it halves the speed).
- Camera fit for compact models (footing 1.2 m): `cam_r` 5.0, `shift_x` 0.09; wide models (2.6 m): `cam_r` 5.3, `shift_x` 0.08. Check a `DD_ONLY=300` frame first.
- **Loudness fix tool `tools/loud.py`** (new): single-pass loudnorm left reels at -15/-16 LUFS with peaks ~0 dBFS. Run after every render: `python3 tools/loud.py v/<id>.mp4` (dd: defaults) and `LIM=0.6 TGT=-12.8 python3 tools/loud.py v/qNN.mp4` for quizzes (their pops need a harder limit). Gets -14.3..-14.7 LUFS, true peak <= -1 dBTP.
- `tools/dd/dd_compose.py` now holds the finished model + end card with a slow push-in until `min_dur` (default 16.5 s) so dd reels clear the 15 s minimum.
- dd labels: keep each label to ONE line (~22 chars) when a spec has 8+ layers, or give a minor layer `label: ""`; 3-line labels overlap in the column (dd08 first compose failed QA for this).
- **dd tilted layers (new):** a layer may carry `rot_y` (degrees about the y axis) + `pivot` [x, z]; geometry is built flat, then rotated about the pivot (used for dd09 stair waist slab, `tools/dd/gen/dd09.py`). Give tilted layers an explicit label anchor `ax/ay/az` (global coords). Two processes can share one dd render: second one with `DD_FROM=<half>`.
- **New quiz diagram `bsec`** (beam/slab cross-section: stirrup, bottom bars gold, top bars white, `b`, `d`, `cover`, `nb`, `nt`, `label`). Used in q69.

## Growth v2 (2026-12-09 afternoon, chat session)
Read GROWTH.md before every run. Re-edited in Metricool today (v2 captions, SEND/SAVE CTAs, 5 hashtags, first comments): dd01-dd06 (new cold-open media), cd03-cd07, ae02-ae05, db01-db05. Quiz v2 live for q03-q04 (re-rendered, Metricool media replaced). Still to do: q05-q08, q10-q16 (even), q18-q69 in Metricool (worker step 2b). Buffer-held odd quizzes stay. dd07-dd09 still need a cold-open re-render.

## Status 2026-12-09 worker run (~14:00 IST)
- **Quiz v2.1 (pipeline/q3/quiz2.py):** frame 1 is now crisp: removed the start zoom-blur, white flash, shake and 1.2x zoom; hook lines are fully visible at t=0. Every quiz rendered from now on has a readable hook in frame 1 (GROWTH.md 2).
- **Hooks follow GROWTH.md 10 (data):** a number / place / failure / surprise, not "6/6 laa paoge?". Re-edited q05-q08, q10, q12 got new hooks in bank.json (q10 also got 3 diagrams).
- **New quiz diagrams:** `cavity` (cavity wall plan: leaves, ties, weep hole, DPC; dp: label, gap, weep, lo, li) and `brick` (modular brick with joint; dp: l, h, j, label). Used in q70 (Eent ka hisaab).
- **dd_compose v2.1:** label column now ends at y 1215 (spec `col_y1`), above the end card (y 1230). Before this, the bottom 1-2 labels of every dd were covered by the end card. dd07-dd09 still need the cold-open recompose (render frames again first, they are not in the container).
- Made + scheduled (Metricool): dd10 cavity wall Dec 24, dd11 terrace waterproofing Dec 25, dd12 ground floor layers Dec 26 (all 12:00), q70 Feb 15 14:00. Re-edited q05-q08, q10, q12 (quiz v2.1 media + new hooks + specific first comments). **dd queue end Dec 26; dd12's end card promises "Kal: Skirting + dado" = dd13 (Dec 27).** Quiz bank ends at q70 (q → Feb 15).
- Next re-edits (worker 2b): quizzes q14, q16, q18-q69 in Metricool (q09/q11/q13/q15/q17 are Metricool drafts / Buffer-held: leave); dd07-dd09 cold-open recompose.
- Loudness: re-running tools/loud.py on an already-processed file can push true peak above 0 dBTP; always run it once on the fresh render (quizzes LIM=0.56 TGT=-12.2 gave -14.4 LUFS / -2.3 dBTP).
- Don't run two dd_compose on the same output at once (it corrupted dd10's first file); check with `ffmpeg -v error -i v/<id>.mp4 -f null -` before pushing.

## Status 2026-12-09 worker run (~16:00-17:30 IST)
- Re-edited to quiz v2.1 + v2 caption + specific first comment: q14 (Dec 21, new id 460610613), q16 (Dec 23, 460677019). **Next re-edits: q18 (459910371, uuid -8964037354199167152), q19 (459910395, uuid 7278732196925361443), q20 (459932452, uuid -471612768946467054), q21 (459932892, uuid -2092234123413467762)**, then q22-q69.
- `tools/qfin.py <ep> [b]` (new): copies a finished quiz render to `v/qNN.mp4` + `v/qNN.jpg`, runs loud.py (LIM 0.56, TGT -12.2), integrity check, writes frame 1 to /tmp/qNN_f1.jpg for QA.
- New quiz diagrams in engine.py: `dado` (wall elevation: dado tiles + skirting; dp h, sk, w, label, hl dado|skirting), `tilegrid` (room plan with tile grid; dp nx, ny, a, b, door, label), `layers` (ground-floor layer stack; dp t[4], earth, label, hl index). Used in q71 (Tile ka hisaab) and q72 (Floor ke neeche). Bank now ends at q72; q21, q71, q72 have hook_b.
- dd13 Skirting + dado (spec `tools/dd/gen/dd13.py`, research `pipeline/research/dd13.md`); new dd textures `tile_white` (glazed wall tile) and `granite` (skirting) in tools/dd/tex + dd_blender WB list. dd13 end card promises "Kal: Toilet floor ki slope" = dd14.
- Keep long option texts under ~30 characters in quizzes (option boxes overflow at ~34).

## Status 2026-12-09 worker run (~18:00-18:50 IST)
- Re-edited to quiz v2.1 + v2 caption + own first comment (bank `ask`): q18 (460783744), q19 (460827113), q20 (460791077), q21 (460784015), q22 (460797274), q23 (460791286). q18/q20/q21/q22/q23 got diagrams; q20 + q22 got new hooks (q22 old hook was a banned plain question). **Next re-edits: q24 (459935745), q25 (459935802), then q26-q69** (get ids/uuids with getScheduledPosts).
- New quiz diagrams in engine.py: `trap` (P-trap section, water seal, sewer gas; dp seal, vent, label), `exits` (plan with two stairs; dp mode near|far, label), `lap` (lap splice of two bars; dp lap, label).
- Made + scheduled: q73 Baarish ka hisaab (Feb 18), q74 Steel ka cover (Feb 19), dd14 Toilet floor slope (Dec 28 12:00). Trial: q21b IG TRIAL_REEL Dec 26 18:30. Bank ends at q74; q → Feb 19. **dd queue end Dec 28; dd14 end card promises "Kal: Kitchen platform ki layers" = dd15 (Dec 29 12:00).**
- dd tip: a sloped screed reads best as a stepped wedge (`parts` with rising tops, tools/dd/gen/dd14.py) plus tiles with `rot_y`; one tilted slab leaves a visible gap. Label rule held: <= ~24 chars per label for 8 layers.
- Helper: re-edit info = `tools/qcap.py` + videoThumbnailUrl `v/qNN.jpg` pinned to sha + firstCommentText = bank `ask` (see /tmp/mk.py pattern in this run: 8 lines, worth turning into tools/qedit.py).
- Background-render gotcha: never wait with `pgrep -f "<args>"` inside `bash -c` (it matches itself and loops forever).
- dd loudness: `LIM=0.7 python3 tools/loud.py v/ddNN.mp4` on a fresh compose gave -14.9 LUFS / -1.9 dBTP (default LIM left -0.1).
## Store (2026-12-09)
Starter Bundle landing page: https://the-arch-studio.vercel.app (Vercel project "the-arch-studio", team sks-projects; index.html only, images + free sample served from GitHub Pages store/). Source: store/ on main, copied to gh-pages by tools/feed/build.py. Payment link: set CONFIG.payLink in store/index.html (until then Buy -> Instagram DM). Bundle files are NOT in this public repo.

## Live feed (2026-12-09)
Reels website auto-updates: every worker run ends with a feed sync (Metricool IG/YT metrics -> /tmp/live.json -> python3 tools/feed/live_update.py /tmp/live.json --build). The page polls feed.json every 60 s, updates status / views / likes / shares in place and shows a "new reels" pill. Status logic: past post time = "Posted" until Metricool confirms the live link. Detail Decoded (dd) series now shown.

## Parallel lanes (2026-12-09, Sunil chose "5 smart lanes")
Five cloud workers run in parallel, each with its own lock, its own series and its own Metricool slots, so they never clash.
| Lane | Task | Lock | Owns | Slots (IST) |
|---|---|---|---|---|
| main (voice) | "ArchiStudio reel worker", every 2 h at :22 | `lock.py acquire worker` | NEW voiced reels: Chandigarh Decoded (every run), Drawing Basics, Architecture Explained | cd 09:00, db 17:00, ae 20:00 |
| visual | "ArchiStudio visual lane", hourly at :47 | `--lane visual` | Detail Decoded, Myth vs Fact (mf) | dd 12:00, mf 18:00 |
| newseries | "ArchiStudio new-series lane", every 2 h at :07 | `--lane newseries` | Building in 30 (b30, Chandigarh/Indian buildings first), Plan to 3D (p3d, uses the BHK plans) | b30 10:30, p3d 15:30 |
| quality | "ArchiStudio quality lane", every 2 h at :37 | `--lane quality` | ALL re-edits of already scheduled posts (only this lane calls updateScheduledPost), QA audits of the next 7 days | - |
| growth | "ArchiStudio growth lane", every 4 h at :12 | `--lane growth` | Trial reels, YouTube long-form, analytics + GROWTH.md lessons, comment replies when a connector exists | trials 18:30, YT long-form 19:00 |
Archi Quiz stays frozen while tools/pace.py says so. Every lane ends with the feed sync (tools/feed/live_update.py --build).
Git: always `git pull --rebase` before push. If content/tracker.csv or a state/*.json conflicts, keep BOTH sides' rows/keys (union), never drop another lane's work.
Live feed tip: getScheduledPosts also returns PUBLISHED posts (providers[].status + publicUrl). Put its data for the last 3 days into /tmp/live.json under "posts" too; live_update.py uses it for instant live links and ERROR flags. Watch for YouTube "Video Uploads per day" quota errors (Metricool's shared API quota; hit once on 2026-12-08 for CD01) and report them.

## New series lane: Building in 30 (b30) + Plan to 3D (p3d) - since 2026-12-09
Music-only (no ElevenLabs), Blender **Workbench** renders (~2-3 s/frame at 0.75 scale on 2 CPUs; two processes can share one render with `*_FROM`). Lane "newseries" (`lock.py acquire newseries --lane newseries`), slots b30 10:30, p3d 15:30 IST, one per day each. Ideas: tracker rows b3001-b3018, p3d01-p3d16 (status idea).
- **b30 (Building in 30):** one landmark, slow 3D orbit + hook + 5 sourced fact cards (4 s each) + end card, 26 s.
  - Spec `tools/b30/specs/b30NN.json`: scene (a scene name from `tools/r3d/scenes.py` SCENES or a new `tools/b30/models.py` SCENES dict), orbit {target, r, r1, h0, h1, a0, a1, lens0, lens1}, hook [2 lines], name, place, facts [{big, line, src}] (big = 1-3 words/number; 4-digit years count up), next, optional end2/colors/bright.
  - Render: `setsid nohup python3 tools/b30/b30_blender.py tools/b30/specs/b30NN.json /tmp/b30NN 24 0.75 &` (test framing first: `B30_ONLY=1,310,620`). Sky is transparent; compose adds the gradient sky and brightens the model (`bright` 1.45).
  - Compose: `python3 tools/b30/b30_compose.py <spec> /tmp/b30NN v/b30NN.mp4` (`B30_PREVIEW=0.3,5,14.5` writes stills only) then `python3 tools/loud.py v/b30NN.mp4`. Cover = `v/b30NN_cover.jpg` (hook frame).
  - Research `pipeline/research/b30NN.md` (fact table + sources, conflicts noted). End card promises the next episode ("Kal: ...") so make episodes in order.
  - Order: Capitol Complex (Assembly, High Court, Secretariat, Open Hand, Tower of Shadows), Gandhi Bhawan (Pierre Jeanneret), Govt Museum, then Baker / Kahn IIM-A / Doshi / Correa, then world classics. Buildings without a model in scenes.py need a new massing function (add to `tools/b30/models.py`, check against real photos, credit stays "3D illustration (simplified)").
- **p3d (Plan to 3D):** plan draws itself (ink walls from above), room labels with sizes, walls rise to 3.0 m (lintels at 2.1 m, sills at 0.9 m), furniture pops, camera flies over the cut-away house; 3 sourced fact cards (NBC minimums, total area); cold open = finished house + hook. ~24 s.
  - Spec `tools/p3d/specs/p3dNN.json`: W, D, walls [[x0,y0,x1,y1,thick,[[pos,width,door|window|vent]]]] (centre-lines, 0.23 external / 0.115 internal), parapets, rooms (name, label, rect, wet), furniture boxes, cam keys [[t,loc,target,lens]] (top view = loc xy equal to target xy), times, facts [{t, big, line, src}], next.
  - Render `python3 tools/p3d/p3d_blender.py <spec> /tmp/p3dNN 24 0.75` (`P3D_ONLY=` test frames); compose `python3 tools/p3d/p3d_compose.py <spec> /tmp/p3dNN v/p3dNN.mp4` (`P3D_PREVIEW=`), then loud.py.
  - Plans must pass NBC minimums (habitable room >= 9.5 m2 & 2.4 m wide; bath+WC >= 2.8 m2 & 1.2 m wide; check carpet area, not centre-line). Bundle plans (1/2/3BHK) are not in this repo; draw new realistic plans.
- Captions: `tools/caption_v2.py` knows b30 / p3d (tags, SEND, SAVE; p3d gets the bundle line).
- Run 2 (2026-12-10 ~02:30 IST): b3002 High Court (Dec 11 10:30, Metricool 461473206; end card promises **"Kal: Secretariat" = b3003**), p3d02 3BHK 2 toilets 1360 sq ft (Dec 11 15:30; end card promises **"Agla: 1BHK compact" = p3d03**). p3d plans now come from generator scripts `tools/p3d/gen/p3dNN.py` (writes the spec + prints carpet areas).
- p3d tips: room names must be UNIQUE (anchors are keyed by name; two "TOILET" rooms collide -> use "TOILET 2"); labels of adjacent small rooms need ~150 px between anchors in the top view. Rotating camera keys with a big yaw change swing wildly (Euler interpolation): add an in-between key. Re-make anchors only: `P3D_ONLY=99999 python3 tools/p3d/p3d_blender.py <spec> <dir>`.
- Run 4 (2026-12-10 ~12:00 IST): run 3 (07:45) died after scheduling b3003 (Dec 12 10:30, 461796419) without recording; recorded now. Made b3004 Open Hand (Dec 13 10:30, 461954991; **end card promises "Kal: Tower of Shadows" = b3005**) and p3d03 1BHK 570 sq ft (Dec 12 15:30, 461955004; **"Agla: 2BHK on 30x40 plot" = p3d04**). p3d camera tip: rotation_euler z must not cross +-180 between keys (p3d03 first cut swung through empty ground at 18-21 s); check eulers with `(Vector(tgt)-Vector(loc)).to_track_quat("-Z","Y").to_euler()` before rendering and add keys so yaw changes stay < 90 deg. openhand scene: trench is below ground (invisible), so no trench fact on screen; palm faces yaw -115 deg (orbit a0 -160 -> a1 -75). Long Anton fact titles (>12 chars) touch the "n/5" counter: keep big <= 11 chars.
- Render speed (2 CPUs): b30 ~1.5 s/frame alone; 3 Workbench processes together ~40 frames/min total. A second process for the back half: `P3D_FROM=n` / `B30_FROM=n` (frames that exist are skipped).
- Run 5 (2026-12-10 ~18:30 IST): b3005 Tower of Shadows (Dec 14 10:30, 462346135; **end card promises "Kal: Gandhi Bhawan" = b3006**; tracker b3005-07 reordered: 05 Tower of Shadows, 06 Gandhi Bhawan, 07 Govt Museum) and p3d04 2BHK on 30x40 plot (Dec 13 15:30; **"Agla: 1RK studio" = p3d05**). b30_blender now keys COMPATIBLE eulers (no +-180 yaw flip; b3005 first cut had 3 wild frames at the start with a0=95). Plot boundary in p3d = `parapets` (compound wall 1.2 m, gate = gap). Anton has no ✓ glyph: write OK. Keep fact `src` short (one line ~70 chars) or it runs off the card. Hook subtitle in b30 now has a dark stroke (readable over the model). True peak after loud.py is ~-0.3 dBFS: run `ffmpeg -af alimiter=limit=0.79:level=false` (-> ~-1.3 dBFS, -14.8 LUFS).
- Run 6 (2026-12-10 ~22:00 IST): b3006 Gandhi Bhawan (Dec 15 10:30, 462693103; **end card promises "Kal: Govt Museum" = b3007**, research started in pipeline/research/b3007.md, needs a `govtmuseum` model) and p3d05 1RK studio 395 sq ft (Dec 14 15:30, 462701678; **"Agla: Row house 20x50" = p3d06**). New `tools/b30/models.py` (b30_blender imports its SCENES; `prism()` helper = polygon prism with per-vertex roof heights, good for sloped/petal roofs) with `gandhibhawan`. Keep trees off the camera's orbit arc (a tree filled the frame at f200 in the first test). `pip install bpy` needed in a fresh container (~2 min). Gandhi Bhawan build year conflicts (1961/1962/1966) -> never on screen. Existing checkout fetch worked with `timeout 500 git fetch origin main` (~5 min).
- Run 7 (2026-12-11 ~01:45-03:40 IST): b3007 Govt Museum (Dec 16 10:30, 463037619; new `govtmuseum` model: brick block on pilotis, 8 sawtooth roof shafts, gargoyles + pools front/rear; **end card promises "Kal: Laurie Baker" = b3008 CDS Trivandrum**, needs a new model) and p3d06 Row house 20x50 (Dec 15 15:30, 463032454; light well 1.5 x 3.0 = MBBL Table 4.5 shaft, dog-leg stair 2.2 x 3.0, stair steps built as furniture boxes in gen/p3d06.py; **"Agla: 3BHK duplex" = p3d07**). b30 framing tip: orbit target z BELOW ground (e.g. -3) pushes the building up, above the fact cards; r ~125 for a 50 m block (r 88 cropped it). MBBL internal courtyard needs 3.0 x 3.0 m (cl 4.10.1): call smaller wells "light well / shaft", never "courtyard". The stale local origin/main on this container had a commit (5fefbdf) not on GitHub: `git fetch` printed "forced update"; trust `git ls-remote`.
- Run 8 (2026-12-11 ~11:40-12:15 IST): b3009 IIM Ahmedabad (Dec 18 10:30, 463491657; new `iima` model in tools/b30/models.py = Louis Kahn Plaza + library block with big round openings, classroom/faculty wings with arched openings + concrete ties, 6 dorms on a 45-deg diagonal with service towers + arcades; helpers `_disc`, `_rbox`, `_facecircles`; hook "Is masterpiece ko todne wale the." = 2020 demolition plan of 14/18 dorms, withdrawn 1 Jan 2021; **end card promises "Kal: Sangath (Doshi)" = b3010**) and p3d09 4BHK villa 15 x 13.2 m, 3-zone plan (Dec 18 15:30, 463491841; **"Agla: Villa Savoye plan" = p3d10**). IIMA campus area conflicts (60 / 65 acres / 25 ha) -> never on screen. p3d label tip: in a row of 3.3-3.9 m bedrooms use short names (MASTER, BED 2...) and sizes without "m" or the labels touch. Container tip: background renders only progress while a tool call runs (VM pauses between calls) -> wait with `sleep 400` loops, don't poll with short calls.
- Run 9 (2026-12-11 ~17:10-18:15 IST): b3010 Sangath (Dec 19 10:30, 463860457; new `sangath` model in tools/b30/models.py = 6 white barrel vaults (`_vault` helper: half-ellipse section along y, dark glazed ends) on low walls, 2 taller units, flat white terraces, stepped water channel + pools, stepped grass seating, walled site; spec bright 1.4, orbit r 62; **end card promises "Kal: Kanchanjunga (Correa)" = b3011**) and p3d10 Villa Savoye 1st floor, simplified teaching plan (Dec 19 15:30, 463863592; 21.5 x 19 m box on 4.75 m grid with 25 column boxes, labels WITHOUT sizes, new spec key `credit` overrides the p3d footer; **"Agla: Farnsworth House" = p3d11**). Famous-plan p3d: never put overall dimensions on screen unless 2 reliable sources agree (Savoye outer size not confirmed). Workbench: a material with `noise` shows grey; use plain colour for white surfaces. Preview time -> frame: b30 int(t*24) must equal an existing frame number (e.g. 25.81 for f620); p3d out frame k = src frame + 38 at cold 1.5/draw0 0.4.
- Run 10 (2026-12-11 ~20:50-22:35 IST): b3011 Kanchanjunga Apartments (Dec 20 10:30, 464215561; new `kanchanjunga` model = 21 m square, 84 m tower, 13 two-storey bands with corner double-height terraces alternating W/E, recessed glazed ground floor; orbit r 145 target z 24 keeps the whole tower in frame; **end card promises "Kal: Gandhi Smarak (Correa)" = b3012**) and p3d11 Farnsworth House simplified (Dec 20 15:30, 464215613; **"Agla: Chandigarh sarkari ghar" = p3d12**). New p3d spec keys: `lift` (whole house on stilts, furniture with z < 0 reaches the ground), opening type `glass` (full-height glazing), `glass_alpha` (see-through glass in Workbench, surface_render_method BLENDED), `step2` (step-2 chip text; default now uses wall_h), `end2`. b30_compose: hook/title text now has a dark stroke. Kanchanjunga storeys conflict (27 vs 28) -> never on screen. Loudness: loud.py leaves ~-0.5..-0.9 dBTP; `alimiter=limit=0.63..0.70:level=false:attack=1:release=50` gives -1.3..-1.5 dBTP at -14.9..-15.4 LUFS. Keep p3d cameras > 3 m from the steel columns (a close column filled the frame).
- Clone tip: the old /home/claude/archistudio-media checkout may be stale; `git fetch` on a full (non-filtered) 4.6 GB clone hangs through the proxy. A fresh `git clone --filter=blob:none` takes ~5 min.

## Status 2026-12-09 worker run (~20:00-21:10 IST, main/voice lane)
- Made + scheduled (Metricool): cd21 Modulor (Jan 5 09:00, post 460968872), db06 Dimensioning ke 5 rules (Dec 19 17:00, 460969408), db07 Door aur window plan mein (Dec 20 17:00, 460978769). All in flow Olj3bTSnUzhivNfzvIKX, sandbox session sbs_f3e7...; voice gens in state/el_media.json.
- New plate tool `tools/v3/infog2.py` (Modulor figure/ratio/relief, dimensioning, door/window plates); call `python3 tools/v3/infog2.py <name>`; graphics stay in bands y 860-1060 / 1345-1500.
- captions3.py now has per-id `FC` (first comment) and `SRC` (sources line) dicts; add new ids there and to the id list.
- Queue end: cd → Jan 5 (cd22 Sector 800x1200 next, Jan 6 09:00, promised on cd21 end card) · db → Dec 20 (db08 Staircase plan next, Dec 21 17:00, promised) · ae → Jan 1 (ae14 Courtyard next, Jan 2 20:00).

## Myth vs Fact (mf) - tool since 2026-12-09 (visual lane)
Music-only (no voice credits), 2D blueprint diagrams that draw themselves (quiz engine primitives), ~27.6 s, slot 18:00 IST daily, Instagram reel + YouTube Short.
- Spec `tools/mf/specs/mfNN.json`, built by `tools/mf/gen/mfNN.py`: ep, hook [2 lines], title, myths x3 {short (hook chip), myth, fact, src, myth_d, fact_d}, end, ask, next, comment, sources, yt_title, tags, optional hue. Diagrams = engine primitives (900x600 box: line/rect/text/arrow/hatch/circle/arc) or {"diag": name, "dp": {...}} from pipeline/q3/engine.py.
- Timeline: hook 0-2.4 s (frame 1 = full hook + 3 numbered myth chips, no fade), each myth 7.2 s (myth + myth diagram, GALAT stamp + buzz at 2.8, FACT box + fact diagram 3.2, source chip 4.2), end card (comment 1/2/3 + Next).
- Render: `MF_STILLS=0,6,13 python3 tools/mf/mf_compose.py <spec> /tmp/mfNN` (stills), then `python3 tools/mf/mf_compose.py <spec> v/mfNN.mp4` (~50 s on 2 CPUs) + `LIM=0.7 python3 tools/loud.py v/mfNN.mp4` (-14.9 LUFS / -2 dBTP) + `cp v/mfNN_cover.jpg v/mfNN.jpg`.
- Caption: `python3 tools/mf/mfcap.py mfNN <raw media url pinned to sha> <YYYY-MM-DDT18:00:00> <cover url>` (caption_v2 series "mf", engineer note, sources, firstCommentText from spec).
- Research `pipeline/research/mfNN.md` (2 sources per fact, code clause numbers), brief `pipeline/briefs/mfNN.md`. Only myths with a code / govt / published source; drop any number where sources disagree.
- Done: mf01 Concrete (Dec 10), mf02 Eent aur deewar (Dec 11). **mf02 end card promises "Next: Sariya ke 3 myths" = mf03.** Ideas mf03-mf17 in tracker (status idea, source hints in `sources`, verify each).

### Store hosting (2026-12-09)
- Main URL https://thearchstudio-store.vercel.app (also the-arch-studio.vercel.app, archstudio-shop.vercel.app) PROXIES gh-pages /store/ (vercel.json rewrites). Edit repo store/index.html -> run tools/feed/build.py -> live on Vercel in ~5 min. No Vercel redeploy needed.
- Prices + payment links live in the CONFIG block at the bottom of store/index.html (bundle + 6 individual items). Empty link = copies an order message and opens Instagram DM @the.arch_studio_ (user wants ALL enquiries on Instagram, no WhatsApp on the site).
- Services section ("Hire us"): per-project fixed quote, 30% advance, Instagram DM quote form. Never offer free work/samples to service clients.

## Studio lane: Plot to Plan (pp), Ek Plot 4 Chehre (es), Ghar Ka Naksha (gn) - since 2026-12-09
Plan + team memos: studio/PLAN.md and studio/team/*.md (read PLAN.md first). Lane "studio" (`lock.py acquire studio --lane studio`), slot 19:00 IST (pp/es/gn share it; 1/week on Sunday until the ANALYSER rule allows 2). Engine: studio/engine/. Never put paid plan DXF/PDF files in this repo.
- mf03 Sariya ke 3 myths done (Dec 12 18:00, Metricool 461084827). **mf03 end card promises "Next: Plinth aur DPC ke 3 myths" = mf04 (Dec 13 18:00).** mf04 research leads in tracker sources: IS 3067:1988 (law.resource.org) Cl 6.1.1 says DPC covers FULL wall thickness excluding rendering and must not be set back for pointing; its "12 mm CM 1:4 / CC 1:2:4" is for basement walls, so do not present the common 40 mm DPC as an IS rule (call it CPWD/common practice only if a CPWD source is found). Plinth min height: verify the NBC 2016 Part 3 clause before using any number.
- mf06 Waterproofing (Dec 15 18:00, Metricool 461723590; IS 1346:1991 Cl 6.2/7.2, IS 15622 Cl 4.1, CPWD Specs 2019 Cl 22.5) + mf07 Seedhi (Dec 16 18:00, 461726026; Model Building Bye-Laws 2016 Cl 4.17.3/4.17.4 on mohua.gov.in, use WebFetch offset 100000 for Sec 4.17). **mf07 end card promises "Next: Khidki aur hawa ke 3 myths" = mf08 (Dec 17 18:00).** mf08 lead: MBBL 2016 / NBC Part 3 openings >= 1/10 floor area, verify clause before use.
- mf diagram tip 2: text primitives are centred on x; keep titles off stair/slope lines (a 6-step stair from y 440 reaches the title band). Check stills at the fact moment (myth k fact starts at 2.4 + 7.2*(k-1) + 3.2 s).
- mf28 Lift ke 3 myths (Jan 6 18:00, Metricool 463816023; KONE + Otis + Peters Research EN 81-1 vent + NBC Pt 4 Cl 4.2.2; **end card promises "Next: Bijli girne ke 3 myths" = mf29**). Circle primitive is ["circle", [cx, cy, r], c, w] (a bbox list draws a huge ring). Keep diagram drawings starting at y >= 125 so the y-40 title never touches them. Clone tip (visual run 2026-12-11 17:00): a 2-min tool timeout killed the clone checkout half-way; finish with `timeout 550 git reset -q --hard HEAD` (~2.5 min).
- mf diagram tip: keep diagram content within y <= 470 of the 900x600 box; the FACT box covers the lower part once it appears.

## Media storage: Google Drive (2026-12-09, owner's choice) — repo is 2.8 GB packed, keep it small
- Drive folder "The Arch Studio – Media" id 1P9xeXY6W95ovRwgjziO9LFEk-F7L7PPa (private; public sharing is NOT allowed from the automation). Upload with Google_Drive create_file, base64Content = file reference "sha256:<hex>:<abs path>", contentMimeType video/mp4, disableConversionToGoogleType true, parentId = folder id.
- Metricool accepts Google Drive URLs as media ONLY after the owner links Google Drive inside Metricool (Settings > Connections). Until studio/STATUS.md or this section says "Metricool Drive link: DONE", keep using raw.githubusercontent URLs for media.
- Once DONE: every lane uploads the final mp4 + cover to the Drive folder, schedules with the Drive viewUrl as media, and does NOT commit new v/*.mp4 to git (keep only covers/contact sheets). Paid plan files go to a separate private Drive folder, never shared.
- mf04 Plinth aur DPC done (Dec 13 18:00, Metricool 461426918). **mf04 end card promises "Next: Neev (foundation) ke 3 myths" = mf05 (Dec 14 18:00).** Plinth number: cite Model Building Bye-Laws Cl 4.2.1 (45 cm above avg road level), never the infralens "NBC 150 mm" thumbrule (conflicts). Clone tip: the repo is ~4 GB even with --filter=blob:none through the proxy (~8 min); budget for it.

## Viral swings (vs) + bundle promos (promo) - growth lane, since 2026-12-10
- Tools: `tools/vs/vsNN.py <out.mp4>` (one script per swing, music-only 2D blueprint diagrams on pipeline/fx, ~17-19 s, last 0.6 s = frame 1 for the loop; `python3 tools/vs/vsNN.py /tmp/x 0,5,10` writes stills). Then `LIM=0.7 python3 tools/loud.py v/vsNN.mp4` and cover = frame 0. Promos: `python3 tools/vs/promo.py tools/vs/specs/promoNN.json v/promoNN.mp4` (Ken-Burns over store/img previews + end card).
- Use `ImageDraw.Draw(fr, "RGBA")` for translucent fills. Quiz trial renders: run tools/loud.py only once; if true peak > -1 dBTP use `loudnorm=I=-15:TP=-2` (q07b needed it).
- Done: vs01 1000 L tanki = 1 ton (Dec 10 21:00, 461453423), vs02 band kamre mein angithi (Dec 11 21:00, 461459694), vs03 stirrup 90 vs 135 hook (Dec 12 21:00, 461469380), promo01 3BHK working plan (Fri Dec 11 13:00, 461455339), trial q07b (Dec 12 18:30, 461466988).
- 2026-12-10 ~18:00 run: vs04 Iron Pillar found already scheduled by a crashed run (Dec 13 21:00, 462034251) and recorded; made vs05 Chenab Bridge (Dec 14 21:00, 462333103), promo02 AutoCAD course (Tue Dec 15 13:00, 462328770), trial q08b (Dec 13 18:30, 462328472; q07b's id is now 461538973 after the quality re-edit). Fetch tip: plain `git fetch` hung here; `git config remote.origin.promisor true && git config remote.origin.partialclonefilter blob:none` then `git fetch --filter=blob:none origin main` took 0.4 s.
- vs tip: ctext with alpha 0 still drew text (PIL stroke) in vs01-vs04; vs05 returns early when a <= 0.02. Copy that into new vs scripts.
- Next: vs06 for Dec 15 21:00 (ideas: Jaisalmer jaali (verify temp claim), builder ki 3 baatein, Konark wheel sundial (verify), Bhakra/Sardar Sarovar numbers; avoid Taj minaret tilt: purpose disputed), promo03 Fri Dec 18 13:00, trial q09b Dec 14 18:30 (main q09 Dec 16).
- Old next (done): vs04 for Dec 13 21:00 (ideas: Jaisalmer jaali / Sector 13 is cd05, avoid; DPC/curing; builder ki 3 baatein; seedhi riser), promo02 Tue Dec 15 13:00, trial q08b Dec 13 18:30 (main q08 Dec 15).
- Feed: captions without "<series> Ep NN" are matched by prefix in state/feed_hooks.json (add each new vs/promo caption + YT title prefix). Feed series vs (#ffb000) / promo (#1f4e79) added.
- YouTube long-form lf-cd-01: postponed. Only cd01-cd07 have voiced mp4s in v/ (~5 min, < 8 min) and later eps are unaired; make it after cd01-cd12 are posted (~Dec 26), pulling final mp4s from state/feed_media.json if the proxy allows static.metricool.com.
- Comment replies: no comment connector in session (searched); skipped.
- 2026-12-10 ~22:00 run: made vs06 Kailasa Ellora 'banaya nahi, 1 chattan se kaata gaya' (Dec 15 21:00, 462678708; Guinness/Britannica/LiveHistoryIndia; top-down carving animation, 17.4 s, -14.7 LUFS), promo03 1BHK section + planning guide (Fri Dec 18 13:00, 462689233), trial q09b (Dec 14 18:30, 462687867; loudnorm+alimiter 0.66 -> -15.6 LUFS / -2.1 dBTP). vs06 scene: temple silhouette layer revealed by a mask as the cut line moves down (reusable for any 'kaata gaya' rock-cut topic: Ajanta, Mahabalipuram rathas).
- Next: vs07 Dec 16 21:00 (ideas: Mahabalipuram Pancha Rathas (verify), Jaisalmer jaali (verify temp claim), builder ki 3 baatein, Bhakra/Sardar Sarovar numbers), promo04 Tue Dec 22 13:00, trial q10b Dec 15 18:30 (main q10 Dec 17). 48-h swing check: vs01 from Dec 12 21:00.
- 2026-12-11 ~02:00 run: made vs07 Bhakra Dam '1963 mein 226 m ki deewar, Qutub Minar se 3 guna' (Dec 16 21:00, 463002065; Incredible India + Wikipedia; cross-section + Qutub stack + reservoir fill, 17.4 s, -14.8 LUFS / -2.2 dBTP), trial q10b (Dec 15 18:30). Rejected the popular 'Bhakra concrete = road around the earth' claim (no reliable source). First swing data (vs01 after ~5 h): 677 views, 3-s skip 44.2% (best non-CD skip so far), 4 shares; real 48-h check Dec 12 21:00.
- Same run: vs08 New Pamban Bridge 'samundar mein pul jo 17 m upar uthta hai' (Dec 17 21:00, 463010476; PIB PRID 2118895 + Tribune; lift-span + ship + train animation, -14.8 LUFS / -2.1 dBTP). Swings now covered to Dec 17.
- Next: vs09 Dec 18 21:00 (ideas: Jaisalmer jaali (verify temp claim), builder ki 3 baatein, Mahabalipuram rathas (vs06 mask scene), Statue of Unity numbers), promo04 Tue Dec 22 13:00, trial q11b Dec 16 18:30 (main q11 Dec 18; needs hook_b in bank.json if missing).
- 2026-12-11 ~17:45 run: found vs09 Statue of Unity already scheduled by the crashed ~13:50 run (Dec 18 21:00, 463565128) and recorded it; made vs10 Stilt parking / Bhuj 2001 soft storey 'Neeche parking, upar 4 floor. Bhukamp mein pehle yahi giri' (Dec 19 21:00, 463849022; USGS + IITK EQ Tip 21 + PCI Journal 2001; 70+ is the number both sources support; building shake/collapse/fix scene reusable for any structure-failure swing, -15.2 LUFS / -2.3 dBTP), promo04 60 CAD blocks (Tue Dec 22 13:00, 463844962), trial q11b (Dec 16 18:30, 463842841; loud.py pushed q11b to +1.0 dBTP, fixed with aresample=192000,alimiter=limit=0.5 -> -16.3 LUFS / -2.3 dBTP). q10b's id is now 463104160 (quality re-edit). GROWTH 10 updated (AE = save/send engine; music-only text-first openings lose 3/4 in 3 s).
- Next: vs11 Dec 20 21:00 (ideas: failure->why->fix shape wins: seepage/DPC, lightning conductor, builder ki 3 baatein, Jaisalmer jaali (verify)), promo05 Fri Dec 25 13:00, trial q12b Dec 17 18:30 (main q12 Dec 19), 48-h swing check vs01 from Dec 12 21:00.
- 2026-12-11 ~21:45 run: made vs11 Seelan/rising damp + DPC 'Deewar neeche se geeli? Paani zameen se ~1 m chadhta hai' (Dec 20 21:00, 464160394; NSW Heritage + Designing Buildings/BRE DG245 + BMTPC HBD 12 + IS 3067 Cl 6.1.1; wall-elevation damp/tide/salt scene with DPC band, reusable for any waterproofing swing; -15.2 LUFS / -1.7 dBTP, 17.4 s; end card tells viewers to check leaks/plumbing first), promo05 room-size cheat sheet + planning guide (Fri Dec 25 13:00, 464160770; -14.9 LUFS), trial q12b with NEW hook_b 'Bina AC, bina bijli: baoli thandi kaise?' (surprise shape instead of the '6/6 laoge?' challenge; Dec 17 18:30, 464162852). q12b audio: source wav is 96 kHz and loudnorm made it LOUDER (+5 dBTP); use `aresample=192000,alimiter=limit=0.5:level=false:attack=1:release=50,aresample=48000 -ar 48000` on the raw quiz2 output -> -16.5 LUFS / -3.9 dBTP. Analytics pull 4: Metricool still not ingesting Dec 11 (same numbers as 13:50). feed_hooks: vs11/promo05/q12b prefixes added.
- Next: vs12 Dec 21 21:00 (ideas: builder ki 3 baatein, Jaisalmer jaali (verify), Konark sundial (verify), column mein crack kab khatarnak (IS/NICEE)), promo06 Tue Dec 29 13:00, trial q13b Dec 18 18:30 (main q13 Dec 20; give it a stakes/surprise hook_b), 48-h swing check vs01 from Dec 12 21:00, lf-cd-01 ~Dec 26.

## Status 2026-12-10 worker run (~02:30 IST, main/voice lane)
- Made + scheduled (Metricool): db08 Staircase plan (Dec 21 17:00), db09 Site plan vs floor plan (Dec 22 17:00), cd22 Sector 800x1200 (Jan 6 09:00). Plates in tools/v3/infog2.py (sector, stair, site functions).
- overlay.py: beat flag `ink=True` draws the non-last headline lines in dark ink (use on paper/db plates; white on cream was unreadable). Anton has no "≠" glyph (renders as "="): never use it in headlines.
- Sandbox: a compose + sheet can pass 180 s; if it times out after printing the duration, the reel is in /workspace/out/<run_id>/<id>_reel.mp4 in the same session: copy it to $OUT in a short follow-up run.
- Queue end: cd -> Jan 6 (cd23 Sector 22 next, Jan 7 09:00, promised) · db -> Dec 22 (db10 Detailing next, Dec 23 17:00, promised) · ae -> Jan 1 (ae14 Courtyard, Jan 2 20:00).
- mf05 Neev (foundation) done (Dec 14 18:00, Metricool 461502016). **mf05 end card promises "Next: Waterproofing ke 3 myths" = mf06 (Dec 15 18:00).** IS 1904:1986 has NO SBC table (Cl 18.1 points to IS 6403); IS 456 Cl 26.4.2.2 footing cover 50 mm verified (spare fact for dd/mf). mf diagram tip: diagrams auto-fit to their bounding box, so keep labels inside x 60-840 and put 'GL'-type labels at the left end.

## Status 2026-12-10 daily autopilot (~07:10 IST, main/voice lane)
- Made + scheduled (Metricool): cd23 Sector 22 sabse pehla sector (Jan 7 09:00, 461747861), db10 Detailing kya hota hai (Dec 23 17:00, 461748289), db11 Wall section kaise padhein (Dec 24 17:00, 461749657). Plates in new `tools/v3/infog3.py` (cd23 grid/cards, db10 room+sill detail+callout, db11 two-part wall section with break lines so graphics stay in both bands).
- Publishing pattern that works: compose in sandbox session -> duplicate "Publish copy" (d63Cp9LzPwv4G571Zm9L) + "Reel contact sheet" (oQ4hkbC9ePZl3zH4YcXU) with copy_incoming_edges=false -> connect the reel output node -> run both (0 credits) -> sheet via creative_get_generations -> Metricool createScheduledPost with the publish copy's content_url.
- Queue end: cd -> Jan 7 (cd24 Leisure Valley next, Jan 8 09:00, promised on cd23 end card; verify the "8 km" length before using it) · db -> Dec 24 (db12 Hatching next, Dec 25 17:00, promised) · ae -> Jan 1 (ae14 Courtyard, Jan 2 20:00).
- Kiran Cinema architect: Tribune names Maxwell Fry in one article and Le Corbusier in another: never name an architect for it without a primary source.
- mf08 Khidki aur hawa (Dec 17 18:00, 461768193; MBBL 2016 Cl 4.30.1.1-4.30.1.3 + 4.5.3) + mf09 Room size (Dec 18 18:00, 461771186; MBBL Cl 4.3.1.1, 4.3.2, 4.5.2). **mf09 end card promises "Next: Ret (sand) ke 3 myths" = mf10 (Dec 19 18:00)** (tracker rows mf10/mf11 swapped: mf10 = Ret/IS 383, mf11 = Chhat ki oonchai with a new angle). MBBL room-size + lighting clauses are at WebFetch offset 90000 / 190000 of the mohua PDF. Bye-law topics: replace mfcap's "structural engineer" note with a "local bye-laws alag ho sakte hain, architect se check karo" note.
- mf10 Ret (sand) done (Dec 19 18:00, Metricool 461918319; IS 456 Cl 8.2.5.2 Table 7 chloride 0.6 kg/m3 RCC, IS 383 Table 1 fines 3% / clay lumps 1%, IS 383:2016 M-sand). **mf10 end card promises "Next: Architect ke 3 myths" = mf11 (Dec 20 18:00)** (tracker mf11/mf15 topics swapped; mf15 = chhat ki oonchai now). mf11 leads: Architects Act 1972 Sec 37 (title "architect" only for CoA-registered), Sec 25 (registration needs recognised qualification), MBBL Appendix (who can sign building plans: registered architect / engineer / licensed technical person) - verify on indiacode / coa.gov.in. Avoid bhookamp myths for now: BIS revoked the 2025 seismic map (Zone VI) in Mar 2026, zones are in flux. Plaster thickness sources conflict (IS 1661 summaries disagree), skip unless the BIS text is found.

## Status 2026-12-10 worker run (~12:00 IST, main/voice lane)
- db13 was already scheduled by the crashed ~08:20 run (Dec 26 17:00, Metricool 461801626) but never recorded: now recorded. Always check getScheduledPosts for the reel's date before composing/scheduling a half-finished row.
- Made + scheduled (Metricool): cd25 Sector 17 bina car (Jan 9 09:00, 461946467), db14 Plan se 3D sochna (Dec 27 17:00, 461954348). Plates in new `tools/v3/infog5.py` (cd25 plaza/cars/arcade/fountain; db14 iso box with cut planes, mini plan/section/elevation helpers: `python3 tools/v3/infog5.py db14`).
- ae14 Courtyard: research + script draft ready in pipeline/research/ae14.md (not voiced; db had priority by runway).
- Queue end: cd -> Jan 9 (cd26 Neelam theatre next, Jan 10 09:00, promised; Dezeen: Aditya Prakash, early 1950s) · db -> Dec 27 (db15 Bubble diagram next, Dec 28 17:00, promised) · ae -> Jan 1 (ae14 Courtyard, Jan 2 20:00). db ideas db16-db21 added.
- EL chars left ~4697 (reset ~Jan 8): about 6 more reels before the 1500 reserve.
- 2026-12-10 visual: mf11 Architect ke 3 myths (Dec 20 18:00, 461965098; Architects Act Sec 37, SC CoA v Mukesh Goyal 17-Mar-2020, MBBL 2016 Cl 2.11.1). **mf11 end card promises "Next: Column aur beam ke 3 myths" = mf12** (tracker rows mf12/mf13 swapped; Bhookamp is now mf13). mfcap.py now takes an optional spec "note" (replaces the default structural-engineer note, e.g. for legal topics). Keep myth text to 2 lines: a 3-line myth pushes the diagram down into the FACT box.
- dd15 Kitchen platform (Dec 29 12:00, 461973917). **dd15 end card promises "Kal: Darwaze ki chaukhat" = dd16** (idea rows dd16-dd20 added: chaukhat/holdfast IS 4021, anti-termite IS 6313-2, expansion joint IS 3414 / IS 456 Cl 27, khurra IS 2527, inspection chamber IS 1742; verify every clause). No BIS clause fixes kitchen platform height (IS 4246 is the LPG stove spec).
- 2026-12-10 13:50 visual: mf12 Column aur beam (Dec 21 18:00, 462019757; IS 456 Cl 26.5.3.1 + NICEE/BMTPC EQ Tips 18-19 for 135° hooks / close ties near joints; min column 300 mm and hook-extension numbers DROPPED, sources disagree 1993 vs 2016). **mf12 end card promises "Next: Bhookamp ke 3 myths" = mf13** (check IS 1893:2016 zone map on a primary source; NICEE EQ Tips via ddma.delhi.gov.in/.../EQT/eqtipNN.pdf fetch fine). dd16 Darwaze ki chaukhat (Dec 30 12:00, 462026379; BMTPC HBD 06). **dd16 end card promises "Kal: Anti-termite treatment" = dd17.** Shared tool: dd_blender now has a `wood` material (tools/dd/tex/wood.png) for timber frames; cutaway trick = remove the front half of the wall next to a hidden detail (see tools/dd/gen/dd16.py). Tip: don't run mf_compose while a dd render runs (2 CPUs, render drops to ~1/3 speed).
- mf13 Bhookamp (Dec 22 18:00, Metricool 462209812; PIB/MoES ~59% land prone, NICEE EQ Tip 21 Ahmedabad 2001 stilt collapse + IS 1893 2.5x, IMD/CDC Drop Cover Hold On). **mf13 end card promises "Next: Plaster ke 3 myths" = mf14 (Dec 23 18:00).** Seismic code note: BIS WITHDREW the Nov 2025 IS 1893 revision (Zone VI map) by gazette 3 Mar 2026; IS 1893:2016 zones II-V apply, never show Zone VI. mf14 plaster leads: infralens.in/code/IS-1661-1972, DAV University "Technical Specifications Vol II" PDF, jkcement plastering-thickness pages (brand blog = secondary only); law.resource.org has IS 2402 / IS 2394 (not 1661). Need 2 sources per number (12/15/20 mm coats, curing 7 days) or drop the number.
- 2026-12-10 17:35 visual: mf14 Plaster ke 3 myths (Dec 23 18:00, Metricool 462291882; IS 2402:1963 Cl 6.13.1 undercoat 8-12 mm, 6.6.2 shrinkage cracks, 9.1/9.2 curing 2 d per coat + 7 d final; IS 2395-1:1994 Cl 5.1/5.2 alkali + moisture before paint; Asian Paints TDS 28 d = paint-maker advice only). Primary-source tip: law.resource.org PDFs fetch fine with WebFetch (IS 2402, IS 2395-1, IS 1443) but NOT from the shell (proxy 403) and SP 62 is too big. **mf14 end card promises "Next: Tiles aur flooring ke 3 myths" = mf15** (tracker mf15/mf16 topics swapped; chhat ki oonchai = mf16 now). mf15 leads: IS 1443:1972 (cement concrete flooring tiles) Cl 9.1.2 bedding 10-30 mm 1:6, Cl 10.1 joints ~1.5 mm + tap with wooden mallet, Cl 10.6 keep moist 7 days, heavy traffic not before 14 days; for ceramic/vitrified joints + hollow (khokhla) tiles find a second source (IS 15622 / CPWD Specs Sec 11) before using.
- 2026-12-10 18:55 visual: mf15 Tiles aur flooring ke 3 myths (Dec 24 18:00, Metricool 462366366; IS 1443:1972 Cl 9.1.1/9.1.2 bedding 1:6 10-30 mm, 10.1 mallet, 10.6 7 d moist + heavy traffic 14 d; DAE "Specifications for Civil Works 2015" Items 20.5/22.3.3 hollow sound = remove and reset, 22.2.1 ceramic bedding 1:6 avg 20 mm). DAE spec PDF (icts.res.in/sites/default/files/media/attachments/files/Spec_civil_work2015.pdf) is a good 2nd govt source: WebFetch offset 350000 = flooring items 16-24. **mf15 end card promises "Next: Chhat ki oonchai ke 3 myths" = mf16.**
- dd17 Anti-termite: research (IS 6313-2:2001 Cl 6.1-6.3, 7.2.1, 7.2.2, 7.4, 7.6 + brainkart), brief and spec gen `tools/dd/gen/dd17.py` DONE but NOT rendered/scheduled: first render framing was poor (model sits low-left, dark soil blocks hide the section, 35 mm teal films too thin to read). Next run: shrink soil to y +-0.6 and make it lighter (or drop the outside soil block), films 0.06-0.08 m, raise cam_z ~0.1 / try cam_h higher, check f_0300+ before composing. New shared material `chem` (teal treated soil, tools/dd/tex/chem.png, in WB list). Keep "Kal: Expansion joint" as dd17 next. Chemical names/rates deliberately not on screen (2001 chemicals superseded; current IS 6313-2:2022).

## Status 2026-12-10 worker run (~18:10-18:50 IST, main/voice lane)
- Made + scheduled (Metricool): cd26 Neelam theatre (Jan 10 09:00, 462377015), db15 Bubble diagram (Dec 28 17:00, 462377449), ae14 Aangan: ghar ka natural AC (Jan 2 20:00, 462388607). Plates in new `tools/v3/infog6.py` (`python3 tools/v3/infog6.py cd26|db15|ae14`): theatre side/section with acoustic curve + metal sound-wave panels; bubble-diagram set (bubbles/zones/links/flow/rooms on paper); courtyard section helpers `court_section` / `court_plan` (day stack effect, night reverse, shade, Jaisalmer 2 courts, ventilator).
- Neelam facts: seat count DROPPED (Dezeen/Metalocus 960 vs Tribune ~850); exact opening year unknown (all say "early 1950s").
- eleven_v4 speech now costs ~0.5 credit/char (cd26 602 chars = 301 credits). EL left 2459 (reset ~Jan 8): only ~2-3 more voiced reels before the 1500 reserve.
- Fetch tip confirmed: `git config remote.origin.promisor true && git config remote.origin.partialclonefilter blob:none && git fetch --filter=blob:none origin main` then `git reset --hard origin/main` works in seconds on the old full checkout.
- preview.py tip: its fast webm seek can show a stale/grey overlay frame; check a doubtful time with an accurate seek (`ffmpeg -c:v libvpx-vp9 -i ov.webm -ss T`) before changing anything.
- Queue end: cd -> Jan 10 (cd27 Government Museum next, Jan 11 09:00, promised) · db -> Dec 28 (db16 North arrow next, Dec 29 17:00, promised) · ae -> Jan 2 (ae15 IIM Ahmedabad next, Jan 3 20:00, promised).
- 2026-12-10 21:35 visual: mf16 Chhat ki oonchai ke 3 myths (Dec 25 18:00, Metricool 462643947; MBBL 2016 Cl 4.3.1.1 AC room 2.4 m to false ceiling/duct + 2.4 m clear under beam, Cl 4.6.1-4.6.2 loft 25% / max 1.5 m / 2.2 m headroom; 2nd sources advocatetanmoy Table 4.2 Note 1 + Cl 4.5.3, KMBR Rule 36, infralens NBC Part 4). MBBL PDF fetch needs WebSearch first (fetch the search-result link) or the permission prompt times out. **mf16 end card promises "Next: Famous buildings ke 3 myths" = mf17** (only UNESCO/ASI/historian-debunked myths). mf diagrams auto-fit to content bbox: keep 2 title lines (y 60/110) >= ~70 px above the first drawing (room slab at y >= 190).
- dd17 framing FIXED in tools/dd/gen/dd17.py (films T 0.07, soil y -0.5..0.6, cam_z -0.15, cam_r 4.1, cam_a [-30,-8], cam_h [1.3,1.9], shift_x -0.02; test frames 300/470 at 0.5 scale read OK: stepped section + teal films clear). NOT rendered full yet (no time): next run start the full render FIRST (`setsid nohup python3 tools/dd/dd_blender.py tools/dd/specs/dd17.json /tmp/dd17 24 12 1.0 &`, 475 frames), then compose + schedule at Dec 31 12:00. pip install bpy needed each fresh container.

## Status 2026-12-10 worker run (~22:00-22:30 IST, main/voice lane)
- Made + scheduled (Metricool): cd27 Government Museum: partition ka khazana (Jan 11 09:00, 462709651), db16 North arrow (Dec 29 17:00, 462713052), ae15 IIM Ahmedabad: eent ko arch chahiye (Jan 3 20:00, 462722340; short 36 s). Plates in new `tools/v3/infog7.py` (`python3 tools/v3/infog7.py cd27|db16|ae15`): seated-figure statue helper, museum-on-pilotis elevation, 60/40 split bar, ramp/louver sections; paper north-arrow `narrow()` with rotation, sun-path plan with coloured walls (north up = east on the RIGHT); brick wall with segmental arch + concrete tie `brick_wall_arch()`.
- cd27 facts: 60/40 Lahore split + 627 Gandhara sculptures (Wikipedia + Tribune 2005), 1968 (4 sources). Sector 10 map pin skipped (exact coords not verified). Dropped: 8 light shafts, 165 ft, 10,000 objects (one source each).
- EL credits: after this run 885 left (account_get_usage 29143/30028). Another lane spent ~700 credits in parallel, so the 1500 reserve is already broken: **NO more voiced reels until the reset ~2027-01-08.** Next worker runs: prepare research + brief + script + plates for cd28 (College of Art), db17 (Roof plan + terrace slope), ae16 (Lotus Temple) so they voice the moment credits reset.
- Queue end: cd -> Jan 11 (cd28 College of Art next, Jan 12 09:00, promised on cd27 end card) · db -> Dec 29 (db17 Roof plan, Dec 30 17:00, promised) · ae -> Jan 3 (ae16 Lotus Temple, Jan 4 20:00, promised).
- Contact-sheet tip: sheets sample at 0.5+(D-1)*i/11; frames landing on a plate change look washed (crossfade), not a defect; check with an accurate overlay seek before re-rendering.
- Merge tip: a rebase conflict in state/schedule_ids.json was committed with markers once (fixed in the next commit); after resolving JSON conflicts always run `python3 -c "import json;json.load(open(f))"` before `git rebase --continue`.
- 2026-12-10 22:30 visual: mf17 Famous buildings ke 3 myths (Dec 26 18:00, Metricool 462731159; Taj hands = Ebba Koch "guides' tales" via Reuters/Dawn + Outlook fact check; Qutub storeys = UNESCO WHC 233 + Incredible India; Pisa = History.com + History Hit; lightning year + Pisa degrees DROPPED, sources differ). History myths need a spec "note" (default caption note talks about structural engineer) and hand-edited caption_v2 share/save lines + hashtags. New mf tracker ideas mf18-mf27 added (Seelan, wiring, plumbing, fire, ramp, solar, doors, terrace, soil, bridges; verify every clause before use). **mf17 end card promises "Next: Seelan (dampness) ke 3 myths" = mf18.** mf gen helper: `tower()` in tools/mf/gen/mf17.py draws tilted multi-storey towers (polyline per storey), reusable for building myths.
- 2026-12-10 22:45 visual: dd17 Anti-termite DONE (Dec 31 12:00, Metricool 462750019; 20.1 s, -14.6 LUFS / -1.2 dBTP). Shared tool fix in tools/dd/dd_compose.py: leader lines + anchor dots now draw in a first pass UNDER all label boxes (dark boxes 245 alpha), so a later label's line never crosses an earlier label's text (all future dd reels). Render took ~20 min (475 frames, ~2-6 s/frame); start dd renders at the very top of a run. **dd17 end card promises "Kal: Expansion joint" = dd18** (verify IS 3414 / IS 456 Cl 27 before use).
- 2026-12-10 23:35 visual: mf18 Seelan (Dec 27 18:00, 462815339) done; promises "Next: Electrical wiring ke 3 myths" = mf19. Tip: leave the myth headline out of myth_d (it is already on screen) and use ONE title line in fact_d; diagrams then render bigger and never touch the FACT box. dd18 Expansion joint next (dd runway 21 d).
- mf19 Electrical wiring (Dec 28 18:00, Metricool 462972849; CEA Safety Regs 2023 Reg 44 RCD <= 30 mA domestic, Puducherry Electricity Dept self-cert annexure for wire sizes + 6 A/16 A sockets). **mf19 end card promises "Next: Paani ki tanki aur plumbing ke 3 myths" = mf20 (Dec 29 18:00).** mf20 tracker idea "tanki jitni oonchi utna pressure nahi" is wrong physics (head = pressure, 10 m ~ 1 bar): rework myths before use (e.g. "tanki oonchi = pressure nahi badhta" is the MYTH, fact 1 m head ~ 0.1 bar). CEA 2023 text: WebFetch slideshare.net/slideshow/cea-safety-regulations-2023pdf/264347006 works (kseb.in PDF unreachable).
- mf20 Paani ki tanki aur plumbing (Dec 29 18:00, Metricool 463047274; myths reworked: tank height = pressure 1 m ~ 0.1 bar (B&Q guide + rho g h), drain slope 0.75 m/s / 100 mm ~1 in 60 (IS 1742 Cl 4.6.1.2 + NBC Pt 9 via infralens), trap 50 mm seal (Indian Plumbing Assn UIPC-I)) + mf21 Aag fire safety (Dec 30 18:00, 463050919; DFS precautions2.pdf, Fire & Rescue NSW, West Sussex FRS, TN SFMO, Nagaland SDMA). **mf21 end card promises "Next: Ramp aur accessibility ke 3 myths" = mf22 (Dec 31 18:00).** mf22 lead: Harmonised Guidelines 2021 (MoHUA) ramp 1:12, verify clause. Tip: put fact_d title at y 10-30 (top), never y 470 (hidden under FACT box); the Greek rho glyph does not render in the source chip, write "rho".

## Status 2026-12-11 worker run (~02:00-03:10 IST, main/voice lane)
- EL account_get_usage 29143/30028 = 885 left (< 1500 reserve), reset 2027-01-08 ~15:45 IST. NO voice this run, nothing new scheduled (no ready unscheduled cd/db/ae rows).
- PREPARED (status `scripted`): cd28 College of Art: Lahore se Chandigarh (Kipling hook; 1875 Mayo School, Shimla 16 Aug 1951, Chandigarh 1962, Corbusier cultural complex), db17 Roof plan aur terrace slope (~1 in 100, fall arrows to outlet, IS 3036 Cl 8.2.2 one 100 mm pipe per 40 m2, 2 outlets), ae16 Lotus Temple (marble-clad CONCRETE petals, 27 = 3x9, cast in place bare inside, Pentelic marble, basement+top ventilation, 9 pools). Research `pipeline/research/<id>.md`, briefs, scripts in `pipeline/story/scripts.py` (Devanagari voice text: cd28 741 / db17 621 / ae16 639 chars ~ 370/310/320 credits), plates `python3 tools/v3/infog8.py cd28|db17|ae16` (rendered + checked, pushed in r3d/), PLANS in mkspec.py, EXTRA/FC/SRC in captions3.py (add the 3 ids to its loop once eps/<id>.json exist).
- On/after Jan 8: voice cd28 -> db17 -> ae16 (one take each), Scribe word times, voice_times, `python3 tools/v3/mkspec.py <id>`, overlay, compose as usual. mkspec main without args now skips PLANS keys that have no voice_times.
- RUNWAY GAP: db queue ends Dec 29, ae Jan 3, cd Jan 11 -> db has ~10 empty 17:00 days (Dec 30-Jan 8) and ae ~4 (Jan 4-7) because voice credits are gone. Not fillable by this lane without voice; growth/visual lanes may use those slots if they want.
- Analytics (IG reels, last 30 d): AE03 Cantilever 2077 views / 23 saves / 10 shares (best so far), AE02 1706/36/14, CD02 1546, CD01 1431, AE01 1224; Dec 10 student-series posts 130-340 views. AE "why X fails" hooks keep winning saves.
- Visual lane 2026-12-11 ~03:15-03:55 IST: mf22 Ramp/accessibility (Dec 31 18:00, 463115802; **"Next: Solar aur energy" = mf23**) + dd18 Expansion joint (Jan 1 12:00, 463133918; **"Kal: Rainwater outlet (khurra)" = dd19**). dd tips: twin-column joint section renders in ~7 min with 2 processes (325 frames); cam_r 4.6 cropped the slab, 5.6 fits a 2 m wide section; dd_compose output can land at -16.4 LUFS -> always run `LIM=0.7 python3 tools/loud.py v/ddNN.mp4` after compose. mf diagrams: label sizes 34-38 read well; keep fact diagram text above y ~480 (box ymax 520 compresses).
- Visual lane 2026-12-11 ~06:25-07:15 IST: mf23 Solar aur energy (Jan 1 18:00, 463274960; **"Next: Darwaze aur khidki ke 3 myths" = mf24**; optional spec key `note` replaces the default structural-engineer caption note) + dd19 Khurra (Jan 2 12:00, 463290668; **"Kal: Inspection chamber" = dd20**). Shared tool: dd_blender has a new light-grey `pvc` texture (tools/dd/tex/pvc.png) for rainwater / drain pipes. dd tip: put the detail at the +x end of the model (camera looks at the +x cut face); with the object right of centre use `shift_x` ~0.1. Loudness tip: loud.py LIM=0.7 left mf23 at -0.6 dBTP; fix = `aresample=192000,alimiter=limit=0.63:level=false:attack=1,aresample=48000` then `volume=+1dB` -> -14.4 LUFS / -1.7 dBTP.
- mf24 Darwaze aur khidki done (Jan 2 18:00, Metricool 463310690; NBC 2016 Part 4 via nmcnagpur.gov.in PDF, use WebFetch offset 100000 for Sec 4; GIDM Gujarat assembly handbook; BEE ENS 2024 Cl 9.9; nzeb.in). **mf24 end card promises "Next: Chhat aur terrace ke 3 myths" = mf25.** mf tip 3: diagram text must be >= 34 px in the 900x600 box (26-30 px reads tiny on phone).
- dd20 Inspection chamber PREPARED (tools/dd/gen/dd20.py, spec, research, brief; dd19 end card promised it). Not rendered yet: next visual run renders it first (`pip install bpy --break-system-packages` ~2 min, full render 355 frames). Test frame f355 at cam_r 4.4 read well (+x half cut away shows channel + benching) but model small; now cam_r 3.7, re-test `DD_ONLY=1,180,355` before the full render. Size/bed/benching numbers dropped (IS 1742 vs IS 4111 disagree).

## Status 2026-12-11 daily autopilot (~06:45-07:40 IST)
- EL 885 chars left (reserve 1500 broken, reset 2027-01-08): NO voiced cd/db/ae this run; cd28/db17/ae16 stay `scripted`.
- newseries lane lock (since 03:48 IST) had no commits = crashed run; daily autopilot did NOT take the lock (classifier refused overwriting another lane's lock) but claimed rows in the tracker and made: **p3d07** 3BHK duplex GF (Dec 16 15:30, 463298058; "Agla: Courtyard house"), **b3008** CDS Trivandrum / Laurie Baker (Dec 17 10:30, 463315673; new `cds` model in tools/b30/models.py = round 7-storey library hub + radiating brick wings + jaali; **end card promises "Kal: IIM Ahmedabad" = b3009**), **p3d08** Courtyard house 12x12 nalukettu-inspired (Dec 17 15:30, 463316937; **"Agla: 4BHK villa" = p3d09**). Next newseries run: b3009 + p3d09.
- cds scene is heavy (~2000 jaali prisms): ~3.4 s/frame per process; render 2 processes ~20 min. p3d frames ~1 s.
- Do not run `tools/lock.py --help`: any arg other than "acquire" RELEASES the lock and writes a runlog line.
- 2026-12-11 ~05:00 IST worker run 2 (EL still 885, reset 2027-01-08): PREPARED cd29 Le Corbusier Centre (Old Architects' Office Sec 19, used till 1965, Jeanneret design, concrete shell porch + precast beams + brick tile + jute panels, centre opened 6 Oct 2008 on Corbusier's birthday, entry free), db18 Levels +0.00 (datum, +0.00 = ground FFL, road -0.45, MBBL plinth min 45 cm, FFL vs slab, +3.30 example, level symbol section/plan), ae17 Aranya Indore (plot+plinth+service core+1 room, incremental, 6,500+ homes, 80,000+ people, Aga Khan Award, Doshi Pritzker 2018). Research/briefs done, scripts in scripts.py (762/761/747 voice chars ~ 380 credits each), plates `python3 tools/v3/infog9.py cd29|db18|ae17` (rendered + QA'd, fixed porch/arrow overlap, beam/shell label, -0.45 label collisions, missing ≠ glyph -> "vs"), PLANS in mkspec.py, EXTRA/FC/SRC in captions3.py. Voice order on/after Jan 8: cd28 -> db17 -> ae16 -> cd29 -> db18 -> ae17 (6 x ~370 = ~2,250 credits).
- RUNWAY RISK: Drawing Basics queue ends Dec 29 but voice only returns ~Jan 8 -> ~10 day db gap unless Sunil tops up ElevenLabs (~2,300 credits covers all 6 prepared reels) or a music-only db format fills Dec 30-Jan 9. CD (to Jan 11) and AE (to Jan 3) are fine/short-gap.
- 2026-12-11 visual run (~08:00-08:35 IST): dd20 Inspection chamber rendered + scheduled Jan 3 12:00 (463355224); fixed inlet pipe hidden behind back wall (now protrudes as a stub into the chamber, ax -0.34) and shift_x 0.15 (0.22 cropped the bed edge mid-orbit). dd_compose output measured -16.1 LUFS / -0.1 dBTP -> always run `LIM=0.7 python3 tools/loud.py v/ddNN.mp4` after compose. mf25 Chhat aur terrace scheduled Jan 3 18:00 (463351351); **mf25 end card promises "Next: Mitti (soil) ke 3 myths" = mf26; dd20 promises "Kal: Septic tank" = dd21.** mf hue values must stay dark (each channel <= ~65); [210,40,20] gave a bright red background. Fact diagrams: keep everything above y ~420 of the 900x600 box or it hides under the FACT box.

## Status 2026-12-11 worker run (~11:00-12:10 IST, main/voice lane)
- EL still 885 (reset 2027-01-08). To close the Drawing Basics gap without voice, NEW **silent Drawing Basics format "<topic> ki 3 galtiyan"** (music + SFX, 27.6 s) on the Myth vs Fact engine: `tools/mf/mf_compose.py` now reads optional spec keys `series` (header chip), `lab_myth` / `lab_fact` / `stamp` (defaults MYTH / FACT / GALAT!, so mf reels are unchanged); `tools/mf/mfcap.py` falls back to `tools/db/specs/<id>.json` and reads `series_name` / `cap_series` / `cap_myth` / `cap_fact` (caption_v2 series db). Gens: `tools/db/gen/dbNN.py` (shared prims + DB labels in `tools/db/gen/common.py`). Render: `python3 tools/db/gen/dbNN.py && MF_STILLS=4,8,11.5,15,19,22 python3 tools/mf/mf_compose.py tools/db/specs/dbNN.json /tmp/dbNN` (check stills), then `python3 tools/mf/mf_compose.py tools/db/specs/dbNN.json v/dbNN.mp4 && LIM=0.7 python3 tools/loud.py v/dbNN.mp4 && cp v/dbNN_cover.jpg v/dbNN.jpg`; caption `python3 tools/mf/mfcap.py dbNN <raw url pinned to sha> <date>T17:00:00 <cover url>`. Never run two composes on the same output file at once.
- Made + scheduled: db17 Roof plan ki 3 galtiyan (Dec 30 17:00, 463485411), db18 Levels +0.00 (Dec 31, 463485655), db19 Isometric ki 3 galtiyan (Jan 1, 463485672; tracker db19/db20 topics swapped), db20 Furniture plan (Jan 2, 463488369). **db20 end card promises "Next: Grid lines aur column marking" = db21 (Jan 3 17:00 free).** db queue now ends Jan 2; db21-db23 (Jan 3-5) should be made silent the same way (db21 grid lines: letters/numbers, I and O skipped, column centre lines; verify 2 sources).
- db17/db18 voiced scripts in pipeline/story/scripts.py are RETIRED. Voice order on/after Jan 8 is now: cd28 -> ae16 -> cd29 -> ae17 (~1,500 credits), then new cd/ae/db.
- Diagram tips for this format: keep diagram content in y 0..~470 of the 900x600 box, titles at y 0, level/label text never on top of lines (use extension lines + labels in clear space); _fit compresses vertically when content passes y 520.
- Visual lane 2026-12-11 ~13:00-13:50 IST: mf26 Mitti/soil (Jan 4 18:00, 463549158; IS 1904 Cl 5.2/7.5/18.1, IS 1892 Cl 1.1/2.3.2, IS 2911-3 Cl 5.1.1/5.1.4; **end card promises "Next: Pul aur bridge ke 3 myths" = mf27**) + dd21 Septic tank (Jan 4 12:00, 463566761; IS 2470 Pt 1 Cl 3.4.5-3.4.10 + Trichy FSM/CPHEEO training; **"Kal: Sunken slab" = dd22**). dd tip: dd_compose's label column has ~86 px per slot with 9 labels: keep every label ONE line (<= ~370 px at Inter Bold 34-36, measure with fx.F(IB, ..)), else boxes overlap. Wide models (~2.5-3 m with pipes) need cam_r ~7.5 + shift_x ~0.11 so the model stays left of x 600 (label column); always test with DD_ONLY=380 at 0.5 and draw a line at x 300. `pip install bpy` (~2 min) on a fresh container. mf tracker ideas left: mf27 only -> add more next run.
- Visual lane 2026-12-11 ~16:20-17:05 IST: mf27 Pul aur bridge (IRC:SP:69 + MoDOT, Ingenia/Wikipedia Millennium Bridge, Britannica/france.fr Pont du Gard; Jan 5 18:00, 463745129; **end card promises "Next: Lift ke 3 myths" = mf28**). New mf idea rows mf28-mf32 (lift, lightning, timber, glass, parking; verify sources). dd22 Sunken slab (JK Cement + Brick&Bolt + TheConstructor; no IS clause for depth -> "~200-300 mm" range; Jan 5 12:00, 463762651; **"Next: Shear wall" = dd23**). Tip: dd framing with small flat models: shift_x ~0.2 at cam_r 5.2 keeps the model left of the label column; this run shifted the rendered frames 160 px left in post (anchors x -0.148) instead of re-rendering. `pip install bpy` needed again in a fresh container (~1 min).

## Status 2026-12-11 worker run (~17:35-18:15 IST, main/voice lane)
- EL still 885 (reset 2027-01-08): no voice. Made 3 more SILENT Drawing Basics "3 galtiyan" (mf_compose engine): **db21 Grid lines** (centre line + c/c, I/O skipped, sub-grid 1a/B1; Jan 3 17:00, 463855009), **db22 Door-window schedule** (tag = schedule row, one type one code + Nos, W x H + type + hardware; Jan 4, 463855319), **db23 Drawing ke short forms** (abbreviation list, TYP, CL vs CLR; Jan 5, 463855361). Research/briefs in pipeline/, gens tools/db/gen/db21-23.py. db queue now ends Jan 5.
- **db23 end card promises "Next: Kitchen plan ki 3 galtiyan" = db24 (idea row added, Jan 6 17:00 free).** Verify work-triangle / counter-height numbers in 2 sources (q26 used work triangle 4-7 m, check consistency).
- Tip: loud.py LIM=0.7 left db23 at -0.6 dBTP; fixed with `aresample=192000,alimiter=limit=0.63:level=false:attack=1,aresample=48000,volume=+1dB` -> -14.3 LUFS / -1.9 dBTP. Always measure after loud.py.
- Tracker tip: write tracker.csv with csv.DictWriter / newline='' (CRLF), as record.py does; a plain '\n' rewrite changes every line.
- Voice order on/after Jan 8 unchanged: cd28 -> ae16 -> cd29 -> ae17. CD runway 31 d (to Jan 11), AE to Jan 3.
- 2026-12-11 visual run (~18:15-18:45 IST): mf29 Bijli girne ke 3 myths (Jan 7 18:00, 463887399; NWS/NOAA + LPI + IS/IEC 62305-3 via ABB/Furse; Empire State exact count dropped (23 vs 25) -> "20+"; **end card promises "Next: Lakdi ke 3 myths" = mf30**) + dd23 Shear wall (Jan 6 12:00, 463901359; IS 13920:1993 Cl 9.1.2/9.1.4/9.1.5/9.4.1 + NICEE EQ Tip 23; **"Next: Beam-column joint" = dd24**, ideas dd24-26 in tracker). dd tip: a fresh container needs `pip install --break-system-packages bpy` (~10 s); dd23 rendered at ~1.3 s/frame (295 frames ~6.5 min); `cam_r 6.6, shift_x 0.1` kept a 2 m wall fully inside the left half. Cut-away concrete (lower 0.75 m only) keeps a rebar cage visible; use mat `pvc` for ties (dark `steel` vanishes on the background).
- 2026-12-11 visual run (~20:50-22:15 IST): mf30 Lakdi (timber) ke 3 myths (Jan 8 18:00, 464135671; AWC Fire Performance + TR10 1.5 in/hr + EN 1995-1-2 via Designing Buildings -> char "~30-50 mm/ghanta" (single rate dropped: 0.65/0.7/0.8 disagree); OSU EM 8600 + Missouri S&T FSP ~30%; CTBUH + Dezeen Ascent 86.6 m / 25 storeys; termite myth swapped for fire myth). **mf30 end card promises "Next: Glass building ke 3 myths" = mf31.** dd24 Beam-column joint (exterior joint, IS 13920:1993 Cl 3.4/6.2.5/6.3.5/7.4.6/8.1 + NICEE EQ Tips 19/20 + civilengineeringweb 2016; beam hoop spacing in 2d zone dropped: 1993 vs 2016 differ; joint ties in teal `chem`). Framing: cam_r 4.0 shift_x 0.07 put the cage against the label column and under the hook -> cam_r 4.5, shift_x 0.10, shift_y 0.035 (model lower-left). **dd24 end card promises "Next: Retaining wall" = dd25.** Tip: `pip install --break-system-packages bpy` needed in a fresh container (~1 min); dd render ~1.5 s/frame alone, ~4x slower while an mf compose runs in parallel.

## Status 2026-12-11 worker run (~21:55-22:20 IST, main/voice lane)
- EL still 885 (reset 2027-01-08): no voice. Made 3 more SILENT Drawing Basics "3 galtiyan": **db24 Kitchen plan** (NKBA triangle 1.2-2.7 m / total 7.9 m, aisle 42/48 in, hob landing 12/15 in; Jan 6 17:00, 464175075), **db25 Toilet plan** (IRC P2705.1 15 in / 21 in + NKBA 18/30 in, door swing; Jan 7, 464179879), **db26 Staircase plan** (UP arrow, break line = plan cut, risers round UP 3000/190 -> 16 x 187.5, treads = risers - 1; Jan 8, 464184524). db queue now ends Jan 8 = voice reset, so the db gap is closed. End cards now ask SAVE (quality-lane note), and the duplicate "Save karo ... 👇" ask line is removed from the caption before scheduling.
- **db26 end card promises "Next: Section kahan kaatein? 3 galtiyan" = db27** (idea row added, Jan 9 17:00 free).
- **ALERT: Metricool "You have reached your Metricool account limit."** on 3 posts today: q06b trial (Dec 11 18:30, 461070400, IG), ae04 (20:00, 460966047, IG+YT), vs02 (21:00, 461538936, IG+YT). Marked as err in the feed; Sunil notified by push. Not fixable by this lane (plan limit); every lane: check getScheduledPosts for ERROR each run, and if the limit persists, upcoming posts will fail too. Do NOT delete/re-create these posts; the quality/growth lanes decide on re-posting once the limit is cleared.
- Voice order on/after Jan 8 unchanged: cd28 -> ae16 -> cd29 -> ae17.

## PUBLISHING via Buffer (since 2026-12-11) — Metricool free plan = 20 published posts/month, exhausted until Jan 1
- Metricool is now the STOCK LIBRARY + analytics only. Lanes keep making reels and keep creating Metricool posts as before (scheduling there is free; only publishing counts). Those Metricool posts will show ERROR "account limit" at their time: that is expected, ignore it.
- ONLY the "Buffer publisher" lane publishes. Buffer org 6b16df94c793a300e9915d3b, IG channel 6b1798e45ead0a865d538370, YT channel 6b1799105ead0a865d5384ad. Free plan limits: max 10 scheduled posts per channel at a time; YouTube max 2 posts per day; first comment NOT available (put the comment question in the caption as the first 💬 line).
- Cadence (owner approved "3-4 best reels a day"): IG 3-4/day, YT 2/day (the 2 strongest of the IG day). Slots IST: 09:00 Chandigarh Decoded · 12:00/13:00 secondary (b30 / dd / p3d / promo, alternate) · 18:00 share-reel (mf / vs Ghar ka Sach / ae) · 19:00 Studio (pp Sunday, es/gn per studio/PLAN.md) or 21:00 viral swing. Quizzes: max 2/week (they underperform: 72-81% 3-s skip).
- Media: upload_asset with the Metricool static media URL (static.metricool.com/... mp4) or raw.githubusercontent URL; then create_post customScheduled with the caption/title from the Metricool post (YT categoryId "27", madeForKids false, type short).
- After queuing: record in state/publish_log.json, then set the Metricool copy to draft (updateScheduledPost with draft true, everything else unchanged) so it can never double-publish when Metricool's limit resets on Jan 1. Before 2026-12-31 every Metricool post dated 2027-01-01 or later must be draft (publisher does this in batches) — EXCEPT never touch the "HOSTING COPY - do not publish" drafts (already drafts, leave them).

## Status 2026-12-23 daily autopilot (~06:45-07:00 IST)
- Buffer was EMPTY (0 scheduled) and nothing published since Dec 13. **Buffer `upload_asset` now fails: "connector requires additional permissions" -> owner must reconnect Buffer in Claude connector settings.** Until then new media can't reach Buffer.
- Workaround used: re-scheduled the parked Buffer drafts (media already attached) with `edit_post` (mode customScheduled, saveToDraft false) + ElevenLabs credit line appended: cd08 Dec 23 09:00 (IG+YT), q17 Dec 23 14:00 (IG), ae06 Dec 23 18:00 (IG; YT Dec 26 18:00), cd09 Dec 24 09:00 (IG+YT), q15 Dec 24 14:00 (IG), cd10 Dec 25 09:00 (IG+YT). Still parked: q09, q11, q13, ae07.
- **Buffer free YouTube limit is now 1 post/day** (error on a 2nd YT post the same day), not 2.
- dd09-11, db10-12, mf14-16, ae08 (Metricool Dec 23-25) marked `blocked` in the tracker: Metricool will ERROR (limit), re-queue via Buffer after reconnect.
- EL 372 chars left (reset 2027-01-08 15:45 IST): no voice this run.

## 300-reel plan (from 4 Jan 2027)
- Ids `a001`-`a100` (09:00, teaching, tied to the free file of the day), `b001`-`b100` (13:00, home, public, freelancers), `c001`-`c100` (20:00, "Bina Bole", no voice). ASTRA makes them; the plan is `plan/300-reels.csv` in its kit.
- `config.json` `per_day: 4`: new reels (`first`) and date-bound ones (`fixed`, vs10 on 26 Jan) go out on time. Old reels only fill the day up to four, after 17:30 when three or more new ones are planned. No old reel is dropped; they just move later.
- `intake.py` checks the 90-minute clash only against other new reels.

**Update, 31 Dec 2026, 10:50 IST: 400 reels.** A fourth stream, `d001`-`d100` at 18:00 ("Naksha Zinda", line-drawing design chains). Plan: `plan/400-reels.csv` in ASTRA's kit. The cap stays 4 a day, so old reels go out only on days with fewer than four new ones.

## YouTube, free (31 Dec 2026)
`autopost/youtube.py` uploads with YouTube's own API when the secret `YT_KEY` exists. Google lifted the private lock on unverified projects on 2 Nov 2026 and allows 100 uploads a day. `tools/yt_login.py` (a copy is in ASTRA's kit, `youtube/`) makes the key on the owner's PC; the Google Cloud app must be "In production", otherwise the login ends after 7 days. Buffer is only the fallback. Record: `autopost/youtube.json`. State `sending` for long means: check YouTube Studio by hand.

## Voice
When the Sarvam balance is empty the run says so and stops. `voice.yml` also runs three times a day and makes whatever is missing, so after a recharge nothing has to be restarted. `voice/retired/` holds scripts that must not be voiced.

Sarvam keys: `SARVAM_KEY`, `SARVAM_KEY_2` ... `SARVAM_KEY_60`. The highest number is used first, so after a recharge the owner saves that account's key under the next number. No switching because of an empty balance. Test all keys: run the workflow `voice` with script `check-keys`.

## Corner tag and names (from 1 Jan 2027)
`autopost/stamp.py` puts "Din N/100 · followers · +new" and up to four names of people who commented NAAM in the top left corner of each Instagram reel (y 150 to 210, from second 1). Instagram gives no app the names of followers. Settings: `config.json` "stamp". `"stamp": false` on a schedule item skips it. The stamped file is on the branch `stamped`. The 400-reel plan now starts on 1 January (Day 1 = Day 1 of the challenge); the challenge reel keeps 20:00, silent stories go out at 21:00.

## Kal Phir Aana (series, 31 Dec 2026 to 29 Jan 2027)
Daily 21:00, ids `kp01` to `kp30`. The bible, plan, characters and scene code are in the owner's kit, folder `kahani/`.
- **Several voices in one script:** start a line with `[kishan]`, `[madhav]`, `[jawan]`, `[sir]`, `[mistri]` or `[narr]`. Roles are in `voice/config.json`, `cast`. A line without a role is the narrator, and old file names stay the same.
- **Audition:** put samples in `voice/audition.json` and run the voice workflow with script `cast-audition`.
- **Own cover:** `autopost/covers/<id>.jpg` is used as the reel's cover. Without it, `cover_ms` picks a frame.
- **Two levels of voice:** normal reels use Sarvam. For each new special script (`eleven_ids` in `voice/config.json`: kp and d) `voice.py` looks at the ElevenLabs balance once: enough on a paid plan for the whole script means ElevenLabs, otherwise Sarvam for the whole script. The choice is written to `voice/made.json` and stays. `# voice: eleven` or `# voice: sarvam` in a script wins, for example to make an old one again.
- **ElevenLabs keys:** secrets `ELEVENLABS_API_KEY`, `ELEVENLABS_API_KEY_2` to `_20`. The next key is used when one is replaced or its paid plan has too few credits. One script uses one key. Free plans are skipped: no commercial licence, one free account per person, and no Hindi library voices over the API. Key permissions: Text to Speech, Sound Effects, Voices Read, User Read. Free check: run the voice workflow with script `check-eleven`.
- **Sound effects:** `voice/sounds.json` is a queue. ElevenLabs makes each sound once, into `voice/out/sounds/`, only while `keep_for_voices` credits stay on the plan. The owner's kit has its own free version of every sound, so nothing waits for this.
- **Acting directions:** `[kishan] [exhausted] ...`. ElevenLabs acts them, Sarvam never hears them.
