<!-- KCE:CUT
type: cut
slug: chicken_breast
name: Chicken Breast
name_sv: Kycklingfilé
name_da: Kyllingebryst
category: poultry
meat: chicken
cut_type: Breast
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: safe
methods:
- air_fryer
- grill
- oven_bake
- oven_roast
- pan_sear
- sous_vide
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
improvement_potential: 1422
cooking_methods_researched: 6
quality_assessed: 2026-04-29
rest_time_min: 3
rest_time_max: 5
carryover_temp_c: 3
-->
# Chicken Breast — Cut Overview

## Cut profile

Chicken breast is the *pectoralis major* muscle — the largest muscle of the bird, positioned on the sternum. Because domesticated chickens rarely fly or flap vigorously, this muscle has almost no connective tissue or intramuscular fat. It is white meat: lower myoglobin content, lighter colour, leaner composition, and a more delicate flavour than dark meat. Typical uncooked weight: 170–280 g per single breast (boneless, skinless). Thicker breasts often have an uneven cross-section that creates doneness gradients — the thick end overcooks before the thin end is safe. The USDA minimum safe temperature is 74 °C (165 °F); at this temperature white meat is cooked through but not dry if pulled immediately.

## Styckesprofil

Kycklingfilé är bröstmuskeln (*pectoralis major*) på kycklingen — den stora, vita muskel som ligger på bröstbenet. Den har varken bindväv eller insprängt fett att tala om, vilket är både dess styrka och dess svaghet: filén är mild och mör, men tål knappt någon överkokning. I svensk butik säljs den benfri och skinnfri, oftast i bitar på 170–280 gram, och den tjocka änden blir lätt torr innan den tunna är färdig. Måltemperatur i appen är 74 °C, mätt i den tjockaste delen — ta ut filén där och låt eftervärmen ta det sista. Enligt Livsmedelsverket är det för helt kött ytan som avgör säkerheten, medan innertemperaturen är en smakfråga.

## Research files by cooking method

- [Air Fryer](./chicken_breast-air_fryer.md)
- [Grill](./chicken_breast-grill.md)
- [Oven Bake](./chicken_breast-oven_bake.md)
- [Pan Sear](./chicken_breast-pan_sear.md)
- [Oven Roast](./chicken_breast-oven_roast.md)
- [Sous Vide](./chicken_breast-sous_vide.md) *(3 pages, gate open)*

## Improvement potential

**1422** — the base for this category is 3350.
The improvement potential falls as the file gains data, so a lower number means less is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 488 leaves (five at the gate, sous vide at three
pages), 768 records (twenty-four), 64 culinary groups, 192 method descriptions, 192 numeric temperature
sections, 64 cut temperatures, 32 safe temperature, 0 behaviour.

All six declared methods now have a leaf, which makes this the most complete chicken cut in the tree. The oven
roast leaf is the best of them: five records, 400–425 °F, and a weight table that doubles the time from a
140 g breast to a 340 g one. The sous vide leaf is the most interesting: it is the only place in the cut where
the water temperature is the pull temperature, and it puts the useful range at 63–66 °C, eleven degrees below
the cut's recommendation.

That disagreement is the cut's largest open question. A breast cooked sous vide at 74 °C is firm and stringy by
the pages' own descriptions, so the app's single `safe` band cannot serve both methods.

### Improvement priorities

1. `chicken_breast-sous_vide.md` — one independent page owed for the gate; two of the three come from one
   writer.
2. `doneness_conflict:sous_vide` — 63–66 °C recommended by the pages, 74 °C by the cut. The cut file needs a
   method-aware note; this pass records the conflict and does not resolve it.
3. `groups_unlabelled` — air fryer, grill, oven bake and pan sear carry records with no `Culinary Group` label,
   so four of the six leaves earn zero groups.
4. Group D absent — the oven roast leaf's D label is the only one; a Scandinavian or Polish breast record would
   make it real.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*

## Data state and gaps

<!-- ledger-state: leaves=6 sources=24 silent=0 silent_leaves=0 methods=air_fryer,grill,oven_bake,oven_roast,pan_sear,sous_vide -->

State on 2026-12-12: six leaves, twenty-four records, five leaves at the gate and one at three pages.

| gap | status | evidence | effort | yield |
|---|---|---|---|---|
| `leaf_below_gate:sous_vide` | open | three pages, two from one writer | S | one independent sous-vide page |
| `doneness_conflict:sous_vide` | open | pages recommend 63–66 °C; cut recommends 74 °C | M | a method-aware doneness note in the cut file |
| `groups_unlabelled` | open | four leaves name no `Culinary Group` | S | relabel the records from their pages |
| `groups_a_c_absent` | open | no Group A or C record in any leaf | L | one of each |
