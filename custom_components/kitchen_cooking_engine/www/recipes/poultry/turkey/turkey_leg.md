<!-- KCE:CUT
type: cut
slug: turkey_leg
name: Turkey Leg
name_sv: Kalkonklubba
name_da: Kalkununderlår
category: poultry
meat: turkey
cut_type: Turkey
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: dark_meat_optimal
methods:
- oven_roast
- smoker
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
improvement_potential: 2190
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 10
rest_time_max: 15
carryover_temp_c: 4
-->
# Turkey Leg — Cut Overview

## Cut profile

The turkey leg (drumstick) is the lower segment of the bird's hind limb — the tibia and
fibula with surrounding dark-meat muscles from the knee joint to the ankle. It is the most
exercise-intensive portion of the turkey, resulting in dense, red, high-myoglobin meat with
significant connective tissue. The single central bone runs the full length; the surrounding
muscle is thick (450–900 g / 1–2 lbs per leg).

**Temperature**: All culinary traditions worldwide agree on the same doneness target:
- **USDA safe minimum**: 74 °C / 165 °F — also the culinary preferred target for turkey leg
- **Dark meat optimal**: 77–82 °C / 170–180 °F — slightly more tender
- Unlike steak or salmon, there is no "medium-rare" target for turkey; it is universally cooked to USDA minimum.

**Probe placement**: Insert from the side of the drum (not the end), angling toward the
geometric centre of the thickest muscle mass. Keep the tip at least 1 cm from the central
tibia bone, which conducts heat faster than the surrounding meat and gives falsely high readings.

## Styckesprofil

Kalkonklubban är den nedre delen av benet — skenbenet med omgivande mörkt kött — och det mest arbetade partiet på fågeln. Köttet är djupt rött, fibrigt och rikt på bindväv, och klubban är stor: ofta ett halvt kilo per styck. Den blir bäst av långsam värmebehandling där bindväven hinner brytas ner, och den tål att gå över måltemperaturen utan att torka. Måltemperatur i appen är 74 °C som lägsta nivå, 77 °C för mörare kött. Sond från sidan in mot mitten av den köttigaste delen, minst en centimeter från benet.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| oven_roast | turkey_leg-oven_roast.md | ✅ 4 sources (Groups B, C, D×2; Group A gap noted) |
| smoker | turkey_leg-smoker.md | ⚠️ 3 sources (US ×2, Jamaican jerk) — short of the four-record floor; rebuild 2026-12-15 |

## Improvement potential

2190

Improvement potential measured 2026-12-15 under the current system: base 3350 (poultry) − (cut 128 + one finished leaf 96 + one short leaf 8 + 7 leaf recipes 224 + 5 leaf groups 160 + 2 leaf descriptions × 2 languages 128 + 1 leaf temperature discussion 32 + 3 leaf behaviour descriptions 96 + cut preferred temperatures 64 + safe temperature 32 + cut behaviour 192) = **2190**.

### Improvement priorities

1. The smoker leaf has three fetched records (Hey Grill Hey, The Black Peppercorn, 84th&3rd) and remains one short of the four-record floor. Add an Asian or European smoked turkey leg if found.
2. Group A is still missing from the oven leaf. A Group A oven record would widen the cut's coverage.
3. The oven leaf remains the main numeric source (four records with a consensus table); the smoker leaf's three records publish 175 °F, 180 °F and 75 °C.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
