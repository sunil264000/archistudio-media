# EDITOR / MOTION DIRECTOR memo: "Plot to Plan" + Services reels style bible

What the ref (Mettle Spaces) does well: one calm iso model, one idea per beat, words appear as they are spoken, small mono labels with numbers, a slow drift, a night flip, and a colour payoff at the end. We keep that **grammar** and change the **look**: warmer "lime-plaster" paper, a terracotta accent (the ref uses periwinkle), a scale-bar progress (the ref uses dots), and serif-italic keywords.

## 1. Palette (sRGB hex; convert to linear before setting `obj.color`)
| Role | Light (day) | Night |
|---|---|---|
| Background paper | `#F1ECE3` + 3% grain | `#10151B` |
| Model top / left / right faces | `#FBF9F5` / `#E6E0D6` / `#D3CBBE` | `#262C34` / `#20252C` / `#1B2026` |
| Edges, ink, captions | `#2B2824` (edges at 70%) | `#C9CED6` (edges at 45%) |
| Secondary mono text | `#8C857A` | `#6E7682` |
| **Brand accent** (Vastu, active chapter, keywords) | **`#C8553D`** terracotta | `#E07A5F` |
| Warm window glow | n/a | `#F4B860` + 12 px blur |
| Layers (services) | Electrical `#F2B233` · Plumbing supply `#2F7DE1` · Drainage `#8C6A4F` · Structure `#B5523B` · HVAC `#3FB7B0` · Interior `#9DAF8A` (sage) + `#C9A27E` (wood) | same colours, +10% brightness |

## 2. Typography and layout (1080×1920 canvas; IG safe area is y 220–1500, x 72–960)
| Element | Font / size | Position |
|---|---|---|
| Caption | Inter Medium 60 px, tracking −2%, line height 1.1 | left x=72, baseline y=1330, max 2 lines × 24 chars |
| Keyword (1 per sentence) | Instrument Serif Italic 68 px, colour `#C8553D` | inline |
| Chapter label | JetBrains Mono 30 px CAPS, tracking +8%, e.g. `03 — VASTU ZONES` | y=1400 |
| Title block, top-left | Mono 26 px: `THE ARCH STUDIO` / `PLOT TO PLAN Nº07` | y=140 |
| Live readout, top-right | Mono 26 px label + Mono 44 px number, e.g. `BUILT-UP 1,184 SQ FT` that counts up | right-aligned x=1008, y=140 |
| Honesty tag | Mono 20 px `CONCEPT DESIGN · NOT A CLIENT PROJECT` | y=1560, 60% opacity |

**Captions:** words appear one at a time on VO word timestamps (whisper/TTS word timings). With no VO: 0.26 s per word, +0.35 s after a comma, +0.6 s at a full stop. Words build up into the sentence, and the whole sentence clears at its full stop (6-frame fade, no slide). Each word pops in over 4 frames: opacity 0→1 with a 6 px rise.

**Progress = architect's scale bar** (our signature): at y=1480, from x=72 to x=1008, split into 6 alternating segments like a drawing scale bar. Finished chapters fill in ink, the current chapter fills in terracotta in step with time, and the unfilled segments stay as outlines. Underneath, in mono 20 px: `0  5  10  15  20  25 FT`.

## 3. Camera
Orthographic, pitch 55° from vertical (`rot_x=55°`), yaw −135° (the ref uses a 2:1 dimetric look, so ours is subtly different). The model sits in the upper band (centre y≈760). Use `shift_y≈+0.12` so captions stay on clean paper. Movement is a **push of 6% scale per 10 s** plus a **yaw drift of ±4°**, eased in and out with sine. Never cut the camera inside a chapter. The one big move is iso → front elevation (pitch 55°→90°, yaw to the road side, 1.4 s, ease-in-out cubic).

## 4. Plot to Plan shot list (38 s, 30 fps)
| t (s) | Chapter | Picture | Caption (example) |
|---|---|---|---|
| 0–2.5 | hook | Finished night house, warm windows, then a snap cut to an empty plot | "30×40, east facing. **One** wrong room costs you light for 30 years." |
| 2.5–6 | 01 PLOT | Plot outline draws itself (0.8 s), dimension strings tick in, N-arrow spins in, road strip on the east | "First, the plot. 1,200 sq ft. Road on the **east**." |
| 6–11 | 02 VASTU | 3×3 Vastu grid draws outward from the centre in terracotta, zone tags pop NE→SE→SW→NW (4 frames apart): `NE POOJA/WATER` `SE KITCHEN` `SW MASTER` `C OPEN` | "Kitchen in the **south-east**, where morning sun dries it." |
| 11–17 | 03 WALLS | Plan linework turns into walls that rise 0→3 m, staggered by room (entry→living→kitchen→beds, 5 frames apart, ease-out cubic, no bounce). Shadows grow with them and the readout counts up | "2 bedrooms. **Zero** corridor." |
| 17–23 | 04 LIFE | Furniture drops in (12 cm fall, 6 frames). 5–7 people fade in at 1.7 m and walk slowly in 2 spots; a sun-path arc crosses the plan | "The living room gets **afternoon** shade." |
| 23–28 | 05 LIGHT | Sun direction sweeps 1.5 s → crossfade to night (12 f). Windows glow room by room, 3 frames apart | "At night the **courtyard** lights the house." |
| 28–33 | 06 FACE | Camera move to front elevation, then 4 styles at 0.6 s each with mono tag (`MODERN GLASS` `CONTEMPORARY` `CLASSICAL` `GLASS BOX`) | "Four faces. **One** plan." |
| 33–38 | end | Final colour iso → paper card: "Plan + DXF + PDF" / "DM **PLAN** on Instagram" / `@the.arch_studio_` + logo | The scale bar completes |

## 5. Services money reel (27 s), "What we draw for you"
The same house works as an X-ray: each layer peels up or lights up, and the rest of the model ghosts to 20%.
| t (s) | Label | Picture |
|---|---|---|
| 0–2 | hook | Night iso, all layers on at once: "Your house needs **8** drawings. Not 1." |
| 2–4.5 | 01 PLANNING | Plan lines draw on the slab with dimensions and a door/window schedule ticker |
| 4.5–7 | 02 INTERIOR | Sage/wood finishes wipe across the floors and furniture drops in |
| 7–9.5 | 03 ELEVATION | Camera move to the front facade, colour wipe |
| 9.5–12 | 04 STRUCTURE | Walls ghost; red-oxide columns and beams rise and footings push down. Tag: `LAYOUT ONLY · DESIGN STAMPED BY LICENSED ENGINEER` |
| 12–14.5 | 05 ELECTRICAL | Night; dashed conduits trace from the DB and amber points light one by one |
| 14.5–17 | 06 PLUMBING | Blue supply drops from the OHT and brown drainage runs to the IC chambers |
| 17–19.5 | 07 HVAC | Cyan airflow chevrons stream from the split units, `1.5 TR` tags |
| 19.5–23 | 08 WORKING SET | Exploded axonometric (layers spaced 0.8 m apart) collapses into one, then sheet thumbnails fan out with a counter `24 SHEETS · DWG + PDF` |
| 23–27 | CTA | Paper card checklist ticking all 8 + "Lump-sum per project. DM **PLAN**." No WhatsApp, no prices on screen |

## 6. Sound (no copyrighted music)
Make our own bed in Python/sox: an 84 bpm felt-piano-style sine pad in D major, −20 LUFS under VO. SFX are synthesised: a pencil-scratch (band-passed pink noise) on line draws, a 55 Hz thud (120 ms) per wall group, a soft glass "tink" per Vastu tag/light-up, and a low-pass sweep on the night flip. Add a tick at −32 dB on each caption word. Master to −14 LUFS. Optionally add IG-library audio at 5% in-app for reach.

## 7. Blender fixes (test_iso.png)
| Problem seen | Fix |
|---|---|
| Model cropped left/right | AUTO ortho_scale spans the **1920 height**, so 19 → only 10.7 m wide. Use `ortho_scale≈30` plus `shift_y` |
| Dark slate faces (`outdoor.sl`) | `light='FLAT'`. Bake the 3 face tones (top/left/right, §1) into a colour attribute by normal, `color_type='VERTEX'`, keep cavity 0.4. You get exact palette control |
| Washed colours | Values like `0.93` are linear. Convert hex with `(c/255)**2.2` |
| Seams and z-fighting moiré where walls overlap | Merge walls: shapely `unary_union` per height band (0–0.9 m sill band minus doors; 0.9–2.1 m minus all openings; 2.1–3.0 m full), extrude with bmesh, `remove_doubles` + `dissolve_limited` |
| No edge lines (Workbench has no Freestyle) | **Post edge pass**: render a 2nd frame with `light='MATCAP'` normal matcap + no AA, then numpy Sobel on normals + depth → 2 px ink lines, multiply over the beauty. About 0.3 s/frame. The alternative, GP Line Art, is slower |
| Glass | Object colour `#BFD6DA` alpha 0.35 (Workbench transparent pass; verify in 5.3) + 40 mm mullion boxes |
| People | Our own extruded 2D silhouettes (or CC0 Open Peeps), 20 mm plates facing the camera, `#BDB6AA`, 1.7 m |
| Render time | 38 s = 1,140 frames × 4 s = 76 min. Use `render_aa='8'`. Render holds as **one** still at 1.3× (1404×2496) and do the push in ffmpeg `zoompan`, so only animated beats get rendered. Target ≤450 frames ≈ 30 min/reel |

## TOP 3
1. Build the **merged-wall + baked-tone + Sobel-edge** pipeline first, because 80% of the premium feel comes from it.
2. Use the **scale-bar progress + serif-italic terracotta keyword** as the brand signature on every reel.
3. Reuse **one house file** across both series: Plot to Plan shows the design, Services peels its layers.

**Crazy idea:** a "Vastu compass" reel where the plot **rotates through all 4 facings live** and the plan re-arranges itself in 3 s, showing all 4 variants of one plot size in a single reel.
