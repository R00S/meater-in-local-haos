<!-- KCE:CUT
type: cut
slug: chicken_leg
name: Chicken Leg / Drumstick
name_sv: Kycklingklubba
name_da: Kyllingeunderlår
category: poultry
meat: chicken
cut_type: Dark Meat
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: dark_meat_optimal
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
- name: dark_meat_optimal
  target_c: 77
  target_f: 170
  min_c: 74
  min_f: 165
  max_c: 82
  max_f: 180
  usda_safe: true
  recommended: true
improvement_potential: 2166
cooking_methods_researched: 3
quality_assessed: 2026-04-29
rest_time_min: 3
rest_time_max: 5
carryover_temp_c: 3
-->
# Chicken Leg / Drumstick — Cut Overview

## Cut profile

The chicken leg comprises the thigh (femur bone and surrounding muscle) and the drumstick (tibiotarsus bone and surrounding muscle). In retail, *drumstick* refers specifically to the lower section below the knee joint; *leg quarter* includes the thigh. Both are dark meat, characterised by higher myoglobin content, more intramuscular fat, and significantly more connective tissue (collagen) than breast. This composition makes the leg the most forgiving chicken cut to cook — it does not dry out at safe temperatures, and improves in texture as temperature rises from 165 °F (74 °C) to 175–180 °F (79–82 °C) as collagen converts to gelatin.

The drumstick has a single bone (tibia/fibula) with a club-shaped muscle mass around it. The bone conducts heat and can make the innermost meat near the joint run slightly below the surface temperature. The MEATER probe is inserted from the meaty end along the bone axis, into the largest muscle mass, avoiding the bone itself.

## Styckesprofil

Kycklingklubban är hela benet — låret kring lårbenet och den smalare underdelen kring skenbenet — och räknas som mörkt kött. Det har mer myoglobin, mer fett och betydligt mer bindväv än bröstet, vilket gör klubban till den mest förlåtande delen av kycklingen: den torkar inte vid måltemperaturen och blir mörare, inte sämre, när temperaturen stiger och bindväven övergår till gelé. I svensk butik säljs den färsk eller fryst, ofta marinerad, och skinnet ska sitta kvar — det är där fettet och krispet finns. Måltemperatur i appen är 74 °C som lägsta nivå, 79 °C om du vill ha den riktigt mör. Sond i den köttigaste delen, längs benet men inte emot det.

## Research files by cooking method

- [Air Fryer](./chicken_leg-air_fryer.md)
- [Grill](./chicken_leg-grill.md)
- [Oven Roast](./chicken_leg-oven_roast.md)

## Improvement potential

**2166** — the base for this category is 3350.
The improvement potential falls as the file gains data, so a lower number means less is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 288 leaves (three at the gate), 416 records
(thirteen), 64 culinary groups, 96 method descriptions, 96 numeric temperature sections, 64 cut temperatures,
32 safe temperature, 0 behaviour.

All three declared methods now have a leaf at the gate, and the two new ones are among the most consistent in
the chapter: five air-fryer records all end at 165 °F with two aiming at 175 °F, and four grill records all end
at 165 °F with one giving 175–185 °F as chef practice.

The 30 °C spread of air-fryer heat is the useful finding: the same leg needs 18 minutes at 205 °C and 40 at
175 °C, and the pages that use the lower heat call it the safer of the two.

### Improvement priorities

1. Group C and D absent — a Moroccan, Nigerian or Lebanese drumstick record and a Polish or Swedish one. The
   cut file has named both gaps for three passes.
2. `chicken_leg-oven_roast.md` group labels — the four records carry no `Culinary Group` label in the text
   read, so they earn zero groups; the cut file's own note claims A, B and D.
3. `well_done_unsupported` — the cut recommends 79 °C for dark meat, and only one of the nine records supports
   a figure above 175 °F.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*

## Data state and gaps

<!-- ledger-state: leaves=3 sources=13 silent=0 silent_leaves=0 methods=air_fryer,grill,oven_roast -->

State on 2026-12-12: three leaves, thirteen records, every declared method at or above the gate.

| gap | status | evidence | effort | yield |
|---|---|---|---|---|
| `groups_c_d_absent` | open | new leaves are Group B only; oven roast names no labels | L | one Group C and one Group D record |
| `well_done_unsupported` | open | 79 °C recommended; one of thirteen records gives 175–185 °F | M | a dark-meat doneness decision across methods |
