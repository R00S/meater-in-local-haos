<!-- KCE:CUT
type: cut
slug: mutton_shoulder
name: Mutton Shoulder
name_sv: Fårskuldra
name_da: Fårebov
category: game
meat: mutton
cut_type: Mutton
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: pulled
methods:
- braise
- oven_roast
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
improvement_potential: unrated
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 15
rest_time_max: 30
carryover_temp_c: 5
-->
# Mutton Shoulder — Cut Overview

## Cut profile

Mutton shoulder is a heavily worked, intensely flavoured cut from an older animal (12 months or more). The extra age means deeper flavour but also denser connective tissue, requiring longer braising times than lamb — typically 2.5–3.5 hours on the stovetop or 3–4 hours in the oven. When braised low and slow, the shoulder yields incredibly rich, yielding meat that is the centrepiece of Indian korma, Turkish tandır, and Italian stuffed shoulder (spalla) traditions. Mutton benefits from full-bodied braising liquids — wine, yoghurt, spiced stocks — that can stand up to its assertive flavour. The MEATER probe is inserted through the thickest muscle of the shoulder, well away from the shoulder blade bone.

Target internal temperature: **85–90 °C (185–194 °F)** for fall-off-the-bone; mutton shoulder may need 90–95 °C due to the older animal's denser tissue.

## Styckesprofil

Fårskuldra är den hårt arbetade framdelen på ett äldre får, med tät bindväv och kraftig smak. Den är för seg för att stekas till rosa kärna och ska i stället bräseras lågt och länge, eller dras i slow cooker, tills bindväven lösts upp och köttet faller från benet. Kraftfulla vätskor med rödvin, yoghurt eller kryddad fond passar smaken, och kryddningen tål att vara generös. Sond i den tjockaste muskeldelen borta från skulderbladsbenet; detaljen är mör först när den nått 93 °C och fått tid där.

## Research files by cooking method

- [Braise](./mutton_shoulder-braise.md)
- [Oven Roast](./mutton_shoulder-oven_roast.md)
- [Slow Cooker](./mutton_shoulder-slow_cooker.md)
## Improvement potential

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Method file `mutton_shoulder-braise.md` copies parent cut profile — rewrite `mutton_shoulder-braise.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
