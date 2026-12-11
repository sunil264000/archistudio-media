# GROWTH.md: Reach and follower strategy (since 2026-12-09)

Every worker, daily task and chat session follows this file together with MASTER.md and QUALITY.md.
Goal: more reach to non-followers, and more follows, saves, shares and subscribers.

## 1. What the algorithms reward (2025-26)

| Platform | Signal | What we do about it |
|---|---|---|
| Instagram | Watch time, first 3 s hold | Hook in frame 1, never a logo or title card first |
| Instagram | Sends per reach (strongest for non-followers) | A "SEND" line in every caption, written for that series' audience |
| Instagram | Saves, likes per reach | A "SAVE" line that names when it will be useful (site, jury, trip) |
| Instagram | Comments | A pinned first comment that asks a question people can answer in 1-3 words |
| YouTube Shorts | Viewed vs swiped away | Same frame-1 hook; title starts with the topic keyword |
| YouTube Shorts | Avg % viewed, loops | Keep quiz ~55 s, dd ~17 s; the end leads back into the start |

## 2. Hook rules per series

| Series | Frame 1 | Formula |
|---|---|---|
| q (Archi Quiz) | Big hook text, title chip, diagram | Challenge: "Sirf 10% log 6/6..." or failure stake: "Seedhi galat bani to..." |
| dd (Detail Decoded) | Finished 3D detail + hook (cold open), rewind, then build | Problem the viewer has seen: "Deewar neeche se geeli kyun?" |
| cd (Chandigarh Decoded) | Satellite/landmark + curiosity line | Hidden fact: "Sector 13 kahan gaya?" |
| ae (Architecture Explained) | Failure or myth | "Balcony mein steel neeche daala... crack aa gaya" |
| db (Drawing Basics) | Student pain | "Plan ek photo nahi, ek cut hai" |

Hooks are 4-9 words on screen, readable in 1 second, no hashtags or handle in frame 1.

## 3. Caption v2 (tools/caption_v2.py does this automatically)

Order: hook line, series + episode, body, 💬 question, ⏪/📌 series links, 📤 SEND line, 💾 SAVE line, Follow, sources/disclosure, then exactly 5 hashtags.
`firstCommentText` is always filled: one easy question about the viewer's own home, city or sheet.

## 4. Editing standard

- Quiz v2: hook-first intro (1.7 s), 5 s per question, outro "FOLLOW + dost ko SEND karo" (~56 s total).
- dd: cold open 1.4 s on the finished detail with push-in, 0.5 s rewind, then layer-by-layer build, leader-line labels, music + SFX, loudnorm -14 LUFS.
- Covers: hook text large, readable at grid size.
- Accuracy first: every number has a source in pipeline/research/ and in the caption.

## 5. Posting slots (IST)

09:00 cd · 12:00 dd · 14:00 q · 17:00 db · 20:00 ae. One reel per series per slot; do not stack two in one slot.

## 6. Re-edits of scheduled posts

When a format improves, re-edit posts still PENDING in Metricool (more than 60 min before their time):
1. Re-render, commit, push; use raw.githubusercontent URLs pinned to the commit sha.
2. `updateScheduledPost` with id + uuid + full info (it returns a NEW id).
3. `python3 tools/record.py <id> "<date time>" <new post id> <static media url>`.

Pending re-edits (2026-12-09): quizzes q05-q39 with quiz v2 (renderer: /home/claude/rr.sh pattern), q40-q69 the same; dd07-dd09 need the cold open (re-render with tools/dd, then recompose).

## 7. Trial Reels and testing

When the user turns on Trial Reels in Instagram, post 2 hook variants of the best quiz/dd as trials; keep the winner. Check analytics (tools/analytics) every 3 days: hold rate, shares, saves per series. Double what wins.

## 8. Comment automation (when a connector exists)

Suggested: Windsor.ai for Social Media (reads and replies to IG/YT comments). Rules once connected:
- Reply within the same run to every new comment on the last 7 days of posts, in Hinglish, 1-2 lines, friendly, factual.
- Quiz score comments: congratulate + point to the next quiz. Questions: answer with a source, or say "agle episode mein".
- Never argue, never reply to spam or abuse (hide if allowed), never promise anything paid, never DM first.
- Log replies to state/replies.json.

## 9. Profile checklist (manual, for the user)

- Bio: "Architecture, simple Hinglish mein | Roz quiz + construction details | B.Arch @ CCA"
- 3 pinned reels: Archi Quiz Ep 01, Chandigarh Decoded Ep 01, Detail Decoded Ep 01.
- Highlights: Quiz, Chandigarh, Details, Drawing.
- YouTube: one playlist per series; channel trailer = best quiz.

## 10. Data so far (pulled 2026-12-10 17:55 IST, state/analytics/2026-12-10.json; Dec 10+ posts not yet in metrics)

| Reel | Views | Reach | Saves | Shares | Avg watch | 3-s skip |
|---|---|---|---|---|---|---|
| CD01 Chandigarh kyun bana | 1428 | 1180 | 3 | 5 | 19.2 s | 49.2% |
| CD02 Pehla plan kiska tha | 1207 | 1066 | 0 | 3 | 11.9 s | **40.4%** |
| AE01 Load path | 1204 | 1034 | 15 | 9 | 5.9 s | 70.8% |
| AE02 Beam gehra kyun | 856 | 702 | **16** | **8** | 8.3 s | 57.0% |
| Q01 Architect jaisa socho | 352 | 278 | 2 | 0 | 8.5 s | 72.5% |
| Q02 Sirf 10% log 6/6 | 224 | 180 | 0 | 0 | 4.2 s | 81.4% |

Series averages (for the 48-h swing check, vs01 from Dec 12 21:00): views ~880, skip ~62%, shares ~4/reel, saves ~6/reel. A swing "wins 3x" at ~2,600 views or ~12 shares.
Update 2026-12-10 (6 reels): CD holds best (40-49% skip, story/"who really" hooks); AE gets the saves and sends (AE02: 1 share per 88 reach, 1 save per 44 reach: "why X" + diagram is saveable); quiz is weakest and the "Sirf 10% log" challenge hook did WORSE than Q01 (81% skip) -> keep quiz frozen, trials test hook_b shapes (stakes/surprise) before any quiz restart. Followers 2061 (+9/-6 Dec 2-8), YT 57 subs: nothing moves followers yet; vs01-vs04 (Dec 10-13) are the first general-public test.
Update 2026-12-11 17:50 IST (growth lane, 16 reels Dec 8-10, state/analytics/2026-12-11.json; Metricool had not ingested Dec 11 posts yet; Dec 10 reels are < 1 day old, so they are low on views):
| Reel | Views | Saves | Shares | 3-s skip |
|---|---|---|---|---|
| AE03 Cantilever steel | **2077** | 23 | 10 | 54.4% |
| AE02 Beam gehra kyun (2 days) | 1706 | **36** | **14** | 56.7% |
| CD02 Pehla plan | 1546 | 3 | 3 | **40.7%** |
| vs01 1000 L tanki (5 h) | 677 | 2 | 4 | 44.2% |
| CD03 Sheher = shareer | 341 | 0 | 0 | 48.6% |
| DB01 Floor plan | 343 | 2 | 0 | 59.3% |
| dd01 / p3d01 / b3001 / mf01 | 184-321 | 0-1 | 0-2 | 68-81% |
| q03 / q05b trial | 134-302 | 0-2 | 0 | 82-86% |
New averages (16 reels): views ~710, saves ~5.7, shares ~2.9, skip ~65%. The 48-h swing "3x win" bar is now ~2,100 views or ~9 shares.
- AE is the save+send engine: AE02/AE03 = 1 save per 40-80 reach and 1 share per 100-180 reach, 4-10x every other series. Shape that works: a failure the viewer can picture ("steel neeche daala... crack") + a "why" diagram. Copy this shape into vs and mf hooks (failure -> why -> fix).
- Hold (3-s skip) ranking: CD (41-49%) > vs01 (44%) > AE (54-57%) > DB (59%) > dd (68%) > b30/p3d (74-77%) > mf (81%) > quiz (82-86%). Music-only text-led openings (mf, quiz, b30) lose 3 of 4 viewers in 3 s: their frame 1 must show the striking picture (the cut, the crack, the building) with at most 6 words, not a title/text card.
- vs01 (first swing) had the best non-CD hold: the general-public stake hook ("1000 L = 1 TON") works; real 48-h check Dec 12 21:00.
- Quiz trial q05b (hook_b) 85.7% skip: hook_b shapes so far do not rescue quiz; keep quiz FROZEN (pace.py unchanged). No pace.py change today: AE/CD/DB are voiced and ElevenLabs has 885 chars until Jan 8, so the lever this week is hooks/frame 1 in music-only series, not more volume.

What it says (3 reels only, re-check after 2 weeks):
- Story + stakes hook wins: "1947. Lahore Pakistan chala gaya. Ab kya?" held half the viewers. Generic question hooks ("Building khadi kaise rehti hai?") and title-card starts lose ~70% in 3 s. Every new hook needs a year/number/place, a failure, or a surprise.
- Target: 3-s skip rate under 50%, avg watch over 40% of length, shares >= 1 per 300 reach.
- Zero comments on all three: the pinned first-comment question is now mandatory.
- Followers flat (+6/-6 in a week): each reel must end with a reason to follow the series ("kal: <next topic>").
- Metricool best-time for this account peaks 17:00-19:00 IST; 09:00 is the weakest slot. New series or extra reels go to 18:00-18:30 first.

## 11. Level-up plan (2026-12-09)

### Instagram: Trial Reels engine (Metricool supports instagramData.type = "TRIAL_REEL"; account has 2000+ followers, so it qualifies)
- Every quiz gets two hooks in bank.json: `hook` (main post) and `hook_b` (trial). Render B with `QHOOK=b python3 quiz2.py bank.json <ep>` (output out2/epNNb), file v/qNNb.mp4.
- Schedule B as an Instagram-only TRIAL_REEL at 18:30 IST, 1-2 days BEFORE the main post. Providers: instagram only.
- 48-72 h later compare B's 3-s skip rate and shares with earlier main posts (Metricool reels metrics IGRE23/28/30/21). The winning hook style goes into the next 5 quizzes. Log in state/trials.json.
- Trial reels also re-use winners: any reel with skip < 50% gets a re-cut (new hook, same body) as a trial a week later.

### Hooks (from the data)
Allowed shapes: stakes ("galti = lakhon barbaad"), number/size ("Plot 100 m²..."), story/time ("1947..."), surprise/myth, direct challenge ("6/6 laoge?"). Banned: plain topic questions ("X kaise kaam karta hai?") and title-card starts.

### YouTube: route to earning
- YPP today: 1,000 subs + 4,000 long-form watch hours (12 months) or 10M Shorts views (90 days). From 1 Feb 2027 new applicants need 8,000 hours or 20M Shorts views. Shorts watch hours never count toward the hours route.
- Earlier tier (fan funding / shopping): 500 subs + 3 uploads (90 days) + 3,000 hours or 3M Shorts views.
- Plan: Shorts bring subscribers; long-form brings watch hours and better pay. From each finished series make one 8-15 min long video ("Chandigarh Decoded: full story", "Detail Decoded: house from neev to chhat", quiz compilations with explanations). Shorts end card / pinned comment link the long video ("full video channel pe").
- YouTube titles: keyword first, Hinglish, <= 60 chars; one playlist per series.

### Earning beyond ads (start now, no threshold)
- Own digital products: B.Arch notes / sheet templates / NATA quiz packs on a simple site (Sunil builds sites); link in bio.
- Brand collabs once reach is steady (software, drafting tools, material brands): media kit from Metricool numbers.

### Weekly targets (review every Monday)
| Week | IG reach/week | 3-s skip | Shares/reel | YT subs |
|---|---|---|---|---|
| Now | ~2,000 | 50-72% | 0-3 | 57 |
| +4 weeks | 20,000 | < 50% | 5+ | 300 |
| +12 weeks | 100,000 | < 40% | 15+ | 1,000 |

## 12. Pacing (Sunil, 2026-12-09): all series move together
Quizzes ran 72 days ahead (to 19 Feb) while Drawing Basics had 9 days and Chandigarh Decoded was behind its potential. From now:
- Run `python3 tools/pace.py` at the start of every run and make reels in its WORK ORDER. FROZEN series get no new reels (re-edits are fine).
- Chandigarh Decoded is ALWAYS in the work order while ideas remain: it is the best performer (1305 views, 50% skip vs 70%+ for others) and Sunil asked for it. Aim: at least 1 CD reel per run.
- Target runway: every series about 21 days ahead, posting daily in its own slot. Archi Quiz stays frozen until the others reach about 3 weeks.
- Voice budget (ElevenLabs, keep 1500 spare): split remaining characters roughly CD 45%, DB 30%, AE 25% until the monthly reset. Music-only formats (dd) fill gaps when voice runs low.

## 13. Earning plan (Sunil, 2026-12-09: "1-2 hafte mein thode paise chalu ho jayein")
Honest timeline: YouTube Partner Program needs 1,000 subs + 4,000 long-form hours or 10M Shorts views in 90 days (from 1 Feb 2027 for new applicants: 8,000 h or 20M). At 57 subs this is months away, not 1-2 weeks. Money in 1-2 weeks comes from our OWN product:
- Product: The Arch Studio Starter Bundle (AutoCAD course, 1/2/3 BHK sets, blocks, template, planning guide), store https://the-arch-studio.vercel.app, free sample PDF as lead magnet. Bundle files are NOT in this repo.
- Captions: caption_v2 adds a soft "📐 ... link in bio" line on q, db, dd, ae, p3d (never on cd, where SEND matters most). The quality lane applies it when it re-edits posts.
- Promo reels (growth lane): 2 per week at 13:00, music-only, showing real bundle sheets (watermarked previews from store/img), hook like "3BHK ka poora working drawing set, 1:50, DXF mein". Max 2/week so the feed stays educational.
- First comment on student-series reels can say "Free AutoCAD sample: link in bio".
- Later (needs reach): brand collabs (CAD/drafting/material brands) with a media kit from Metricool numbers; YouTube memberships/Super Thanks after the 500-sub tier.

## 14. Viral swings (Sunil, 2026-12-09: "logon ka channel 3-6 videos mein monetize ho jaata hai")
It does happen: one Short that reaches millions of non-followers can bring 1,000+ subs and most of the 10M-views-in-90-days in weeks. It cannot be planned or promised, but the odds go up with more, broader, sharper attempts. So, besides the student series, make ONE "viral swing" per day (id vsNN, 21:00 IST, Instagram + YouTube Short), built for the general Indian public, not only B.Arch students:
- Topic test: would a non-architect stop, feel something (surprise / fear of loss / pride / "mere ghar mein bhi?"), and SEND it to family? Examples: "Ghar banwa rahe ho? Ye 1 galti 5 saal mein deewar phaad degi" (DPC/curing), "Chandigarh mein Sector 13 kyun nahi hai", "Is building ka ek bhi pillar zameen ko nahi chhoota", "AC ke bina 6 degree thanda: Jaisalmer ka jaali trick", "Builder ye 3 cheezein kabhi nahi batayega", famous Indian building myths.
- Format: 0.0 s hook with a number or stake + a striking visual (3D cut, satellite zoom, before/after), payoff by 3 s, one idea only, 12-25 s, loop the ending into the start, on-screen text big enough for mute viewing, music + SFX (voice only if credits allow).
- Facts must still be sourced in pipeline/research/vsNN.md; no fake claims, no fear-mongering beyond what the source says, no vastu claims presented as science.
- Measure: after 48 h compare views, shares per reach and skip rate with the student series; double down on topics that beat the average 3x, drop those that don't. Log in GROWTH.md section 10.
- Owner: growth lane (one per day). If a swing goes viral, the growth lane immediately plans 3 follow-ups on the same topic ("part 2", deeper detail) and pins the best comment.

## 15. Scripting framework (Sunil's prompt, 2026-12-09)
Every reel and YouTube video now starts with a brief (SCRIPTING.md) built on AUDIENCE.md: audience problem in their own words, chosen angle, best of 5 text + 5 verbal hooks, HOOK -> VALUE -> SOLUTION -> CTA, a retention pass and one CTA matching the series goal. The growth lane keeps AUDIENCE.md real by logging phrases from comments/DMs, and compares brief choices (angle type, hook type) against the 48-h data in section 10.
