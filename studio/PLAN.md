# The Arch Studio — Studio lane master plan (Leader synthesis, 2026-12-09)

## OWNER OVERRIDES (Sunil, 2026-12-09 21:38) — these beat anything below and in the team memos
- NO prices anywhere in reels, captions or services pages. "Price/details jaanne ke liye DM karo." Pricing is discussed only with clients in DM. (Store product prices for the bundle/files stay.)
- The owner's personal name must NEVER appear anywhere public (reels, captions, title blocks, store, PDFs). Brand only: "The Arch Studio".
- The studio HAS its own team of licensed structural engineers / partners: structure, electrical, plumbing, HVAC, full working sets can all be offered as studio services. Still never claim the personal title "Architect"/"Engineer" for anyone unnamed; say "our team" / "our licensed structural engineers".
- Faceless. All leads -> Instagram DM @the.arch_studio_.

Team memos (read them, they are the detailed spec): studio/team/STRATEGIST.md, BUSINESS.md, ANALYSER.md, EDITOR.md, ARCHITECT.md, CLIENT.md. Brief: studio/team/BRIEF.md.
Owner decisions (Sunil, 2026-12-09): faceless; 1-2 reels/week decided by analytics; ALL leads to Instagram DM @the.arch_studio_ (no WhatsApp in public);
plan must work without his real projects (he may share a few later -> anonymise, only "Sunil Kumar"); money reels showing services are wanted.

## Three series (all 19:00 IST, Instagram + YouTube Short)
| id | Series | Length | Goal | CTA |
|---|---|---|---|---|
| pp | Plot to Plan (36 concept plans, isometric story) | 35-45 s | saves + comments | "Comment your plot size + facing" / DM keyword per reel |
| es | Ek Plot, 4 Chehre (elevation swap of a pp house) | 12-16 s loop | shares + comments | "Comment 1-4" |
| gn | Ghar Ka Naksha (faceless services/money reels) | 20-30 s | DM leads | "Comment NAKSHA" |
First 8: pp01 30x40 E · es01 same house 4 styles · gn01 what a proper naksha must contain · pp02 20x30 N · gn02 5 things to send before ordering · pp03 40x60 W · es02 classical vs glass box · gn03 process 3 options -> final DXF+PDF.
Cadence: 1/week (Sun) until 4 pp reels have 72 h data, then ANALYSER rule (2/week Wed+Sun if 3 of 4 met: skip <=50%, avg watch >=35%, saves+shares >=12/1k reach, >=3 qualified DMs). gn max 1/week, first as TRIAL reel.
p3d: finish already-scheduled p3d reels; no new p3d ideas (pp supersedes it).

## Look (EDITOR.md is the bible)
Own identity, not a copy of the reference: paper #F1ECE3, night #10151B, terracotta accent #C8553D, service-layer colours (elec #F2B233, plumb #2F7DE1, drain #8C6A4F, struct #B5523B, HVAC #3FB7B0).
Inter captions word-by-word bottom-left, one keyword per sentence in Instrument Serif Italic terracotta, JetBrains Mono title block + live sq-ft counter, drawing scale-bar progress.
Chapters: HOOK · PLOT · VASTU (3x3 grid + score card "9/11 met, why") · WALLS · LIFE · LIGHT (night) · FACE (elevation) · CTA.
Money reels (CLIENT.md): isometric alone reads as "just animation" -> mix in PROOF: real DXF zoom/screen capture, plotted A3 sheet, checklist of what the set contains (columns, door/window sizes, stair details, Vastu, notes).
Render: Blender bpy (pip bpy works here). Prototype studio/iso_render_proto.py (Cycles+Freestyle ~50 s/frame, too slow for full motion) -> build per EDITOR.md: walls merged via shapely height bands (sill/openings/lintel), fixed face tones, edge pass, glass alpha, silhouettes; budget ~30 min render per reel.

## Plans (ARCHITECT.md is the spec)
9 plots (20x30, 20x40, 25x40, 25x50, 30x40, 30x50, 30x60, 40x60, 50x80 ft) x 4 facings = 36. Each plot has one real household problem; facing changes the design move.
Priority: structure/bye-laws/fire > light & ventilation > climate/function > Vastu; always show an honest Vastu score.
Per plan: ONE DXF (sheets PP-01..PP-08) + ONE PDF, watermark "CONCEPT – NOT FOR CONSTRUCTION OR SANCTION". Elevation style by facing (N glass box, E modern glass, W contemporary fins/jaali, S classical) + 4-style variants for es reels.
Engine upgrades first: Plot+setbacks+facing map, multi-level Building (G+1, frame structure), stair generator, column auto-placement (span <= 4.5 m), Vastu overlay + checker, light/vent/coverage checks, elevation kits, JSON/OBJ export for Blender.
Bundle engine lives OUTSIDE this public repo (/home/claude/bundle). Put the new engine in studio/engine/ (public is fine: it is code, not the paid files). Paid plan DXFs/PDFs never go in this repo; only watermarked previews.

## Business (BUSINESS.md) — prices are PROPOSALS until Sunil confirms; never show prices on screen before that
Packages: A Basic Naksha ~₹2,499/floor (3 options, 3 revision rounds) · B Naksha + 3D Elevation ~₹5,999 · C Complete Home Set ~₹14,999 (G+1 <=2400 sft; structure quoted separately via partner) · D Interior ₹25-40/sft.
Catalogue (36 concept plans): ₹149 PDF / ₹299 DXF+PDF / ₹799 all 4 facings / ₹1,999 all 36, credited toward a custom naksha.
Terms: 30% advance, milestones for C/D, watermarked preview before final, editable files after final payment, no free custom work.
Legal/honesty (non-negotiable): never "Architect"/"Engineer" titles — "design & drafting studio, by Sunil Kumar (B.Arch student)". Structure = indicative column layout + drafting of a licensed engineer's design; sanction drawings via CoA architect/licensed engineer partner. HVAC = "AC & duct point layout". Concept plans labelled "CONCEPT DESIGN · NOT A CLIENT PROJECT". No fake testimonials.

## Measurement (ANALYSER.md)
Own DM keyword per reel; log state/pp_kpi.csv (24h/72h/7d) and state/leads.csv (no IG handles). Fix: analytics "posted" times are UTC -> convert to IST.
Red flags: skip >65% on 3 of first 4; no homeowner DMs after 6 reels/5k reach; followers down 2 weeks; "fake / Vastu wrong / sanctioned?" comments.

## Team crazy ideas (backlog, in order)
1. Plot Matcher on the store: enter plot + facing -> matching concept plan + price + DM button (launch reel "36 plans in 10 seconds").
2. Comment-driven: "Comment your plot + facing" -> the most requested plot is made next and announced on screen.
3. One reel: the plot rotates through 4 facings and the plan rearranges live.
4. Plot Doctor: ₹499 animated redline review of a client's existing naksha (reel only with written permission).
5. Naksha zameen pe: full-size plan marked with lime powder on a real plot, filmed overhead (needs Sunil on site).
