<!-- KCE:CUT
type: cut
slug: whole_chicken
name: Whole Chicken
name_sv: Hel kyckling
name_da: Hel kylling
category: poultry
meat: chicken
cut_type: Whole
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: thigh_optimal
methods:
- air_fryer
- grill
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
- name: thigh_optimal
  target_c: 79
  target_f: 175
  min_c: 77
  min_f: 170
  max_c: 85
  max_f: 185
  usda_safe: true
  recommended: true
improvement_potential: unrated
cooking_methods_researched: 1
quality_assessed: 2026-04-29
rest_time_min: 10
rest_time_max: 20
carryover_temp_c: 5
-->
# Whole Chicken — Cut Overview

## Cut profile

A whole chicken is a complete bird — comprising breast meat (white, lean *pectoralis major*), thighs (*biceps femoris* and surrounding dark meat), drumsticks, wings, and the backbone, all connected by skin. The fundamental cooking challenge with a whole bird is the simultaneous presence of two very different muscle types: white breast meat, which dries out if taken above 165 °F (74 °C), and dark thigh/drumstick meat, which benefits from reaching 170–175 °F (77–79 °C) to convert collagen to gelatin. The temperature differential between breast and thigh at the moment of pulling is typically 5–15 °C.

Techniques to manage this differential include: starting the bird breast-side down, trussing to compact the bird and slow the breast, using a high-temperature start to colour the skin before reducing heat, and inserting the probe into the thigh (the slowest-cooking part) rather than the breast. Carryover for a whole 1.5–2 kg bird is 4–7 °C in the breast and 3–5 °C in the thigh.

## Styckesprofil

En hel kyckling rymmer två helt olika köttslag: det magra, vita bröstet som torkar strax över måltemperaturen, och de feta, bindvävsrika låren som tvärtom blir bättre av att gå lite längre. Skillnaden brukar ligga på fem till femton grader när fågeln tas ut, och hela hantverket går ut på att hantera den: bröstsidan nedåt första delen av tiden, sammanbunden fågel och sonden i låret i stället för i bröstet. En kyckling på omkring 2 kg tar oftast en dryg timme i ugn. Måltemperatur i appen är 74 °C i bröstet och 79 °C i låret — mät i låret, det är den långsammaste delen. Enligt Livsmedelsverket är det för helt kött ytan som avgör säkerheten; innertemperaturen är en smakfråga.

## Research files by cooking method

- [`whole_chicken-oven_roast.md`](whole_chicken-oven_roast.md) — 4 sources: Group B (Jessica Gavin/American, BBC Good Food/British, Natasha's Kitchen/Ukrainian-American counted as Group B), Group C (Suzy Karadsheh/Egyptian)

## Improvement potential

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

### Improvement priorities

1. Cooking methods not researched — survey all methods for whole chicken; update `methods:` list; set `cooking_methods_researched: 1`
2. Air fryer and grill leaves missing — create with verified sources
3. Group A tradition missing — find a Chinese, Japanese, Korean, or Indian whole-chicken recipe
4. Group D tradition missing — find a Swedish, Polish, Baltic, or Slavic whole-chicken recipe

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
