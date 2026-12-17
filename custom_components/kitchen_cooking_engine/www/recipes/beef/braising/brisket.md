<!-- KCE:CUT
type: cut
slug: brisket
name: Brisket
name_sv: Bringa
name_da: Oksespidsbryst
category: beef
meat: cow
cut_type: Braising Cuts
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: pulled
methods:
- braise
- oven_roast
- slow_cooker
- smoker
doneness:
- name: pulled
  target_c: 93
  target_f: 200
  min_c: 88
  min_f: 190
  max_c: 96
  max_f: 205
  usda_safe: true
  recommended: true
cooking_methods_researched: 1 # All four declared methods (braise, oven_roast, slow_cooker, smoker) have populated leaves; other enum methods were not surveyed.
culinary_groups: [] # cut file holds no recipes of its own; the leaves carry A/B/C/D
quality_assessed: 2026-04-29
rest_time_min: 30
rest_time_max: 60
carryover_temp_c: 5
-->
# Brisket — Cut Overview

## Cut profile

Beef brisket is taken from the breast and lower chest of the animal, comprising two muscles — the flat (*pectoralis profundus*) and the point (*pectoralis superficialis*) — that together support much of the animal's standing weight. The flat is a large, lean slab of dense muscle; the point (also called the deckle) lies over and across the flat, separated by a fat seam, and is more heavily marbled. Both muscles are extremely collagen-dense from a lifetime of supporting the animal's weight. Collagen begins softening at around 70 °C but fully converts to gelatin only with prolonged cooking at or above 85–90 °C. At gelatin conversion, the brisket transforms from a tough, chewy slab to a silky, pull-apart masterpiece.

## Styckesprofil

Bringa, eller oxbringa, är nötdjurets bröstmuskler och räknas som framdelskött: mycket bindväv, hög fetthalt och en grov fiberstruktur som kräver lång tillagning. I svensk styckning delas bringan i flera detaljer — bringspets, bringfäste och bringa med ben — medan den amerikanska brisket är en större, sammanhängande detalj med de två musklerna flat (den undre) och point (den övre, fetare). Vanligast i svensk butik är rimmad bringa, men färsk bringa är densamma som används till pulled beef och BBQ. Bindväven mjuknar kring 70 °C men omvandlas till gelatin först vid 85–90 °C under lång tid, och först då blir bringan silkeslen och faller isär.

## Research files by cooking method

| Method | Leaf | Records | Numeric | Non-numeric | Groups | Status |
|--------|------|---------|---------|-------------|--------|--------|
| `oven_roast` | [Oven Roast](./brisket-oven_roast.md) | 6 | 5 pull figures | 1 | A, B, C, D | ✅ COLLECTED (consensus opened) |
| `braise` | [Braise](./brisket-braise.md) | 9 | 2 pull figures | 7 | A, B, C, D | ⚠️ COLLECTION INCOMPLETE |
| `slow_cooker` | [Slow Cooker](./brisket-slow_cooker.md) | 8 | 3 pull figures | 5 | A, B, C, D | ⚠️ COLLECTION INCOMPLETE |
| `smoker` | [Smoker](./brisket-smoker.md) | 5 | 5 pull figures | 0 | A, B, C, D | ✅ COLLECTED (consensus opened) |

28 recipes across 4 methods.

## Names for this cut in other languages — reference index

Every name below comes from a source fetched for this cut. It is the search key for the next pass, not a glossary.

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| D | Swedish | oxbringa, bringa | Köket.se (Markiz Talhaoui Tainton) uses *oxbringa* and allows *högrev*; Receptfavoriter (Henrik Mattsson) titles *Pulled oxbringa* and names *lägg*, *högrev* and *ytterlår* as equivalents; the braise leaf records *oxbringa* for this cut | this cut |
| D | Danish | oksebryst (brisket) | MadGuru (Christian Nielsen) uses *oksebryst (brisket)* in a Texas-style slow-cooker recipe, fetched 2026-12-13 | this cut |
| C | Turkish | döş | The Macrocenter braise record, fetched 2026-12-13, gives *döş* as the Turkish butchers' term for this body region, though the recipe headword is *dana brisket*; no equivalence is asserted | body-region name, not a direct cut equivalence |
| D | Polish | mostek wołowy | Borniak's smoker record, fetched 2026-12-12, uses *mostek wołowy* for brisket | this cut |
| A | Chinese (Traditional) | 牛胸肉 | QUBE BBQ's smoker record, fetched 2026-12-12, uses 牛胸肉 / brisket for the packer cut | this cut |
| A | Korean | 차돌양지 | ezhomecooking.net reserve source, fetched 2026-12-12, uses 차돌양지 for brisket | named comparator, held as reserve and not promoted to a record |

## Temperature consensus

Derived from the records in the four leaves. No figures are averaged, and the cut's own probe target is shown separately from source-stated temperatures.

- **Oven roast:** 88–93 °C (190–200 °F) across five numeric records (Group A Korean, B American/Jewish-American/British, C Middle Eastern); the Group D Swedish record states no internal temperature and finishes on the fork.
- **Braise:** 190–200 °F (88–93 °C) from two numeric Group B records; the other seven records (three Group B, one Group A Chinese, one Group C Turkish, two Group D Swedish and Russian) state no internal temperature.
- **Slow cooker:** 190–205 °F (88–96 °C) from three numeric Group B records; five records (Group B Southern Living and Meat Supermarket, Group A Chinese Oh Snap! Let's Eat!, Group C Immaculate Bites, Group D Danish MadGuru) state no internal temperature.
- **Smoker:** 93–96 °C (199–205 °F) across all five numeric records (Texas, Jamaican, Taiwanese, South African, Polish); all sit in the top half of the cut's `pulled` band.

The cut's `pulled` probe band (88–96 °C / 190–205 °F, target 93 °C / 200 °F) is supported by all four leaves where numbers are stated: the low end matches braise and oven roast, the high end matches slow cooker and smoker. The wider ceiling is the shredding end of slow-cooker brisket, not a disagreement. The seven braise records and five slow-cooker records that state no internal temperature are not assigned a figure.

## Summary

- **Records:** 28 in **4** method leaves — `oven_roast` 6, `braise` 9, `slow_cooker` 8, `smoker` 5.
- **Leaves:** 4; `methods:` lists `braise`, `oven_roast`, `slow_cooker`, `smoker`, and all four now hold records.
- **Culinary groups present in the leaves:** A, B, C, D in all four leaves (oven_roast, braise, slow_cooker, smoker). This cut file has no recipes of its own, so its `culinary_groups` is `[]`.
- **Numeric sources:** 5 pull figures in oven_roast, 2 in braise, 3 in slow_cooker, 5 in smoker.
- **Negative searches:** logged in each updated leaf (braise, slow_cooker, smoker, oven_roast).
- **Sources accepted this stint:** braise 2 and slow_cooker 2 new records fetched 2026-12-17; smoker and oven_roast had wording/field updates only. Earlier records are accepted as written and were not re-verified.
- **Reviewer sign-off:** 2026-12-17 (round 2, 0 items); previous review 2026-12-16 (round 6, 0 items).

## Collection status

| Field | Value |
|-------|-------|
| Records | 28 (oven_roast 6, braise 9, slow_cooker 8, smoker 5) |
| Method leaves | 4 (`oven_roast`, `braise`, `slow_cooker`, `smoker`) |
| Culinary groups | A, B, C, D in all four leaves (`oven_roast`, `braise`, `slow_cooker`, `smoker`) |
| Numeric sources | oven_roast 5; braise 2; slow_cooker 3; smoker 5 |
| Negative searches | logged in each updated leaf |
| `cooking_methods_researched` | 1 — all four declared methods have populated leaves; other enum methods were not surveyed |
| Leaf warning marker | ⚠️ COLLECTION INCOMPLETE in `braise` and `slow_cooker` only |
| Reviewer sign-off | 2026-12-17 (round 2, 0 items) |

## Open gaps

What is open, and where the next pass would gain most:

1. **The braise leaf does not meet the analysis gate.** Nine records across Groups A–D, but only two state an internal temperature (both Group B: America's Test Kitchen and The Modern Proper); seven records, including the Group A Chinese, Group C Turkish and Group D Swedish and Russian records, state none. A third numeric braise source — ideally outside Group B — would close the gap.
2. **The slow-cooker leaf's numeric evidence is all Group B.** Eight records across Groups A–D; the Group A Chinese and Group C West African-published records added on 2026-12-17 state no internal temperature, so all three numeric records remain Group B. A numeric source outside Group B would widen the probe base.
3. **Oven-roast fetch dates are uneven.** Every record now has one citation form, but records 1–5 cite books or publications without a fetch date; the missing fetch dates are verification limits (record 1's URL was not re-fetched), and the group labels are on every record.
4. **The staged-oven record deserves a second source.** One test kitchen dropped from 325 °F to 250 °F when the centre read 180 °F. No other page does that; the Russian record stages on the clock (180 °C uncovered, then 150 °C covered), not on the probe. A second page using a probe to change the oven would turn one kitchen's trick into a method.
5. **The method survey beyond the four declared methods is open.** `methods:` lists braise, oven_roast, slow_cooker and smoker; sous-vide, boil, pressure-cooker and steam brisket were not surveyed in this stint, so `cooking_methods_researched` rests on the four declared methods only.
