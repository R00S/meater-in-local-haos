<!-- KCE:CUT
type: cut
slug: pork_cheek
name: Pork Cheek
name_sv: Fläskkind
name_da: Svinekæbe
category: pork
meat: pig
cut_type: Other / Offal
usda_safe_c: 71
usda_safe_f: 160
recommended_doneness: pulled
methods:
- braise
- oven_roast
- pan_fry
- slow_cooker
doneness:
- name: pulled
  target_c: 93
  target_f: 200
  min_c: 88
  min_f: 190
  max_c: 96
  max_f: 205
  usda_safe: true
  recommended: true
improvement_potential: 2047
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 10
rest_time_max: 15
carryover_temp_c: 3
-->
# Pork Cheek — Cut Overview

## Cut profile

Pork cheek (*carrillera de cerdo*, *guanciale di maiale*, *griskind*) is the small dense jaw muscle — roughly 80–120 g per cheek — composed of tightly interleaved fast-twitch fibres permeated by a dense collagen network built up through the animal's constant chewing. This makes it one of the toughest muscles on the pig at rest but one of the most flavourful and texturally rewarding when properly cooked. Intramuscular fat is distributed in thin sheets between the muscle bundles, basting the meat from within during long cooking. Depending on method: braising and slow cooking dissolve the collagen fully into gelatin, producing a spoon-tender or pull-apart result (91–94 °C); oven roasting in shallow liquid gives a caramelised crust with a fork-tender interior (91–93 °C); pan frying with butterflied cheeks creates a quick-crusted result at a lower internal temperature (65–67 °C) where the collagen hasn't converted but the fine-grained fibre structure remains bouncy rather than rubbery. The cut weighs 80–120 g per cheek, making precise probe placement critical.

## Styckesprofil

Fläskkind — spanskt *carrillera*, och *guanciale* när den saltats — är den lilla täta käkmuskeln som genomkorsas av ett tätt kollagennät. Det gör kinden till en av de segaste musklerna på grisen i rå form och en av de mest givande efter lång tillagning, då kollagenet blir gelatin och fettet smälter inifrån. Bräserad eller långkokt blir den skedmör, medan en fjärilad kind som steks snabbt i panna serveras rosa inuti, där fibrerna är spänstiga i stället för gummiartade.

## Research files by cooking method

- [Braise](./pork_cheek-braise.md)
- [Oven Roast](./pork_cheek-oven_roast.md)
- [Pan Fry](./pork_cheek-pan_fry.md)
- [Slow Cooker](./pork_cheek-slow_cooker.md) — 4 sources: RootsandCook (Spanish, LOW 5 h), ArtisanBox (British, Low 7–8 h or High 4–5 h), Where Is My Spoon (German, low about 5 h) and Anna's Family Kitchen (British, slow cooker 4–6 h or a 130 °C oven). All four Group B, which the leaf states; none gives an internal temperature

## Improvement potential

**2047** under `IMPROVEMENT_POTENTIAL_SYSTEM.md` (base 3455 for meat): cut file 128, four leaves at
384 (all four carry four records and pass the four-source gate), 16 leaf records 512, leaf
culinary-group bonus 32 (Group B in the new slow cooker leaf; the other three leaves name no group),
four leaf method descriptions 128, one leaf temperature section 32 (slow cooker only), cut preferred
temperatures 64, safe temperature 32, behaviour 96 (English: the profile compares the cheek at 91–94 °C
with a butterflied cheek at 65–67 °C).

### Improvement priorities

1. Groups A, C and D are missing from all four leaves; the new slow cooker leaf is entirely Group B and says so rather than padding the count
2. The braise, oven roast and pan fry leaves have no temperature section and no group labels, so 12 of the 16 leaf records count zero groups
3. No source on any leaf states an internal temperature for the cheek; the 93 °C `pulled` figure is the cut's own and the fork test is what every page uses
4. `cooking_methods_researched` is still 0 — this pass confirmed slow cooking and found no fifth method the tree lacks, but the full survey has not been written down here

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
