# Final built-up: the rules step by step

This folder is the working set for the final built-up layer. It walks through rules 0 to 3, one at a time, on Salta with the revised boundary (`salta_rev`).

The point is to check two things before fixing a rule set:
- that each rule does what we think;
- what it hands on to the next rule.

Exploratory. No number here is a project figure, and Overture Maps is a validation layer, not an approved project source. The numbers come from the CSVs in this folder, which the commands at the end regenerate.

**Viewer.** `docs/visor/extension.html`:
- locally: `python -m http.server 8811` inside `docs/visor`, then <http://127.0.0.1:8811/extension.html>;
- online: <https://makijota.github.io/Arg_crecimiento/visor/extension.html>.

The **"Show the layer after"** buttons in its Rules panel show the same five stages as the maps below.

---

## 1. What the engine works with

Everything happens on a grid of 30 m pixels covering the frame of step 11: the city of 2020 plus 3 km. Each pixel carries the data in the table below; nothing else enters the rules.

| Data | From | Varies by year? | Used by |
|---|---|---|---|
| **Start class** of the pixel: `1` built-up of the city, `2` open land of the city, `3` built-up outside the city, `0` rest | GISD30 → Angel classes (step 04) → "the city" = Angel patches touching the perimeter (step 11) | yes | all rules |
| **Tract** the pixel falls in | census tracts 1991 / 2001 / 2010 / 2022 (step 09), one census per year | yes | rules 0, 2, 3 |
| Tract **persons, dwellings, area** | census (step 09) | yes | densities (rules 0, 2, 3), dwelling cap (rule 3) |
| **Overture tags**: % of the pixel under buildings, distance to the nearest building, % road, % water, and the flags protected, airport, public space, services, farmland, plus ESA land cover | Overture Maps release 2026-11-18 (steps 20 and 21) | **no: it is today's map, used for every year** | rule 0, and the footprint mode of rule 3 |

Two quantities are computed **inside the engine**, again at each rule, on the layer the previous rule left:

- **Tract density** = persons ÷ km² of city pixels in the tract. A tract enters the percentile universe only if at least 10 % of its area is city. Every threshold of the form "tracts from percentile X" uses this distribution of the city's own tracts. So the same rule means the same thing in Salta and in La Plata: there is no density typed in by hand.
- **Geometry**:
  - distance from each pixel to the city edge;
  - % built-up within 150 m;
  - patches of open land (pixels touching by a side);
  - narrow gaps between built-up pixels (a closing with a disc).

```mermaid
flowchart LR
  G["GISD30<br/>built-up by decade"] --> A["Angel classes<br/>(step 04)"]
  A --> C["start class per pixel<br/>1 city built · 2 city open<br/>3 built outside · 0 rest<br/>(step 11)"]
  T["census tracts<br/>persons · dwellings · area<br/>(step 09)"] --> C
  O["Overture today<br/>buildings · roads · water<br/>airports · parks · farmland<br/>(steps 20-21)"] --> E
  C --> E["rules 0 → 1 → 2 → 3<br/>(viewer, or step 23 in R)"]
  E --> F["final class per pixel"]
  F --> R["reclassify:<br/>urbanized · fringe · captured open"]
```

## 2. The sequence

Each rule reads the layer the previous one left. Before it acts, it recomputes the parts of the geometry and the densities that depend on that layer.

**A pixel changes only once.** A pixel that rule 0 removes cannot be filled by rule 2. Rule 3 can only trim GISD30 built-up that is still standing.

```mermaid
flowchart TB
  L0["Layer 0 · GISD30<br/>rb built-up · ru built outside · oo open land of the city"]
  L0 --> R0{"Rule 0 · Overture<br/>reads: tract density on layer 0"}
  R0 -->|"built-up → ow / oc / on / od"| L1
  R0 -->|"open land or airport → of"| L1
  R0 -->|"the rest unchanged"| L1["Layer 1"]
  L1 --> R1{"Rule 1 · edge ring<br/>recomputes: edge distance,<br/>% built within 150 m"}
  R1 -->|"open land ≤ D m from the edge → rr"| L2
  R1 -->|"sparse built-up in the ring → re (off by default)"| L2
  R1 --> L2["Layer 2"]
  L2 --> R2{"Rule 2 · fill<br/>recomputes: tract densities,<br/>open patches, gaps"}
  R2 -->|"small patch or narrow gap in a dense tract → rf"| L3
  R2 -->|"every other open pixel → ro"| L3["Layer 3"]
  L3 --> R3{"Rule 3 · trim<br/>recomputes: % built within 150 m,<br/>tract densities"}
  R3 -->|"surplus built-up in sparse tracts → rx"| L4["Final layer"]
```

What each rule **changes** and what the next ones **see**:

| | Changes | Recomputed before acting | Hands on to the next rules |
|---|---|---|---|
| **Rule 0** | built-up → removed (`ow` `oc` `on` `od`); open land or airport → filled (`of`) | tract density on GISD30 | `of` pixels count as **city** and as **built-up**; removed pixels stop counting as built-up |
| **Rule 1** | open land near the edge → ring (`rr`); optionally sparse built-up near the edge → discounted (`re`) | distance to the edge; % built within 150 m | ring pixels leave the pool of open land that rule 2 can fill |
| **Rule 2** | remaining open land → filled (`rf`) or kept open (`ro`) | tract densities; patches of the remaining open land; gaps between built-up | `rf` pixels count as built-up, so they raise the % built around their neighbours |
| **Rule 3** | surplus GISD30 built-up in sparse tracts → trimmed (`rx`) | % built within 150 m; tract densities | — |

---

## 3. Rule 0 · Overture: remove what is not built, fill what is

**Idea.** GISD30 sees impervious surface: roofs, but also pavement, bare compacted soil and some fields. Overture says where the buildings, roads, water, airports and parks are today.

**Two directions:**
1. **Remove** GISD30 built-up that Overture says is not a building.
2. **Fill** open land that Overture says is urban.

**Reads.** The layer as GISD30 gives it, and the tract density computed on it.

```mermaid
flowchart TB
  P["built-up pixel<br/>(city rb or outside ru)"] --> W{"water ≥ 50 % of the pixel,<br/>or protected area?"}
  W -->|yes| OW["ow · removed"]
  W -->|no| EL{"eligible?<br/>outside the city,<br/>or tract density below percentile 50"}
  EL -->|no| K["kept"]
  EL -->|yes| CR{"OSM farmland, no building<br/>in the pixel or within 30 m?"}
  CR -->|yes| OC["oc · removed"]
  CR -->|no| RD{"≥ 30 % road and<br/>no building in the pixel?"}
  RD -->|yes| OD["od · road"]
  RD -->|no| NB{"nearest building<br/>more than 60 m away?"}
  NB -->|yes| ON["on · removed"]
  NB -->|no| K
```

```mermaid
flowchart TB
  Q["open pixel of the city (oo),<br/>or any pixel inside an airport"] --> AP{"inside an airport that is active that year?<br/>(it touches the city, or GISD30 sees ≥ 2 % of it built)"}
  AP -->|yes| OF["of · filled"]
  AP -->|no| PU{"public space today<br/>(park, plaza, pitch)?"}
  PU -->|yes| OF
  PU -->|no| BU{"≥ 30 % under buildings today,<br/>in a tract from percentile 25?"}
  BU -->|yes| OF
  BU -->|no| OO["stays open (oo)"]
```

Only open pixels of the city are filled, except airports: a whole active airport counts even if it lies outside the city.

**Defaults:**

| Setting | Value |
|---|---|
| Water | ≥ 50 % |
| Protected areas | on |
| Farmland | OSM farmland only |
| Road | ≥ 30 % |
| No building within | 60 m |
| Eligible tracts (removals other than water) | below percentile 50 |
| Airports | on, from the year they touch the city or have ≥ 2 % built |
| Public spaces | on |
| Fill by buildings | ≥ 30 % of the pixel, tracts from rule 2's percentile 25 |

**Salta, revised boundary.** km² that rule 0 moves (`cambios_salta_rev.csv`):

| From → to | 1990 | 2020 |
|---|---|---|
| city built-up → removed, no building within 60 m | 0.55 | **39.97** |
| city built-up → road | 3.13 | **23.41** |
| city built-up → farmland | 0.06 | 5.22 |
| city built-up → water or protected | 0.13 | 1.26 |
| built outside the city → removed (all reasons) | 13.13 | 47.76 |
| city open land → filled | 6.54 | 4.88 |
| outside the city → filled (airport land) | 4.52 | 4.08 |

The 2020 city built-up falls from 189.2 to 119.4 km² at this step alone. Rule 0 is by far the strongest rule in Salta.

The southern edge shows why. GISD30 2020 marks whole fields and bare plots as impervious. Overture finds no buildings there and tags several of them as farmland:

![2020, south](img/etapas_salta_rev_2020_sur.png)

## 4. Rule 1 · edge ring: the fringe

**Idea.** Open land right next to the edge of the city is the fringe, Angel's "urbanized open space". It is kept as open fringe and never filled.

**Reads.** Layer 1. It recomputes the distance from every pixel to the nearest non-city pixel, where the city is GISD30's city plus the pixels rule 0 filled. It also recomputes the % built within 150 m.

```mermaid
flowchart TB
  P["city pixel<br/>(after rule 0)"] --> D{"≤ D m from the edge<br/>(default 200 m)?"}
  D -->|no| N["unchanged"]
  D -->|yes| T{"what is it?"}
  T -->|"open land (oo)"| RR["rr · edge ring (fringe)"]
  T -->|"built-up (rb)"| E{"% built within 150 m < E?<br/>(E off by default)"}
  E -->|yes| RE["re · discounted"]
  E -->|no| N
```

"The edge" means any border between city and non-city. That includes the border around non-city holes inside the city: in the centre map, a ring forms around the large white area on the right of the window.

**Salta, revised boundary.** Open land turned into ring: 14.75 km² in 1990 and **70.86 km²** in 2020, about half of the city's open land in 2020 (155.1 km²).

![2020, centre](img/etapas_salta_rev_2020_centro.png)

**What this hands on to rule 2.** The ring is taken out of the open land before rule 2 measures the patches. A patch that touches the edge is cut down to its interior remainder, so it looks smaller to rule 2:

```
before rule 1:   edge | o o o o o o o o o o | built-up      patch of 10 px = 0.9 ha
after rule 1:    edge | r r r r r r r o o o | built-up      rule 2 sees a patch of 3 px = 0.27 ha
                        └─ 200 m ring ─┘
```

A wider ring therefore makes more of the remaining patches small enough to be filled. The ring itself is never filled.

## 5. Rule 2 · fill: captured open land

**Idea.** Small open patches and narrow gaps inside dense parts of the city are urban land that GISD30 missed: plots between houses, small yards, streets with trees. Large patches, and patches in sparse tracts, are real open space and are kept as captured open space.

**Reads.** Layer 2. It recomputes:
- the tract densities and their percentiles;
- the open patches, which are the pixels still `oo` after the ring, joined by a side, leaving out pixels that are at least 50 % water;
- the narrow gaps: open pixels that a closing of the built-up layer (rb, ru, of) covers, with a disc of the chosen radius.

```mermaid
flowchart TB
  P["open pixel still oo<br/>(not ring)"] --> W{"≥ 50 % water?"}
  W -->|yes| RO["ro · kept open"]
  W -->|no| T{"density of its tract?"}
  T -->|"from percentile 75"| A["any patch size"]
  T -->|"from percentile 50"| B["patches ≤ 5 ha"]
  T -->|"from percentile 25"| C["patches ≤ 2 ha"]
  T -->|"below percentile 25"| Z["no fill"]
  A --> S{"its patch ≤ the limit,<br/>or a gap ≤ 60 m closes it?"}
  B --> S
  C --> S
  S -->|yes| RF["rf · filled"]
  S -->|no| RO
  Z --> RO
```

Gaps count only in tracts from percentile 25. Default gap: closing at 60 m.

**Salta, revised boundary.**

| | 1990 | 2020 |
|---|---|---|
| filled (`rf`) | 2.72 km² | 2.84 km² |
| kept open (`ro`) | 8.07 km² | **76.53 km²** |

In 2020 rule 2 fills very little. Most of the open land left after the ring lies in tracts below percentile 25, or in patches above the size limit. The south map shows it: large lilac areas in sparse peri-urban tracts.

## 6. Rule 3 · trim: built-up beyond what the tract can hold

**Idea.** In sparse tracts, GISD30 often sees more "built-up" than the dwellings there could occupy. Rule 3 trims the surplus, starting with the pixels that have the least built-up around them.

**Reads.** Layer 3. It recomputes the % built within 150 m, now including what rule 2 filled, and the tract densities. Candidates are only GISD30 built-up still standing: `rb`, plus `ru` when "the cap also trims built-up outside the city" is on.

```mermaid
flowchart TB
  R["tract"] --> T{"density below percentile 25?"}
  T -->|no| K["nothing trimmed"]
  T -->|yes| M{"mode"}
  M -->|"cap (default)"| CAP["keep at most<br/>dwellings × k pixels (k = 1 → 900 m² each)"]
  M -->|"floor"| FL["keep persons ÷ the density at percentile 10<br/>of built-up density"]
  M -->|"footprint"| FP["if built-up ÷ building footprint is above percentile 90:<br/>remove pixels with no building, up to the surplus"]
  CAP --> O["order the candidates by % built within 150 m;<br/>pixels with ≥ 80 % are never trimmed;<br/>trim from the lowest up"]
  FL --> O
  O --> RX["rx · trimmed"]
  FP --> RX
```

**Salta, revised boundary.**

| | 1990 | 2020 |
|---|---|---|
| trimmed, city built-up | 0.61 km² | 14.07 km² |
| trimmed, built outside the city | 2.29 km² | 8.69 km² |

## 7. Result and reclassification

| Stage | City built-up (`rb`) 1990 | 2020 |
|---|---|---|
| Start · GISD30 | 39.71 | 189.24 |
| After rule 0 | 35.84 | 119.39 |
| After rule 1 | 35.84 | 119.39 |
| After rule 2 | 35.84 | 119.39 |
| After rule 3 | 35.23 | 105.32 |

**Urbanized** = built-up kept in the city + filled by rule 0 + filled by rule 2:
- 1990: 39.7 → 49.0 km²;
- 2020: 189.2 → 117.1 km².

Both come from step 23's report, `corrida/REPORTE.md`.

The **Reclassify** switch in the viewer collapses the classes:

| Final class | Becomes |
|---|---|
| `rb`, `rf`, `of` | urbanized |
| `rr` | fringe |
| `ro` (and any `oo` left) | captured open space |
| `ru` | built outside the city (shown apart, not urbanized) |
| `ow`, `oc`, `on`, `od`, `re`, `rx` | nothing (dropped) |

Areas in this folder use 900 m² per pixel on the UTM grid of step 23. The viewer works on a Web Mercator copy and calibrates its pixel area to step 11, so its panel can differ by a few tenths of a km².

---

## 8. Points to decide before fixing the rule set

Reading the engine line by line turned up these. None is a bug in the code: each is a choice that is currently implicit.

1. **Rule 0's removals do not shrink the city.** A removed pixel stops being built-up, but it still counts as city:
   - for the edge distance of rule 1;
   - for the city area in every tract density.

   So removing 40 km² in 2020 moves neither the edge nor the density percentiles. The alternative is that removed pixels leave the city. The edge would then move inward and the ring would follow it.
2. **"Recomputed after each rule" changes little for densities.** City membership only changes in rule 0, through airport land outside the city. So the densities of rules 2 and 3 are those of GISD30's city plus that airport land. The geometry, on the other hand, does change at each step: the edge, the % built around, the patches and the gaps. Point 1 decides whether densities should move too.
3. **Overture is today's map, used for every year.** Removing 1990 built-up where no building exists today is reasonable. Filling 1990 open land because buildings stand there **today** adds land built after 1990: 6.54 km² filled in 1990, part of it public space that may well have existed then. Option: in 1990-2010, use only the removals and the airport dating, and leave out the fill by buildings.
4. **Removing "no building within 60 m" is the biggest single change in 2020**: 40 km² of city built-up, plus 23 km² as roads. It only applies in tracts below the median density, but in the revised boundary that is a large peri-urban area. Before fixing 60 m and the median, check it on the south window against Landsat.
5. **The patch limit comes from each pixel's own tract.** A patch that crosses two tracts can be filled in the dense one and kept in the sparse one.
6. **The water limit for patches is fixed at 50 %.** It does not follow the "Remove built-up on water" slider.
7. **The dwelling cap counts only GISD30 built-up.** Pixels filled by rules 0 and 2 do not use up a tract's cap, so a tract can end with more urbanized land than dwellings × k.
8. **"Never trim pixels with ≥ 80 % built around" applies in cap and floor modes only.** The footprint mode does not use it.
9. **The ring forms around every non-city area**, including large parks or hills inside the city that Angel left out of the city.

## 9. Files and how to rebuild them

| File | What |
|---|---|
| `img/etapas_salta_rev_<year>_<zone>.png` | the five stages side by side, `centro` = downtown (8 km), `sur` = southern edge (8 km) |
| `etapas_salta_rev.csv` | km² per class at each stage, 1990 and 2020, whole frame |
| `cambios_salta_rev.csv` | km² each rule moves, from which class to which |
| `corrida/` | step 23's report for this run (settings in `rg=` form, growth chart, table) |

```
Rscript scripts/23_corregido.R --ciudades salta_rev --reporte final_builtup/corrida [--config my_rules.json]
Rscript scripts/35_etapas.R --ciudad salta_rev --carpeta final_builtup --anios 1990,2020 \
        --zonas "centro:-65.411,-24.789,8;sur:-65.44,-24.86,8"
```

To try your own rule set:
1. Tune the sliders in the viewer.
2. Press **Save settings**.
3. Pass the saved `.json` with `--config`.
4. Rerun both commands.

Zones are `name:lon,lat,side in km`.
