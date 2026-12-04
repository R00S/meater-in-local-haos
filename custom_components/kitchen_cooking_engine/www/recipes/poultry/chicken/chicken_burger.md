<!-- KCE:CUT
type: cut
slug: chicken_burger
name: Chicken Burger
name_sv: Kycklingburgare
name_da: Kyllingeburger
category: poultry
meat: ground_poultry
cut_type: Ground
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: safe
methods:
- air_fryer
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
improvement_potential: 2494
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 2
rest_time_max: 5
carryover_temp_c: 2
-->
# Chicken Burger — Cut Overview

## Cut profile

Ground chicken burgers are formed patties made from minced chicken, typically 85–93% lean. Because ground poultry must be cooked to a higher internal temperature than whole muscle, and because the meat is lean and prone to drying out, adding binders (egg, breadcrumbs, or cooked rice) helps retain moisture. The air fryer circulates hot air to brown the exterior without deep frying.

Target internal temperature: **165 °F (74 °C)** — USDA minimum for ground poultry

Livsmedelsverket, the Swedish food authority, treats minced meat as cooked through at 70 °C; the USDA threshold for ground poultry is 74 °C (165 °F). The Swedish profile quotes the Swedish figure and keeps the file's 74 °C as the app's target.

## Styckesprofil

Kycklingburgare görs på mald kyckling, oftast 85–93 % mager. Malet kött är blandat rakt igenom, så hela biffen måste upp i temperatur; samtidigt torkar det magra köttet fort, och bindemedel som ägg eller ströbröd hjälper biffen att hålla ihop. Livsmedelsverket räknar färs som genomstekt vid 70 °C. Appens måltemperatur är 74 °C, vilket är USDA:s nivå för malet fjäderfä. Mät i mitten av den tjockaste biffen och vänd en gång.

## Research files by cooking method

- [Air Fryer](./chicken_burger-air_fryer.md)
- [Grill](./chicken_burger-grill.md)
- [Pan Fry](./chicken_burger-pan_fry.md)
## Improvement potential

2494

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Missing Culinary Group A, Culinary Group B and Culinary Group D tradition(s) — add Culinary Group A, Culinary Group B and Culinary Group D source recipes to method leaf files — each tradition needs at least one recipe across the method files
3. Method file `chicken_burger-air_fryer.md` copies parent cut profile — rewrite `chicken_burger-air_fryer.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
