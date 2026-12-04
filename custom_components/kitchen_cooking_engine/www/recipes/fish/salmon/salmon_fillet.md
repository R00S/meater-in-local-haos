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
improvement_potential: unrated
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

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

Methods survey incomplete (`cooking_methods_researched: 0`) — the methods list may be missing traditions (e.g. cured/gravlax as a cold preparation, poached/court-bouillon, traditional Japanese teriyaki as a distinct method). Research required before setting `cooking_methods_researched: 1`.

### Improvement priorities

1. Complete broad method-survey research for salmon fillet across culinary traditions; update the `methods:` list in the frontmatter; set `cooking_methods_researched: 1` only after thorough research.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
