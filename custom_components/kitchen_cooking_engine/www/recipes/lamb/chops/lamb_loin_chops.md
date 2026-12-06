<!-- KCE:CUT
type: cut
slug: lamb_loin_chops
name: Lamb Loin Chops
name_sv: Parkotlett
name_da: Lammerygkoteletter
category: lamb
meat: lamb
cut_type: Chops
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- grill
- pan_sear
doneness:
- name: rare
  target_c: 49
  target_f: 120
  min_c: 46
  min_f: 115
  max_c: 52
  max_f: 125
  usda_safe: false
- name: medium_rare
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
  recommended: true
- name: medium
  target_c: 60
  target_f: 140
  min_c: 57
  min_f: 135
  max_c: 63
  max_f: 145
  usda_safe: false
- name: medium_well
  target_c: 66
  target_f: 150
  min_c: 63
  min_f: 145
  max_c: 68
  max_f: 155
  usda_safe: true
improvement_potential: unrated
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 3
rest_time_max: 5
carryover_temp_c: 3
-->
# Lamb Loin Chops — Cut Overview

## Cut profile

Lamb loin chops are the T-bone of lamb — cut from the saddle, containing both the loin and the small section of tenderloin. They are larger and meatier than rib chops, with a characteristic T-shaped bone. In the UK they are sold as "lamb chump chops" (slightly different cut, from the rump). They are pan-seared 4–5 minutes per side to medium.

Target: **57–62 °C (135–144 °F)** for medium (slightly pink). Africanbites.com: 135–140°F (57–60°C).

## Styckesprofil

Parkotlett är den dubbla lammkotletten: kotlettraden skuren rakt över så att skivan innehåller filé, ben och en rejäl köttkudde på båda sidor om ryggbenet — det som i amerikansk styckning kallas loin chop eller T-benkotlett. Den sitter i lammsadeln, ryggpartiet mellan revbenen och låret, och är köttigare och fetare än en enkel kotlett. Eftersom biten är tjockare behöver den lite mer tid: grilla eller stek på medelhög värme och vänd en gång, och mät borta från benet — medium-rare ger rosa kärna, medium en fastare. Låt den vila tre minuter, eftervärmen är omkring 3 °C.

## Research files by cooking method

- [Pan Sear](./lamb_loin_chops-pan_sear.md)
## Improvement potential

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Missing method leaf file — create `lamb_loin_chops-grill.md` with 4–6 diverse source recipes, a method-specific cut profile, and pull temperatures from sources
3. Method file `lamb_loin_chops-pan_sear.md` copies parent cut profile — rewrite `lamb_loin_chops-pan_sear.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it
4. Missing Culinary Group A tradition(s) — add Culinary Group A source recipes to method leaf files — each tradition needs at least one recipe across the method files

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
