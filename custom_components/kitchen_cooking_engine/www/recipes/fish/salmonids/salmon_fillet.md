<!-- KCE:CUT
type: cut
slug: salmon_fillet
name: Salmon Fillet
name_sv: Laxfilé
name_da: Laksefilet
category: fish
meat: salmonids
cut_type: Salmonids
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium
methods:
- air_fryer
- grill
- oven_bake
- oven_broil
- pan_sear
- poach
- smoker
- sous_vide
- steam
doneness:
- name: medium_rare
  target_c: 49
  target_f: 120
  min_c: 46
  min_f: 115
  max_c: 52
  max_f: 125
  usda_safe: false
- name: medium
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
  recommended: true
- name: well_done
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 66
  max_f: 150
  usda_safe: true
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-05-31
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 2
culinary_groups: []
-->
# Salmon Fillet — Cut Overview

## Cut profile

Salmon fillet comes from the side of the fish, running the full length of the body from behind the head to the tail, with the pin bones removed. The flesh is divided into distinct fat-layered muscle segments (myotomes) separated by connective tissue (myocommata); that connective tissue softens and gives the characteristic flaking texture when the protein reaches its set point. Atlantic and Pacific salmon differ in fat distribution — farmed Atlantic salmon is uniformly rich, while wild sockeye and king salmon have denser, more mineral flesh. Pan searing suits salmon because the high conductive heat of a stainless or cast-iron pan rapidly crisps the skin (if skin-on) and caramelises the exposed flesh, producing textural contrast between crust and interior. Carryover in a seared salmon fillet is modest — 2–3 °C — because the thin geometry dissipates heat quickly, so accurate pull timing is essential to avoid overcooking.

## Styckesprofil

Laxfilén skärs från sidan av fisken, från bakom huvudet till stjärten, med pinnbenen borttagna. Köttet är delat i tydliga muskelsegment som hålls samman av bindväv; bindväven mjuknar vid värme och ger laxen dess karakteristiska flagor. Odlad atlantlax är jämnt fet, medan vild lax som sockeye och kunglax har fastare, mer mineraliskt kött. Pannstekning passar laxfilén: het panna krispar skinnet och ger kontrast mot den saftiga insidan, och filén är så tunn att den är klar nästan direkt — bedöm den på att köttet precis blivit ogenomskinligt i mitten och lättar i flagor. Eftervärmen är liten, ett par grader, så ta den av värmen i tid. Sonden sticks in från sidan till mitten av den tjockaste delen.

## Research files by cooking method

| Leaf | Records | Numeric | Non-numeric | Culinary groups | Pull/serving range (numeric sources only) | Status |
|------|---------|---------|-------------|-----------------|--------------------------------------------|--------|
| [Air Fryer](./salmon_fillet-air_fryer.md) | 6 | 5 | 1 | A, B | 52–55 °C pull; 54–58 °C served | partial research; Groups C and D open |
| [Grill](./salmon_fillet-grill.md) | 6 | 5 | 1 | A, B, C, D | 50–54 °C pull; 52–58 °C served | conforms to ToR; all four groups present |
| [Oven Bake](./salmon_fillet-oven_bake.md) | 6 | 5 | 1 | A, B, C | 52–60 °C pull; 54–62 °C served | partial research; Group D open |
| [Oven Broil](./salmon_fillet-oven_broil.md) | 1 | 1 | 0 | B | 57 °C pull (60 °C well-done); 5-min rest | partial research; below the 4-record gate |
| [Pan Sear](./salmon_fillet-pan_sear.md) | 6 | 6 | 0 | A, B, C | 48–54 °C pull; 50–57 °C served where stated | partial research; Group D open |
| [Poach](./salmon_fillet-poach.md) | 1 | 0 | 1 | B | None stated | partial research; below the 4-record gate |
| [Smoker](./salmon_fillet-smoker.md) | 6 | 5 | 1 | A, B, D | 50–66 °C numeric pull range; 63 °C USDA or 50–57 °C Swedish style | partial research; Group C open |
| [Sous Vide](./salmon_fillet-sous_vide.md) | 6 | 6 | 0 | A, B | 48–65 °C bath (= core/serving) | partial research; Groups C and D open |
| [Steam](./salmon_fillet-steam.md) | 1 | 1 | 0 | A | 63 °C / 145 °F pull | partial research; below the 4-record gate |
| **Total** | **39** | **34** | **5** | **A, B, C, D** | — | 9 of 9 declared leaves present |

Counts read from the nine leaf files after the 2026-12-18 pass: **39 records** (the six earlier leaves now hold six records each, and the three new leaves hold one record each), **34 numeric sources** and **5 non-numeric records**. The 2026-12-18 pass added six fetched records (one to each earlier leaf), created three new method leaves (`oven_broil`, `poach`, `steam`) with one fetched record each, and filled `culinary_groups`, method boundaries, collection status and search logs, limits and markers on every leaf. Earlier records are accepted as written and were not re-fetched.

## Temperature consensus

Across the cut the numeric pull/bath targets run from **48 °C** (Robuchon sous vide, sashimi-grade *mi-cuit*) to **65 °C** (BONIQ sous vide, cooked through and served cold); the highest numeric oven-bake target is **60 °C** (Wolfert's Moroccan cocotte), and the lowest conventional pull is **50 °C** (Redzepi grilled wild salmon and the Swedish foil-smoked salmon). The source set is not a single roast: each method targets the texture it describes, and the spread from 48 °C to 65 °C reflects those stated preferences rather than a reconciled average. The three new leaves add one numeric source each: oven broil at 57 °C / 60 °C, steam at 63 °C, and one non-numeric poach record with no internal temperature. No figure is averaged or inferred.

## Summary

Salmon fillet is cooked nine ways in this tree — air fry, grill, oven bake, oven broil, pan sear, poach, smoke, sous vide and steam — and the nine leaves hold **39 source records** across all four culinary groups. The 2026-12-18 pass added six fetched records: Japanese T-fal air-fryer salmon, Turkish grilled salmon skewers (Lezzet), Japanese foil-baked salmon with aromatics (葛西麗子 / Orange Page), Turkish pan-seared salmon with an explicit 50–52 °C internal target (İçim), Japanese 65 °C sous-vide salad salmon (小野寺桂子 / BONIQ), and Japanese tea-smoked frying-pan salmon (黒田民子 / All About). It also opened three new methods with one fetched record each: poach (US, TheCookful), steam (Cantonese, Made With Lau) and oven broil (US, Well Plated), and rewrote every leaf with `culinary_groups`, method boundaries, search logs, limits and status markers. Thirty-four records state an internal or bath temperature; five do not. Groups A–D appear across the cut, but several leaves remain partial or below the four-record gate.

## Collection status

| Item | Value |
|---|---|
| Records | 39 across nine leaves (six earlier leaves with 6 records each; three new leaves with 1 each) |
| Method leaves | 9 files, all registered in `methods:` |
| Culinary groups | A, B, C, D across the leaves; cut own recipes `[]` |
| Numeric sources | 34 |
| Non-numeric records | 5 |
| Reviewer sign-off | signed off 2026-12-18 (0 items) |

`cooking_methods_researched` stays **0**: the 2026-12-18 pass opened the method survey and added three new leaves from fetched sources (poach, steam, oven broil), but other common methods (pan fry, sauté, braise, oven roast, boil, pressure cooker, slow cooker) were not fully searched and the new leaves are below the four-record gate.

### Names for this cut in other languages — reference index

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| A | Japanese | 鮭の切り身 (sake no kirimi) | salmon fillets cut in portions, about 100 g each (T-fal Japan air-fryer recipe); 生鮭の切り身 used for raw salmon fillets (Orange Page) | this cut |
| A | Japanese | サーモン (sāmon) | salmon used in the BONIQ sous-vide recipe, 160 g Atlantic salmon block | this cut |
| A | Chinese (Cantonese) | 蒸三文魚 (zhēng sānwényú) | steamed salmon, title of Daddy Lau's Cantonese recipe using a 1 lb salmon fillet | this cut |
| B | English | salmon fillet / salmon fillets | skin-on or skinless portions in the US recipes (Well Plated, TheCookful) and the earlier British, Australian and book records | this cut |
| C | Turkish | somon fileto | salmon fillet used in İçim's pan-seared recipe and Lezzet's grilled skewers | this cut |
| D | Swedish | laxfilé | the cut named in the Swedish cut profile and in the Swedish and Finnish smoker sources | this cut |

The index is built only from names that appear in the fetched sources or in the cut's own Swedish profile; no definition beyond what those sources show is claimed.

## Method survey

`cooking_methods_researched: 0` records that the survey is still open. The 2026-12-18 pass reviewed the common fish-cut enum methods and searched for poach, steam and oven broil. Each returned a qualifying fetched recipe and was registered as a new leaf with one record; those leaves are below the 4–6-record gate and do not close the survey. The candidates named in the file's earlier Open gaps were checked: gravlax is a cold cure, not a thermal cooking method and has no leaf; Japanese teriyaki is a glaze or sauce applied by grilling, pan searing or baking rather than an independent cooking method, so it is not registered separately. The survey still needs searches for pan fry, sauté, oven roast, braise, boil, pressure cooker and slow cooker before `cooking_methods_researched` can be set to 1.

## Open gaps

1. **Below the four-record gate:** the new leaves `oven_broil`, `poach` and `steam` each hold one fetched record. They are honest partial leaves, not finished collections.
2. **Missing culinary groups by leaf:** `air_fryer` has A, B (C and D open); `grill` has all four groups; `oven_bake` has A, B, C (D open); `oven_broil` has B only; `pan_sear` has A, B, C (D open); `poach` has B only; `smoker` has A, B, D (C open); `sous_vide` has A, B (C and D open); `steam` has A only.
3. **Method survey open:** `cooking_methods_researched` stays 0; pan fry, sauté, oven roast, braise, boil, pressure cooker and slow cooker were not searched to a conclusion. Gravlax is a cold cure (not thermal), and teriyaki is a glaze, not a separate method.
4. **Numeric endpoints:** 34 records give an internal or bath temperature; five do not (the T-fal air-fryer record, the Lezzet grill record, the Orange Page oven-bake record, the All About smoker record and the TheCookful poach record). The sous-vide leaf has a wide 48–65 °C bath range that includes a 48 °C *mi-cuit* recipe for sashimi-grade fish and a 65 °C cooked-through salad-fish recipe.
5. **Earlier records and missing sources:** earlier records were accepted as written and not re-fetched; the smoker leaf's earlier consensus row for Minmadopskrift.dk had no matching source recipe and was removed in this pass. Several earlier leaves still rest on book citations only.
