<!-- KCE:CUT
type: cut
slug: scallops
name: Scallops
name_sv: Pilgrimsmusslor
name_da: Kammuslinger
category: fish
meat: shellfish
cut_type: Shellfish
methods:
- pan_sear
- grill
- oven_broil
culinary_groups: []
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
doneness:
- name: medium_rare
  target_c: 46
  target_f: 115
  min_c: 43
  min_f: 110
  max_c: 49
  max_f: 120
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
cooking_methods_researched: 0 # Surveyed 2026-12-18: pan_sear, grill and oven_broil have leaves. Ceviche and carpaccio are cold raw preparations, not thermal methods and not in the enum; oven_bake, oven_roast, air_fryer, sous_vide, steam, boil, poach, braise, pressure_cooker, saute, pan_fry, smoker, charcoal_grill, slow_cooker and simmer remain unsearched, so the field stays 0.
quality_assessed: 2026-04-26
rest_time_min: 0
rest_time_max: 0
carryover_temp_c: 2
-->
# Scallops — Cut Overview

## Cut profile

Sea scallops (*Pecten maximus* in Europe; *Placopecten magellanicus*, the Atlantic sea scallop, in North America) are the large adductor muscle that opens and closes the bivalve shell. The flesh is cream-white, sweet, and extremely tender with almost no connective tissue; it is composed mainly of striated muscle fibres held in a dense but delicate matrix. Pan searing is the defining method for large sea scallops because extreme heat produces rapid caramelisation of the natural sugars on the flat cut surfaces — the golden-brown crust contrasts dramatically with the cool, almost raw centre that is the mark of a well-executed scallop. Overcooking tightens the fibres sharply and produces a rubbery, squeaky texture. The critical requirements are: completely dry exterior, a blazing pan, and a very short cook time. Carryover is significant relative to the small mass — 3–5 °C — so pull early. Grilling colours the muscle over a grate in a few minutes, and oven broiling (gratinering) browns a buttered or crumb-topped scallop from above in the oven.

## Styckesprofil

Pilgrimsmussla (*Pecten maximus* i Europa, *Placopecten magellanicus* i Nordamerika) är den stora muskel som håller ihop de två skalen, och det är den som säljs som pilgrimsmussla: krämvit, söt och mycket mör med nästan ingen bindväv. I Sverige köps den färsk, fryst eller rökt, och färsk ska lukta hav och ha fast, glansig yta. Pannsearing är den gängse metoden: torr, mycket het gjutjärnspanna, lite smör och neutralt fett, och muskeln ska ligga stilla tills den fått gyllenbrun yta på båda sidor. Salta och torka av precis före stekning, för fukt på ytan ger kokt yta i stället för stekyta. Muskeln är klar när den är fast men fortfarande genomskinlig i mitten, och eftervärmen är ett par grader.

## Research files by cooking method

| Leaf | Records | Numeric | Non-numeric | Culinary groups | Pull/serving range (numeric sources only) | Status |
|------|---------|---------|-------------|-----------------|--------------------------------------------|--------|
| [Pan Sear](./scallops-pan_sear.md) | 8 | 5 | 3 | A, B, C, D | 44–54 °C pull in 5 book sources | partial research; Groups A–D present; book records not fetched |
| [Grill](./scallops-grill.md) | 7 | 2 | 5 | A, B, C, D | 46 °C and 63 °C in 2 sources | partial research; Groups A–D present |
| [Oven Broil](./scallops-oven_broil.md) | 4 | 2 | 2 | B, D | 50 °C and 63 °C in 2 sources | partial research; Groups A and C open |
| **Total** | **19** | **9** | **10** | **A, B, C, D** | — | 3 of 3 declared leaves present |

Counts read from the three leaf files after the 2026-12-18 pass: **19 records** (pan_sear 8, grill 7, oven_broil 4), **9 numeric sources** and **10 non-numeric comparators**. The pass added 8 fetched records: one Lebanese pan-seared recipe (Group C), three grilled recipes (Japanese, American and Middle Eastern; Groups A, B and C) and four oven-broiled recipes (two Swedish, two American; Groups B and D), and created the new `oven_broil` leaf. Earlier records are accepted as written and were not re-fetched.

## Temperature consensus

The numeric targets come from three methods and two schools. The pan-sear book records sit in a 44–54 °C band: Nobu 44–46 °C, Blumenthal 46–48 °C, López-Alt 46–50 °C, Keller 48–50 °C and Stein 52–54 °C. The new grilled records give two measured endpoints: Leite's Culinaria pulls at **115 °F (46 °C)** for a just-cooked centre, while Hey Grill Hey pulls at **145 °F (63 °C)**. The oven-broil records give **about 50 °C** (Kockens, Sweden) and **145 °F (63 °C)** (Club.Cooking, US). The remaining 10 records state no internal temperature and judge doneness by time, colour and opacity. The spread is a doneness choice inside a narrow window, not an averaged figure; the 63 °C endpoints match the USDA safe floor and the cut's `well_done` target.

## Summary

Scallops are cooked three ways in this tree — pan sear, grill and oven broil — and the three leaves hold **19 source records** across all four culinary groups. The 2026-12-18 pass added eight fetched records: a Lebanese saffron-butter pan sear (Zaatar and Zaytoun, Group C), a Japanese grilled scallop and shiitake dish (Tokyo Gas, Group A), an American grilled scallop with a 145 °F pull (Hey Grill Hey, Group B), a Middle Eastern grilled scallop kabob with a 115 °F pull (Leite's Culinaria, Group C), two Swedish gratins (Kockens with a 50 °C internal target, and Arla, Group D) and two American broiled scallop recipes (Club.Cooking with a 145 °F target, and Erren's Kitchen, Group B). The new `oven_broil` leaf holds four records. Ceviche and carpaccio were checked and are cold raw preparations, not thermal methods, so no leaf was created for them.

## Collection status

| Item | Value |
|---|---|
| Records | 19 across three leaves (pan_sear 8, grill 7, oven_broil 4) |
| Method leaves | 3 files, all registered in `methods:` |
| Culinary groups | A, B, C, D across the leaves; cut own recipes `[]` |
| Numeric sources | 9 (pan_sear 5 book records; grill 2; oven_broil 2) |
| Non-numeric comparators | 10 |
| Reviewer sign-off | signed off 2026-12-18 (0 items) |

`cooking_methods_researched` is **0**: the 2026-12-18 pass added `oven_broil` and filled the missing groups in pan sear and grill, but oven_bake, oven_roast, air_fryer, sous_vide, steam, boil, poach, braise, pressure_cooker, saute, pan_fry, smoker, charcoal_grill, slow_cooker and simmer were not searched to a conclusion. Ceviche and carpaccio are cold raw preparations, not thermal methods and not in the enum.

### Names for this cut in other languages — reference index

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| D | Swedish | pilgrimsmusslor, kammusslor | the large adductor muscle sold as pilgrimsmussla; Kockens writes both names | this cut |
| A | Japanese | ホタテ (hotate), 焼き帆立 (yaki hotate) | grilled scallop; Tokyo Gas uses ホタテ (刺身用) for the raw muscle and 焼き帆立 for the grilled dish | this cut |
| B | English | sea scallops, jumbo sea scallops | large dry-packed sea scallops, side muscle removed | this cut |

The index is built only from names that appear in the fetched sources or in the cut's own Swedish profile; no definition beyond what those sources show is claimed.

## Method survey

`cooking_methods_researched: 0` records that the survey is still open. The 2026-12-18 pass reviewed the fish-cut method list and searched for oven broil/gratin and for the missing groups in pan sear and grill. Oven broil returned four qualifying fetched recipes and was registered as a new leaf. Ceviche and carpaccio were checked: both are cold raw preparations (citrus or salt cure without heat), not thermal cooking methods and not in the enum, so no leaf was created. The remaining enum methods — oven_bake, oven_roast, air_fryer, sous_vide, steam, boil, poach, braise, pressure_cooker, saute, pan_fry, smoker, charcoal_grill, slow_cooker and simmer — were not searched to a conclusion for scallops and remain open.

## Open gaps

What is open, and where the next pass would gain most:

1. **Method survey open:** `cooking_methods_researched` is 0; oven_bake, oven_roast, air_fryer, sous_vide, steam, boil, poach, braise, pressure_cooker, saute, pan_fry, smoker, charcoal_grill, slow_cooker and simmer were not searched to a conclusion. Ceviche and carpaccio are cold raw preparations, not thermal methods.
2. **Groups:** all four groups now appear across the cut (pan sear and grill hold A–D; oven broil holds B and D). Oven broil lacks Groups A and C; pan sear and grill each have only one record for some groups.
3. **Numeric evidence:** 9 of 19 records state a temperature. The five pan-sear book records are citations without a URL; the fetched pan-sear records give no internal temperature. The grill and oven-broil numeric records give two endpoints each (46 °C and 63 °C; 50 °C and 63 °C), so the middle of the band is still untested by a fetched source.
4. **Oven broil depth:** the new leaf holds four records (two Swedish, two American) and meets the count gate but lacks Groups A and C.
5. **Earlier records:** the five pan-sear book records and the four earlier Swedish grill records were accepted as written and not re-fetched; the book records have no URL.
