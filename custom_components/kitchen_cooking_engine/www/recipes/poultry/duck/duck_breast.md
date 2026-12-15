<!-- KCE:CUT
type: cut
slug: duck_breast
name: Duck Breast
name_sv: Ankbröst
name_da: Andebryst
category: poultry
meat: duck
cut_type: Duck
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: medium_rare
methods:
- oven_roast
- pan_sear
- sous_vide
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
- name: safe
  target_c: 74
  target_f: 165
  min_c: 74
  min_f: 165
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
improvement_potential: 2454
cooking_methods_researched: 1
quality_assessed: 2026-04-29
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 4
-->
# Duck Breast — Cut Overview

## Cut profile

Duck breast is a dark, rich cut with a thick layer of subcutaneous fat beneath a scored skin. Unlike chicken breast, duck breast is best cooked to medium-rare (135–145 °F / 57–63 °C), where the meat remains pink, juicy, and tender. The oven-roast method typically follows a stovetop fat-rendering sear: the breast starts skin-side down in a cold or lightly warmed oven-safe pan to slowly render the fat cap, then transfers to a moderate oven to finish gently and evenly without overshooting the internal temperature.

Target internal temperature: **135–145 °F (57–63 °C)** — medium-rare, pull at 130 °F and rest; carryover brings it to target. For well-done (USDA), pull at 160 °F for a final resting temp of 165 °F.

## Styckesprofil

Ankbröst är ett mörkt, rikt snitt med ett tjockt fettlager under det ristade skinnet — och det är fettet som bestämmer tillagningen. Skinnsidan ska ner i en kall eller svagt uppvärmd panna så att fettet smälter långsamt och skinnet blir krispigt, innan bröstet går vidare i ugnen och precis når målet. Köttet är bäst rosa: måltemperatur i appen är 54 °C för rare och 60 °C för medium, och eftervärmen tar det sista. Skär bröstet i skivor tvärs fibrerna och servera skinnet först. Enligt Livsmedelsverket är det för helt kött ytan som avgör säkerheten; innertemperaturen är en smakfråga.

## Research files by cooking method

- [Oven Roast](./duck_breast-oven_roast.md) — 3 records (Group B, an adapted whole-duck BBC cook, Group A Xiachufang)
- [Pan Sear](./duck_breast-pan_sear.md) — 3 records (Group B BBC twice), and one of them is a general-technique synthesis rather than a fetched page
- [Sous Vide](./duck_breast-sous_vide.md) — 1 source: Per Asmussen / GastroFun.dk (Danish, 58 °C bath for 2 h, 3 min skin + 1 min flesh in a smoking-hot pan)

## Improvement potential

**2454** under `IMPROVEMENT_POTENTIAL_SYSTEM.md` (base 3350 for poultry): cut file 128, four leaves at
8 (oven_roast, pan_sear, smoker, sous_vide — none reaches the four-source gate), 7 leaf recipes 224,
4 leaf culinary-group bonuses 128, 3 leaf method descriptions 96, 3 leaf temperature discussions 96,
cut preferred temperatures 64, safe temperature 32, behaviour 96 (English only).

### Improvement priorities

1. `duck_breast-sous_vide` was created on 2026-12-12 with one Danish source — the bath bands in it (54 / 58 / up to 62 °C) need a second and third page before a consensus is worth writing
2. `duck_breast-smoker` is still a stub with no source
3. `duck_breast-pan_sear` record 2 is credited to "general knowledge synthesis", which the source integrity rule does not accept; it is left in place and labelled rather than deleted, and no improvement potential row above counts it as a Group B source
4. Groups A and C are missing across the whole cut

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
