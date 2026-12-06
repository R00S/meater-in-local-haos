<!-- KCE:CUT
type: cut
slug: green_beans
name: Green Beans
name_sv: Haricots verts
name_da: Grønne bønner
category: vegetables
meat: green_vegetables
cut_type: Green Vegetables
methods:
- boil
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
# Green Beans — Cut Overview

## Cut profile

Green beans (*Phaseolus vulgaris* and *Vigna unguiculata* — runner beans, French haricots verts, yard-long beans) boiled is the classic preparation in French haute cuisine, American home cooking, and the base technique in almost every global kitchen that uses fresh green beans. The target for boiled green beans is bright-green and tender-crisp: 78–82 °C (172–180 °F) inside the bean. Overcooked beans turn army-green, drab and mushy at 88+ °C. The classic French technique is to boil rapidly in a large quantity of salted water (blanching) for 3–5 minutes, then shock in ice water (*refresh*) to stop cooking and fix the bright green. MEATER probe: insert horizontally through the side of the longest/thickest bean at the mid-point; the probe must be in the water and not reading ambient air.

## Styckesprofil

Haricots verts är den späda, gröna brytbönan som i svensk butik säljs färsk i påse, fryst och ibland som bredare vaxbönor; den är en omogen balja av *Phaseolus vulgaris* med tunna, ätbara skal och små bönor inuti. Bönorna är fasta och knapriga råa och mjuknar snabbt av värme — de ska koka eller ångas kort och vara genomvarma men fortfarande spänstiga, annars tappar de både färg och tuggmotstånd. I svenskt kök kokas de till stekt kött och till högtidsbord, steks i smör med vitlök eller rostas i ugn med olja och salt. Skölj dem i kallt vatten efter kokning om de ska serveras senare, så stannar den gröna färgen och krispigheten.

## Research files by cooking method

- [Boil](./green_beans-boil.md)
- [Oven Roast](./green_beans-oven_roast.md)
- [Sauté](./green_beans-saute.md)
- [Steam](./green_beans-steam.md)
## Improvement potential

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Cut profile lacks anatomy — expand the cut profile with anatomical details: where on the animal, which muscle/structure, why it matters for cooking
3. Method file `green_beans-boil.md` copies parent cut profile — rewrite `green_beans-boil.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it
4. Missing Culinary Group D tradition(s) — add Culinary Group D source recipes to method leaf files — each tradition needs at least one recipe across the method files

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
