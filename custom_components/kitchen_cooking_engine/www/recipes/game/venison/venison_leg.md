<!-- KCE:CUT
type: cut
slug: venison_leg
name: Leg
name_sv: Hjortlår
name_da: Hjortekølle
category: game
meat: venison
cut_type: Venison
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- braise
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
improvement_potential: 2735
cooking_methods_researched: 1
quality_assessed: 2026-04-27
rest_time_min: 10
rest_time_max: 20
carryover_temp_c: 5
-->
# Leg — Cut Overview

## Cut profile

The venison leg (also called haunch, *Keule* in German, *cuisse* in French) is the entire hindquarter of the deer — a large primal that includes the rump, topside, silverside, and leg bone. It is the largest single cut from a deer carcass, typically weighing 2–4 kg for roe deer (*Capreolus capreolus*) or 4–8 kg for red deer (*Cervus elaphus*). Like all venison cuts, the leg is very lean (2–4% fat) and deeply flavoured, with a mildly gamey taste that varies by species, age of animal, and season. The leg has significant connective tissue between muscle groups, especially around the femur and in the seam between the topside and silverside — this makes it suitable for both oven roasting (where the connective tissue is kept tight, producing a firm, sliceable roast) and braising (where the collagen converts to gelatin, producing a richer, more tender result). Whole-leg oven roasting is a British, French, and Central European festive tradition. Braising (covered pot, oven, 160–180°C) is common in Germany (*Rehkeule geschmort*) and France (*cuisse braisée*). For oven roasting without braising liquid, the leg should be barded (wrapped in bacon) to compensate for the lack of fat. Target internal temperature for medium-rare: **54–57°C / 130–135°F** for oven-roasted leg; well-done braised leg reaches 80–90°C / 176–194°F.

## Styckesprofil

Hjortlåret är bakdelen av rådjur, kronhjort eller dovhjort: hela låret med rumpa, innanlår, fransyska, ytterlår, rulle och lårben, det största enskilda stycket på kroppen — oftast 2–4 kg från rådjur och upp till 8 kg från kronhjort. Köttet är mycket magert med tät fiber och tydlig viltsmak, och hur länge djuret hängt efter jakten avgör hur mört det blir. Dela låret längs hinnorna: innanlår och fransyska blir stek eller skivor, ytterlår och rulle grytbitar, och lägget kokas eller sågas i skivor. Sond i den tjockaste muskeln; dra vid 54 °C för rosa kärna eller 60 °C för medium, och räkna med omkring 5 °C eftervärmning vid ugnsstekning. Bräserade delar får gå tills bindväven gett upp.

## Research files by cooking method

- [Braise](./venison_leg-braise.md) — 2 sources: Chefkoch *Rehkeule geschmort* (Germany, 160 °C lidded) and Swaledale / *The Balkan Kitchen* (170 °C fan, uncovered finish, at least 70 °C internal); consensus written
- [Oven Roast](./venison_leg-oven_roast.md) — 2 sources: Great British Recipes (220 → 180 °C, 10 min per 500 g, 58 °C) and BR.de / Alexander Herrmann (100 °C to 58 °C core); consensus written

## Improvement potential

**2735** under `IMPROVEMENT_POTENTIAL_SYSTEM.md` (base 3455 for meat): cut file 128, two leaves at
8 (neither reaches the four-source gate), 4 leaf recipes 128, 4 leaf culinary-group bonuses 128, 2
leaf method descriptions 64, 2 leaf temperature discussions 64, cut preferred temperatures 64, safe
temperature 32, behaviour 96 (English; the Swedish profile reasons across 54–60 °C but the row is
only taken once).

### Improvement priorities

1. Both leaves hold two sources — both need two more before the gates close; the 58 °C agreement between a British hot roast and a German low oven is the cut's strongest finding so far
2. Missing Groups A and C in both leaves — no Asian, African or Middle Eastern venison leg record has been fetched
3. **Doubts to settle, not repaired:** the Swaledale recipe is from a Balkan cookbook published in Britain, and it is counted here as Culinary Group B under the table's "Southern European" entry; the Balkan assignment itself is unsettled. `venison_leg-braise`'s German record carries an internal-temperature note that is an inference ("approximately 80–90 °C"), not a figure its page prints, and it is labelled as such in the leaf

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
