<!-- KCE:CUT
type: cut
slug: turbot
name: Turbot
name_sv: Piggvar
name_da: Pighvar
category: fish
meat: white_fish
cut_type: White Fish
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- pan_sear
- oven_bake
- grill
- sous_vide
doneness:
- name: medium_rare
  target_c: 49
  target_f: 120
  min_c: 46
  min_f: 115
  max_c: 52
  max_f: 126
  usda_safe: false
- name: medium
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
- name: well_done
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 66
  max_f: 150
  usda_safe: true
  recommended: true
improvement_potential: 1678
cooking_methods_researched: 4
quality_assessed: 2026-05-31
rest_time_min: 0
rest_time_max: 3
carryover_temp_c: 2
-->
# Turbot — Cut Overview

## Cut profile

Turbot (*Scophthalmus maximus*, Swedish: piggvar, German: Steinbutt, French: turbot, Dutch: tarbot, Norwegian: piggvar) is a large, diamond-shaped flatfish of the family Scophthalmidae and one of the most prized and expensive food fish in Europe. It is found in the North Sea, Baltic Sea, and North Atlantic and is both wild-caught and farmed (mainly in Spain, France, and Norway). The flesh is brilliant white, very firm, lean (1–2 g fat per 100 g), and richly flavoured — considered by many chefs to be the finest European flatfish. Turbot is sold whole (2–8 kg) or as thick portioned fillets; the thick, gelatinous skin and bones are rich in collagen and add flavour when the fish is cooked on the bone. Pan-searing thick turbot fillets or steaks in butter until golden is the classic restaurant preparation (*turbot meunière*). Oven-roasting whole or portioned on the bone in butter is traditional in French and British fine dining. Grilling over charcoal is popular in Spain (*rodaballo a la parrilla*). Sous vide at 52–54 °C produces luxurious, silky results. Probe placement: insert from the thickest edge of the fillet or steak into the centre, avoiding the central bone on whole fish.

## Styckesprofil

Piggvar (*Scophthalmus maximus*) är en stor, diamantformad plattfisk och en av Europas dyraste och mest uppskattade matfiskar, med odling i Spanien, Portugal och Frankrike. Köttet är kritvitt, mycket fast, magert (1–2 g fett per 100 g) och rikt på smak, med tjocka muskelknippen som håller ihop vid tillagning. Den klassiska beredningen är hel, ugnsbakad eller grillad på benet, eller som tjocka filéer i panna med smör — köttet tål hög värme utan att falla sönder. Piggvaren är klar när köttet släpper från benet och är ogenomskinligt ända in. Sonden sätts i den tjockaste delen ovanför ryggraden.

## Research files by cooking method

- [Pan Sear](./turbot-pan_sear.md)
- [Oven Bake](./turbot-oven_bake.md)
- [Grill](./turbot-grill.md)
- [Sous Vide](./turbot-sous_vide.md) *(2 records — gate open)*

## Improvement potential

**1678** — base for fish is 3350. The number falls as the file gains data, so a lower number means less is left
to add. It is not a quality mark.

What the file already holds: three method files, two at the gate, fifteen records, thirteen culinary-group
instances (the widest flatfish coverage in the tree), four method descriptions and four temperature discussions,
cut temperatures and the safe temperature.

Turbot is now the best-covered flatfish for culinary groups: the grill leaf alone carries A (Indian), B (British,
Basque, French) and D (Swedish), and it is the only flatfish leaf in the tree with four groups. The sous vide
leaf is the opposite — two records, both Group B, and a named range from 40 to 60 °C.

Both new leaves agree on one thing that matters: 55 °C. The grill leaf's only probe record pulls there and the
sous-vide recipe cooks there, which is eight degrees below the cut's 63 °C. That is the same gap the plaice and
sole leaves record.

### Improvement priorities

1. `turbot-sous_vide.md` — two records owed for the gate.
2. `doneness_conflict` — 55 °C from two independent methods against 63 °C in the cut file. A third kitchen
   stating 55 °C would make it a pattern rather than two coincidences.
3. Group C still absent — after four passes and three leaves with A, B and D, no African, Arabic or Turkish
   turbot record has been found.
4. `sous_vide` numbers — two pages only, and one is a times-and-temperatures table rather than a recipe.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*

## Data state and gaps

<!-- ledger-state: leaves=4 sources=15 silent=0 silent_leaves=0 methods=pan_sear,oven_bake,grill,sous_vide -->

State on 2026-12-12: four leaves, fifteen records, three leaves at the gate and one at two records.

| gap | status | evidence | effort | yield |
|---|---|---|---|---|
| `leaf_below_gate:sous_vide` | open | two records | S | two more pages |
| `doneness_conflict` | open | grill 55 °C and sous vide 55 °C against the cut's 63 °C | M | a doneness note in the cut file |
| `group_c_absent` | searched-negative | four passes, no find | — | none found |