<!-- KCE:CUT
type: cut
slug: leeks
name: Leeks
name_sv: Purjolök
name_da: Porrer
category: vegetables
meat: alliums
cut_type: Alliums
methods:
- braise
- oven_roast
- saute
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
- name: caramelized
  target_c: 160
  target_f: 320
  min_c: 150
  min_f: 300
  max_c: 175
  max_f: 350
  usda_safe: true
improvement_potential: unrated
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 1
-->
# Leeks — Cut Overview

## Cut profile

Leeks (*Allium ampeloprasum* var. *porrum*) braised are one of the most refined of all vegetable preparations. The long white shafts soften over 20–40 minutes of gentle simmering in stock, wine, or butter-enriched liquid, their sharp raw flavour mellowing to a delicate sweetness. The technique — covering with a cartouche (buttered paper) or lid and cooking barely at simmer — is classical French *étuvée*, used also in British and Flemish cuisines. Leeks are cut in half lengthwise, or left whole and halved after cooking. The internal temperature of a fully braised leek is 82–88 °C (180–190 °F), where the cell walls have fully softened and the shaft is yielding to a paring knife but not collapsed. A MEATER probe is inserted along the axis of the leek into the thickest part of the white base, as far from the cut ends as possible to get a representative reading.

## Styckesprofil

Purjolök är en av de vanligaste grönsakerna i svensk butik och säljs i bunt eller styckvis, oftast som klass 1 med den vita nedre delen hel och blasten grön. Den är ingen stjälk utan ett knippe bladslidor som sitter tätt, och sanden samlas djupt mellan dem — skär upp längs ena sidan och skölj under rinnande vatten innan du skivar. Smaken är mildare och sötare än gul lök, och sötman träder fram när den värms; den långa vita delen är mörast medan blasten är grönare och fastare. I svenskt kök går den i purjolökssoppa, i paj med Västerbottensost, stuvad till fisk, i wok och ugnsrostad som tillbehör. Svensk skörd finns från sommaren och långt in på hösten, men purjolök är tillgänglig året runt.

## Research files by cooking method

- [Braise](./leeks-braise.md)
- [Oven Roast](./leeks-oven_roast.md)
- [Sauté](./leeks-saute.md)
## Improvement potential

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Cut profile lacks anatomy — expand the cut profile with anatomical details: where on the animal, which muscle/structure, why it matters for cooking
3. Method file `leeks-braise.md` copies parent cut profile — rewrite `leeks-braise.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
