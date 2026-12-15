<!-- KCE:CUT
type: cut
slug: reindeer_steak
name: Reindeer Steak
name_sv: Renbiff
name_da: Rensdyrbøf
category: game
meat: reindeer
cut_type: Reindeer
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- grill
- pan_sear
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
improvement_potential: 2399
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-27
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 3
-->
# Reindeer Steak — Cut Overview

## Cut profile

Reindeer (*Rangifer tarandus*) is the traditional game meat of Sápmi (Lapland), northern Finland, Norway, and Sweden. The fillet (renfilé) and backstrap (sadel) are the premium steak cuts — structurally equivalent to the beef tenderloin and striploin respectively, cut from the *psoas major* and *longissimus dorsi*. Reindeer meat is very lean, deep red, and has a delicate sweet-earthy flavour milder than moose or red deer. Because of its leanness it cooks faster than beef of equivalent thickness and has a narrow safe window: medium-rare (55–57 °C / 131–135 °F) is the Nordic standard. Above 65 °C the meat becomes dry and tough.

## Styckesprofil

Renbiff är en skiva av renfilén eller av sadelryggen, de två snitt som lämpar sig för snabb stekning — filén är mörast, sadeln något grövre men smakrikare. Köttet är mycket magert och djupt rött rakt igenom, så det går inte att bedöma på färgen: sonden är avgörande. Pannstek i smör på hög värme, 3–4 minuter per sida, och vila kort på varm tallrik. Dra biffen vid 54 °C, räkna med omkring 3 °C eftervärmning, och servera den inte genomstekt — då blir fibrerna torra och tråiga.

## Research files by cooking method

| Method | Leaf | Records | Culinary groups | Gate status |
|---|---|---|---|---|
| Grill | [grill](./reindeer_steak-grill.md) | 4 | D (Swedish, Danish, Finnish), B (American) | ✅ count met, distinct met |
| Pan sear | [pan_sear](./reindeer_steak-pan_sear.md) | 4 | D (Swedish ×2, Finnish ×2) | ✅ count met · ⚠️ distinct row open |

## Improvement potential

**2399** — the base for this category is 3455. The improvement potential falls as the file gains data, so a lower number means less is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 192 leaves (grill and pan sear, 96 each), 256 records (four in each leaf at 32 each), 96 culinary groups (two in the grill leaf — Group B and Group D — and one in the pan sear leaf), 64 cut temperatures, 32 safe temperature, 96 cut behaviour (the profile reasons from the 54 °C pull to the drying point above 65 °C), and 192 leaf certificate rows (96 for each leaf).

### What is open

1. **The pan sear leaf is single-group.** All four records are Nordic (Group D); the American grill record does not help it, because the group row is counted per leaf. A Group A, B or C pan-seared reindeer or caribou record is worth 32.
2. `cooking_methods_researched` stays 0 — sous vide, smoker and braise for the steak were not searched on 2026-12-14.
3. The cut file has no recipes of its own.
4. Culinary Group A and C have no record on this cut of any kind.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
