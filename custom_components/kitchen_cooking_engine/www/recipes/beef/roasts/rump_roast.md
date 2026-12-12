<!-- KCE:CUT
type: cut
slug: rump_roast
name: Rump Roast
name_sv: Rostbiff
name_da: Rumpsteg
category: beef
meat: cow
cut_type: Roasts
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium
methods:
- braise
- oven_roast
- slow_cooker
doneness:
- name: medium_rare
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
- name: medium
  target_c: 60
  target_f: 140
  min_c: 57
  min_f: 135
  max_c: 63
  max_f: 145
  usda_safe: false
  recommended: true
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
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 10
rest_time_max: 20
carryover_temp_c: 5
-->
# Rump Roast — Cut Overview

## Cut profile

The rump roast is cut from the primal **round** — the hindquarter hip area. In North American
butchery this encompasses the top round, bottom round, eye of round, and rump roast proper.
In British butchery the same anatomical region produces **topside** (inner thigh, the leanest)
and **top rump** / thick flank (slightly higher and more marbled). In Finnish cooking this cut
is called **paahtopaisti** and is the classic joint for Sunday oven roast beef.

**Anatomy**: Rump and round cuts are large, well-exercised muscles with relatively low
intramuscular fat but tight, even grain. Connective tissue content is modest compared to chuck
or brisket. This means rump roast does not require braising temperatures for collagen-dissolution
— it responds well to moderate dry heat up to 60–65 °C.

**Best uses**: Oven roasting (dry heat, 120–220 °C), braising (covered with liquid,
low-and-slow), and slow cooker. For oven roasting, two approaches are documented: (1) high
start (220–240 °C) then reduce to 160–190 °C; (2) low-and-slow throughout (120–130 °C). For
braising, covered cooking with wine/stock transforms the cut into pull-apart tender pot roast.

**Slicing**: Always slice against the grain for the most tender result. The tight grain of
round/rump cuts makes slicing direction critical.

## Styckesprofil

Rostbiff är den svenska motsvarigheten till amerikansk *rump roast* — ett stycke ur bakdelen som i svensk butik också kan säljas som rulle. Det är inte rumpstek, som är spetsen av ytterlåret och en helt annan, mörare detalj. Köttet är magert och tätfibrigt med måttligt insprängt fett och bara lite bindväv, så det behöver ingen lång bräsering för att bli mört. Ugnsstek det hellre i torr värme, antingen med hög start och sedan sänkt värme, eller lågt hela tiden, till en kärna kring 65 °C. Vill du ha en grytstek som faller sönder går det bra att bräsera den, men då är det en annan rätt. Eftervärmen är omkring 5 °C, och steken ska alltid skäras tvärs över fibrerna.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| oven_roast | rump_roast-oven_roast.md | ✅ 4 sources (Groups B×2, C, D) |
| braise | rump_roast-braise.md | ✅ 4 sources (Food Network twice, Kraft Heinz, The Spruce Eats) — Group B |
| slow_cooker | rump_roast-slow_cooker.md | ✅ 4 sources (The Carefree Kitchen, Taste of Home, Allrecipes, Slow Cooker Club) — Group B |

## Improvement potential

**2111** under `IMPROVEMENT_POTENTIAL_SYSTEM.md` (base 3455 for meat): cut file 128, three leaves 288
(all three pass the four-source gate), 12 leaf records 384, leaf culinary-group bonuses 64 (Group B in
the braise and slow cooker leaves; the oven roast leaf's four records name no code, only their
countries), three leaf method descriptions 96, three leaf temperature sections 96, cut preferred
temperatures 64, safe temperature 32, behaviour 192 (both profiles put moderate dry heat at 60–65 °C
against a long braise and state what each does to the muscle).

### Improvement priorities

1. The oven roast leaf names its countries but no `Culinary Group` code, so its four records count zero
   groups; its stated groups B, C and D need writing as labels
2. The braise and slow cooker leaves are Group B only; a Group A or C pot roast of rump or topside would
   close both gaps at once
3. The braise leaf's own finding needs a decision, not a note: two of its four sources take this lean,
   tight-grained joint to falling apart, which the cut profile says the cut does not need
4. `cooking_methods_researched` stays 0 — the three declared methods now all have leaves, but no survey
   of further rump methods (grill, air fryer, pressure cooker) is written down here

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
