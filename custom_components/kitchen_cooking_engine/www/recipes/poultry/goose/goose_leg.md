<!-- KCE:CUT
type: cut
slug: goose_leg
name: Goose Leg
name_sv: Gåsklubba
name_da: Gåseunderlår
category: poultry
meat: goose
cut_type: Goose
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: dark_meat_optimal
methods:
- braise
- oven_roast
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
- name: dark_meat_optimal
  target_c: 77
  target_f: 170
  min_c: 74
  min_f: 165
  max_c: 82
  max_f: 180
  usda_safe: true
  recommended: true
improvement_potential: unrated
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 10
rest_time_max: 15
carryover_temp_c: 4
-->
# Goose Leg — Cut Overview

## Cut profile

Goose legs are large, tough, highly flavoured cuts rich in connective tissue and intramuscular fat. Braising — browning the legs in fat, then cooking them submerged or partially submerged in aromatic liquid at low heat for 2–3 hours — is the optimal method for transforming this tough cut into fork-tender, fall-off-the-bone meat. The collagen-rich connective tissue converts to gelatin above 160 °F, but the most tender, succulent results come at 175–185 °F (79–85 °C) after extended braising. USDA minimum for poultry is 165 °F. Unlike duck confit, braising adds moisture; the braising liquid becomes a rich, gelatin-laden sauce.

Target internal temperature: **175–185 °F (79–85 °C)** — well above USDA minimum; extended time at this temperature melts collagen and produces best texture. Minimum safe: 165 °F (74 °C).

## Styckesprofil

Gåsklubban — hela benet med lår och underben — är ett stort, segt och mycket smakrikt snitt med tjock bindväv och rejält med fett, och det blir aldrig mört av snabb tillagning. Bräsering är den klassiska metoden: brynt i fett, sedan några timmar i aromatisk vätska på låg värme, där bindväven bryts ner och vätskan blir en gelérik sås. Skinnet kan krispas separat mot slutet. Måltemperatur i appen är 74 °C som lägsta nivå, 77 °C om du vill att köttet ska släppa benet. Mät i den köttigaste delen, inte mot benet.

## Research files by cooking method

- [Braise](./goose_leg-braise.md)
- [Oven Roast](./goose_leg-oven_roast.md)
## Improvement potential

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Missing Culinary Group B and Culinary Group C tradition(s) — add Culinary Group B and Culinary Group C source recipes to method leaf files — each tradition needs at least one recipe across the method files
3. Method file `goose_leg-braise.md` copies parent cut profile — rewrite `goose_leg-braise.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
