<!-- KCE:CUT
type: cut
slug: rabbit_saddle
name: Rabbit Saddle
name_sv: Kaninsadel
name_da: Kaninryg
category: game
meat: rabbit
cut_type: Rabbit
usda_safe_c: 71
usda_safe_f: 160
recommended_doneness: well_done
methods:
- oven_roast
- pan_sear
doneness:
- name: medium
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 66
  max_f: 150
  usda_safe: true
- name: well_done
  target_c: 71
  target_f: 160
  min_c: 68
  min_f: 155
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
improvement_potential: 2431
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 3
rest_time_max: 5
carryover_temp_c: 2
-->
# Rabbit Saddle — Cut Overview

## Cut profile

The rabbit saddle is the backbone section of the rabbit bearing two boneless loins
and, when left bone-in, thin belly flaps that protect the loins during roasting.
Oven roasting suits the saddle particularly when it is stuffed, tied, or cooked
bone-in as a whole piece: the oven's dry, even heat browns the exterior more gently
and uniformly than a stovetop pan, and the belly flaps — which would burn in a pan
— insulate the loins and add a thin layer of fat that bastes the meat from the
inside. The saddle is lean enough that it needs a hot oven (190–200°C) to brown
before the interior overcooks; conversely, finishing times are short (10–15 minutes)
and carryover is 2–3°C, so the cut demands close monitoring. Stuffed or rolled
saddle (farce or ballotine style) can tolerate a slightly lower oven and longer
time because the stuffing moderates heat transfer into the loin.

inside. The saddle is lean enough that it needs a hot oven (190–200°C) to brown
and carryover is 2–3°C, so the cut demands close monitoring. Stuffed or rolled

## Styckesprofil

Kaninsadel är ryggens sektion med de möraste och magraste musklerna, och den rostas hel, fylld eller ihopbunden. Stektiden är kort — en hel sadel är klar på omkring 20–25 minuter i ugn — och köttet är färdigt vid 71 °C men saftigast om det tas av vid 63 °C och får vila. Låt sadeln aldrig gå långt över 71 °C, då torkar den magra muskeln. Sond längs med ryggraden, vila täckt före skärning, eftervärmning omkring 2 °C.

## Research files by cooking method

| Method | Leaf | Records | Culinary groups | Gate status |
|---|---|---|---|---|
| Oven roast | [oven_roast](./rabbit_saddle-oven_roast.md) | 4 | B (US, French, Canadian-French, British/Middle East) | ✅ count met · ⚠️ distinct row open |
| Pan sear | [pan_sear](./rabbit_saddle-pan_sear.md) | 4 | B (US, British, French, Italian) | ✅ count met · ⚠️ distinct row open |

## Improvement potential

**2431** — the base for this category is 3455. The improvement potential falls as the file gains data, so a lower number means less is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 192 leaves (oven roast and pan sear, 96 each), 256 records (four in each leaf at 32 each), 64 culinary groups (one per leaf — every record on both leaves is Group B), 64 cut temperatures, 32 safe temperature, 96 cut behaviour (the profile reasons from a 190–200 °C oven to the 63–71 °C pull band), and 192 leaf certificate rows (96 for each leaf).

### What is open

1. **Both leaves are single-group.** Eight records, all Group B: American, British, French, Italian and Canadian-French. The 32-per-extra-group row is worth 32 per leaf and is the cheapest gain left on this cut.
2. `cooking_methods_researched` stays 0 — braise, grill and sous vide for the saddle were named as options but not searched on 2026-12-14.
3. **The two leaves disagree about the target.** Pan searing runs 57–71 °C across four traditions; oven roasting clusters at 63–70 °C. The cut's `well_done` default at 71 °C follows the Italian and American home traditions and the USDA figure, not the European restaurant band.
4. The cut file has no recipes of its own.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
