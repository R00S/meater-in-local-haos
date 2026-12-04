<!-- KCE:CUT
type: cut
slug: broccoli
name: Broccoli
name_sv: Broccoli
name_da: Broccoli
category: vegetables
meat: green_vegetables
cut_type: Green Vegetables
methods:
- air_fryer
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
# Broccoli — Cut Overview

## Cut profile

Broccoli (*Brassica oleracea* var. *italica*) sautéed in a hot pan — or stir-fried in a wok — produces golden-blistered florets with a caramelised stem and bright-green colour. The pan must be very hot; broccoli must be completely dry; it should not be crowded. Cooking time: 6–8 minutes. Pull temperature: 78–83 °C (172–181 °F) for tender-crisp, golden broccoli. MEATER probe through the stem of the largest floret.

## Styckesprofil

Broccoli är en kålväxt odlad för sina gröna blomknoppar på en köttig stjälk, och den säljs i svensk butik som helt huvud med stjälk, i buketter och fryst — importerad större delen av året, med svensk och europeisk säsong under sommaren. Huvudet är fast och knaprigt och stjälken mörare och sötare än man tror; skala den grova ytan på stjälken och skär den i skivor, så går den att använda hela vägen upp. Broccolin mår bäst av snabb värme: ångad eller stekt i het panna med olja och vitlök behåller den färg och tuggmotstånd, medan lång kokning gör den grågrön och mjuk. I svenskt kök serveras den till fisk och kyckling, i gratäng med ost och i wok, och stjälkarna blir goda i soppa.

## Research files by cooking method

- [Air Fryer](./broccoli-air_fryer.md)
- [Oven Roast](./broccoli-oven_roast.md)
- [Sauté](./broccoli-saute.md)
- [Steam](./broccoli-steam.md)
## Improvement potential

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Cut profile lacks anatomy — expand the cut profile with anatomical details: where on the animal, which muscle/structure, why it matters for cooking
3. Method file `broccoli-saute.md` copies parent cut profile — rewrite `broccoli-saute.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it
4. Missing Culinary Group D tradition(s) — add Culinary Group D source recipes to method leaf files — each tradition needs at least one recipe across the method files

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
