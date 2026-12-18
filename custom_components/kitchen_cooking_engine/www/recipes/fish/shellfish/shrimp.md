<!-- KCE:CUT
type: cut
slug: shrimp
name: Shrimp
name_sv: Räkor
name_da: Rejer
category: fish
meat: shellfish
cut_type: Shellfish
culinary_groups: []
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: just_cooked
methods:
- pan_fry
- grill
- boil
doneness:
- name: just_cooked
  target_c: 60
  target_f: 140
  min_c: 57
  min_f: 135
  max_c: 62
  max_f: 144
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
cooking_methods_researched: 0 # Surveyed 2026-12-18: pan_fry, grill and boil have leaves. Deep-frying has no enum slug in the tree, so it is recorded as a gap, not a leaf. Other common methods (steam, oven bake, oven roast, air fryer, pan sear, sous vide, poach, braise, sauté, smoker, pressure cooker, slow cooker) were not searched to a conclusion.
quality_assessed: 2026-04-26
rest_time_min: 0
rest_time_max: 0
carryover_temp_c: 2
-->
# Shrimp — Cut Overview

## Cut profile

Shrimp (called prawns in British, Australian, and much of Asian-English usage) are the most widely consumed shellfish globally; the species most commonly used for pan frying include tiger prawns (*Penaeus monodon*), white leg shrimp (*Litopenaeus vannamei*), spot prawns (*Pandalus platyceros*), and Gulf shrimp (*Farfantepenaeus aztecus*). The edible flesh is the tail muscle, which contracts rapidly under heat and curls the tail from the characteristic C-shape of a live shrimp to a tighter O-shape when overcooked. Pan frying over high heat produces a caramelised exterior on the natural sugars in the shell or flesh, and in shell-on preparations the shell acts as a protective layer. The protein in shrimp begins to denature around 50 °C and is fully set at 60 °C; the culinary window for moist, tender shrimp is extremely narrow, typically 3–4 minutes total cook time for medium prawns in a very hot pan. Carryover is 2–3 °C.

## Styckesprofil

Räkor är världens mest ätna skaldjur, och i svensk fiskdisk dominerar den kalla nordhavsräkan (*Pandalus borealis*) från Skagerrak och Barents hav, den som kokas ombord och säljs färdigkokt. Varmräkor som tigerräka och vannameiräka används mest i wok och panna, med eller utan skal. Det ätbara är svansmuskeln, som drar ihop sig snabbt: den går från genomskinlig till fast och vit på ett par minuter och kröker sig då till en tydlig C. Ligger den kvar i pannan blir den gummig — den är klar när den är fast och ogenomskinlig rakt igenom, och eftervärmen är 2–3 °C. I skal-på-rätter skyddar skalet köttet och ger smak åt fettet.

## Research files by cooking method

| Leaf | Records | Numeric | Non-numeric | Culinary groups | Pull/serving range (numeric sources only) | Status |
|------|---------|---------|-------------|-----------------|--------------------------------------------|--------|
| [Pan Fry](./shrimp-pan_fry.md) | 8 | 5 | 3 | A, B, C, D | 60–62 °C (one record 60 °C) | partial research; Groups A–D present |
| [Grill](./shrimp-grill.md) | 5 | 0 | 5 | A, B, C, D | None stated | partial research; no probe target |
| [Boil](./shrimp-boil.md) | 4 | 0 | 4 | B, C, D | None stated | partial research; Group A open |
| **Total** | **17** | **5** | **12** | **A, B, C, D** | — | 3 of 3 declared leaves present |

Counts read from the three leaf files after the 2026-12-18 pass: **17 records** (pan_fry 8, grill 5, boil 4), **5 numeric sources** and **12 non-numeric comparators**. The pass added one Turkish pan-fry record and created two new leaves (grill and boil) with nine fetched records. Earlier records are accepted as written and were not re-fetched.

## Temperature consensus

The numeric pull targets all sit in the pan-fry leaf: five book records state 60–62 °C (record 3 states 60 °C), the tightest agreement in the cut. The three fetched pan-fry records, the five grill records and the four boil records state no internal temperature; they judge doneness by colour, firmness, shape, floating or time. The cut's `just_cooked` target is set to 60 °C (140 °F) to match the leaf pulls and the profile's fully-set point; the earlier 49 °C target was below the leaf evidence. Carryover is 2–3 °C, so a shrimp pulled at 60 °C is served at about 62 °C. These figures are not averaged: each method targets its own texture, and several leaves are below the collection gate.

## Summary

Shrimp is cooked three ways in this tree — pan fry, grill and boil — and the three leaves hold **17 source records** across all four culinary groups. The 2026-12-18 pass added a Turkish pan-fried shrimp recipe (Selin Hıdır / Lezzet) to the pan-fry leaf and created two new partial leaves: grill (Swedish, Japanese, Turkish, Australian and American records) and boil (American, Spanish, Turkish and Swedish records). Five pan-fry book records state 60–62 °C pulls (one at 60 °C); the other twelve records state no internal temperature. Deep-frying is a real shrimp method but has no enum slug in the tree, so it is recorded as a gap rather than a leaf. `cooking_methods_researched` stays 0 because the method sweep is open.

## Collection status

| Item | Value |
|---|---|
| Records | 17 across three leaves (pan_fry 8, grill 5, boil 4) |
| Method leaves | 3 files, all registered in `methods:` |
| Culinary groups | A, B, C, D across the leaves; cut own recipes `[]` |
| Numeric sources | 5 (pan_fry book records: 60–62 °C, one at 60 °C) |
| Non-numeric comparators | 12 |
| Reviewer sign-off | signed off 2026-12-18 (0 items) |

`cooking_methods_researched` is **0**: the 2026-12-18 pass opened the method survey and registered two new methods from fetched sources (`grill`, `boil`), but other common methods (steam, oven bake, oven roast, air fryer, pan sear, sous vide, poach, braise, sauté, smoker, pressure cooker, slow cooker) were not searched to a conclusion and the boil leaf lacks Group A.

### Names for this cut in other languages — reference index

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| D | Swedish | räkor | the cut name in the Swedish frontmatter and in ICA, Köket and Hemmaköket recipes | this cut |
| D | Danish | rejer | the cut name in the Danish frontmatter | this cut |
| C | Turkish | karides | shrimp in Yemek.com, Sofra and Lezzet recipes | this cut |
| A | Japanese | エビ (ebi) | shrimp in Tokyo Gas recipes | this cut |
| B | Spanish | gambas | shrimp in Spanish Sabores *gambas cocidas* | this cut |
| B | Australian / British English | prawns | the cut name in RecipeTin Eats recipes | this cut |

The index is built only from names that appear in the fetched sources or in the cut's own frontmatter; no definition beyond what those sources show is claimed.

## Method survey

`cooking_methods_researched: 0` records that the survey is still open. The 2026-12-18 pass reviewed the fish-cut method list and searched for grill and boil; each returned qualifying fetched recipes and was registered as a new leaf. Deep-frying was also checked: Chinese, Japanese, Swedish, Australian and Turkish deep-fried shrimp recipes exist, but the tree has no `deep_fry` slug in the enum, so no leaf was created and the finding is recorded as a gap. Other common methods (steam, oven bake, oven roast, air fryer, pan sear, sous vide, poach, braise, sauté, smoker, pressure cooker, slow cooker) were not searched to a conclusion.

## Open gaps

1. **Method survey open:** `cooking_methods_researched` stays 0; steam, oven bake, oven roast, air fryer, pan sear, sous vide, poach, braise, sauté, smoker, pressure cooker and slow cooker were not searched to a conclusion.
2. **Deep-frying has no enum slug:** real deep-fried shrimp recipes exist in several traditions, but the tree has no `deep_fry` method value; this is a method-list decision, not a leaf.
3. **Group A is open in the boil leaf:** boil holds Groups B, C and D; grill and pan fry hold all four groups.
4. **Numeric evidence is thin:** only five pan-fry book records state a pull (60–62 °C, one at 60 °C); the three fetched pan-fry records, all five grill records and all four boil records state no internal temperature.
5. **No measured Swedish pan-fry source:** the two Group D pan-fry records state time only; a Swedish recipe with a probe target was not found.
6. **Book citations:** pan-fry records 1–5 are book citations without a URL; a fetched page for each would let the numbers be rechecked.
