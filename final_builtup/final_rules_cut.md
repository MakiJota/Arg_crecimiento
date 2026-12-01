# final_rules_cut.html: built / not built, recomputed between rules

On 2026-11-30 the rules engine changed to work only on built / not built. This note says what changed, what it fixes from [counter.md](counter.md), and what is still open.

The new viewer is `docs/visor/final_rules_cut.html`. `extension.html` is unchanged. The method page will be updated later. Exploratory: no number here is a project figure.

## The two points behind it

1. **"All I care about is built / not built."**

   The old engine carried thirteen classes from start to finish. Each class mixed two things: what the pixel is (built or open) and which rule touched it.

   The new engine keeps one state per pixel and stage: **built or not built**. On top of that sit three flags, each with a single job:

   | Flag | Meaning |
   |---|---|
   | city | the pixel is part of the city |
   | ring | edge ring from rule 1: open and never filled |
   | locked | rule 0 decided it: removed or added on Overture evidence, and no later rule changes it |

   The thirteen classes survive only as an explanation, in the third view.

2. **"After each step I should be able to recompute and transform."**

   Each rule now builds what it needs from the layer it receives:
   - the city;
   - its edge;
   - the tract densities and their percentiles;
   - the open patches and the gaps.

   Between rules, **the city is recomputed from built-up with the Angel rule of step 04**. A pixel is urban or suburban if at least 25 % is built within 1 km². Add the 100 m fringe and the enclosed open patches under 200 ha. The city is the patches of that extent that touch the perimeter.

   So a rule that removes built-up can shrink the city. That moves its edge and the densities for the next rule.

```mermaid
flowchart LR
  S["start<br/>built / not built<br/>(GISD30)"] -->|"city from built-up"| R0["rule 0<br/>removes · adds<br/>(locked)"]
  R0 -->|"city from built-up"| R1["rule 1<br/>marks the ring<br/>(open, never filled)"]
  R1 --> R2["rule 2<br/>adds: small patches,<br/>narrow gaps"]
  R2 -->|"city from built-up"| R3["rule 3<br/>removes: surplus<br/>in sparse tracts"]
  R3 -->|"city from built-up"| F["final<br/>built / not built<br/>+ city"]
```

Rule 1 does not change built-up unless its edge discount is on, so the city is not recomputed after it.

## In the viewer

**Show the layer after** (Start, Rule 0 … Rule 3), in three views:

| View | What it shows |
|---|---|
| **Built / not built** | built-up of the city, built-up outside it, not built inside the city; plus what *this* rule added (green) and removed (red) |
| **What the next rule sees** | the classes the next rule works on: built-up of the city, built-up outside, open land of the city, edge ring, locked pixels |
| **Which rule changed it** | the old explanatory classes (removed by water, road, no building…, filled, trimmed) |

- **Recompute the city after each rule** is a switch. Off, the city stays the one of step 11, which is the old behaviour on a binary layer.
- **The right panel has a table with one row per stage.** Columns: km² built in the city, built outside, open in the city, added, removed. It also shows how closely the recomputed starting city matches step 11's.
- **Clicking a pixel** shows its state at each stage, which rule changed it, and the geometry each rule saw: distance to the edge, patch size, gap, % built around.
- **Rule 3 is unchanged**, with its on/off switch.

## What it does in Salta

These come from the viewer's engine run outside the browser on Salta with its revised boundary, all settings at their defaults. City built-up, km²:

| | Fixed city (old, step 11) 1990 | 2020 | City recomputed 1990 | 2020 |
|---|---|---|---|---|
| Start | 39.7 | 189.2 | 39.2 | 186.5 |
| After rule 0 | 46.9 | 129.2 | 46.1 | 112.0 |
| After rule 2 | 49.6 | 131.5 | 49.5 | 114.1 |
| Final (urbanized) | 49.0 | 116.8 | 48.9 | 105.1 |
| Edge ring at the end | 16.1 | 88.2 | 15.0 | 26.7 |

What changes and why:

- **The recomputed starting city is close to step 11's.** In 2020 it holds 95.7 % of step 11's city, and 99.0 % of it falls inside step 11's. The gap comes from two approximations: a 1 km square stands in for the 1 km² circle, and the viewer works on a Web Mercator copy of the grid.
- **1990 barely moves.** Rule 0 removes little that year, so the city hardly changes shape.
- **2020 moves a lot.** Rule 0 removes about 116 km² of built-up, inside and outside the city. With the city recomputed, much of that land is no longer city: it was the built-up holding up the "≥ 25 % built in 1 km²" share. So:
  - the city's open land falls from 146 to 66 km²;
  - the edge ring at the end falls from 88 to 27 km²;
  - the densities rise, so every percentile cut shifts up.

  This is the behaviour the old engine hid: there, removed pixels stayed in the city as open land.
- **The fixed-city run matches step 23.** It ends at 116.8 km² against step 23's 117.1, so the engine was ported without changing the old logic.

## Against counter.md

| counter.md | Status in final_rules_cut |
|---|---|
| 1.1 correct built-up first, then run Angel on the corrected layer | **Done, after every rule.** The city is Angel's extent of the corrected layer at each stage. |
| 1.2 a removed pixel becomes open land; check the area accounting | **Partly.** A removed pixel is open land: city open if it stays in the recomputed city, outside if not. It goes through the ring, but it is **locked**: rule 2 cannot refill it, though it still counts in its patch's size. Accounting: built + open = city at every stage, in the table. |
| 1.3 Overture both corrects and validates | Not addressed; needs the accuracy sample (4.1). |
| 1.4 per-city, per-year percentiles | Not addressed. Recomputing the city makes it more visible, since densities now move between rules. |
| 1.5 rule 3 assumes all built-up is residential | Not addressed. |
| Rule 1: Angel's fringe is 100 m from built-up | **Partly by construction.** The recomputed city already contains Angel's 100 m fringe. Rule 1's ring (200 m inward from the city edge) is now only a "never fill here" mask. |
| Rule 2: "captured" should mean enclosed and under 200 ha | **Yes, by construction.** With the city recomputed, all its open land is either Angel fringe or captured open space (under 200 ha, enclosed). The large peri-urban open land falls out of the city instead of being labelled captured. |
| Point 9: ring around every non-city area | **Partly.** Enclosed holes under 200 ha are now city (captured), so the ring forms only around larger holes and the outer edge. |
| 4.2 years should nest | Not addressed; can be checked once the rule set is fixed. |

## Four changes from the review (2026-12-01)

Added to `final_rules_cut.html` as switches, **all on by default**. Turning one off gives back the behaviour described above.

| Switch | What it does | Answers |
|---|---|---|
| **Rule 1 is part of rule 2** | Rule 1 no longer runs as its own step. Rule 2 just does not fill open land within D m of the city edge. The recomputed city already contains Angel's 100 m fringe. | rule 1 vs Angel's fringe |
| **Rule 3 trims only pixels with no building today** | Factories, warehouses and universities in tracts with few dwellings are no longer trimmed. | 1.5 |
| **Before 2020, Overture only removes and dates airports** | In 1990–2010 there is no fill by today's buildings or public spaces. Removals and airport dating stay. | point 3 |
| **Density cuts fixed on 2022** | Each percentile becomes one density value, taken from the 2022 tracts of step 11's city (persons / km² urbanized). The same value is used in every year and every rule, so a tract does not change from dense to sparse because of the year. | 1.4 |

The fixed cuts apply to:
- rule 0's eligibility;
- rule 2's three cuts;
- rule 3's tract cut and its floor.

The footprint ratio of rule 3 (built-up ÷ footprint) is still a percentile of each year's own tracts.

**Salta, revised boundary, city recomputed**, from the viewer's engine run outside the browser. km² of city built-up:

| | 1990 | 2020 |
|---|---|---|
| Start (GISD30) | 39.2 | 186.5 |
| Final, the four switches off | 48.9 | 105.1 |
| Only "rule 1 inside rule 2" | 48.9 | 105.1 |
| Only "trim only without a building" | 49.5 | 110.6 |
| Only "Overture only removes before 2020" | 42.3 | 105.1 |
| Only "cuts fixed on 2022" | 53.0 | 105.6 |
| **Final, the four switches on** | **45.7** | **111.1** |

- **Merging rule 1 gives exactly the same result**, as it should: only where the edge zone is marked changes.
- **The building guard is what moves 2020.** Rule 3's trim falls from 22.0 to 9.0 km², because most of what it trimmed has a building today.
- **"Overture only removes before 2020" lowers 1990.** Rule 0's fill falls from 11.1 to 4.6 km², airports only.
- **The fixed cuts mainly change 1990.** The 2022 cut (3,789 persons / km² at percentile 25) is lower than 1990's own (5,396), so more 1990 tracts count as dense.

With the four on, city built-up goes from 45.7 to 111.1 km² between 1990 and 2020. Exploratory, not project figures.

The accuracy sample and the sensitivity analysis (counter.md 4.1 and 4.3) are left for the paper.

## Still to decide

1. **Locking.** Should rule 2 be allowed to refill pixels rule 0 removed? Today it cannot.
2. **Rule 1 as a setting of rule 2.** In a built / not built world it adds nothing and removes nothing (unless the discount is on). It could become "never fill within D m of the edge", which would leave three rules: remove, fill, trim.
3. **Do fills count against rule 3's dwelling cap?** Today they don't (counter.md point 7).
4. **Cost.** Recomputing the city adds about 15 s per year the first time (Salta, 11 million pixels). After that:
   - moving a rule 3 slider reruns only rule 3;
   - a rule 2 slider reruns rules 2 and 3;
   - and so on up the chain.

   Buenos Aires will be slower.
5. **Step 23 (R) has not changed yet.** It still runs the old engine and ignores `rc`. The settings file of the new viewer carries it, so step 23 can follow once the rule set is fixed.
