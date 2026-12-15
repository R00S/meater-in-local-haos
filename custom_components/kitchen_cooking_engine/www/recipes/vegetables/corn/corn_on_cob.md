<!-- KCE:CUT
type: cut
slug: corn_on_cob
name: Corn on the Cob
name_sv: Majskolv
name_da: Majskolbe
category: vegetables
meat: corn
cut_type: Corn
methods:
- air_fryer
- boil
- grill
- oven_roast
- steam
doneness:
- name: tender
  target_c: 95
  target_f: 203
  min_c: 90
  min_f: 195
  max_c: 100
  max_f: 212
  usda_safe: true
  recommended: true
- name: charred
  target_c: 200
  target_f: 390
  min_c: 175
  min_f: 350
  max_c: 230
  max_f: 450
  usda_safe: true
improvement_potential: 1114
cooking_methods_researched: 1 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 1
-->
# Corn on the Cob — Cut Overview

## Cut profile

Corn on the cob (*Zea mays*) is cooked by five methods in this cut: boil, steam, grill, oven roast and air fryer. Boiling and steaming cook the ears evenly from all sides; grilling and roasting concentrate the sugars and brown the outer kernels; the air fryer does the same quickly with moving hot air. The best method depends on how the corn will be served and how fresh it is, because the sugars in the kernels turn to starch over time. The cut's tender target is 90–100 °C at the cob; the sources in the leaves rarely publish a core temperature and mostly judge by tender kernels.

## Styckesprofil

Majskolv är i svensk handel nästan alltid sötmajs, importerad större delen av året men med europeisk och svensk säsong från juli till september, då den säljs med blasten kvar och är som sötast. Kärnorna består till 70–75 % av vatten och innehåller socker som börjar omvandlas till stärkelse så snart kolven är skördad — därför smakar en nyplockad kolv sötare än en som legat några dagar, och därför kortas koktiden för färsk majs. Den vanligaste svenska serveringen är enkel: kokt eller grillad kolv med smör och salt, gärna till grillat på sommaren. Blasten kan vara kvar som skydd vid grillning och ugnsrostning, men ska tas bort vid kokning.

## Research files by cooking method

- [Air Fryer](./corn_on_cob-air_fryer.md)
- [Boil](./corn_on_cob-boil.md)
- [Grill](./corn_on_cob-grill.md)
- [Oven Roast](./corn_on_cob-oven_roast.md)
- [Steam](./corn_on_cob-steam.md)
## Improvement potential

1114

Improvement potential measured 2026-12-15 under the current system: base 3282 (vegetables, threshold 2) − (cut 128 + 5 finished leaves 312 [2×96 + 2×48 + 1×24] + 22 leaf recipes 496 [one leaf of 6: 112; four leaves of 4: 96 each] + 10 leaf groups 304 + 5 leaf descriptions × 2 languages 320 + 9 leaf preferred-temperature languages 288 + 7 leaf behaviour languages 224 + cut preferred temperatures 64 + safe temperature 32) = **1114**.

### Improvement priorities

1. Every leaf now has four or more fetched records; the air-fryer leaf replaced four adapted records with six real US air-fryer recipes.
2. Only the air-fryer and oven leaves publish any core temperature data; boil, grill and steam remain without a consensus table.
3. The boil leaf still has a profile that needs a check against the general cut profile after the 2026-12-15 cut rewrite.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
