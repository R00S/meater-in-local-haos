<!-- KCE:CUT
type: cut
slug: haddock
name: Haddock Fillet
name_sv: Kolja
name_da: Kullerfilet
category: fish
meat: white_fish
cut_type: White Fish
culinary_groups: []
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- air_fryer
- oven_roast
- pan_fry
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
cooking_methods_researched: 0 # Surveyed 2026-12-18: three methods have leaves (pan_fry, oven_roast, air_fryer). The smoker leaf is an empty stub and is not declared. Grill, poach, sous_vide, steam, oven_broil, braise, boil and deep fry were not searched to a conclusion, so the field stays 0.
quality_assessed: 2026-04-27
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 2
-->
# Haddock Fillet — Cut Overview

## Cut profile

Haddock (*Melanogrammus aeglefinus*, Norwegian: hyse/kolje, German: Schellfisch, Swedish: kolja, Turkish: mezgit in the sources with a species caveat) is a lean white-fleshed cold-water gadoid fish closely related to cod. It has a mild, slightly sweet flavour and firm but fine-grained flesh with a clean flaking structure when cooked. The fillets are typically 1–2 cm thick with a distinctive lateral line and fine pin bones that are typically removed in retail fillets. The flesh is very lean (under 1% fat), white throughout, and more delicate than cod — it breaks into smaller, finer flakes. The thin fillet cross-section means it cooks very rapidly and must be pulled before it dries out and turns dry and rubbery. USDA minimum safe temperature: 63 °C (145 °F) for finfish. The probe must be inserted laterally from the thick edge in thin fillets. Flouring the fillets before frying (as in the German, British and Norwegian traditions) creates a protective crust that helps moisture retention and even browning.

## Styckesprofil

Kolja (*Melanogrammus aeglefinus*) är en mager torskfisk från Nordatlanten, nära släkt med torsken och i svensk fiskdisk en av de vanligaste vita fiskarna vid sidan av den — i Norge heter den hyse. Köttet är vitt, fast men finskiktat, med mild, lätt söt smak och ren, flagig struktur; det är finare i flagorna än torsken och faller därför lättare sönder. Filéerna är 1–2 cm tjocka med en tydlig sidolinje, och pinnbenen är oftast borta i butikens filéer. Kolja är mycket mager (under 1 % fett), så den blir torr snabbt: stek eller ugnsbaka den kort, mjöla den gärna för att skydda ytan, och ta av den när flagorna precis blivit ogenomskinliga. Sonden sticks in från den tjocka kanten, lateralt, eftersom filén är tunn.

## Research files by cooking method

| Leaf | Records | Numeric | Non-numeric | Culinary groups | Pull/serving range (numeric sources only) | Status |
|---|---|---|---|---|---|---|
| [pan_fry](./haddock-pan_fry.md) | 5 | 4 | 1 | B, C, D | 58–60 °C pull (four records) | ✅ 5 records, gate met; Group A open |
| [oven_roast](./haddock-oven_roast.md) | 5 | 4 | 1 | B, C | 59–61 °C pull (four records) | ✅ 5 records, gate met; Groups A and D open |
| [air_fryer](./haddock-air_fryer.md) | 5 | 3 | 2 | B | 145 °F / 63 °C (three records) | ✅ 5 records, gate met; Groups A, C and D open |
| [smoker](./haddock-smoker.md) | 0 | 0 | 0 | — | — | ⚠️ empty stub; not in `methods:` |
| **Total** | **15** | **11** | **4** | **B, C, D** | — | 3 of 3 declared leaves present |

Counts read from the three declared leaf files after the 2026-12-18 pass: **15 records** (pan_fry 5, oven_roast 5, air_fryer 5), **11 numeric sources** and **4 non-numeric comparators**, with 6 group instances (pan_fry 3, oven_roast 2, air_fryer 1); the smoker stub holds 0 records. The pass added 2 fetched records (1 pan fry, 1 oven roast), added `culinary_groups` to the cut (`[]`) and all four leaf files, added Tradition/Group lines and fetch dates to the earlier records, and gave every leaf consensus, collection status, search logs, limits and markers. Earlier records are accepted as written and were not re-fetched.

## Temperature consensus

The numeric records cluster in one narrow register. Pan-fried haddock pulls at **58–60 °C (136–140 °F)** in all four numeric records (British, Norwegian, German, Mediterranean), and oven-roasted haddock pulls at **59–61 °C (138–142 °F)** in all four numeric records (UK, Germany, Scandinavian-style, Mediterranean-style). Air-fryer records that name a figure state **145 °F (63 °C)**; two state no internal temperature. The cut's `well_done` band (63 °C target) is supported by the USDA figure and the air-fryer records; the **medium** band (54 °C target, 52–57 °C) has no source in any leaf. Pulling at 58–60 °C and resting briefly brings the fish to 60–63 °C.

## Summary

Haddock fillet is cooked three declared ways in this tree — pan fry, oven roast and air fryer — and the declared leaves hold **15 source records** across Groups B, C and D. The 2026-12-18 pass added two fetched Turkish records: Turkish Food & Recipes *Mezgit Tava* (pan fry, Group C, golden and cooked through, no time or internal temperature) and Yemek.com *Fırında Mezgit* (oven roast, Group C, 200 °C for 25–30 minutes, no internal temperature). Both use *mezgit*, which usually names whiting, so a species caveat is recorded. Earlier leaves already held numeric pull figures: 58–60 °C for pan fry, 59–61 °C for oven roast and 145 °F for air fryer. The smoker leaf is still an empty stub and is not declared in `methods:`. `cooking_methods_researched` is 0 because the method survey is open.

## Collection status

| Item | Value |
|---|---|
| Records | 15 across three declared leaves (pan_fry 5, oven_roast 5, air_fryer 5); smoker stub 0 |
| Method leaves | 3 declared in `methods:` plus 1 empty stub (smoker) |
| Culinary groups | B, C, D across leaves; cut own recipes `[]`; Group A absent |
| Numeric sources | 11 (pan_fry 4, oven_roast 4, air_fryer 3) |
| Non-numeric comparators | 4 (pan_fry 1, oven_roast 1, air_fryer 2) |
| Reviewer sign-off | signed off 2026-12-18 (0 items) |

`cooking_methods_researched` is **0**: the 2026-12-18 pass reviewed the fish-cut method list. Grill, poach, sous vide, steam, oven broil, braise, boil and deep fry were not searched to a conclusion, so the field stays 0. No new method leaf was created; the smoker stub stays with one logged American lead.

### Names for this cut in other languages — reference index

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| B | English | haddock | cut name in frontmatter and fetched English recipes | this cut |
| D | Swedish | kolja | cut name in Swedish frontmatter | this cut |
| D | Danish | kullerfilet | cut name in Danish frontmatter | this cut |
| D | Norwegian | hyse / kolje | the Norwegian frontmatter variant and Matprat recipe (hyse-/koljefilet) | this cut |
| B | German | Schellfisch | German frontmatter variant and Chefkoch recipes (Schellfischfilet) | this cut |
| C | Turkish | mezgit | Turkish Food & Recipes and Yemek.com call the fish mezgit; usually whiting (*Merlangius merlangus*), so a species caveat applies | related species, not this cut |

## Method survey

`cooking_methods_researched: 0` records that the survey is still open. The 2026-12-18 pass reviewed the fish-cut method list and searched for pan fry, oven roast, air fryer, smoker, grill, poach, sous vide, steam, oven broil, braise, boil and deep fry. Pan fry, oven roast and air fryer have declared leaves with records. Smoker returned only one American lead (BBQ Hero pellet-smoker haddock, 225 °F, 45–60 min, 145 °F) and brand/history pages; the stub stays empty and undeclared. Grill, poach, sous vide, steam, oven broil, braise, boil and deep fry were not searched to a conclusion. The field stays 0 until the remaining methods are settled.

## Open gaps

1. **Group A is absent from every declared leaf.** No Japanese, Chinese or Korean haddock fillet recipe with quantities and numbered steps was found; the Turkish recipes are Group C with a *mezgit* species caveat.
2. **Numeric evidence is narrow and has no lower pull.** All numeric pan-fry records state 58–60 °C, all numeric oven-roast records 59–61 °C and the air-fryer figures 145 °F; no page states a lower medium pull, so the 130 °F medium band has no source.
3. **The smoker leaf is an empty stub** and is not declared in `methods:`. One American lead (BBQ Hero) is logged; four full records across at least two traditions are needed to fill it, or it needs a decision to remove it.
4. **Thin numeric and group coverage:** air_fryer has Group B only and 3 of 5 records numeric; pan_fry and oven_roast each have one non-numeric Turkish record; Group D appears only in pan_fry (Norwegian); no Group A record anywhere.
5. **Species caveat:** both Turkish records use *mezgit*, which usually names whiting (*Merlangius merlangus*), not haddock (*Melanogrammus aeglefinus*).
6. **Method survey open:** `cooking_methods_researched` stays 0; grill, poach, sous vide, steam, oven broil, braise, boil and deep fry were not searched to a conclusion.
7. **Earlier records accepted as written:** the 13 earlier records were not re-fetched; the three air-fryer leaves were fetched 2026-12-12 and the pan-fry and oven-roast records 2026-04-24.
