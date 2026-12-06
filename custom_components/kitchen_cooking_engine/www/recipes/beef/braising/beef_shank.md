<!-- KCE:CUT
type: cut
slug: beef_shank
name: Beef Shank / Osso Buco
name_sv: Oxlägg
name_da: Okseskank / osso buco
category: beef
meat: cow
cut_type: Braising Cuts
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: pulled
methods:
- braise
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
rest_time_min: 10
rest_time_max: 15
carryover_temp_c: 3
-->
# Beef Shank / Osso Buco — Cut Overview

## Cut profile

Beef shank is the lower portion of the front (foreshank) or hind (hindshank) leg, structurally one of the most aggressively-worked muscles in the carcass: the constant motion of walking and standing builds dense bundles of muscle fibre wrapped in thick sheets of connective tissue, with a substantial central marrow bone running through cross-cut steaks (the *osso buco* preparation). Raw shank is among the toughest cuts in the animal; braised slowly for 3–4 hours at 85–95 °C, the connective tissue dissolves into rich gelatin, the marrow renders into the sauce, and the muscle becomes pull-apart tender. The bone-in cross-cut section holds shape because the connective-tissue ring around the muscle keeps it bound during the cook. Carryover is negligible — the surrounding liquid buffers temperature swings.

## Styckesprofil

Oxlägg är läggen från frambenet — i svensk styckning framlägget, alltså den nedre delen av benet där senor och bindväv dominerar och köttet sitter i täta knippen kring märgbenet. Det är en av de mest arbetade musklerna på djuret och därför en av de segaste detaljerna i rå form. Vid lång brässering, tre till fyra timmar i 85–95 °C, löses bindväven till gelatin, märgen smälter ut i såsen och köttet blir trådigt och lätt att dra isär. Skivor med ben — det italienska snittet för osso buco — håller formen tack vare bindvävsringen runt muskelköttet. Eftervärmningen är försumbar eftersom den omgivande vätskan jämnar ut temperaturen.

## Research files by cooking method

- [Braise](./beef_shank-braise.md)
- [Slow Cooker](./beef_shank-slow_cooker.md)
## Improvement potential

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Method file `beef_shank-braise.md` copies parent cut profile — rewrite `beef_shank-braise.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
