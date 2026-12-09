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

## 10. Data so far (pulled 2026-12-09, state/analytics/)

| Reel | Views | Reach | Likes | Saves | Shares | Avg watch | 3-s skip |
|---|---|---|---|---|---|---|---|
| CD01 Chandigarh kyun bana | 1305 | 1083 | 17 | 3 | 3 | 19.4 s | 49.9% |
| AE01 Load path | 718 | 607 | 12 | 5 | 1 | 5.6 s | 70.6% |
| Q01 Architect jaisa socho | 318 | 250 | 3 | 1 | 0 | 8.7 s | 72.0% |

What it says (3 reels only, re-check after 2 weeks):
- Story + stakes hook wins: "1947. Lahore Pakistan chala gaya. Ab kya?" held half the viewers. Generic question hooks ("Building khadi kaise rehti hai?") and title-card starts lose ~70% in 3 s. Every new hook needs a year/number/place, a failure, or a surprise.
- Target: 3-s skip rate under 50%, avg watch over 40% of length, shares >= 1 per 300 reach.
- Zero comments on all three: the pinned first-comment question is now mandatory.
- Followers flat (+6/-6 in a week): each reel must end with a reason to follow the series ("kal: <next topic>").
- Metricool best-time for this account peaks 17:00-19:00 IST; 09:00 is the weakest slot. New series or extra reels go to 18:00-18:30 first.
