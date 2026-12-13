<!-- KCE:CUT
type: cut
slug: roasting_joint
name: Roasting Joint
name_sv: Ugnsstek
name_da: Oksesteg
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
improvement_potential: 2591
cooking_methods_researched: 1
quality_assessed: 2026-04-27
rest_time_min: 15
rest_time_max: 30
carryover_temp_c: 8
-->
# Roasting Joint — Cut Overview

## Cut profile

"Roasting joint" is a British and Australian umbrella term covering any large beef joint suitable for oven roasting as a Sunday centrepiece. It encompasses multiple distinct anatomical cuts — most commonly topside (Top Round), silverside (Bottom Round), bolar blade, rib of beef (standing rib), or sirloin of beef — unified by size (typically 1–3 kg) and their suitability for dry oven roasting without braising liquid.

**Anatomy summary**: All roasting joint cuts come from the hindquarter or loin region. They share relatively low collagen content compared to braising cuts (brisket, chuck, shank), meaning they do not require high-temperature collagen dissolution. The defining cooking challenge across all roasting joint types is moisture retention: lean cuts (topside, silverside) dry out quickly above 60 °C, while fattier cuts (rib) are more forgiving.

**Key cooking distinction**: Unlike stewing/braising cuts, roasting joints should not be cooked in liquid — the whole point is dry heat producing a Maillard-browned exterior with a juicy, pink interior. Braising changes the character of the cut entirely, softening it to a "pull apart" texture that is neither desired nor appropriate for a Sunday roast.

**Temperature targets**: Consistently confirmed across culinary traditions — pull at 44–57 °C, serve at 50–63 °C. Lean joints (topside, silverside) should not exceed 57 °C final temperature; rib joints are more forgiving to 60 °C.

**Probe placement**: Enter from the end of the joint to the geometric centre of the lean section. Stay 2 cm clear of any bones (bone-in rib roast).

## Styckesprofil

Ugnsstek är inget eget snitt i det svenska styckningsschemat, utan ett samlingsord för stora bitar som passar att ugnssteka — ungefär det brittiska och australiska *roasting joint*. I svensk butik heter bitarna i stället efter detalj: rostbiff, fransyska (som ofta säljs just som oxstek eller nötstek), innanlår, ytterlår, rulle, ryggbiffsstek, entrecôtestek, revbensstek eller liten bogstek. Det de har gemensamt är storleken, oftast 1–3 kg, och att de tillagas i torr värme utan vätska så att ytan bryns medan insidan förblir rosa. Magra detaljer som innanlår, ytterlår och fransyska tål inte mycket över 60 °C innan de torkar, medan entrecôte och revbensstek är mer förlåtande tack vare fettet. Eftervärmen växer med steken — räkna med omkring 8 °C för en stor bit och något mindre för en liten — och biten ska vila 15–30 minuter innan den skivas.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| oven_roast | [roasting_joint-oven_roast.md](roasting_joint-oven_roast.md) | ✅ 4 recipes — Groups B, C, D; Group A gap noted |

## Improvement potential

2591

How the number was reached is written in the branch timeline, `docs/22f5f8cd174ece44c9d712fd-0.11.0.x.md`.

### Notes

- `cooking_methods_researched: 1` — oven_roast confirmed as the correct method; braising is not appropriate for roasting joints (no collagen to dissolve)
- 4 source recipes with explicit figures across Groups B, C, D
- **Group A, revisited 2026-12-13 and left open.** Japanese and Turkish pages do roast large beef pieces in a domestic oven — a Japanese 1.4 kg beef loin block at 220 °C then 180 °C (kyounoryouri.jp) and a Turkish 1 kg whole ribeye at 200 °C for 45 minutes (lezzet.com.tr) — but both are named cuts with their own files, `sirloin_roast` and `prime_rib`. "Roasting joint" is a British and Australian shopping term with no equivalent umbrella in either kitchen, so neither record belongs here. The gap is the word, not the cooking.
- Still open: no record in the leaf roasts a joint smaller than 1.3 kg or larger than 1.8 kg, so the leaf's 1–3 kg claim rests on four sources only.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
