<!-- KCE:CUT
type: cut
slug: roasted_garlic
name: Roasted Garlic
name_sv: Rostad vitlök
name_da: Bagt hvidløg
category: vegetables
meat: alliums
cut_type: Alliums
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
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 2
-->
# Roasted Garlic — Cut Overview

## Cut profile

Whole garlic heads (*Allium sativum*) oven-roasted are entirely transformed: the sharp, pungent raw allicin flavour mellows over 35–50 minutes at 180–200 °C into a sweet, nutty, spreadable paste. The papery outer skin chars slightly; the cloves themselves absorb their own concentrated sugars and caramelise within their individual sheaths. The classic preparation exposes the cloves by slicing the top off a whole head, drizzling with olive oil, and wrapping in foil or placing cut-side-up in a small dish. Internal clove temperature at full softness is 90–96 °C (194–205 °F). A MEATER probe is inserted from the top of the head, between two central cloves, to the geometric centre of the head.

## Styckesprofil

Rostad vitlök är en beredning av hela vitlökshuvuden, och det är samma vitlök som svensk handel säljer i nät eller lös — oftast importerad från Spanien eller Argentina, eftersom svenskodlad vitlök är en liten och säsongsbunden post. Rå vitlök smakar skarpt av allicin, men under 35–50 minuter i ugn vid 180–200 °C mjuknar den till en söt, nötig pasta som går att breda på bröd och röra ned i aioli, dressingar och smör. Skalet skyddar klyftorna, som karamelliserar i sina egna hinnor, medan det pappersaktiga ytterskalet får lite färg. Skär av toppen på huvudet, ringla över olivolja och linda in det i folie eller ställ det i en liten form med snittytan uppåt.

## Research files by cooking method

- [Oven Roast](./roasted_garlic-oven_roast.md)
## Improvement potential

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Cut profile lacks anatomy — expand the cut profile with anatomical details: where on the animal, which muscle/structure, why it matters for cooking
3. Method file `roasted_garlic-oven_roast.md` copies parent cut profile — rewrite `roasted_garlic-oven_roast.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it
4. Missing Culinary Group D tradition(s) — add Culinary Group D source recipes to method leaf files — each tradition needs at least one recipe across the method files

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
