<!-- KCE:CUT
type: cut
slug: goat_shank
name: Goat Shank
name_sv: Getlägg
name_da: Gedeskank
category: game
meat: goat
cut_type: Goat
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: pulled
methods:
- braise
- oven_roast
- slow_cooker
doneness:
- name: pulled
  target_c: 93
  target_f: 200
  min_c: 88
  min_f: 190
  max_c: 96
  max_f: 205
  usda_safe: true
  recommended: true
improvement_potential: 2367
cooking_methods_researched: 1
quality_assessed: 2026-04-29
rest_time_min: 10
rest_time_max: 20
carryover_temp_c: 5
-->
# Goat Shank — Cut Overview

## Cut profile

The goat shank (*getlägg*, Swedish; *jarrete de cabra*, Spanish; *kuzu kolu*, Turkish; *paaya*, Urdu) is the lower portion of the leg — the *radius/ulna* (fore) or *tibia/fibula* (hind) segments and the surrounding musculature. The shank muscles are among the most heavily worked in the carcass; they are dense, tight-fibred, and packed with collagen-rich connective tissue and bone marrow. Goat shank is leaner than lamb shank but has the same collagen density and braise requirement: prolonged moist heat at 88–93 °C internal for 1.5–2 hours to fully convert collagen to gelatin. A single shank serves one person. The bone marrow enriches braising liquid significantly. MEATER probe horizontally through the thickest part of the muscle, parallel to the bone.

## Styckesprofil

Getlägg är den nedre delen av benet — underarm eller underben — med sin täta, hårt arbetade muskulatur och mycket kollagenrik bindväv. Det är en klassisk grytdetalj i Mellanöstern, Nordafrika och Sydasien, och i Sverige säljs den främst hos specialhandlare och gårdsbutiker. Geten är äldre vid slakt än lammet, så läggen behöver längre tid: bräsering i vätska tills köttet lättar från benet. Sondens värde är underordnat gaffelprovet — detaljen är mör först när bindväven gett upp.

## Research files by cooking method

- [Braise](./goat_shank-braise.md)
- [Oven Roast](./goat_shank-oven_roast.md)
- [Slow Cooker](./goat_shank-slow_cooker.md) — 4 sources: Nom Nom Paleo (American, low 10 hours), CookingHub (Indian, low 6–8 h or high 4–5 h), Slow Cooker Central (Australian, Auto 7 h) and Nish Kitchen (Indian, low 8 h or high 4 h, cooked with lamb shanks and labelled as such). Groups A and B. No source states an internal temperature

## Improvement potential

**2367** under `IMPROVEMENT_POTENTIAL_SYSTEM.md` (base 3455 for meat): cut file 128, three leaves at
288 (all three carry four records and pass the four-source gate), 12 leaf records 384, leaf
culinary-group bonuses 64 (Group A and Group B in the new slow cooker leaf; the braise and oven roast
leaves name no group), three leaf method descriptions 96, one leaf temperature section 32 (slow cooker
only), cut preferred temperatures 64, safe temperature 32, behaviour 0 (the profile states the 93 °C
pulled figure and one 88–93 °C range, and never compares two temperatures).

### Improvement priorities

1. The braise and oven roast leaves carry no temperature section and no group labels on their records, so 8 records count zero groups
2. The slow cooker leaf is all it can be from Group B and A sources: no page states an internal temperature, so the cut's 93 °C `pulled` figure is still confirmed by neither the leaves nor a source
3. Group C and Group D are missing from all three leaves — Moroccan *tajine* and Greek *kleftiko* are the obvious next searches, in Arabic and Greek
4. The slow cooker leaf records that one of its Indian sources cooks lamb, not goat; that record needs a goat-specific Indian page to replace it

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
