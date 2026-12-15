<!-- KCE:CUT
type: cut
slug: chicken_wing
name: Chicken Wing
name_sv: Kycklingvinge
name_da: Kyllingevinge
category: poultry
meat: chicken
cut_type: Dark Meat
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: dark_meat_optimal
methods:
- air_fryer
- grill
- oven_roast
doneness:
- name: safe
  target_c: 74
  target_f: 165
  min_c: 74
  min_f: 165
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
- name: dark_meat_optimal
  target_c: 77
  target_f: 170
  min_c: 74
  min_f: 165
  max_c: 82
  max_f: 180
  usda_safe: true
  recommended: true
improvement_potential: 2238
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-12-12
rest_time_min: 2
rest_time_max: 3
carryover_temp_c: 2
-->
# Chicken Wing — Cut Overview

## Cut profile

Chicken wings consist of three sections: the drumette (the single-bone upper section, anatomically the humerus), the flat/wingette (the two-bone middle section, radius and ulna), and the tip (the distal cartilaginous section with no significant meat). In retail, wings are sold whole or already split into drumettes and flats ("party wings"); tips are typically discarded or used for stock. The meat is dark meat, meaning higher myoglobin content, more intramuscular fat, and more connective tissue than white-meat breast. This dark-meat composition makes wings highly forgiving at the grill — they do not dry out as quickly as breast — and explains why they respond well to high-heat methods (grill, air fryer, oven at 220°C+) that render the fat under the skin and promote Maillard browning. The high skin-to-meat ratio is the defining structural feature: wings have more skin per gram of meat than any other chicken part, making the quality of the skin the primary determinant of the eating experience.

Because dark-meat chicken is safe at 165 °F (74 °C) but more palatable (less chewy, more tender) at 170–175 °F (77–79 °C), most cooks target the upper end of the safe range. The thin bones conduct heat quickly; carryover is minimal (1–2 °C).

## Styckesprofil

Kycklingvingen består av tre delar: den övre enkelbenade delen, mittendelen med två ben och den köttfattiga spetsen som oftast går till buljong. I svensk butik säljs vingar hela eller delade, färska eller frysta, och det som avgör resultatet är skinnet — vingen har mer skinn per gram kött än någon annan del av kycklingen, och skinnet ska renderas och bli krispigt utan att köttet torkar. Mörkt kött och hög värme hör ihop här: grill, air fryer och het ugn passar bättre än låg temperatur. Måltemperatur i appen är 74 °C som lägsta nivå, 77 °C om du vill ha dem riktigt möra. Sond i den köttigaste delen, borta från benet.

## Research files by cooking method

- [`chicken_wing-air_fryer.md`](chicken_wing-air_fryer.md) — 4 sources: Group A (Pailin/Thai), Group B (Natasha's Kitchen/USA, Skinnytaste/USA), Group C (Immaculate Bites/Cameroonian)
- [`chicken_wing-grill.md`](chicken_wing-grill.md) — 2 sources, in-progress: Group B (Taste of Home/USA), Group C (Immaculate Bites/Cameroonian)
- [`chicken_wing-oven_roast.md`](chicken_wing-oven_roast.md) — 2 sources, in-progress: Group B (Taste of Home/USA, 220 °C for 50–60 min) and Group D (Receptfavoriter/Sweden, 250 °C for about 20 min, 70–75 °C at the bone) — **expanded 2026-12-12**
- [`chicken_wing-smoker.md`](chicken_wing-smoker.md) — stub, no source yet; `smoker` is not in this cut's `methods:` list and stays out of it until a fetched smoker recipe exists
## Improvement potential

2238

Improvement potential measured 2026-12-12 under `IMPROVEMENT_POTENTIAL_SYSTEM.md`, base 3350 (poultry), threshold 4. One of the four leaves meets the 4–6-source gate (`air_fryer`, four sources); `grill` and `oven_roast` hold two each and the `smoker` stub holds none, so three leaves count as unfinished. Leaf recipe rows total 8, leaf culinary-group instances 7 (A once, B three times, C twice, D once — Group D entered with the Swedish oven source added 2026-12-12), no leaf carries a method description, three leaves carry a numeric temperature section, and the cut file holds no recipes of its own. Both languages of the cut's behaviour text are earned. The improvement potential rises with every leaf improved, and it stays high because two leaves sit two sources from the gate and five of the eight leaf rows are still open.

### Improvement priorities

1. Cooking methods not researched — do a proper survey of all cooking methods for chicken wings; update `methods:` list and set `cooking_methods_researched: 1` only after that survey
2. Group D tradition missing — find Swedish, Polish, Baltic or Slavic/Ukrainian chicken wing recipe; add to any leaf file (air_fryer, grill, or oven_roast)
3. **grill leaf in-progress** — add Group A and Group D sources to reach 4+ sources
4. **oven_roast leaf in-progress** — add Groups A, C, D sources to reach 4+ sources

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
