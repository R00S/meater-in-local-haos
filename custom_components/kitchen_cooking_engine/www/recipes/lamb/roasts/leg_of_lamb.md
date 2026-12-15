<!-- KCE:CUT
type: cut
slug: leg_of_lamb
name: Leg of Lamb
name_sv: Lammstek
name_da: Lammekølle
category: lamb
meat: lamb
cut_type: Roasts
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- grill
- oven_roast
- smoker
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
improvement_potential: 2231
cooking_methods_researched: 1 # 2026-12-15: oven_roast and grill leaves hold 4 fetched records each; smoker is registered with a partial leaf (1 record).
quality_assessed: 2026-12-15
rest_time_min: 15
rest_time_max: 30
carryover_temp_c: 8
-->
# Leg of Lamb — Cut Overview

## Cut profile

Leg of lamb is the quintessential festive roast throughout the Mediterranean, Middle East, British Isles, Australia, and New Zealand. A bone-in leg typically weighs 2–3 kg and is roasted at 160–175 °C with a garlic-herb rub, either to medium-pink (internal 54–60 °C) or slow-roasted to fall-apart (80–90 °C). The choice between these two approaches is the fundamental split in leg of lamb cooking.

**How the leg behaves at different temperatures**: at 49–52 °C the centre is rare; at 54–57 °C it is medium-rare and juicy; at 60–63 °C it is medium and firmer; at 68–74 °C it is well done; at 79–90 °C the collagen has converted and the meat falls apart. Carryover is large in a 2–3 kg leg — up to 8 °C — so the roast comes out below its serving target and rests 15–30 minutes. The fetched leaves split the same way: the Mediterranean, Danish and Norwegian records pull at 54–60 °C for pink lamb, the Indian *raan* roasts slowly at 140 °C for 3 hours and judges by a toothpick, and the Turkish grill record takes a whole leg to 75–78 °C.

**Temperature guide** (from The Mediterranean Dish, fetched 2026-04-24):
- Rare: 52 °C (125 °F) — 15 min/lb
- Medium-rare: 54–57 °C (130–135 °F) — 20 min/lb
- Medium: 57–63 °C (135–145 °F) — 25 min/lb
- Well-done: 68–74 °C (155–165 °F) — 30 min/lb
- Falling apart: 80 °C (175 °F) — 40 min/lb (slow 6 hours+)

## Styckesprofil

Lammstek är lammets bakdel, oftast benfri i butik och sammansatt av flera muskler: innanlår, ytterlår, fransyska, rostbiff och rulle. Det är påskens och söndagens stek — finmarmorerad, förlåtande och lika god varm som kall — och den säljs också torrmarinerad eller färdigstekt. Räkna 125–175 gram kött per person och ugnssteka den hel: en rosa kärna för den som vill ha steken saftig, en fastare rosa till medium och helt genomstekt för den som ska skära den kall. Vid 54–57 °C är kärnan rosa och saftig, vid 60–63 °C fastare, och vid 79–90 °C har bindväven smält så att köttet faller isär. Vikten gör eftervärmen stor, upp till 8 °C, så dra steken i tid och låt den vila täckt i minst en kvart.

## Research files by cooking method

- [Grill](./leg_of_lamb-grill.md) — 4 fetched sources (Australian, African, Turkish, Greek); Groups B and C. Group A and D are owed.
- [Oven Roast](./leg_of_lamb-oven_roast.md) — 4 fetched sources (Egyptian/Mediterranean, Danish, Norwegian, Indian); Groups A, C and D. Group B is owed.
- [Smoker](./leg_of_lamb-smoker.md) — partial: 1 fetched source (CIA Greek-style smoked leg); Groups A, C and D are owed.

Three declared methods have a leaf; grill and oven roast meet the 4–6-source gate and the smoker leaf is partial. `smoker` is now registered in `methods:`.

## Improvement potential

**2231** under the current system (base 3455). The improvement potential counts: the cut-file row (128); two finished leaves (2 × 96); one partial smoker leaf as a stub (8); the finished leaf recipe rows and their group bonuses (grill 4 × 32 + B,C = 192; oven roast 4 × 32 + A,C,D = 224); cut preferred temperatures (64); safe temperature (32); the behaviour rows in English and Swedish (2 × 96); and the two finished leaf certificate rows (2 × 96).

### Improvement priorities

1. The smoker leaf has one record and owes Groups A, C and D; three more fetched records would close it.
2. Group A is missing from the grill leaf and Group B from the oven leaf; a British or French oven roast and an Indian or Korean grill would close them.
3. No recipe in the cut file itself.
4. The oven leaf's Mediterranean Dish record was duplicated and has been merged back to one record; the leaf now counts four unique sources.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
