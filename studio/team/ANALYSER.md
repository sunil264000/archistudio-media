# ANALYSER memo: Plot to Plan (PP), numbers and decision rules

## 1. What the data actually says (Metricool pull, 9 Dec 14:10 IST)
| Reel | Length | Reach | 3-s skip | Avg watch (% of length) | Saves+shares per 1k reach | Comments |
|---|---|---|---|---|---|---|
| CD01 story hook | 61.8 s | 1083 | 49.9% | 19.4 s (31%) | 5.5 | 0 |
| AE01 question hook | 37.3 s | 607 | 70.6% | 5.6 s (15%) | 9.9 | 0 |
| Q01 quiz | 67.8 s | 250 | 72.0% | 8.7 s (13%) | 4.0 | 0 |

Honest reading:
- **n = 3**, one reel per series, read after only ~24-31 h. Series, hook, length and slot all differ, so we cannot say *which* factor won. "Story hooks win" is a good guess, not a proven fact.
- The skip gap (50% vs 71-72%) is big enough to be real for these reels. Saves and shares (0-5 each) are noise.
- Follows per reel: no data. Account net 0 (+6/-6). Comments: 0. DMs: not logged.
- Data bugs: the "posted" times are UTC (07:03 = 12:33 IST), and CD02, Q02 and AE02 have no stats yet. Fix both before comparing anything.

## 2. Rule for 1 or 2 PP reels a week (decide after 4 reels, each read at 72 h)
| Metric (median of 4 PP reels) | Go to 2/week | Stay at 1/week | Pause and redesign |
|---|---|---|---|
| 3-s skip | ≤ 50% | 50-62% | > 62% |
| Avg watch, % of length | ≥ 35% | 20-35% | < 20% |
| Saves+shares per 1k reach | ≥ 12 | 5-12 | < 5 |
| Qualified DMs (all 4 reels together) | ≥ 3 | 1-2 | 0 |

**Go to 2/week** if 3 of the 4 rows are in the green column AND one reel renders in under 1 day. **Pause** if 2 or more rows are in the red column.

## 3. A/B tests (one variable at a time; trial reels go to IG only at 18:30, 1-2 days before the main post)
| Reel | Main post (A) | Trial reel (B) | What we learn |
|---|---|---|---|
| PP1 | Number hook: "30x40 East: 3BHK + car parking, sab fit" | Problem hook: "30x40 mein 3BHK? Builder bolega 'nahi hoga'" | Hook type |
| PP2 | Winning hook style, Vastu angle | Same body, Vastu-first hook | Does Vastu pull in homeowners? |
| PP3 | 45 s cut | 30 s cut, same hook | Length |
| PP4 | CTA "DM PLAN3040" | CTA "plan PDF: link in bio" | Which CTA brings leads |

Read a test only when both versions have **≥ 500 reach**. Call a winner only if skip or watch % differs by **≥ 8 points**. Anything smaller counts as a tie.

## 4. KPI log (one row per reel; I suggest a new file, state/pp_kpi.csv)
| When | Log |
|---|---|
| Setup | id, plot, facing, style, hook type, length, slot, trial yes/no |
| 24 h | views, reach, % non-followers, 3-s skip, avg watch |
| 72 h (decision point) | all of the above + saves, shares, comments, follows (IG app insights), profile visits, link taps, DMs |
| 7 d | totals, YT Shorts views/subs, leads, quotes |

## 5. Lead tracking (handles kept private, never posted)
- Each reel gets its own DM keyword (PLAN3040E) so every lead traces back to one reel.
- leads.csv: date, source reel, keyword, lead type (homeowner / student / builder / other), plot, facing, floors, service asked, status (new, replied, quote sent, 30% paid, lost), quote in ₹, reason lost.
- Funnel targets: reply within 2 h. DMs per 1k reach ≥ 1. DM to quote ≥ 30%. Quote to advance ≥ 20%.

## 6. Red flags: change course if any of these happen
- 3-s skip above 65% on 3 of the first 4 reels.
- 0 homeowner DMs after 6 reels or 5k reach (only students asking for free files).
- Net follower loss for 2 weeks in a row while PP runs.
- Comments say "fake", "Vastu wrong" or "is this sanctioned?". Make the "concept design" label clearer before posting more.
- Rendering PP pushes other series' runway below 7 days.

## TOP 3
1. Fix the UTC time bug and start pp_kpi.csv + leads.csv **before** PP1 goes live.
2. Post 1 PP reel a week until 4 reels have 72-h data, then apply the table in section 2.
3. Give every reel its own DM keyword. Leads, not views, decide whether this series stays.

**Crazy idea:** end each reel with "Comment your plot size + facing". Make the most-requested plot next and say so on screen ("You asked: 25x50 North"). Comments then work as a free demand survey for the 36 plans, and every comment is a possible lead.
