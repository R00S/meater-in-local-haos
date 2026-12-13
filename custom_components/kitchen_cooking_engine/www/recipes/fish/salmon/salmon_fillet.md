<!-- KCE:CUT
type: cut
slug: salmon_fillet
name: Salmon Fillet
name_sv: Laxfilé
name_da: Laksefilet
category: fish
meat: salmon
cut_type: Salmon
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium
methods:
- air_fryer
- grill
- oven_bake
- pan_sear
- smoker
- sous_vide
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
improvement_potential: 662
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-05-31
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 2
-->
# Salmon Fillet — Cut Overview

## Cut profile

Salmon fillet comes from the side of the fish, running the full length of the body from behind the head to the tail, with the pin bones removed. The flesh is divided into distinct fat-layered muscle segments (myotomes) separated by connective tissue (myocommata); that connective tissue softens and gives the characteristic flaking texture when the protein reaches its set point. Atlantic and Pacific salmon differ in fat distribution — farmed Atlantic salmon is uniformly rich, while wild sockeye and king salmon have denser, more mineral flesh. Pan searing suits salmon because the high conductive heat of a stainless or cast-iron pan rapidly crisps the skin (if skin-on) and caramelises the exposed flesh, producing textural contrast between crust and interior. Carryover in a seared salmon fillet is modest — 2–3 °C — because the thin geometry dissipates heat quickly, so accurate pull timing is essential to avoid overcooking.

## Styckesprofil

Laxfilén skärs från sidan av fisken, från bakom huvudet till stjärten, med pinnbenen borttagna. Köttet är delat i tydliga muskelsegment som hålls samman av bindväv; bindväven mjuknar vid värme och ger laxen dess karakteristiska flagor. Odlad atlantlax är jämnt fet, medan vild lax som sockeye och kunglax har fastare, mer mineraliskt kött. Pannstekning passar laxfilén: het panna krispar skinnet och ger kontrast mot den saftiga insidan, och filén är så tunn att den är klar nästan direkt — bedöm den på att köttet precis blivit ogenomskinligt i mitten och lättar i flagor. Eftervärmen är liten, ett par grader, så ta den av värmen i tid. Sonden sticks in från sidan till mitten av den tjockaste delen.

## Research files by cooking method

- [Air Fryer](./salmon_fillet-air_fryer.md)
- [Grill](./salmon_fillet-grill.md)
- [Oven Bake](./salmon_fillet-oven_bake.md)
- [Pan Sear](./salmon_fillet-pan_sear.md)
- [Smoker](./salmon_fillet-smoker.md)
- [Sous Vide](./salmon_fillet-sous_vide.md)
## Improvement potential

662

How the number was reached is written in he branch timeline, `docs/22f5f8cd174ece44c9d712fd-0.11.0.x.md`.

### Improvement priorities

1. **All six leaves are finished.** Each carries a `## Temperature consensus` table and a method description, so the system credits six finished leaves (576) instead of six stubs (48). The cut draws on five countries and its four groups are spread across four different leaves.
2. **All four culinary groups are covered, but thinly.** Group C is one record (Wolfert's Moroccan `cocotte` in `oven_bake`), Group A is two (Tetsuya in `grill`, Nobu in `pan_sear`) and Group D is four (Redzepi in `grill`, the Swedish and Finnish smokers). Three leaves are Group B only.
3. **The method survey is still open.** `cooking_methods_researched` stays 0. The file's own note names gravlax, poached salmon in court-bouillon and Japanese teriyaki as candidates; none was researched or written this pass.
4. **The Swedish rows are not counted.** The `## Styckesprofil` of every leaf states the method's band, but no leaf has a Swedish consensus table or a Swedish argument for its figure, so 96 per leaf remains.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
