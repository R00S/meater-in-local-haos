<!-- KCE:CUT
type: cut
slug: ostrich_steak
name: Ostrich Steak
name_sv: Strutsbiff
name_da: Strudsebøf
category: game
meat: ostrich
cut_type: Ostrich
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- grill
- oven_roast
- pan_sear
- sous_vide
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
improvement_potential: 1847
cooking_methods_researched: 0 # A sweep on 2026-12-14 found sous_vide and oven-finished steak and both now have leaves, but air_fryer, smoker and braise were not searched, so the field stays 0.
quality_assessed: 2026-04-27
rest_time_min: 3
rest_time_max: 5
carryover_temp_c: 2
-->
# Ostrich Steak — Cut Overview

## Cut profile

Ostrich (*Struthio camelus*) steak is produced primarily in South Africa, Namibia, and increasingly in France, Belgium, and Germany. Despite being a bird, ostrich meat is red, very low in fat, and treated culinarily exactly like beef or venison. Fan fillet (outerfilé) and top loin are the main steak cuts. The meat is extremely lean and must not be overcooked: medium-rare (54–57 °C) is the South African standard. Above 70 °C the meat becomes tough and liver-like.

Target internal temperature: **54–57 °C (129–135 °F)** for medium-rare. Pull at 52 °C and rest.

### What the fetched corpus says about that band

Four pages re-fetched on 2026-12-14 agree that ostrich must be served pink and that the ceiling is low, and they disagree
about how low:

- **55–58 °C for medium-rare, “the only correct doneness”**, with the meat dry above 60 °C — a South African braai recipe.
- **120 °F (49 °C) pull for rare**, **125–130 °F (51–54 °C) pull for medium-rare**, plus a stated **5 °F carryover** — a US
  grilling site.
- **145 °F (63 °C) internal for medium rare** — a South African restaurant recipe published by Gusto TV.
- **At least 150 °F (65.5 °C)** — an older US recipe.

So two sources put medium-rare at 51–58 °C and two put it at 63–65.5 °C. The cut keeps 54–57 °C, which is where the two
South African-practice sources and the grilling site overlap, and records the 63–65.5 °C pair as the well-done end of a
poultry-trained scale rather than a medium-rare target. That divergence is the most important finding of this pass.

## Styckesprofil

Strutsbiff skärs av strutsens ytterfilé och top loin och är, trots att strutsen är en fågel, ett rött och mycket fettfattigt kött som kulinariskt behandlas som nöt- eller viltkött. Det kommer främst från Sydafrika och Namibia, med växande produktion i Europa. Fibrerna är täta och magra, så biffen ska stekas snabbt på hög värme och inte dras förbi medium — då blir den torr och seg. Sond i mitten av snittet, eftervärmning omkring 2 °C, och skär alltid tvärs fibrerna.

## Research files by cooking method

| Method | Leaf | Sources | Gate status |
|---|---|---|---|
| Grill | [grill](./ostrich_steak-grill.md) | 5 (South Africa ×2, Namibia, US ×2) | ⚠️ count met, mixed verification |
| Oven roast | [oven_roast](./ostrich_steak-oven_roast.md) | 1 (German) | ⚠️ short leaf |
| Pan sear | [pan_sear](./ostrich_steak-pan_sear.md) | 4 (South Africa ×4) | ✅ count met |
| Sous vide | [sous_vide](./ostrich_steak-sous_vide.md) | 4 (South Africa, US ×2, Belgium) | ✅ count + distinct met |

## Improvement potential

**1847** — the base for this category is 3455. The improvement potential falls as the file gains data, so a lower number means less
is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 296 leaves (grill, pan sear and sous vide finished at 96 each; oven roast unfinished at
8), 448 records (5, 4, 1 and 4 per leaf at 32 each), 224 culinary groups (two in the grill leaf, one in the pan-sear leaf, one
in the oven-roast leaf, three in the sous vide leaf — South African, US and Belgian), 64 cut temperatures, 32 safe temperature,
96 cut behaviour (the profile reasons from a 49 °C pull to the 63–65.5 °C figures it rejects), and 320 leaf certificate rows (96
for each of the grill, pan sear and sous vide leaves, 32 for the oven-roast leaf).

### Improvement priorities

1. **Oven roast** — one record where four are the floor. The sous vide leaf reached four records on 2026-12-14 (52 °C,
   55 °C, 56 °C and 57–59 °C), and it holds the cut's tightest band.
2. **Verification** — the grill leaf's two older South African records and the pan-sear leaf's EatOut and Food24 records were
   web-search citations from 2026-04-24. The four pages re-fetched on 2026-12-14 are cited by URL; the older ones are marked
   in their own records as not re-fetched this pass.
3. **Doneness pass** — 49–58 °C (South African practice and the US grilling site) against 63–65.5 °C (Gusto TV and
   The Spruce Eats). The cut keeps 54–57 °C and names the spread.
4. Group A tradition missing — find a Japanese, Chinese, or SE Asian ostrich recipe. Group D is now partly closed: the German
   cellardoor24 and Chefkoch records are European, though cellardoor24's recipe is South African cuisine.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
