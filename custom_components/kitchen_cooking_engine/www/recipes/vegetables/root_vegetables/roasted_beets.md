<!-- KCE:CUT
type: cut
slug: roasted_beets
name: Roasted Beets
name_sv: Rostade rödbetor
name_da: Bagte rødbeder
category: vegetables
meat: root_vegetables
cut_type: Root Vegetables
methods:
- oven_roast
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
improvement_potential: unrated
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 3
-->
# Roasted Beets — Cut Overview

## Cut profile

Whole beetroot (*Beta vulgaris*) oven-roasted, still in the skin, at 190–200 °C is the most flavour-preserving technique for beets: the skin protects the flesh from direct heat, preventing the water-soluble betalain pigments (which give beets their vibrant red-purple colour) from leaching out, as they would during boiling. Small-to-medium beets (7–10 cm diameter) take 50–70 minutes; large beets (>10 cm) take 70–90 minutes. Individual foil-wrapped beets cook slightly faster. Pull temperature: 92–96 °C (198–205 °F) at the thickest centre — at this point a skewer inserts with no resistance. MEATER probe inserted through the root end into the geometric centre.

## Styckesprofil

Rödbetan säljs i svensk butik hela året, med svensk skörd från sensommaren, och kommer både som röd, gul och randig sort — den röda är den vanliga, med hög sockerhalt och kraftig jordig smak. Den rostas bäst hel och oskalad, eftersom skalet skyddar mot direkt värme och håller kvar både sötma och den djupa röda färgen; när den är mjuk går skalet lätt att skrapa bort med händerna. I svenskt kök blir den inlagd till sillsallad och smörgåsbord, rödbetssallad med äpple och grädde, och rostade klyftor till getost och honung. Färgen färgar allt den kommer i kontakt med, så använd handskar när du skalar och skär den på egen skärbräda.

## Research files by cooking method

- [Oven Roast](./roasted_beets-oven_roast.md)
## Improvement potential

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Cut profile lacks anatomy — expand the cut profile with anatomical details: where on the animal, which muscle/structure, why it matters for cooking
3. Method file `roasted_beets-oven_roast.md` copies parent cut profile — rewrite `roasted_beets-oven_roast.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it
4. Missing Culinary Group A tradition(s) — add Culinary Group A source recipes to method leaf files — each tradition needs at least one recipe across the method files

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
