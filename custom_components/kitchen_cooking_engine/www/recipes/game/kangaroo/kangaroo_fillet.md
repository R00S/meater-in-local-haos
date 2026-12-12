<!-- KCE:CUT
type: cut
slug: kangaroo_fillet
name: Kangaroo Fillet
name_sv: Kängurufilé
name_da: Kængurufilet
category: game
meat: kangaroo
cut_type: Kangaroo
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- grill
- pan_sear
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
improvement_potential: 2831
cooking_methods_researched: 1
quality_assessed: 2026-04-27
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 3
-->
# Kangaroo Fillet — Cut Overview

## Cut profile

The kangaroo fillet (also called backstrap or loin fillet) is the longissimus dorsi muscle running along each side of the spine of the *Macropus* species. It is the most prized kangaroo cut: consistently the most tender due to the spine-parallel muscle orientation and low load-bearing, with a fine grain and deep crimson colour from elevated myoglobin and iron content. Fat content is exceptionally low (under 1.5%), which makes the backstrap the leanest of all common red meat cuts. That same leanness demands very short cooking times at high heat — 2–3 minutes per side in a very hot pan or over a high direct grill — to produce a caramelised exterior while keeping the interior rare to medium-rare. Beyond medium, the tight fibres seize entirely and the meat becomes liver-textured and dry. Unlike the kangaroo rump steak (which can handle slightly longer cooking due to higher collagen content), the backstrap/fillet must be pulled quickly; carryover is typically only 2–4°C / 4–7°F due to the very thin, lean profile. Kangaroo fillet is widely used in Australian bush-to-table cuisine, and is available in specialty game meat shops across Europe and Southeast Asia.

## Styckesprofil

Kängurufilé är ryggmuskeln längs var sida av ryggraden och det mest uppskattade snittet på kängurun: finfibrig, djupt karmosinröd av hög myoglobin- och järnhalt och med under 1,5 procent fett. Den magra muskulaturen kräver hög värme och kort tid — 2–3 minuter per sida i het panna eller på grill — så att ytan bryns innan mitten hinner torka. Utöver medium blir de täta fibrerna torra och sträva. Sond i den tjockaste delen, vila kort — eftervärmningen är omkring 3 °C — och skär alltid tvärs fibrerna.

## Research files by cooking method

- [Pan Sear](./kangaroo_fillet-pan_sear.md) — 2 sources (German Chefkoch, Group D; Australian kangaroowings.au, Group B); Groups A and C needed
- [Grill](./kangaroo_fillet-grill.md) — 1 source: Australian Meats / Paroo striploin (hot BBQ, 4–7 min a side, 57 °C, rest 5 min); the stub is gone and the leaf now has a temperature discussion

## Improvement potential

**2831** under `IMPROVEMENT_POTENTIAL_SYSTEM.md` (base 3455 for meat): cut file 128, two leaves at
8 (neither reaches the four-source gate), 3 leaf recipes 96, 3 leaf culinary-group bonuses 96, 2 leaf
method descriptions 64, 1 leaf temperature discussion 32, cut preferred temperatures 64, safe
temperature 32, behaviour 96 (English only).

### Improvement priorities

1. Both leaves are one and two sources from the gate; the grill leaf's single source pulls at 57 °C while the cut file's table says 52–54 °C, and the leaf records both figures rather than picking one silently
2. Missing Groups A and C in both leaves — no South/SE Asian or Middle Eastern/African kangaroo record has been fetched
3. `kangaroo_fillet-pan_sear` record 1 dates from the Chefkoch archive and carries an inferred pull temperature that its page does not print; it is labelled as inference in the leaf

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
