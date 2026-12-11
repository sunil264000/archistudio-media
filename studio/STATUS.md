# Studio lane STATUS (progress log; newest first)

## Owner-set catalogue prices
(none yet: store shows "DM for price" until the owner writes prices here)

## Run 2026-12-11 ~21:40 IST (run 10)
DONE
- PLAN 6/36: studio/plans/pp_20x30_S.py = PP-20x30-S, young couple + toddler on a SOUTH road: guest bed GF front-left (SW), kitchen SE front-right with a south window + 1.2 m servery to the dining, S4 Grihakshat door -> 1.15 m foyer -> living + dining at the bright north rear, pooja NE, dog-leg stair rear-left (NW) entered under its upper flight, stacked toilets N-middle; FF master front-left, WFH study SE over the kitchen (walls on walls, no free columns in FF rooms), kids room + play NE, small lobby. 880 sft built-up, coverage 73%, FAR 1.47, all NBC/daylight/vent/stair MET. Vastu 8/11 honest (master centre in W cell, stair NW, centre column). Style classical.
- PLAN 7/36: studio/plans/pp_30x40_N.py = PP-30x40-N, retired couple, G only (G+1 ready), wheelchair: +150 plinth, 1:12 ramp from the N5 Soma gate, 1.4 m lobby linking every room, pooja NE in the north living, sump NE (tanker from road), porch + septic NW, accessible bath W with 2 sliding doors, kitchen + dining SE open to the lobby, master SW, guest bed E. 629 sft built-up, coverage 60%. All NBC checks MET. Vastu 10/11 (centre column). Style glass-box.
- Both DXFs audited (recover + audit 0 errors, 41 layers, watermark x16, title block x8, no owner name / prices); PDFs 9 pages; PP-02/03/05/07/08 + cover checked with Read.
- Drive: PP-20x30-S.pdf 1jSQx88PNIkdzM82D01lHpr3glCPcbQ2K, .dxf 1yaG-_H7-sAZ_WDIbSc0uD2KdS-aldemC; PP-30x40-N.pdf 1C2G7Ql3C9Uuz0UUpyPLqrjXFSl3JnG_P, .dxf 1RJViboveWo5uh6bR-1IsjXnozt_oyKwF. Previews studio/previews/PP-20x30-S_* and PP-30x40-N_*.
- pp04 (20x30 W hot-front buffer, 41.5 s, -14.1 LUFS): spec studio/reels/pp04.json, brief pipeline/briefs/pp04.md, v/pp04.mp4 + cover, preview studio/previews/pp04_frames.jpg (9 preview stills + 11 mp4 frames checked). SCHEDULED Sun 2027-01-17 19:00 IST IG REEL + YT Short, Metricool 464168788, DM "DHOOP", first comment filled; recorded.
- ENGINE reel_gn.py: services chapters take "layers" (elec / plumb / drain / hvac) so each service gets its own chapter; new HVAC layer (indoor unit per room, dashed copper/drain run to an outdoor unit on the nearest outer wall, tonnage chip ~1 TR per 130 sft; spec keys ac_rooms / ac_wall); legend adapts to 4 layers.
- gn04 X-ray "deewar ke andar kya hai" (26.4 s, -14.0 LUFS) on PP-30x40-E: structure, electrical, water, drainage, AC, all layers no clash -> CTA DM "XRAY". spec studio/reels/gn04.json, brief pipeline/briefs/gn04.md, v/gn04.mp4 + cover, preview studio/previews/gn04_frames.jpg (15 frames checked). SCHEDULED Wed 2027-01-06 19:00 IST IG TRIAL_REEL + YT Short, Metricool 464172959; recorded.
- Note: tried making free ends of 115 partitions column-free in core.columns() -> it changes published Vastu scores (PP-20x30-N 9->10) and leaves 5.9 m beam spans, so reverted; plans avoid free columns in FF rooms by stacking walls instead.

NEXT (in order)
1. pp01 measure: 24h Mon 2026-12-14 19:00, 72h Wed 12-16 19:00 -> state/pp_kpi.csv (+ gn01 trial 24h Thu 12-17 / 72h Sat 12-19); apply ANALYSER rule at each 72 h mark.
2. Queue now: pp01 12-13, gn01 T 12-16, es01 12-20, gn02 T 12-23, pp02 12-27, gn03 T 12-30, pp03 01-03, gn04 T 01-06, es02 01-10, pp04 01-17. Next: pp05 (20x30 S or 30x40 N) Sun 2027-01-24, gn05 trial Wed 2027-01-13 (e.g. "5 galtiyan jo naksha mein dikh jaati hain" redline proof, or interior/3D elevation service).
3. Plans 8..: 30x40 W (shaded west verandah), 30x40 S (verandah N rear garden, ramp front), then 40x60 E/N/S, then 20x40, 25x40, 25x50, 30x50, 30x60, 50x80 (12 plans -> store catalogue; 7 done).
4. Engine polish: FF balcony + jaali not in PP-07 / 3D JSON; PP-30x40-E sheet polish list (run 1) + re-upload; pp03 road label vs 40'-0" dim; septic label overlaps the car label on PP-02 (30x40 N).
5. setup: `pip install --break-system-packages OpenEXR` still needed every run (reel_post).
BLOCKERS
- none.

## Run 2026-12-11 ~17:40 IST (run 9)
DONE
- Run 8 (13:50 IST) had built plan 4 PP-20x30-E (Drive: PP-20x30-E.pdf 1aH4TNw4DlhKPEsFy84gAH1189U7Nxnsp, .dxf 1RxaaOvl5vlTtgUwt2qT-krxdtf6Gvgqb) + gn03 and scheduled gn03 (Metricool 463568137, Wed 2026-12-30 19:00 IST, IG TRIAL_REEL + YT Short, DM OPTIONS) but ended before recording -> now recorded (tracker row + record.py).
- ENGINE/RENDER: reel_es_blender.py ES_FIT=1 camera auto-fit (projects all site meshes except ground/road into camera space -> ortho_scale + shift so the house fills the band above the caption scrim; ES_BAND / ES_UP); car mesh rebuilt (gap between parked cars, wheels, shorter cabin, windshield; orientation from the long side). reel_es.py: spec keys "key"/"night"/"cam_env", new mode "vs" (2 styles: split hook -> style 1 -> style 2 -> style 2 night -> slider sweep -> vote, loops) via compose_vs.
- es02 classical vs glass box on PP-40x60-W (16 s, -14.2 LUFS): spec studio/reels/es02.json, brief pipeline/briefs/es02.md, v/es02.mp4 + cover, preview studio/previews/es02_frames.jpg (13 stills/frames checked; fixed label overlap + clipped CLASSICAL label + 2-line night caption).
- SCHEDULED es02 Sun 2027-01-10 19:00 IST IG REEL + YT Short (EDUCATION), Metricool 463836096, DM "FACADE", first comment filled; record.py + tracker row.
- PLAN 5/36: studio/plans/pp_20x30_W.py = PP-20x30-W, young couple + toddler on a HOT west road: stair (SW) + 900 FF jaali balcony as the west buffers, guest bed GF NW, entry passage from the W4 Pushpadanta door into living + dining at the cool east rear, kitchen SE with east window, pooja NE, stacked toilets east-middle, FF master (front, behind jaali) + kids NE + study SE. Stair mirrored so its foot faces the rear (mirror_stair helper in the plan file). 880 sft built-up, coverage 73%, FAR 1.47. All NBC/daylight/vent/stair checks MET. Vastu 9/11 honest (master not SW, centre column). Style contemporary.
- DXF audited (recover + audit 0 errors, watermark x32 texts, title block, 41 layers, no owner name / prices). PDF 9 pages; PP-02, PP-03, PP-07 + iso checked with Read.
- Drive: PP-20x30-W.pdf 1Hc7NJHlbNu47HSp5tA187GNPfEq8Wqm7, PP-20x30-W.dxf 1g9oiKk41meyGWbVfwwcP4oPlWamDCrH-. Previews studio/previews/PP-20x30-W_{PP-02,PP-03,iso}.jpg.

NEXT (in order)
1. pp01 measure: 24h Mon 2026-12-14 19:00, 72h Wed 12-16 19:00 -> state/pp_kpi.csv (+ gn01 trial 24h Thu 12-17 / 72h Sat 12-19); apply ANALYSER rule at each 72 h mark.
2. Next reels per cadence (Sundays only until 4 pp reels have 72 h data): queue is pp01 12-13, es01 12-20, pp02 12-27, pp03 01-03, es02 01-10 (+ gn trials 12-16, 12-23, 12-30). Next: pp04 = 20x30 W "hot west front" (Sun 2027-01-17) and gn04 trial (Wed 2027-01-06) e.g. X-ray services (electrical/plumbing/AC) money reel.
3. Plans 6..: 20x30 S, then 30x40 N/W/S, 40x60 E/N/S, then 20x40, 25x40, 25x50, 30x50, 30x60, 50x80 (12 plans -> store catalogue).
4. Engine polish: FF "open" balcony + jaali not drawn on PP-07 elevation / not in the 3D JSON (add balcony slab + jaali screen to sheets + reel_es_blender); PP-30x40-E sheet polish list (run 1) + re-upload (new file, then trash old); pp03 road label vs 40'-0" dim.
5. setup: `pip install --break-system-packages OpenEXR` still needed every run (reel_post).
BLOCKERS
- none.

## Run 2026-12-11 ~11:40 IST (run 7)
DONE
- gn02 (made in run 6, 03:52 IST, which ended before recording): verified 6 mp4 frames with Read; it WAS already scheduled (Metricool 463137236, Wed 2026-12-23 19:00 IST, IG TRIAL_REEL + YT Short, DM SHURU) -> now recorded (record.py + tracker row).
- ENGINE: sheets go to A1 @ 1:50 for big plots (D > 13 m or W > 11 m; notes column moves right of the plan, PP-05 shows GF + FF side by side, title block says A1); extras "car2" + "car_label" (2 cars) in sheets / reel_blender / reel_es_blender / iso_still; extras "label_pos" {room key: (x, y)} to place room names; iso_still ortho auto-fits the plot (ISO_ORTHO env override). PP-20x30-N + PP-30x40-E still build (A2).
- PLAN 3/36: studio/plans/pp_40x60_W.py = PP-40x60-W, doctor working from home + spouse + 2 children + elderly parents. Clinic block front-left (waiting NW with own road door + clinic gate, consult, clinic WC), doctor's lockable private door from the family foyer, family main door W4 Pushpadanta through the 2-car porch (SW), study/records, elders' bed GF with attached toilet, living+dining L with pooja NE, kitchen SE + utility/back door, dog-leg stair 1000 wide (S); FF master SW over the porch + dress + toilet, study/reading, beds 3+4 (N), family lounge -> east terrace; one north wet core (4 toilets stacked). 2290 sft built-up (GF 1247 / FF 1043), coverage 58.7%, FAR 0.95. All NBC/daylight/vent/stair checks MET. Vastu 10/11 honest (centre column from the 4.5 m span). FF walls aligned to GF walls (no free columns in FF rooms).
- DXF audited (ezdxf recover + audit 0 errors, watermark x16, title block x8, no owner name / prices). PDF 9 pages (cover with auto-fit iso still); PP-01/02/03/05/06/07/08 + cover checked with Read.
- Drive: PP-40x60-W.pdf 1J2AGPeekaiu50YQcKr7McHdN-Xw_VmB5, PP-40x60-W.dxf 1__iI0hKEWzcTvkXqLIzcFQ_RPvTEMd_L. Previews studio/previews/PP-40x60-W_{PP-02,PP-03,iso}.jpg.
- pp03 reel (42.0 s, -14.1 LUFS): spec studio/reels/pp03.json (REEL_ORTHO 55, REEL_TZ 1.0, ffoff 3000 for the 40x60 plot), brief pipeline/briefs/pp03.md, v/pp03.mp4 + cover, preview studio/previews/pp03_frames.jpg (12 mp4 frames + 13 preview stills checked).
- SCHEDULED pp03 Sun 2027-01-03 19:00 IST IG REEL + YT Short (EDUCATION), Metricool 463484003, DM "CLINIC", first comment filled; record.py + tracker row.
- Note: pip OpenEXR was missing again (reel_post needs it) -> add `pip install OpenEXR` to the setup step.

NEXT (in order)
1. pp01 measure: 24h Mon 2026-12-14 19:00, 72h Wed 12-16 19:00 -> state/pp_kpi.csv (+ gn01 trial 24h Thu 12-17 / 72h Sat 12-19); apply ANALYSER rule at each 72 h mark.
2. es02 classical vs glass box: reel_es_blender camera auto-fit for G+1 (use the 20x30 N or 40x60 W house); slot after pp03 = Sun 2027-01-10 19:00.
3. gn03 process (3 options -> revisions -> final DXF+PDF), TRIAL reel, Wed 2026-12-30 19:00.
4. Plans 4..: next in ARCHITECT.md order after 30x40 E / 20x30 N / 40x60 W (remaining facings of these plots, then 20x40, 25x40, 25x50, 30x50, 30x60, 50x80).
5. PP-30x40-E sheet polish list (run 1) + re-upload (new file, then trash the old one).
6. Polish: pp03 road label overlaps the 40'-0" dim label in PLOT; two cars render as stacked red blocks (separate them / smaller car mesh).
BLOCKERS
- none.

## Run 2026-12-10 ~21:00 IST (run 5)
DONE
- reel_blender.py is now multi-level: FF walls (cut at FFL+REEL_WALLTOP, own 6 strips), FF floors + FF slab with stair void, FF glass (opening sill/head are ABSOLUTE above plinth), FF furniture (furniture_ff, QUEEN = bed), FF people, GF stair steps (18R from extras.stair.treads), bikes; state keys ff / ffoff (exploded lift, mm) / ffwalls / fffurn / stair. Camera target z via REEL_TZ.
- reel_pp.py: optional "ff" spec + chapter "FIRST FLOOR" (timeline key "first floor"): FF walls rise on the GF, then the whole floor lifts to the exploded view (60 frames), ff_tags [x,y,z,label], life_z, cam_env {REEL_ORTHO, REEL_TZ} passed to Blender; generic facing-aware Vastu zone placement (works for N/E/W/S); G+1 elevation cards cropped/scaled to fit above the style list. reel_elev.py: card height covers all storeys. pp01 spec still compatible.
- pp02 (20x30 N G+1, 41.5 s, -14.1 LUFS): spec studio/reels/pp02.json (ortho 29, TZ 4.0, ffoff 2600), brief pipeline/briefs/pp02.md, v/pp02.mp4 + cover, preview studio/previews/pp02_frames.jpg; 20 frames checked with Read (preview stills + final mp4).
- SCHEDULED pp02 Sun 2026-12-27 19:00 IST IG REEL + YT Short (EDUCATION), Metricool 462682523, DM "PEHLAGHAR", first comment filled; record.py + tracker row done.

NEXT (in order)
1. pp01 measure: 24h Mon 2026-12-14 19:00, 72h Wed 12-16 19:00 -> state/pp_kpi.csv; gn01 trial 24h/72h (Thu 12-17 / Sat 12-19).
2. gn02 "5 things to send before ordering" (TRIAL reel, Wed 2026-12-23 19:00) with reel_gn proof pipeline (PP-20x30-N sheets at DPI=150 for zooms).
3. Plan 3: 40x60 W (ARCHITECT.md household) -> pp03 (next Sunday slot after Dec 27 = Sun 2027-01-03 19:00).
4. es reel camera auto-fit for G+1 (reel_es_blender) -> es02 classical vs glass box.
5. PP-30x40-E sheet polish list (run 1) + re-upload to Drive (new file, then trash old).
BLOCKERS
- none. (Note: pip OpenEXR is needed by reel_post.py; install it in setup if missing.)

## Run 2026-12-10 ~17:45 IST (run 4)
DONE
- ENGINE G+1 (multi-level): core.Building.upper = first-floor Building on the same plot (stack(), n_levels(), all_rooms()); checks() covers all floors ("FF ..." rows) + NBC stair check (riser <=190, tread >=250, width >=900); vastu() reads rooms of all floors; area_statement() per level + total built-up + FAR; coverage cap 75% for plots <= 100 m2 (else 65%); room kind "stair"; columns now only where MAJOR walls meet (ext, or internal >= 1500) or at free wall ends, so pooja niches / short partitions no longer get columns.
- sheets.py: draw_stair (treads, walking line + arrow, UP 18R / DN, mid-landing, safety gate, 1200 cut line); PP-03 = real FF working plan when upper exists; PP-04 stair head room (mumty) + OHT on it; PP-05 GF + FF furniture side by side (furniture_ff in meta) + per-floor area rows + FAR; PP-06 multi-storey sections (floor slabs with stairwell void, stair profile cut/beyond, mid landing, mumty + OHT, FF level marks), A-A and B-B side by side for G+1; PP-07 multi-storey elevations (floor bands, doors, compound wall + gate, glass-box 2-storey glass bay frame); PP-08 D/W schedule over all floors; x dim chain moved ABOVE the plot (no more dims on parking/sump in the front setback); bikes in draw_extras; stair/small lobby labels decluttered.
- JSON export: wall_bands of all levels at absolute z (+ level), floor_slabs (with stair void), roof_z, rooms/openings with level, furniture_ff. iso_still.py: G+1 = GF + FF cutaways side by side (CUT=1500), stair steps, bikes. reel_es_blender.py: roof at roof_z, works without ramp/vgate (entry steps, bikes) -> tested glass-box day+night on the 20x30 N house: renders a real 2-storey glass box (camera framing still tuned for 30x40: house sits top-left, needs auto-fit to the G+1 bounds).
- PLAN 2/36: studio/plans/pp_20x30_N.py = PP-20x30-N, young couple + toddler, tight budget, G+1 2BHK (GF bed 2 guest + FF master), living+dining+open kitchen one L (toddler in view of the hob), pooja NE beside the N5 door, internal dog-leg 18R x 175 x 900 in SW landing into a FF family lounge/play (future bed 2), stacked toilets (S), utility+drying over the kitchen, 2 bikes on the septic slab (NW), sump NE, OHT on the mumty (SW). 440 sft/floor, 880 sft built-up, 745 carpet, coverage 73%, FAR 1.47. All NBC/daylight/vent/stair checks MET. Vastu 9/11 honest: master on FF east-front (SW carries the stair); frame columns at the dining corners touch the centre.
- DXF audited (ezdxf recover + audit 0 errors, 8 sheets, watermark x16, title block x8, no owner name/prices). PDF 9 pages; PP-02/03/05/06/07/08 + cover + PP-01/PP-04 checked with Read.
- Drive (folder 1tNGDU8kPyU3nZLCN-sf1_S9YFMevR1Te): PP-20x30-N.pdf 1WnGX2OdwURQok0YnJFKjCqlY-tSF9k8g, PP-20x30-N.dxf 1T3Ob_FyvGZPnZpy9IVFCWEcsirty5Iox.
- Previews: studio/previews/PP-20x30-N_{PP-02,PP-03,iso}.jpg.
- PP-30x40-E rebuilds fine with the new engine (dims now above the plot, fewer columns: 20) - NOT re-uploaded yet (Drive update_file cannot replace content: upload as a new file "PP-30x40-E.pdf" and trash the old one only after the polish list is done).

NEXT (in order)
1. pp01 measure: 24h Mon 2026-12-14 19:00, 72h Wed 12-16 19:00 -> state/pp_kpi.csv; gn01 trial 24h/72h.
2. pp02 reel (20x30 N, Sun 2026-12-27 19:00 slot; brief pipeline/briefs/pp02.md): reel_blender.py needs levels -> build the GF story, then "lift" the FF (FF bands from JSON level 1 rise above the GF, stair connects), chapter STAIR (dog-leg walk line), Vastu 9/11 card; DM keyword e.g. "20x30". reel_es_blender: auto-fit camera ortho/shift to the building bounds (G+1 is taller).
3. gn02 "5 things to send before ordering" (TRIAL reel, Wed 2026-12-23 19:00) with the reel_gn proof pipeline (PP-20x30-N sheets at DPI=150 for zooms).
4. Plan 3: 40x60 W (clinic household, ARCHITECT.md) -> pp03.
5. PP-30x40-E sheet polish list (run 1) + re-upload.
BLOCKERS
- none.

## Run 2026-12-10 11:45 IST (run 3)
DONE
- es pipeline: studio/engine/reel_es_blender.py = FULL-HEIGHT 3D house from engine JSON (all wall bands + roof slab + parapet, glass + mullions + sills, free porch columns, compound wall + gates, lawn, trees, car, people, roof OHT + solar from extras) with 3D elevation KITS: modern-glass (450 overhang, lintel fins, wood HPL strips), contemporary (brick skin piers + brick parapet, vertical fins 230 c/c, jaali at entry porch), classical (stepped cornice, chajjas + window surrounds, round pillars w/ base+capital, balusters, string band), glass-box (projecting white frame + wood lining, full-height curtain glass, glass rail, boxed side windows); + night version. ~2.5 s per style (Workbench AA16). studio/engine/reel_es.py = 15 s loop composer (night snap hook, wipe + terracotta scan line between styles, big serif numeral + kit line, 4-segment scale bar, 2x2 vote grid, own music -14 LUFS).
- es01 (15 s, -14.2 LUFS): spec studio/reels/es01.json, brief pipeline/briefs/es01.md, v/es01.mp4 + cover, preview studio/previews/es01_frames.jpg. SCHEDULED Sun 2026-12-20 19:00 IST IG REEL + YT Short, Metricool 461933570, comment 1-4 + DM "CHEHRE".
- gn pipeline: studio/engine/reel_gn.py = proof-first money reel: real sheet zooms (sheet PNGs at DPI=150: `DPI=150 python3 studio/engine/build_plan.py <plan> /tmp/gn01_sheets`), X-ray structure (columns rise via cam.json affine, beams <=4.6 m, dashed footings, tag "designed & stamped by our licensed structural engineers"), X-ray services at night (DB -> room points amber dashed, OHT -> wet rooms blue, drainage to septic brown), counter "n/6 LAYERS", CTA sheet thumbnails + checklist + "Price + details: DM NAKSHA on Instagram".
- gn01 (25.8 s, -14.0 LUFS): spec studio/reels/gn01.json, brief pipeline/briefs/gn01.md, v/gn01.mp4 + cover, preview studio/previews/gn01_frames.jpg. SCHEDULED Wed 2026-12-16 19:00 IST as Instagram TRIAL_REEL (non-followers, not on feed) + YT Short, Metricool 461936802. Decision: trial reels do not count against the Sunday-only feed cadence (PLAN: gn max 1/week, first as TRIAL).
- 13 frames checked with Read across es01/gn01. Tracker rows + record.py done.

NEXT (in order)
1. pp01 measure: 24h (Mon 2026-12-14 19:00), 72h (Wed 12-16 19:00) into state/pp_kpi.csv; gn01 trial 24h/72h too.
2. Engine multi-level G+1 (FF rooms + internal dog-leg stair placement, FF wall bands in JSON, reel_es_blender reading levels) -> plan 2: 20x30 N (pp02, next Sunday slot Sun 2026-12-27 19:00) and gn02 "5 things to send before ordering" (trial, Wed 2026-12-23).
3. Sheet polish for PP-30x40-E (run 1 list) then re-upload to Drive (update_file).
4. Reel polish: es scrim band edge visible on gn services frame; es could add a front-elevation camera move (pitch 90) as a 5th beat.
BLOCKERS
- none.

## Run 2026-12-10 07:45 IST (run 2)
DONE
- RENDER pipeline (public code, studio/engine/):
  - reel_blender.py: bpy 5.3 Workbench, walls merged per height band via shapely constrained triangulation (no seams), cutaway at 2.1 m (REEL_WALLTOP) so rooms read, 6 front->back wall strips for a wave rise, baked face tones (day/night palettes from EDITOR.md), glass (lit = #F4B860 at night), furniture (sage/wood), people silhouettes, car accent, ramp; renders STATES to multilayer EXR (Combined + Depth) ~1.3 s/frame at 1242x2208; writes cam.json (world mm -> pixel affine) for exact 2D overlays. Blender 5 note: set image_settings.media_type='MULTI_LAYER_IMAGE' before file_format='OPEN_EXR_MULTILAYER'.
  - reel_post.py: OpenEXR read, sRGB, edge pass = depth Laplacian + colour Sobel -> 2 px ink lines.
  - reel_elev.py: 4 front-elevation cards from the engine's style kits (modern-glass, contemporary, classical, glass-box).
  - reel_pp.py <spec.json> <workdir> <out.mp4>: plates -> overlays (plot outline draw, dashed setbacks, dims, road, N arrow, 3x3 Vastu grid + ✓/✗ tags, wall/life tags), 2D push-in, HUD (title block, live readout, chapter label, scale-bar progress, honesty tag), caption scrim, word-by-word Inter captions with Instrument Serif Italic terracotta keyword, FACE chapter, end card; own synthesized music (84 bpm D major pad + plucks + kick) + SFX (scratch/thud/tink/drop/sweep/ticks) -> loud.py -14 LUFS. PREVIEW=t1,t2 env renders stills only. Whole pp reel builds in ~70 s.
  - fonts added: pipeline/fonts/InstrumentSerif-Italic.ttf, JetBrainsMono.ttf (OFL). JetBrains Mono lacks ✓/✗ -> DejaVu Sans Mono Bold for those chips.
- pp01 (30x40 E zero-step, 38 s, 1080x1920, -14.0 LUFS): spec studio/reels/pp01.json, brief pipeline/briefs/pp01.md, v/pp01.mp4 + v/pp01_cover.jpg, preview studio/previews/pp01_frames.jpg; 19 frames checked with Read.
- SCHEDULED pp01 Sun 2026-12-13 19:00 IST, Instagram REEL + YouTube Short (EDUCATION), Metricool 461787863, DM keyword ZEROSTEP, recorded (tools/record.py), tracker row, feed SER + S0 now have pp/es/gn. state/pp_kpi.csv created (empty; first 24h check Mon 2026-12-14 19:00).

NEXT (in order)
1. es01 (same house, 4 elevations, 12-16 s loop): reuse reel_elev cards + a 3D facade pass; also make elevation kits 3D in reel_blender (fins/cladding/cornice boxes) so FACE can be a camera move instead of flat cards. Schedule only on a Sunday slot per cadence (next free: Sun 2026-12-20 19:00) -> cadence is Sundays only, so es01/gn01 queue for Dec 20 / Dec 27 unless ANALYSER allows more.
2. gn01 "what a proper naksha must contain" (TRIAL_REEL first): X-ray house layers + DXF sheet zoom proof (render PP-30x40-E PNG sheets via build_plan DPI=150) + checklist; end "Price + details: DM 'NAKSHA' on Instagram".
3. Sheet polish for PP-30x40-E (list from run 1) then re-upload to Drive (update_file).
4. Engine multi-level G+1 (FF rooms + internal dog-leg stair) -> plan 2: 20x30 N (pp02).
5. pp01 measure: 24h/72h/7d into state/pp_kpi.csv (Metricool analytics, posted times UTC -> IST).
Reel polish ideas: day->night crossfade looks grey for 0.4 s (use a dip via night tone or wipe); end card is static 5.7 s (add subtle motion/loop back to hook); people silhouettes still mostly hidden by walls.
BLOCKERS
- none. tools/feed/live_update.py needs a live json arg (feed sync left to other lanes this run).

## Run 2026-12-10 02:05 IST (run 1)
DONE
- Engine v1 in studio/engine/ (public code, no paid files):
  - core.py: Plot (setbacks, facing->compass map, 3x3 zones, 32-pada front, pada names), Room (centreline rects, unions/cuts), Building (auto walls 230/115 from room edges via shapely, open edges, wall_solid height bands), indicative column grid (junctions + intermediates, span <= 4.5 m), stair generator (dog-leg/straight, 18R x 175), checks (coverage, setbacks, NBC room sizes, daylight 1/10, toilet vent), honest Vastu checker (11 rules -> score card), area statement.
  - draw.py: one Sheet primitive list -> DXF (ezdxf R2018, mm, layers per ARCHITECT.md incl. L-SETB, A-VAST(-TEXT), A-AREA, A-ROOF, A-PARK, A-RAMP, P-SUMP, P-SEPT, S-COLS/BEAM/FOOT, A-WMRK) AND PDF (matplotlib), so both match. Title block "The Arch Studio · Concept design", watermark "CONCEPT – NOT FOR CONSTRUCTION OR SANCTION" on every sheet.
  - sheets.py: PP-01 site+setbacks+Vastu overlay, PP-02 GF working plan, PP-03 FF / future-floor provision, PP-04 terrace, PP-05 furniture + area statement, PP-06 sections A-A/B-B, PP-07 front+side elevation (style kits: modern-glass, glass-box, contemporary, classical), PP-08 D/W schedule + notes + checks + Vastu card; PDF cover with Blender still; JSON export for Blender (wall height bands, slab, rooms, openings, columns, furniture, extras).
  - build_plan.py <plan.py> [/tmp/studio_out]; iso_still.py <json> <png> [night] (bpy Workbench, baked face tones, works headless ~5 s).
- Plan 1/36: studio/plans/pp_30x40_E.py = PP-30x40-E, retired couple, G only (G+1 ready), wheelchair-ready (+150 plinth, 1:12 ramp from E3 gate, 1000 doors, accessible bath with 2 sliding doors), 2BHK + pooja NE, car porch SE. 720 sft covered (60%), 621 sft built-up. All NBC/daylight checks MET. Vastu 9/11 honest: kitchen in N (SE is the covered car porch for wheelchair transfer); bath edge + 1 column touch the centre.
- DXF audited with ezdxf recover/audit: 0 errors; 8 sheets, watermark x16, title block x8. PDF 9 pages (cover + PP-01..08), pages checked with Read.
- Drive folder "The Arch Studio – Plot to Plan concept plans" = 1tNGDU8kPyU3nZLCN-sf1_S9YFMevR1Te: PP-30x40-E.pdf (11yEU4baQIDLB4RQjwHiRQOp6vmw5Cifa), PP-30x40-E.dxf (1FzBKyrjx6iKPm5c0QAEvGLoXQpNWsp_J).
- Previews (low-res, watermarked): studio/previews/PP-30x40-E_{PP-01,PP-02,iso}.jpg

NEXT (in order)
1. Sheet polish for PP-30x40-E then re-upload (update_file): room sub-text/tag collisions (OP1, living dims, porch store), dim chain inside plot -> move outside, ramp hatch reads like stairs (use slope arrow only), elevation needs ramp/compound wall + chajja on W6/W8, PP-05 table next to furniture plan.
2. RENDER pipeline per EDITOR.md on top of iso_still.py: merged walls per band (union already in JSON; fix band seam lines by merging bands into one mesh + remove_doubles/dissolve_limited), Sobel edge pass, glass, silhouettes, night palette, camera 55/-135 + shift_y, 1080x1920. Then reel pp01 (brief pipeline/briefs/pp01.md per SCRIPTING.md, chapters HOOK/PLOT/VASTU/WALLS/LIFE/LIGHT/FACE/CTA, scale-bar progress, word captions, own music -14 LUFS, DM keyword e.g. "ZEROSTEP").
3. Schedule pp01 Sun 2026-12-13? -> check Metricool for existing Sunday 19:00 slot first (other lanes post 18:00); else Sun 2026-12-20 19:00.
4. Plans 2..: 20x30 N (pp02 reel), 40x60 W (pp03), then the rest of ARCHITECT.md order. Engine needs multi-level (G+1 FF rooms + internal dog-leg stair placement) for 20x30 onward.
BLOCKERS
- none. (Drive upload by sha256 file reference needs the file in the scratchpad dir, not /tmp.)
