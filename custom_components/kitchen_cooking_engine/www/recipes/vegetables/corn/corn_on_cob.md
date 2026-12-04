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
improvement_potential: unrated
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 1
-->
# Corn on the Cob — Cut Overview

## Cut profile

Corn on the cob (*Zea mays*) boiled is the simplest and most globally common cooking method, used in North America, Mexico, Peru, Japan, India, China, and Africa. Boiling achieves even cooking from all sides simultaneously, and the hot water transfers heat efficiently into the dense cob structure. The debate between "boil to order" (3–5 minutes for very fresh corn) vs. "bring to a boil then leave" (5–10 minutes for slightly older corn) hinges on the age of the corn — as the sugars in the kernels convert to starch over time. Internal kernel temperature (at the cob interface) of fully boiled corn: 88–95 °C (190–203 °F). A MEATER probe inserted through the kernels into the cob core monitors this; since the water temperature is ≈ 100 °C, the probe prevents overcooking by showing exactly when the kernel temperature has risen high enough.

## Styckesprofil

Majskolv är i svensk handel nästan alltid sötmajs, importerad större delen av året men med europeisk och svensk säsong från juli till september, då den säljs med blasten kvar och är som sötast. Kärnorna består till 70–75 % av vatten och innehåller socker som börjar omvandlas till stärkelse så snart kolven är skördad — därför smakar en nyplockad kolv sötare än en som legat några dagar, och därför kortas koktiden för färsk majs. Den vanligaste svenska serveringen är enkel: kokt eller grillad kolv med smör och salt, gärna till grillat på sommaren. Blasten kan vara kvar som skydd vid grillning och ugnsrostning, men ska tas bort vid kokning.

## Research files by cooking method

- [Air Fryer](./corn_on_cob-air_fryer.md)
- [Boil](./corn_on_cob-boil.md)
- [Grill](./corn_on_cob-grill.md)
- [Oven Roast](./corn_on_cob-oven_roast.md)
- [Steam](./corn_on_cob-steam.md)
## Improvement potential

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Cut profile lacks anatomy — expand the cut profile with anatomical details: where on the animal, which muscle/structure, why it matters for cooking
3. Method file `corn_on_cob-boil.md` copies parent cut profile — rewrite `corn_on_cob-boil.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
