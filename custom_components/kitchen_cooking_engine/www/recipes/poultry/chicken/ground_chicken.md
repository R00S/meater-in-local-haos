<!-- KCE:CUT
type: cut
slug: ground_chicken
name: Ground Chicken
name_sv: Kycklingfärs
name_da: Hakket kyllingekød
category: poultry
meat: ground_poultry
cut_type: Ground
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: safe
methods:
- braise
- grill
- pan_fry
doneness:
- name: safe
  target_c: 74
  target_f: 165
  min_c: 74
  min_f: 165
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
improvement_potential: unrated
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 2
rest_time_max: 3
carryover_temp_c: 2
-->
# Ground Chicken — Cut Overview

## Cut profile

Ground chicken braised in liquid is a moist-heat method that keeps the lean meat from drying out and develops a flavourful sauce simultaneously. Because ground poultry is mixed throughout with bacteria (unlike whole muscle), every part of the meat must reach safe temperature. Braising is forgiving — the surrounding liquid prevents the meat from going above 212 °F (100 °C), but interior temp still easily exceeds 165 °F (74 °C) with adequate cooking time.

Target internal temperature: **165 °F (74 °C)** — USDA minimum for ground poultry; visual: no pink inside

Livsmedelsverket, the Swedish food authority, treats minced meat as cooked through at 70 °C; the USDA threshold for ground poultry is 74 °C (165 °F). The Swedish profile quotes the Swedish figure and keeps the file's 74 °C as the app's target.

## Styckesprofil

Kycklingfärs är mald kyckling — oftast av lår och skinn, eftersom bröstfärs blir torr — och säljs färsk eller fryst i svenska butiker. Färs är blandad rakt igenom, till skillnad från en hel bit, så hela massan måste upp i temperatur; det gör färsen till den del av kycklingen där temperaturen är minst förhandlingsbar. Bräserad i vätska hålls den under kokpunkten och blir saftig, medan pannan kräver omrörning och korta steg. Livsmedelsverket räknar färs som genomstekt vid 70 °C. Appens måltemperatur är 74 °C.

## Research files by cooking method

- [Braise](./ground_chicken-braise.md)
- [Grill](./ground_chicken-grill.md)
- [Pan Fry](./ground_chicken-pan_fry.md)
## Improvement potential

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Missing Culinary Group B and Culinary Group D tradition(s) — add Culinary Group B and Culinary Group D source recipes to method leaf files — each tradition needs at least one recipe across the method files
3. Method file `ground_chicken-braise.md` copies parent cut profile — rewrite `ground_chicken-braise.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
