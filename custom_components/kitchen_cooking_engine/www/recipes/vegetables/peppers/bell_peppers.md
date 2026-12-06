<!-- KCE:CUT
type: cut
slug: bell_peppers
name: Bell Peppers
name_sv: Paprika
name_da: Peberfrugter
category: vegetables
meat: peppers
cut_type: Peppers
methods:
- air_fryer
- grill
- oven_roast
- saute
doneness:
- name: crisp_tender
  target_c: 85
  target_f: 185
  min_c: 80
  min_f: 175
  max_c: 90
  max_f: 195
  usda_safe: true
- name: charred
  target_c: 200
  target_f: 390
  min_c: 175
  min_f: 350
  max_c: 230
  max_f: 450
  usda_safe: true
improvement_potential: unrated
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 0
rest_time_max: 1
carryover_temp_c: 1
-->
# Bell Peppers — Cut Overview

## Cut profile

Bell peppers (*Capsicum annuum*) sautéed in strips or rings are one of the most globally versatile vegetable preparations, appearing in Chinese stir-fries, Indian sabzis, Spanish pisto, French ratatouille, Korean bokkeum, and beyond. The sweet, watery flesh softens quickly in a hot, oiled pan; at 180–200 °C contact temperature, the cut surfaces caramelise while the interior remains tender-crisp to soft depending on cooking time. The target internal temperature for a tender-but-intact sauté is 80–88 °C (176–190 °F): at 80–82 °C the strips are tender-crisp (still with a slight bite); at 85–88 °C they are fully softened but hold their shape. A MEATER probe inserted horizontally into the thickest part of a strip (or the wall of a halved pepper) reads representative flesh temperature; carryover is negligible due to the high water content.

## Styckesprofil

Paprika är i svensk handel den stora, milda och söta arten av spanskpeppar, såld röd, gul, orange och grön — den gröna är samma frukt som den röda men skördad tidigare, innan sockret hunnit bildas. Svenskodlad paprika finns från växthus i Skåne och Västergötland under sommaren, men merparten importeras från Holland och Spanien året runt. Frukten är mestadels vatten med en tunn, glansig hud som lossnar lätt när den bränns, och den innehåller mer C-vitamin än citrus. I svenskt kök går den i wok, i ratatouille, i ugnsrostade grönsaksfat och som grillad och skalad paprikasallad; paprikapulver är däremot mald torkad paprika av en annan typ och smakar helt annat. Kärnhuset och de vita hinnorna är beska och tas bort.

## Research files by cooking method

- [Air Fryer](./bell_peppers-air_fryer.md)
- [Grill](./bell_peppers-grill.md)
- [Oven Roast](./bell_peppers-oven_roast.md)
- [Sauté](./bell_peppers-saute.md)
## Improvement potential

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Cut profile lacks anatomy — expand the cut profile with anatomical details: where on the animal, which muscle/structure, why it matters for cooking
3. Method file `bell_peppers-saute.md` copies parent cut profile — rewrite `bell_peppers-saute.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it
4. Missing Culinary Group D tradition(s) — add Culinary Group D source recipes to method leaf files — each tradition needs at least one recipe across the method files

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
