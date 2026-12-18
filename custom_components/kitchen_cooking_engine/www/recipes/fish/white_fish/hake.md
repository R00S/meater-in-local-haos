<!-- KCE:CUT
type: cut
slug: hake
name: Hake Fillet
name_sv: Kummel
name_da: Kulmulefilet
category: fish
meat: white_fish
cut_type: White Fish
culinary_groups: []
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- oven_roast
- pan_fry
- pan_sear
- poach
- simmer
- steam
doneness:
- name: medium
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
- name: well_done
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 66
  max_f: 150
  usda_safe: true
  recommended: true
cooking_methods_researched: 0 # Surveyed 2026-12-18: six methods have leaves (oven_roast, pan_fry, pan_sear, poach, simmer, steam). Grill, air fryer, sous vide, braise and oven broil returned qualifying leads but were not collected to the four-record gate; boil, pressure cooker, slow cooker and saute were not searched to a conclusion, so the field stays 0.
quality_assessed: 2026-12-12
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 2
-->
# Hake Fillet — Cut Overview

## Cut profile

Hake (*Merluccius merluccius*, European hake; *Merluccius capensis/paradoxus*, Cape hake; *Merluccius productus*, Pacific hake) is a slender, elongated fish of the family Merlucciidae. The fillet is cut from the flanks, running from behind the pectoral fins to the tail; the flesh is lean (< 1% fat), firm when raw, and produces large clean flakes when cooked. The lateral muscle is composed of W-shaped myotomes separated by collagen-rich myosepta; this structure gives hake its characteristically large flake and means it separates cleanly at the natural seams when cooked. The flesh is slightly softer than cod raw but firms to a similar texture under heat. It is the dominant food fish of Iberian cuisine (*merluza* in Spanish, *pescada* in Portuguese) and important in Moroccan, West African, and British traditions. Carryover is minimal (2–3 °C); pull at 60–63 °C for moist flakes.

## Styckesprofil

Kummel (*Merluccius merluccius*) är en slank torskfisk från nordöstra Atlanten och Medelhavet, där den är den viktigaste matfisken i spansk och portugisisk matlagning (*merluza*, *pescada*). Filén skärs från flankerna och är mager, med fast kött som delar sig i stora, rena flagor när det är klart. Det är just flagorna som kännetecknar kummel: köttet hänger ihop i långa segment som släpper rent vid de naturliga sömmarna, vilket gör fisken lätt att servera men också känslig — den tål inte att ligga kvar i pannan. Kummel är något mjukare än torsk rått och blir fastare vid värme; ta den av värmen när flagorna precis blivit ogenomskinliga och släpper från benet. Sonden sätts i den tjockaste delen av filén, från sidan.

## Research files by cooking method

| Leaf | Records | Numeric | Non-numeric | Culinary groups | Pull/serving range (numeric sources only) | Status |
|---|---|---|---|---|---|---|
| [pan_fry](./hake-pan_fry.md) | 4 | 0 | 4 | A, B, C | — | ✅ 4 records, gate met; Group D open; no numeric source |
| [pan_sear](./hake-pan_sear.md) | 4 | 0 | 4 | B, C | — | ✅ 4 records, gate met; Groups A and D open; one sear stage only |
| [oven_roast](./hake-oven_roast.md) | 4 | 3 | 1 | B, D | 44–52 °C (three records) | ✅ 4 records, gate met; Groups A and C open |
| [poach](./hake-poach.md) | 6 | 0 | 6 | B, C | — | ✅ 6 records, gate met; Groups A and D open; French species caveat |
| [simmer](./hake-simmer.md) | 6 | 0 | 6 | A, B, C | — | ✅ 6 records, gate met; Group D open; two hybrids |
| [steam](./hake-steam.md) | 4 | 0 | 4 | B | — | ⚠️ 4 records, gate met; Group B only; no numeric source |
| **Total** | **28** | **3** | **25** | **A, B, C, D** | — | 6 of 6 declared leaves present |

Counts read from the six leaf files after the 2026-12-18 pass: **28 records**, **3 numeric sources** and **25 non-numeric comparators**, with 13 group instances (pan_fry 3, pan_sear 2, oven_roast 2, poach 2, simmer 3, steam 1). The pass added 4 fetched records (1 each to pan_fry, pan_sear, oven_roast and steam), added `culinary_groups` to the cut (`[]`) and all six leaves, added Tradition/Group lines to every record, and gave every leaf a temperature consensus statement, Collection status, search log, `## Limits` and a PARTIAL marker. Earlier records are accepted as written and were not re-fetched.

## Temperature consensus

Only one leaf publishes internal temperatures. The oven-roast leaf has three numeric records: 45 °C (BBC Food / Paul Ainsworth, 195 °C oven, 7 minutes), 52 °C (Johans mat, 150 °C oven) and 44–50 °C (Arla Mat, 125 °C oven). Together they give a low-oven band of **44–52 °C** for oven-roasted hake, all below the cut's 60–63 °C default; the fourth oven-roast record (MSC / Mitch Tonks Basque-style sear-and-roast) gives no number. The other five leaves publish no internal temperature: pan fry, pan sear, poach, simmer and steam give time and visual cues only, so no consensus is claimed there. The cut's `well_done` band (60–66 °C, target 63 °C) remains the protocol default and is not contradicted or confirmed by this corpus; the 44–52 °C oven band is recorded as an alternative low-temperature practice.

## Summary

Hake is cooked six ways in this tree: pan fry, pan sear, oven roast, poach, simmer and steam. The six leaves hold **28 source records** across Groups A, B, C and D. The 2026-12-18 pass added 4 fetched records: Bord Bia Irish pan-fried hake (pan fry, Group B); AFTouch Cuisine French pan-seared hake steak (pan sear, Group B); BBC Food Paul Ainsworth baked hake with brown butter (oven roast, Group B, **45 °C internal**); and Irish Heart Foundation steamed hake parcels (steam, Group B). Every leaf now meets the four-record collection gate. Groups C and D are thin: Group D appears only in oven_roast (two Swedish records), and Latin American records (Chilean, Ecuadorian) are placed in Group C with the doubt recorded because Latin America is not named in the protocol's A–D definitions. `cooking_methods_researched` was set from 1 to 0 because the method survey is open.

## Collection status

| Item | Value |
|---|---|
| Records | 28 across six leaves (pan_fry 4, pan_sear 4, oven_roast 4, poach 6, simmer 6, steam 4) |
| Method leaves | 6 files, all registered in `methods:` |
| Culinary groups | A, B, C, D across the leaves; cut own recipes `[]`; Group D only in oven_roast |
| Numeric sources | 3 (oven_roast 3: 45 °C, 52 °C, 44–50 °C) |
| Non-numeric comparators | 25 (pan_fry 4, pan_sear 4, oven_roast 1, poach 6, simmer 6, steam 4) |
| Reviewer sign-off | signed off 2026-12-18 (0 items) |

`cooking_methods_researched` is **0**: the 2026-12-18 pass checked the remaining enum methods. Grill (Jana Cooks grilled hake; Harbor Fish cedar-plank grilled hake; Global Seafoods guide), air fryer (Daily Maverick; Mindful Chef), sous vide (Anova Culinary 54 °C for 30 minutes), braise (Djurenko braised hake) and oven broil (Jana Cooks oven grill; patient.info) returned qualifying leads, but none was collected to the four-record gate and no new leaf was created. Boil, pressure cooker, slow cooker and sauté were not searched to a conclusion. The field stays 0 until those leads are collected or closed.

### Names for this cut in other languages — reference index

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| B | English | hake | the cut name in the frontmatter and in the fetched English pages | this cut |
| D | Swedish | kummel | the cut name in the Swedish frontmatter and in Johans mat and Arla Mat | this cut |
| D | Danish | kulmule | the cut name in the Danish frontmatter (*Kulmulefilet*) | this cut |
| B | Spanish | merluza | the fish named in the cut profile and in the Spanish recipes (Recipes From Europe, Laylita) | this cut |
| B | Portuguese | pescada | the fish named in the cut profile and the Portuguese/Azorean poach record | this cut |
| B | French | merlu | the fish named in AFTouch Cuisine (coastal hake steak) | this cut |
| C | French (ambiguous) | colin | WW France uses *colin* for hake or pollock without saying which | ambiguous, caveat recorded |

The index is built only from names that appear in the fetched sources or in the cut's own frontmatter; no definition beyond what those sources show is claimed.

## Method survey

The six declared methods each have a fetched leaf and now meet the four-record count gate. The 2026-12-18 pass reviewed the unsearched methods and found leads, not collected sets: grill (Jana Cooks; Harbor Fish; Global Seafoods), air fryer (Daily Maverick; Mindful Chef), sous vide (Anova Culinary, 54 °C for 30 minutes), braise (Djurenko braised hake with onion and white wine) and oven broil (Jana Cooks oven grill; patient.info). Each is logged as a lead only. Boil, pressure cooker, slow cooker and sauté were not searched to a conclusion. No new method leaf was created.

## Open gaps

1. **Numeric evidence is thin.** Only oven_roast has internal temperatures (45 °C, 52 °C, 44–50 °C); pan_fry, pan_sear, poach, simmer and steam have none. The cut's 60–63 °C default has no support in these fetched sources, and the 44–52 °C oven band is recorded as an alternative practice.
2. **Group coverage.** Group D appears only in oven_roast (two Swedish records); Group A appears in pan_fry (UK-published Indian-restaurant curry) and simmer (same source); Group C appears in pan_fry (Chilean), pan_sear and simmer (South African), poach (South African ×2), simmer (Nigerian, Ecuadorian) and oven_roast is B/D only; steam is Group B only. Chilean and Ecuadorian records are placed in Group C with the doubt recorded because Latin America is not named in the A–D definitions.
3. **Method boundaries and caveats.** One pan_sear record is a sear stage only (South African potjie); two simmer records are hybrids that brown or grill first; one poach record is French *colin* with a species caveat; one pan_sear record (AFTouch) is filed under whiting while naming hake in the text; one steam record is a sealed oven parcel, not a stovetop steamer.
4. **Method survey open.** `cooking_methods_researched` stays 0; grill, air fryer, sous vide, braise and oven broil have qualifying leads only, and boil, pressure cooker, slow cooker and sauté were not searched to a conclusion.
5. **Earlier records.** The earlier records were accepted as written and not re-fetched; the two Swedish oven records were fetched 2026-12-12 and the rest 2026-10-24.

## Data state and gaps

| gap | status | evidence | effort | yield |
|---|---|---|---|---|
| `numeric_evidence_thin` | open | only oven_roast has numeric figures (3 of 28 records) | M | more probe-using hake recipes |
| `groups_a_c_d_thin` | open | Group D only in oven_roast; Group A only in pan_fry and simmer; steam Group B only | L | more searched traditions |
| `method_survey_open` | open | `cooking_methods_researched` is 0; grill, air fryer, sous vide, braise and oven broil are leads | L | four fetched records per method |
| `boundary_and_species_caveats` | recorded | potjie sear stage, two hybrids, *colin* ambiguity, AFTouch whiting filing, oven-parcel steam | S | labelled in each leaf |
