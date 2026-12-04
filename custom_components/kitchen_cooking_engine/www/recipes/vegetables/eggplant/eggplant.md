<!-- KCE:CUT
type: cut
slug: eggplant
name: Eggplant / Aubergine
name_sv: Aubergine
name_da: Aubergine
category: vegetables
meat: eggplant
cut_type: Eggplant
methods:
- air_fryer
- grill
- oven_roast
- pan_fry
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
carryover_temp_c: 2
-->
# Eggplant / Aubergine — Cut Overview

## Cut profile

Eggplant (*Solanum melongena*; UK aubergine) achieves its most dramatic transformation on a live flame or a very hot grill. The outer skin chars to a brittle black shell, the interior softens and collapses, and the flesh takes on a deep, irreplaceable smokiness from the volatiles released as the skin carbonises. Whole-grilled eggplant is the foundational technique for baba ganoush, baingan bharta, and countless other mashed or puréed dips across South Asian, Middle Eastern, East Asian, and Mediterranean traditions. Halved and grilled (dengaku-style), the cut face browns via Maillard reactions while the flesh steams from the inside. A MEATER probe inserted through the side into the thickest part of the flesh monitors the transition from dense and opaque (~60 °C) to fully collapsed and silky (~90–95 °C for whole; 82–88 °C for halved). Carryover is minimal once the flesh is at this level of softness.

## Styckesprofil

Aubergine är den mörkt violetta frukten av spanskpepparsläktingen *Solanum melongena* och säljs i svensk butik året runt, mest importerad från Holland och Spanien men också svenskodlad i växthus under sommaren. Fruktköttet är uppbyggt av luftfyllda celler kring en kärna med frön, och rå suger det åt sig fett aggressivt — därför saltar och pressar man den ofta en stund före stekning, så att vatten dras ut och cellerna faller ihop. Vid tillagning kollapsar cellväggarna och texturen blir silkig, nästan krämig. I svenskt kök går den i moussaka, ratatouille, ugnsrostade grönsaksfat och i baba ganoush, och den är godast när den får rejält med färg. Skalet är ätbart men blir bittert om det bränns hårt.

## Research files by cooking method

- [Air Fryer](./eggplant-air_fryer.md)
- [Grill](./eggplant-grill.md)
- [Oven Roast](./eggplant-oven_roast.md)
- [Pan Fry](./eggplant-pan_fry.md)
- [Sauté](./eggplant-saute.md)
## Improvement potential

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Cut profile lacks anatomy — expand the cut profile with anatomical details: where on the animal, which muscle/structure, why it matters for cooking
3. Method file `eggplant-grill.md` copies parent cut profile — rewrite `eggplant-grill.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it
4. Missing Culinary Group D tradition(s) — add Culinary Group D source recipes to method leaf files — each tradition needs at least one recipe across the method files

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
