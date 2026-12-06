<!-- KCE:CUT
type: cut
slug: asparagus
name: Asparagus
name_sv: Sparris
name_da: Asparges
category: vegetables
meat: green_vegetables
cut_type: Green Vegetables
methods:
- grill
- oven_roast
- saute
- steam
doneness:
- name: crisp_tender
  target_c: 85
  target_f: 185
  min_c: 80
  min_f: 175
  max_c: 90
  max_f: 195
  usda_safe: true
- name: tender
  target_c: 95
  target_f: 203
  min_c: 90
  min_f: 195
  max_c: 100
  max_f: 212
  usda_safe: true
  recommended: true
improvement_potential: unrated
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 0
rest_time_max: 1
carryover_temp_c: 1
-->
# Asparagus — Cut Overview

## Cut profile

Asparagus (*Asparagus officinalis*) sautéed in a hot pan is the fastest preparation: 4–6 minutes over medium-high to high heat, producing tender-crisp spears with a lightly browned stem and vivid green colour. The pan must be large enough to hold all spears in a single layer, and the oil or butter must be hot before the asparagus goes in — otherwise the spears will steam rather than sauté. Pull temperature: 78–83 °C (172–181 °F) for tender-crisp asparagus, still with some bite. MEATER probe inserted along the long axis of the thickest spear.

## Styckesprofil

Sparris är en vårgrönsak som i Sverige är som bäst i maj och juni, och som säljs både grön och vit — den vita är samma skott men odlad under jord, mörare och mildare i smak. Stjälken är fast och träig vid basen och mör men knaprig i toppen, och den bryts enklast där den naturligt ger efter, ungefär en tredjedel upp. Grön sparris behöver bara några minuter i panna, ugn eller på grill — den ska vara genomvarm men fortfarande ha tuggmotstånd, och blir mjuk och tråkig om den får gå för långt. I svenskt kök serveras den med smör och parmesan, i ugnsplåt med citron eller som tillbehör till påskens fisk; den vita sparriseen kokas och serveras med smörsås eller hollandaise.

## Research files by cooking method

- [Grill](./asparagus-grill.md)
- [Oven Roast](./asparagus-oven_roast.md)
- [Sauté](./asparagus-saute.md)
- [Steam](./asparagus-steam.md)
## Improvement potential

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Cut profile lacks anatomy — expand the cut profile with anatomical details: where on the animal, which muscle/structure, why it matters for cooking
3. Method file `asparagus-saute.md` copies parent cut profile — rewrite `asparagus-saute.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it
4. Missing Culinary Group D tradition(s) — add Culinary Group D source recipes to method leaf files — each tradition needs at least one recipe across the method files

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
