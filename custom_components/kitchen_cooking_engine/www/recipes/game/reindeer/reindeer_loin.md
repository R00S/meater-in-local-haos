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
improvement_potential: 2927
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

- [Pan Sear](./reindeer_loin-pan_sear.md) — 1 source: Culinari / Inarin Luonnonporo (Finland, 90 °C oven with a 50–55 / 55–60 / 60–65 °C alarm, 10 min rest); Groups A, B, C needed
- [Oven Roast](./reindeer_loin-oven_roast.md) — 1 source: Swedish Wild (Johannes Örnemark, 125 °C oven, out at 50 °C and rest to 52 °C); Groups A, B, C needed

## Improvement potential

**2927** under `IMPROVEMENT_POTENTIAL_SYSTEM.md` (base 3455 for meat): cut file 128, two leaves at 8
(none reaches the four-source gate), 2 leaf recipes 64, 2 leaf culinary-group bonuses 64, 2 leaf
method descriptions 64, cut preferred temperatures 64, safe temperature 32, behaviour 96 (English
only — the Swedish profile names two degrees but does not reason about them).

### Improvement priorities

1. Both leaves hold one source — each needs three more before a `## Temperature consensus` can carry weight; the Group D pair (Finland 90 °C, Sweden 125 °C) is the only comparison available today
2. Missing Groups A, B and C in both leaves — no Asian, Western European or African/Middle Eastern reindeer loin record has been fetched
3. `reindeer_loin-pan_sear` and `reindeer_loin-oven_roast` were cross-references until 2026-12-12; their own records now exist and the cross-reference lines are gone, but the sibling `reindeer_steak` leaves still hold the older Köket.se material

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
