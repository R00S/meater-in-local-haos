<!-- KCE:CUT
type: cut
slug: cauliflower
name: Cauliflower
name_sv: Blomkål
name_da: Blomkål
category: vegetables
meat: cruciferous
cut_type: Cruciferous
methods:
- air_fryer
- oven_roast
- saute
- steam
- whole_roast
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
# Cauliflower — Cut Overview

## Cut profile

Cauliflower (*Brassica oleracea* var. *botrytis*) is a tightly clustered head of immature flower buds (curd) attached to a thick fibrous stem. The curd is roughly 92 % water, with delicate cell walls and a very small amount of free sugar — when sautéed in a hot, fat-coated pan, the surface dehydrates quickly and the residual sugars caramelise into a brown, nutty crust while the interior softens but retains some structural integrity. Sauteing differs from roasting in that contact-area browning is concentrated on whichever face touches the pan: success depends on cutting florets with a flat side and not crowding the pan. Carryover is small but real because the dense curd traps heat in its centre after removal — pulling 1–2 °C below the target preserves a touch of bite.

## Styckesprofil

Blomkål är samma art som vitkålen men odlad för sina täta, vita blomknoppar på en köttig stam; i svensk butik säljs den som helt huvud med blast, ibland delad i buketter och allt oftare i färgerna lila och grön. Huvudet är fast och knaprigt rått och mjuknar snabbt när det kokas eller ångas — buketterna är färdiga när en kniv går igenom stjälken utan motstånd, medan de fortfarande har lite tuggmotstånd kvar. I svenskt kök blir den kokt med smör och ströbröd, gratäng med ost och grädde, eller ugnsrostad i klyftor där kanterna får färg och smaken blir nötig och söt. Koka den i rikligt saltat vatten eller salta i ugnen — blomkål behöver mer salt än man tror.

## Research files by cooking method

- [Air Fryer](./cauliflower-air_fryer.md)
- [Oven Roast](./cauliflower-oven_roast.md)
- [Sauté](./cauliflower-saute.md)
- [Steam](./cauliflower-steam.md)
- [Whole Roast](./cauliflower-whole_roast.md)
## Improvement potential

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Cut profile lacks anatomy — expand the cut profile with anatomical details: where on the animal, which muscle/structure, why it matters for cooking
3. Method file `cauliflower-saute.md` copies parent cut profile — rewrite `cauliflower-saute.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
