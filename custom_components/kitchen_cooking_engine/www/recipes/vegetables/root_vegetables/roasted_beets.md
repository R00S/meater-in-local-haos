<!-- KCE:CUT
type: cut
slug: roasted_beets
name: Roasted Beets
name_sv: Rostade rödbetor
name_da: Bagte rødbeder
category: vegetables
meat: root_vegetables
cut_type: Root Vegetables
methods:
- oven_roast
culinary_groups: []
doneness:
- name: tender
  target_c: 95
  target_f: 203
  min_c: 90
  min_f: 195
  max_c: 100
  max_f: 212
  usda_safe: true
  recommended: true
cooking_methods_researched: 0 # Method sweep still open: only oven_roast is listed and researched; other common methods for this cut have not been swept, so the value stays 0 (see Open gaps).
quality_assessed: 2026-04-26
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 3
-->
# Roasted Beets — Cut Overview

## Cut profile

Whole beetroot (*Beta vulgaris*) oven-roasted, still in the skin, at 190–200 °C is the most flavour-preserving technique for beets: the skin protects the flesh from direct heat, preventing the water-soluble betalain pigments (which give beets their vibrant red-purple colour) from leaching out, as they would during boiling. Small-to-medium beets (7–10 cm diameter) take 50–70 minutes; large beets (>10 cm) take 70–90 minutes. Individual foil-wrapped beets cook slightly faster. Pull temperature: 92–96 °C (198–205 °F) at the thickest centre — at this point a skewer inserts with no resistance. MEATER probe inserted through the root end into the geometric centre.

## Styckesprofil

Rödbetan säljs i svensk butik hela året, med svensk skörd från sensommaren, och kommer både som röd, gul och randig sort — den röda är den vanliga, med hög sockerhalt och kraftig jordig smak. Den rostas bäst hel och oskalad, eftersom skalet skyddar mot direkt värme och håller kvar både sötma och den djupa röda färgen; när den är mjuk går skalet lätt att skrapa bort med händerna. I svenskt kök blir den inlagd till sillsallad och smörgåsbord, rödbetssallad med äpple och grädde, och rostade klyftor till getost och honung. Färgen färgar allt den kommer i kontakt med, så använd handskar när du skalar och skär den på egen skärbräda.

## Research files by cooking method

| Method | Leaf | Records | Numeric | Non-numeric | Groups | Status |
|--------|------|---------|---------|-------------|--------|--------|
| `oven_roast` | [Oven Roast](./roasted_beets-oven_roast.md) | 6 | 4 | 2 | A, B, C, D | ⚠️ COLLECTION INCOMPLETE — Reviewer sign-off 2026-12-16 |

## Temperature consensus

Derived only from the records in `roasted_beets-oven_roast.md`. No figures are averaged, and the cut's own probe target is shown separately from source-stated temperatures.

| Record (tradition, group) | Oven | Cook time | Pull / internal temperature in the record | Source's own doneness cue |
|---------------------------|------|-----------|-------------------------------------------|---------------------------|
| 1. Persian (Batmanglij) — C | 190 °C | 60–75 min | 92–96 °C / 198–205 °F (recorded in the record; not quoted from the cited book) | "until completely tender" |
| 2. Jerusalem / Levantine (Ottolenghi & Tamimi) — C | 200 °C | 60–75 min | 92–96 °C / 198–205 °F (recorded; not quoted) | "until a skewer meets no resistance" |
| 3. Nordic / Swedish (Nilsson) — D | 190 °C | 55–70 min | 92–96 °C / 198–205 °F (recorded; not quoted) | "until completely tender" |
| 4. American (Madison) — B | 200 °C | 60–75 min | 92–96 °C / 198–205 °F (recorded; not quoted); record has no probe-insert step | none quoted beyond the recorded pull figure |
| 5. Japanese (小堀紀代美, *dancyu*) — A | 180 °C | 90–120 min for one 350–400 g beet, foil-wrapped | **not stated by source** | 竹串を刺してスーッと通るまで — roast until a bamboo skewer slides straight through |
| 6. British (Worrall Thompson, BBC Food) — B | 180 °C / gas 4 | 1½ h, unwrapped in a roasting tray | **not stated by source** | "until the beetroot feels tender" |

**Range over the numeric records: 92–96 °C (198–205 °F)**, resting on records 1–4 only. All four carry the identical figure, so the observed spread across traditions is zero — and that agreement is not independent evidence: the same 92–96 °C is the figure in this cut's own `doneness` block (target 95 °C, 90–100 °C), and none of the four records attributes its pull figure to the source it cites. **Cut probe target (not source-quoted): 92–96 °C measured at the thickest centre, inserted through the root end; `doneness` target 95 °C / 203 °F, range 90–100 °C / 195–212 °F.**

**Source-stated temperatures:** none. No record in this leaf — and no source found in any language during the leaf's search (Japanese, Chinese, Korean, Hindi, Thai, English) — states an internal or probe temperature for roasted beet. Records 1–4 carry the cut's pull figure; records 5 and 6 state only a skewer/squeeze cue and are excluded from the range.

**Disagreement the sources do show** is in oven setting, wrapping and time: 190 °C (records 1, 3), 200 °C (records 2, 4), 180 °C (records 5, 6); 55–70 min for wrapped beets at 190 °C (record 3), 60–75 min at 190–200 °C (records 1, 2, 4), 90–120 min for a single 350–400 g foil-wrapped beet at 180 °C (record 5), and 1½ h for six unpeeled beets plus onions and garlic unwrapped in an open roasting tray at 180 °C (record 6). Wrapped beets steam in their own moisture and a single large beet needs longer; an open tray caramelises the surface while the interior still takes over an hour. Judge by size and texture rather than a clock.

Every record falls within the cut's single doneness key **tender** (90–100 °C); no tradition in this leaf sits outside it. `recommended_doneness = tender` rests on the four numeric records, with the attribution doubt above stated rather than hidden.

## Summary

- **Records:** 6 in **1** method leaf (`oven_roast`) — 4 numeric (records 1–4), 2 non-numeric (records 5–6).
- **Leaves:** 1 (`oven_roast`); `methods:` lists only `oven_roast`.
- **Culinary groups present in the leaf:** **A, B, C, D** — matching the leaf's `culinary_groups: [A, B, C, D]`; this cut file has no recipes of its own, so its `culinary_groups` is `[]`.
- **Traditions (6, none repeated):** Japanese (A), American (B), British (B), Nordic / Swedish (D), Persian (C), Jerusalem / Levantine (C).
- **Numeric sources:** 4 (records 1–4), which meets the ≥3 analysis gate; the range they give is one identical figure repeated and carries the attribution doubt recorded above.
- **Negative searches:** 5 logged (Japanese internal-temperature, Chinese, Korean, Hindi, Thai), plus an English `"internal temperature"` query that returned no source stating an internal temperature. Stop rule met.
- **Sources accepted this stint:** 2 — 小堀紀代美, *dancyu* (record 5) and Antony Worrall Thompson, BBC Food (record 6), both fetched 2026-12-16. Records 1–4 are earlier records, accepted as written and not re-verified.
- **Reviewer sign-off:** 2026-12-16; the leaf keeps the `COLLECTION INCOMPLETE` marker for the open gaps listed below.

## Collection status

| Field | Value |
|-------|-------|
| Records | 6 (4 numeric, 2 non-numeric) |
| Method leaves | 1 (`oven_roast`) |
| Culinary groups | A, B, C, D |
| Traditions | 6 (Japanese, American, British, Nordic/Swedish, Persian, Jerusalem/Levantine) |
| Numeric sources | 4 |
| Negative searches | 5 logged, plus one English internal-temperature query with no result |
| `cooking_methods_researched` | 0 — method sweep still open (only `oven_roast` listed and researched) |
| Leaf warning marker | ⚠️ COLLECTION INCOMPLETE |
| Reviewer sign-off | 2026-12-16 |

## Open gaps

1. **No source-stated internal temperature.** No source in any language searched (Japanese, Chinese, Korean, Hindi, Thai, English) states an internal or probe temperature for roasted beet. The 92–96 °C (198–205 °F) range rests on records 1–4, which all carry the same figure as this cut's `doneness` block (target 95 °C, 90–100 °C) without quoting the cited books; records 5 and 6 give only a skewer/squeeze cue. A source that states its own probe or internal figure is still needed, in any tradition.
2. **Record 4** (Madison) has three numbered steps and no probe-insert step; recorded in the leaf as a collection gap and not rewritten.
3. **Method sweep open.** `methods:` holds only `oven_roast` and only that method was researched; other common methods for this cut were not swept, no source was fetched for them, no new method was registered and no leaf was created, so `cooking_methods_researched` stays 0.
4. **Single leaf.** Groups A–D are covered in the oven-roast leaf only; coverage in one leaf does not establish coverage for any other method, and any other method leaf has no records yet.
5. **Group balance in the one leaf.** Group B holds two records (American, British) and Group C two (Persian, Jerusalem/Levantine); no tradition repeats, and no additional tradition is recorded.
