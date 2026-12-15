<!-- KCE:CUT
type: cut
slug: reindeer_loin
name: Loin
name_sv: Renfilé
name_da: Rensdyrfilet
category: game
meat: reindeer
cut_type: Reindeer
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- oven_roast
- pan_sear
- grill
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
improvement_potential: 2063
cooking_methods_researched: 1
quality_assessed: 2026-04-27
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 3
-->
# Loin — Cut Overview

## Cut profile

The reindeer loin (Swedish: *renfilé*; Finnish: *poron filee/sisäfilé*; Norwegian: *reinsdyrsindrefilet*) is the longissimus dorsi — the tender, lean muscle running along each side of the reindeer's spine. It is the most prized reindeer cut: consistently tender regardless of the animal's age due to minimal load-bearing activity, and finer-grained than the round or shoulder. Reindeer (*Rangifer tarandus*) is the iconic game meat of Sápmi and circumpolar Scandinavia — it is also the culinary touchstone of Sami cuisine, northern Finnish tradition, and Norwegian festive cooking. The loin is extraordinarily lean (1–3% fat), deep crimson from high myoglobin content, and carries the characteristic sweet-earthy, slightly gamey flavour that distinguishes reindeer from beef or lamb. It must be treated with the same care as a beef tenderloin: high initial heat to form a crust, then low-heat finishing to target temperature. Above 65°C / 149°F, the fibres seize irreversibly. The Nordic culinary standard for renfilé is rare (52°C) to medium (57°C); well-done is strongly discouraged. Carryover in a rested loin is typically 3–5°C / 5–9°F.

## Styckesprofil

Renfilén är den möra, magra muskeln längs var sida av renens ryggrad — *longissimus dorsi* — och det mest uppskattade snittet av renen, konsekvent mört oavsett djurets ålder. Köttet är mycket magert, ofta under 2 procent intramuskulärt fett, och djupt rött av hög myoglobin- och järnhalt, med en mild, lätt söt viltsmak som är mindre kraftig än älgens. Tillaga det som en mager nöt- eller hjortfilé: hett och snabbt, draget väl innan det blir genomstekt. Sond i den tjockaste delen, eftervärmning omkring 3 °C — går filén över 60 °C torkar den.

## Research files by cooking method

- [Pan Sear](./reindeer_loin-pan_sear.md) — 4 numeric sources (Finland, Norway, Sweden, US); consensus 45–60 °C — **filled 2026-12-15**
- [Oven Roast](./reindeer_loin-oven_roast.md) — 4 sources (Sweden, Finland, US, UK/Swedish); consensus 50–56 °C — **filled 2026-12-15**
- [Grill](./reindeer_loin-grill.md) — 2 numeric sources (Sweden, US), below the gate — **created 2026-12-15**
- [Sous Vide](./reindeer_loin-sous_vide.md) — 2 numeric bath temperatures (49 °C, 59 °C), below the gate — **created 2026-12-15**

## Improvement potential

2063

Improvement potential measured 2026-12-15 under `IMPROVEMENT_POTENTIAL_SYSTEM.md`, base 3455 (meat), threshold 8. This number measures missing evidence, not quality, and it is not a target. Cut file 128; leaves 208 (oven roast and pan sear at 96 each after meeting the gate; grill and sous vide at 8 each for two sources); leaf recipes 384 (12 recipes, all below the meat threshold within their own leaf); leaf culinary groups 256 (two groups in each of four leaves); leaf method descriptions 64 (two English descriptions in the gated leaves; grill and sous vide have no analysis sections because the collection gate is not met); leaf preferred-temperature discussions 64 (English consensus in oven roast and pan sear); cut preferred temperatures 64; safe temperature 32; cut behaviour 192 (English and Swedish). No leaf behaviour rows are taken.

### Improvement priorities

1. Grill and sous-vide leaves below the gate — each holds two sources; find two more from distinct traditions (a Group A or C record would close the last group gap)
2. Group A and C are absent from every leaf; the circumpolar range of reindeer makes those sources rare, but the search is documented
3. No Group D pan-sear source from Finland/Norway/Sweden beyond the three now present; no British or Central European pan-sear record exists in the leaf yet
4. `reindeer_steak` sibling leaves still hold older Köket.se material

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
