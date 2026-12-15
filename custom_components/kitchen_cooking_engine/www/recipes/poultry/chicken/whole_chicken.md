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
improvement_potential: 2246
cooking_methods_researched: 3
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

**2246** — the base for this category is 3350.
The improvement potential falls as the file gains data, so a lower number means less is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 208 leaves (grill and oven roast at the gate,
air fryer short at two records, smoker empty), 320 records (ten), 64 culinary groups, 96 method descriptions,
96 numeric temperature sections, 64 cut temperatures, 32 safe temperature, 96 behaviour (the English profile
reasons across the 74 °C breast and 79 °C thigh).

All three declared methods now have a leaf, and the grill leaf is the strongest: four records, an hour at
350–450 °F indirect, and four different finishing figures that the leaf records instead of averaging. The air
fryer leaf stands at two records and says so at the top. `whole_chicken-smoker.md` is still empty.

The cut's own contradiction is untouched: the breast wants 165 °F and the thigh 175–185 °F, and only the
Safeway guide gives the higher figure for dark meat.

### Improvement priorities

1. `whole_chicken-air_fryer.md` — two records owed for the gate. Leads: a second basket-size page, a British
   air-fryer chart with a per-kilogram rate.
2. `whole_chicken-smoker.md` — the gate is untouched; four fetched smoked-whole-bird records are owed.
3. Group A and D absent — a Chinese *white cut chicken*, a Thai grilled bird, or a Swedish roast chicken record
   would close the two traditions the cut file names.
4. `oven_roast` group labels — the four records in `whole_chicken-oven_roast.md` carry no `Culinary Group`
   label in the text read, so they earn zero groups.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*

## Data state and gaps

<!-- ledger-state: leaves=4 sources=10 silent=0 silent_leaves=1 methods=air_fryer,grill,oven_roast -->

State on 2026-12-12: four leaves, ten records in three of them, and `whole_chicken-smoker.md` still without a
record.

| gap | status | evidence | effort | yield |
|---|---|---|---|---|
| `leaf_below_gate:air_fryer` | open | two records (The Kitchn, AirFriers.org) | M | two more whole-bird air-fryer pages |
| `leaf_without_records:smoker` | open | no source recipe | L | four fetched smoking records |
| `groups_a_d_absent` | open | all labelled records are Group B | L | one Group A and one Group D record |
| `breast_thigh_split` | recorded | grill leaf gives 165/170 °F and 175–185 °F for dark meat; the cut recommends 79 °C in the thigh | — | no repair, the split is real |
