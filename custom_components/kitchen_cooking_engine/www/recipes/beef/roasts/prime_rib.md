<!-- KCE:CUT
type: cut
slug: prime_rib
name: Prime Rib / Standing Rib Roast
name_sv: Entrecôtestek
name_da: Højrebssteg
category: beef
meat: cow
cut_type: Roasts
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- oven_roast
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
improvement_potential: 2815
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-28
rest_time_min: 15
rest_time_max: 30
carryover_temp_c: 8
-->
# Prime Rib / Standing Rib Roast — Cut Overview

## Cut profile

Prime rib (also called standing rib roast) is cut from the rib primal (ribs 6–12), comprising the longissimus dorsi and surrounding muscles, with a generous fat cap and the rib bones attached. It is one of the most marbled subprimal sections of the animal — the rib muscles do relatively little work, and the high intramuscular fat content self-bastes during roasting, keeping the interior moist across a wide temperature range. Oven roasting is the canonical method for prime rib because the sustained, even heat of an enclosed oven allows the large mass (typically 2.5–5 kg) to heat evenly from edge to centre while the exterior fat cap renders and browns. Carryover is substantial for a prime rib — the large, dense mass retains heat efficiently, and internal temperature continues to rise for 15–30 minutes after removal; this must be accounted for in the pull temperature.

## Styckesprofil

Entrecôtestek är den svenska detaljen för det amerikanerna kallar prime rib eller standing rib roast: en hel entrecôte från nötdjurets främre ryggparti, revben 6–12, benfri eller med benen kvar. Det är en av de mest marmorerade delarna på djuret — musklerna här arbetar lite och det insprängda fettet gör att steken bastar sig själv i ugnen. Detaljen består av två muskler, den möra entrecôtekärnan (*longissimus dorsi*) och den mer strukturerade entrecôtekappan (*spinalis dorsi*) som löper längs ena sidan, åtskilda av en tydlig fettkärna eller *kappa*. En hel entrecôtestek väger oftast 2,5–5 kg och säljs benfri, med ben eller som tomahawk när revbenet lämnats kvar, och ugnsstekning är den självklara metoden. Eftervärmen är stor i en så massiv stek: räkna med omkring 8 °C under en kvart till en halvtimme efter uttag, så dra den ur ugnen i tid.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| oven_roast | [prime_rib-oven_roast.md](prime_rib-oven_roast.md) | ✅ 6 records — Groups B, C; A and D gaps noted |

## Improvement potential

2815

How the number was reached is written in the branch timeline, `docs/22f5f8cd174ece44c9d712fd-0.11.0.x.md`.

### Improvement priorities

1. Group C is now one record, a Turkish whole ribeye roasted at 200 °C for 45 minutes (Lezzet, fetched 2026-12-13), and it states no internal temperature. A Group C source that gives a pull figure is still owed.
2. Groups A and D stay open. The 30+ probes of 2026-04-28 found nothing, and the Swedish pass of 2026-12-13 found ICA's and Arla's fillet and sirloin roasts but no standing rib roast.
3. Rows 1–5 of the leaf are book citations without URLs; check them against pages when the leaf is next opened.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
