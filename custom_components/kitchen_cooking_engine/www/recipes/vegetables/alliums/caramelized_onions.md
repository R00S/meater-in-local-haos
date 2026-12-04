<!-- KCE:CUT
type: cut
slug: caramelized_onions
name: Caramelized Onions
name_sv: Karamelliserade lökar
name_da: Karamelliserede løg
category: vegetables
meat: alliums
cut_type: Alliums
methods:
- pan_fry
- saute
doneness:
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
rest_time_max: 0
carryover_temp_c: 0
-->
# Caramelized Onions — Cut Overview

## Cut profile

Caramelised onions via pan-frying refers to the style in which sliced or halved onions are cooked in generous hot fat over medium-to-high heat, with deliberate browning as the primary goal, contrasted with the slow-sauté method. At 170–190 °C pan temperature, the natural sugars (roughly 5 % of the onion's weight) undergo both caramelisation and Maillard reactions with the amino acids, producing deeply browned, almost crispy-edged onions with intense sweetness and bitterness in balance. This technique appears in South Asian birista (fried garnish), Alsatian Zwiebelkuchen bases, French *soubise* shortcuts, and Japanese-style glazed onion sides. A MEATER probe inserted horizontally into a thick half-onion near the centre reads the internal transition from crisp-dense (~60 °C) to fully soft (85–92 °C). Carryover is small but the browned rings crisp up further as they cool on a wire rack.

## Styckesprofil

Karamelliserade lökar är ingen egen grönsak utan en beredning av den vanliga gula löken, den svenska handelns arbetshäst som oftast är en gul lagerlök. Löken består till runt 90 % av vatten och innehåller ungefär 5 % socker plus svavelföreningar som ger den råa skärpan; när den steks kokar vattnet bort, cellväggarna faller ihop och sockret karamelliserar samtidigt som aminosyrorna driver Maillardreaktionen. Resultatet är en mörkt gyllenbrun, nästan syltig massa där sötma och en lätt bitterhet balanserar varandra. I svenskt kök är den basen i löksmör, i stuvad lök till lever och i grytor, och den går att lägga på smörgås eller i paj. Metodbladen skiljer på den snabba pannstekningen vid hög värme och den långsamma sauteringen vid låg — samma lök, två helt olika resultat.

## Research files by cooking method

- [Pan Fry](./caramelized_onions-pan_fry.md)
- [Sauté](./caramelized_onions-saute.md)
## Improvement potential

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Cut profile lacks anatomy — expand the cut profile with anatomical details: where on the animal, which muscle/structure, why it matters for cooking
3. Method file `caramelized_onions-pan_fry.md` copies parent cut profile — rewrite `caramelized_onions-pan_fry.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it
4. Missing Culinary Group D tradition(s) — add Culinary Group D source recipes to method leaf files — each tradition needs at least one recipe across the method files

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
