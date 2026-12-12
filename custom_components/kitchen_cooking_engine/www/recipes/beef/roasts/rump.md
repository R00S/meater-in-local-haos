<!-- KCE:CUT
type: cut
slug: rump
name: Rump
name_sv: Rumpstek
name_da: Rumpsteak
category: beef
meat: cow
cut_type: Roasts
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- grill
- oven_roast
- pan_sear
doneness:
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
improvement_potential: 2111
cooking_methods_researched: 1
quality_assessed: 2026-04-26
rest_time_min: 10
rest_time_max: 20
carryover_temp_c: 5
-->
# Rump (Beef) — Cut Overview

## Cut profile

The beef rump is cut from the rump primal — the top of the hindquarter, at the junction between
the sirloin and the round. In British and Australian butchery, **rump steak** is a popular
budget-premium steak; more flavourful than topside due to intramuscular fat and the mix of
muscles, but less tender than sirloin or ribeye. In Swedish butchery it is called **rumpstek**.

**Anatomy**: Rump comprises several overlapping muscles (mainly the biceps femoris, tensor
fasciae latae, and gluteus medius). Because the rump is from a moderately exercised area, it
has both more fat and more connective tissue than the round, contributing to fuller flavour.
The composite nature of the cut means it benefits from slicing against the grain.

**Steak vs roast**: At steak thickness (2–3 cm), rump is best served medium-rare at 54–60 °C
via pan-sear or grill. As a whole joint, it can be oven-roasted.

**Best uses**: Pan sear (most common), grill (charcoal or grill pan), oven roast (less common).
Not typically braised in Western traditions.

## Styckesprofil

Rumpstek är i svensk styckning spetsen av ytterlåret — den del som hänger samman med ytterlåret men är betydligt mörare, ibland kallad rostbifflock. Det är inte samma detalj som det brittiska och australiska *rump steak*, som snarare motsvarar svensk rostbiff; den svenska rumpsteken är en långsmal bit av den yttre lårmuskeln (*biceps femoris*) med en tunn fettrand. Köttet har tydlig nötsmak och fin fiber, och eftersom det är mörare än resten av ytterlåret klarar det snabb tillagning i panna eller på grill utan att bli segt. Den kan också ugnsstekas som hel bit, men ska då dras tidigt: sikta på 54–57 °C för medium-rare, för över 60 °C torkar det magra köttet. Skiva alltid tvärs över fibrerna och räkna med en eftervärme på omkring 5 °C.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| pan_sear | [rump-pan_sear.md](./rump-pan_sear.md) | 4 sources — Groups A and C labelled, no temperature discussion (debt) |
| grill | [rump-grill.md](./rump-grill.md) | 4 sources, Group B — 250 °C+ direct, pull 50–56 °C |
| oven_roast | [rump-oven_roast.md](./rump-oven_roast.md) | 5 sources, Group B — 425–450 °F then 275–325 °F, pull 130–145 °F |

## Improvement potential

**2111 / 3455** — rated 2026-12-12. Deducted: 128 cut file, 288 leaves (three, all at the gate), 448 records
(fourteen), 128 culinary groups (four labelled instances), 96 method descriptions, 64 numeric temperature
sections, 64 cut temperatures, 32 safe temperature, 96 behaviour (both profiles reason about the 54–60 °C band,
taken as one row).

All three declared methods now have a leaf at the gate. The grill leaf is the best of them and the most useful
page in the cut: five records from British, Australian and German barbecue, a full time-by-doneness table, and a
3–6 °C rest rise that no other beef cut in the tree states so plainly. The oven leaf adds a four-point doneness
table and the only record that skips the hot blast entirely.

Two things are still owed. The pan-sear leaf carries no temperature discussion, and the grill and oven leaves are
both all Group B — the cut's named Group A/C gap is untouched by this pass.

### Improvement priorities

1. `rump-pan_sear.md` — add a temperature discussion. It labels Groups A and C, which no other leaf here does,
   and then says nothing numeric.
2. Groups A and C in the grill and oven leaves — both new leaves are Group B only, so the cut's group coverage
   now rests entirely on the old pan-sear leaf.
3. The Swedish *rumpstek* leaf — the cut profile says the Swedish and British rump are different muscles, and no
   Swedish source has been fetched for either new leaf to test that.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
