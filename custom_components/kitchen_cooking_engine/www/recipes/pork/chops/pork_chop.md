<!-- KCE:CUT
type: cut
slug: pork_chop
name: Pork Chop
name_sv: Fläskkotlett
name_da: Svinekotelet
category: pork
meat: pig
cut_type: Chops & Tenderloin
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- air_fryer
- grill
- oven_roast
- pan_fry
- pan_sear
doneness:
- name: medium
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 66
  max_f: 150
  usda_safe: true
- name: well_done
  target_c: 71
  target_f: 160
  min_c: 68
  min_f: 155
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
improvement_potential: unrated
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 3
rest_time_max: 5
carryover_temp_c: 3
-->
# Pork Chop — Cut Overview

## Cut profile

A pork chop is a cross-sectional cut of the pork loin taken from the back of the pig between the shoulder and the leg. Depending on position along the loin, it may be a rib chop (one rib bone, mostly loin muscle), loin chop (between two vertebrae, sometimes with tenderloin attached), or sirloin chop (hip end, irregular shape). Bone-in chops have more flavour and better moisture retention. The lean loin muscle dries rapidly above 68°C; modern food-safety guidelines (USDA 2011, Livsmedelsverket) allow a pull temperature of 63°C (145°F) with a 3-minute rest. Carryover is 3–5°C.

Target internal temperatures (air fryer):
- Juicy/slightly pink: **63–65 °C (145–149 °F)**

## Styckesprofil

Fläskkotlett är ett tvärsnitt genom kotlettraden, grisens rygg mellan bog och bakdel, och säljs benfri eller med ben. Skuren nära nacken blir den en karrékotlett med mer fett och grövre fibrer, mitt på radan en vanlig kotlett med ett revben, och längst bak biffkotletten. Det magra kotlettköttet torkar snabbt, så dra kotletten medan den fortfarande är lätt rosa inuti och låt den vila täckt några minuter; benet gör den saftigare eftersom det leder värme långsammare än köttet. Fläskkotletten är den vanligaste vardagsdetaljen i svensk butik och steks i panna eller på grill med salt, peppar och en klick smör.

## Research files by cooking method

- [Air Fryer](./pork_chop-air_fryer.md)
- [Grill](./pork_chop-grill.md)
- [Oven Roast](./pork_chop-oven_roast.md)
- [Pan Fry](./pork_chop-pan_fry.md)
- [Pan Sear](./pork_chop-pan_sear.md)
## Improvement potential

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
