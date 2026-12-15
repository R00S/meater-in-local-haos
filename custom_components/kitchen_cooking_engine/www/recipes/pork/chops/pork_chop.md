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
- smoker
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
improvement_potential: 863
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

Fläskkotlett är ett tvärsnitt genom kotlettraden, grisens rygg mellan bog och bakdel, och säljs benfri eller med ben. Skuren nära nacken blir den en karrékotlett med mer fett och grövre fibrer, mitt på radan en vanlig kotlett med ett revben, och längst bak biffkotletten. Vid 63 °C (145 °F) är det magra kotlettköttet saftigt och lätt rosa, men över 68 °C torkar det snabbt; dra därför kotletten medan den fortfarande är lätt rosa inuti och låt den vila täckt några minuter. Benet gör den saftigare eftersom det leder värme långsammare än köttet. Fläskkotletten är den vanligaste vardagsdetaljen i svensk butik och steks i panna eller på grill med salt, peppar och en klick smör.

## Research files by cooking method

- [Air Fryer](./pork_chop-air_fryer.md)
- [Grill](./pork_chop-grill.md)
- [Oven Roast](./pork_chop-oven_roast.md)
- [Pan Fry](./pork_chop-pan_fry.md)
- [Pan Sear](./pork_chop-pan_sear.md)
- [Smoker](./pork_chop-smoker.md) — 4 sources (US ×4); ⚠️ Group B only

## Improvement potential

**Improvement potential: 863** (base 3455, meat). Deducted: 128 cut file; 6 finished leaves × 96 = 576; 24 leaf recipes × 32 = 768; 8 culinary-group placements × 32 = 256; preferred temperatures 64; safe temperature 32; behaviour description EN + SV 192; leaf certificates 6 × 96 = 576. Cut file carries no recipes of its own. Total deducted 2592.

The improvement potential counted: cut file reduction, six finished leaves (air_fryer, grill, oven_roast, pan_fry, pan_sear, smoker), their 24 recipe records and 8 group placements (air_fryer B; grill A/B; oven_roast B; pan_fry A/B; pan_sear B; smoker B), cut-level preferred and safe temperatures, cut behaviour rows in English and Swedish, and one 96 certificate for each finished leaf.

### Improvement priorities

1. Smoker leaf has four US sources (Group B only) — fetch a non-US or Group A/C smoked pork chop recipe to break the duplication.
2. Air-fryer, oven-roast and pan-sear leaves are mostly Group B and several older records are adapted from other cuts or "inspired by" sources; add one Group A/C/D recipe to each where real sources exist.
3. The enum-wide method survey is not recorded as complete (`cooking_methods_researched: 0`): check slow_cooker, pressure_cooker, sous_vide, braise and charcoal_grill for this cut.
4. Cut file carries no prominent recipes of its own; consider adding verified cut-level recipes across groups.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
