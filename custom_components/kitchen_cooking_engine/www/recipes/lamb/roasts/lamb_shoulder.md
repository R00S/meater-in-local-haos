<!-- KCE:CUT
type: cut
slug: lamb_shoulder
name: Shoulder
name_sv: Lammbog
name_da: Lammebov
category: lamb
meat: lamb
cut_type: Roasts
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: pulled
methods:
- braise
- oven_roast
- slow_cooker
- smoker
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
improvement_potential: 2927
cooking_methods_researched: 1
quality_assessed: 2026-04-29
rest_time_min: 15
rest_time_max: 30
carryover_temp_c: 5
-->
# Shoulder — Cut Overview

## Cut profile

Lamb shoulder comprises the scapula, humerus, and associated muscles — primarily the *supraspinatus*, *infraspinatus*, *triceps brachii*, and *deltoideus*. These are heavily worked muscles, fattier and with more connective tissue than the leg, because the shoulder carries the weight of the front of the animal. The higher collagen density and better fat distribution make it the preferred shoulder cut for slow cooking: gelatin conversion transforms the tough fibres into silky, spoonable meat. The shoulder can be bone-in (whole shoulder, most flavourful) or bone-out (butterflied, faster cooking, easier carving). Typical weight: 1.5–3 kg bone-in.

## Styckesprofil

Lammbog är lammets framdel — en av de fetaste och mest smakrika detaljerna, med kraftig muskulatur och rikligt med bindväv. I svensk styckning säljs den hel eller halv, ofta med ben, och den passar för långsam tillagning: ugnsstekt med rosmarin och vitlök, bräserad i gryta eller riven till pulled lamb. Bindväven behöver tid och fukt — räkna med innertemperatur kring 93 °C och gott om tid i ugnen innan köttet går att dra isär. Mät i den tjockaste muskeldelen, en bit från skulderbladsbenet.

## Research files by cooking method

- [Oven Roast](./lamb_shoulder-oven_roast.md) — 3 records, no tradition labels and a temperature summary
- [Smoker](./lamb_shoulder-smoker.md) — 1 source: Smoked BBQ Source (250–275 °F to 165–170 °F, foil-pan braise at 300 °F to 200–205 °F, rest at least 1 h). `smoker` is now registered in `methods:`
- Braise and slow cooker — **declared in `methods:` with no leaf files**

## Improvement potential

**2927** under `IMPROVEMENT_POTENTIAL_SYSTEM.md` (base 3455 for meat): cut file 128, two leaves at
8 (neither reaches the four-source gate), 4 leaf recipes 128, 1 leaf culinary-group bonus 32 (B), 2
leaf method descriptions 64, 2 leaf temperature sections 64, cut preferred temperatures 64, safe
temperature 32, no behaviour row (neither profile reasons across two temperatures).

### Improvement priorities

1. `braise` and `slow_cooker` are declared in `methods:` and have no leaves — two files owed before the structure is complete
2. `lamb_shoulder-smoker` was a stub outside `methods:` until 2026-12-12; it is now registered and holds one source, and needs three more
3. Groups A and D are missing; a Turkish or Levantine spit-roast shoulder is the obvious Group C/A target for a future pass
4. The oven leaf's three records carry no `Culinary Group` labels

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
