<!-- KCE:CUT
type: cut
slug: tomahawk
name: Tomahawk Steak
name_sv: Tomahawk
name_da: Tomahawkbøf
category: beef
meat: cow
cut_type: Steaks
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- charcoal_grill
- grill
- oven_roast
- pan_sear
- sous_vide
doneness:
- name: rare
  target_c: 49
  target_f: 120
  min_c: 46
  min_f: 115
  max_c: 52
  max_f: 125
  usda_safe: false
- name: medium_rare
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
  recommended: true
- name: medium
  target_c: 60
  target_f: 140
  min_c: 57
  min_f: 135
  max_c: 63
  max_f: 145
  usda_safe: false
- name: medium_well
  target_c: 66
  target_f: 150
  min_c: 63
  min_f: 145
  max_c: 68
  max_f: 155
  usda_safe: true
- name: well_done
  target_c: 71
  target_f: 160
  min_c: 68
  min_f: 155
  max_c: 77
  max_f: 170
  usda_safe: true
improvement_potential: 2271
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-12-12
rest_time_min: 10
rest_time_max: 15
carryover_temp_c: 5
-->
# Tomahawk Steak — Cut Overview

## Cut profile

The tomahawk over charcoal is the premier outdoor cooking experience — the enormous bone handle allows it to stand upright beside the coals for resting. Charcoal-grilled tomahawk requires the same reverse-sear principle as gas grill: indirect heat to bring the core up safely, then direct high heat for the crust. The Maillard reaction on the fat-cap over charcoal produces flavour compounds unavailable from gas. Use hardwood charcoal (oak, holm oak, beech) for best flavour.

Target internal temperatures (charcoal grill):
- Medium-rare: **core 55–57 °C (131–135 °F)** · pull at **52–54 °C (126–129 °F)**
- Medium: **core 60–63 °C (140–145 °F)**

## Styckesprofil

Svenskt Kött beskriver tomahawk som en skiva entrecôte med ett extra långt ben utstyckat, och namnet kommer från den amerikanska stridsyxan. Det är alltså samma möra, djupt marmorerade entrecôtekött som i en vanlig entrecôte, men skuret 5–8 cm tjockt och 1,2–1,8 kg, vilket gör att bara hög värme ger bränd yta och rå kärna. Det långa revbenet är framför allt en presentationseffekt; köttet och smaken är entrecôtens. Metoden som fungerar är därför omvänd searing: indirekt värme tills kärnan ligger nära målet och sedan en hård bryning för skorpan. Sonden placeras i den tjockaste delen av köttet, bort från benet, och eftervärmningen är omkring 5 °C för ett exemplar i den här storleken.

## Research files by cooking method

- [Charcoal Grill](./tomahawk-charcoal_grill.md)
- [Grill](./tomahawk-grill.md)
- [Oven Roast](./tomahawk-oven_roast.md) — 4 sources after 2026-12-12 (DE, AU, IT, ZA), with a temperature consensus section
- [Pan Sear](./tomahawk-pan_sear.md)
- [Sous Vide](./tomahawk-sous_vide.md)
## Improvement potential

2271

Improvement potential measured 2026-12-12 under `IMPROVEMENT_POTENTIAL_SYSTEM.md`, base 3455 (meat), threshold 8. One of the five leaves meets the 4–6-source gate (`oven_roast`, four sources after the 2026-12-12 pass); the other four hold three sources each and count as unfinished. Leaf recipe rows total 16, leaf culinary-group instances 6 (B and D in `charcoal_grill`, B and C in `oven_roast`, B in `pan_sear` and `sous_vide`; `grill` has no verifiable tradition label in its rows). No leaf carries a method description and only `oven_roast` carries a numeric temperature discussion, so 32-point rows stand open on four leaves. The cut file holds no recipes of its own and its own `## Cut profile` still describes charcoal rather than the cut — that is the largest single piece of work left.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Missing Culinary Group A and Culinary Group C tradition(s) — add Culinary Group A and Culinary Group C source recipes to method leaf files — each tradition needs at least one recipe across the method files
3. Method file `tomahawk-charcoal_grill.md` copies parent cut profile — rewrite `tomahawk-charcoal_grill.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it. The same applies to this cut file's own `## Cut profile`, which still describes charcoal rather than the cut
4. `charcoal_grill`, `grill`, `pan_sear` and `sous_vide` hold three sources each and need one more to reach the 4–6-source gate

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
