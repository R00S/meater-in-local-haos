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
improvement_potential: 2223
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
- [Braise](./lamb_shoulder-braise.md) — 5 sources: Ottolenghi (160 °C 4½ h + 200 °C 30 min), Simply Beef & Lamb (170 °C 2½–3 h), Food by Maria (175 °C 3–3½ h + 220 °C 30 min), Zafferano & Co. (165 °C 2–2½ h) and Lezzet (180 °C 2–2½ h + 30–40 min). Groups B and C
- [Slow Cooker](./lamb_shoulder-slow_cooker.md) — 4 sources: BBC Food (high 5–5½ h / low 8–9 h), Slow Cooker Club (low 5½ h / high 4 h, then 190 °C), The Smart Slow Cooker (low 7–9 h to 200–205 °F) and Taming Twins (high 10 h / low 12 h, then 220 °C). All four are Culinary Group B

## Improvement potential

**2223** under `IMPROVEMENT_POTENTIAL_SYSTEM.md` (base 3455 for meat): cut file 128, four leaves at
208 (the oven and smoker leaves have 3 and 1 records and stay below the four-source gate at 8 each;
braise and slow cooker reach it at 96 each), 13 leaf recipes 416, leaf culinary-group bonuses 128
(Group B in the smoker and slow cooker leaves, Groups B and C in the braise leaf), 4 leaf method
descriptions 128, 4 leaf temperature sections 128, cut preferred temperatures 64, safe temperature
32, no behaviour row (no profile in the cut file reasons across two temperatures).

### Improvement priorities

1. The oven and smoker leaves have 3 and 1 records; both need sources to reach the four-source gate, and `smoker` was a stub outside `methods:` until 2026-12-12
2. The four leaves are owed a Group A record; the braise leaf is the natural home for an Indian or Pakistani shoulder, the slow cooker leaf for a diaspora one
3. No braise source states an internal pull temperature; the leaf records the fork as the test and leaves the cut file's 93 °C `pulled` figure unconfirmed by that method
4. The oven leaf's three records carry no `Culinary Group` labels
5. Groups A and D are missing from the cut as a whole; a Turkish or Levantine spit-roast shoulder is the obvious Group C/A target for a future pass

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
