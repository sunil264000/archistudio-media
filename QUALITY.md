# QUALITY.md — the bar every new reel must clear (v4, from 2026-12-09)

> **2026-12-09, mandatory for every lane:** before rendering or voicing any new reel, write its brief `pipeline/briefs/<id>.md` exactly as **SCRIPTING.md** describes (audience from **AUDIENCE.md**, angle, 5 text + 5 verbal hooks, HOOK -> VALUE -> SOLUTION -> CTA, retention pass, one goal-matched CTA). No brief, no schedule.

Sunil's feedback (2026-12-09): "84 reels bani, par masterpiece / satisfaction wali reel nahi dikh rahi." From now on
**quality beats count**. A reel that fails this checklist is not scheduled; fix it or drop it. Count still matters:
keep producing every run, but never ship a weak reel to hit a number.

## 1. Research (before any script)
- Write `pipeline/research/<id>.md`: a fact table, one row per fact, each with its source URL.
- At least 3 sources, at least 1 primary (UNESCO, official/government site, the architect's foundation, a university
  or published book). Numbers (year, height, area, cost, counts) must match in 2 sources or be dropped.
- Add one "surprising" fact or a common myth to correct; that becomes the hook.
- Put the sources in the tracker `sources` column and in the YouTube description.

## 2. Script (voiced reels)
- 25-45 s. Hook in the first 2 s (question, number, or myth) that is ALSO visible on screen.
- One idea per reel, 4-6 beats: hook → context → mechanism / the "why" → proof (number, drawing) → payoff → question CTA.
- Easy Hinglish, one analogy from daily life, technical words explained once.
- Every beat names what is on screen (shot list in the spec), so voice and picture match.

## 3. Pictures (per voiced reel)
- **3D:** at least 3 different shots of a model checked against 2+ real photos: proportions from sourced dimensions,
  correct materials (exposed concrete, brick, stone, glass), sun from the right side, a human figure for scale,
  context (trees, ground, water, road). Prefer **moving shots**: keyframed camera dolly / orbit / crane, 3-5 s each,
  rendered as clips (540x960 or 720x1280 is fine, low samples + denoise), not only still plates with zoom.
- **Animated diagrams:** at least 2 per reel that build on screen (lines draw on, arrows for load / air / sun / water,
  dimension lines with real numbers, a section or plan cut). Diagrams carry the explanation; text stays in the overlay.
- **Real photos** of real buildings, when useful: only freely licensed (Wikimedia Commons CC0 / CC-BY / CC-BY-SA, or
  official press images that allow reuse). Check the license on the file page with WebFetch, credit
  "Photo: <author>, <license>, Wikimedia Commons" on screen and in the caption. Our cloud shell cannot reach image
  sites; fetch them into the ElevenLabs flow with `creative_attach_reference_file` (URL of the original file) and use
  them inside the sandbox compose. Never use random Google images, stock footage without a license, or AI pictures
  that pretend to be a real building.
- Layout rule (unchanged): words come only from the overlay; plate graphics in original y 860-1060 and 1345-1500.

## 4. Motion and edit
- A new visual every 2-4 s; matched cuts on the beat; gentle push-in / parallax on stills; no static frame > 4 s.
- Keyword highlight in subtitles; numbers animate (count up) when spoken.
- End card: next episode + @the.arch_studio_.

## 5. Audio design
- Voice cleaned (high-pass 80 Hz, light compression), music bed ducked under voice (sidechain, about -18 dB under).
- SFX: soft whoosh on cuts, tick/pop when a label or number appears, riser before the reveal, short sting on the end card.
- Final mix: -14 LUFS integrated, true peak <= -1 dBTP (measure with pyloudnorm in the sandbox). No clipping.

## 6. Quizzes
- Every question checked twice (calculation re-done in Python where there is a number).
- At least 3 of 6 questions with a diagram (add new diagram functions to `pipeline/q3/engine.py` when none fits:
  plan, section, column grid, ramp, window, lintel/chajja, tank, parking bay, sun path, wind, etc.).
- Correct answer position varies; explanation gives the reason or the number.

## 7. Broader idea span (new formats, cheap on voice credits)
Music-only or text-led formats with strong visuals, to grow volume without ElevenLabs characters:
- **Detail Decoded** (dd): one construction detail (DPC, lintel, expansion joint, parapet, sunshade, skirting) as an
  animated exploded 3D / section, labels pop in, 15-25 s, music + SFX.
- **Building in 30** (b30): one famous Indian/world building, 3D orbit + 5 on-screen facts with sources.
- **Plan to 3D** (p3d): a plan draws itself, walls extrude to 3D, camera walks in.
- **Myth vs Fact** (mf): 3 myths, each busted with a diagram.
Add these as tracker rows (`series` new name, id prefix as above) and slot them after the existing series.

## 8. QA gate before scheduling
0. Brief exists in pipeline/briefs/<id>.md (SCRIPTING.md) and the video follows it: chosen hook in frame 1, payoff on time, exactly one CTA matching the series goal (AUDIENCE.md).
1. Facts table complete, sources in caption.
2. Preview sheet + 3 full-res frames looked at with Read: no text overlap, no cut-off text, correct handle.
3. Duration 15-60 s; loudness measured; audio heard in the sheet's sync check (subtitles match words).
4. Only then schedule. Log what was checked in `state/runlog.md`.
