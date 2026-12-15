<!-- KCE:CUT
type: cut
slug: wild_boar_shoulder
name: Wild Boar Shoulder
name_sv: Vildsvinsskuldra
name_da: Vildsvinebov
category: game
meat: wild_boar
cut_type: Wild Boar
usda_safe_c: 71
usda_safe_f: 160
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
improvement_potential: 2199
cooking_methods_researched: 1
quality_assessed: 2026-04-27
rest_time_min: 15
rest_time_max: 30
carryover_temp_c: 5
-->
# Wild Boar Shoulder — Cut Overview

## Cut profile

Wild boar shoulder (*Sus scrofa*) is the anterior limb and associated muscles, primarily the *triceps brachii*, *deltoid*, and *infraspinatus*, surrounded by dense connective tissue layers. Wild boar develops significantly more connective tissue than farmed pig due to its active, ranging lifestyle; the shoulder in particular is built for constant movement and contains large quantities of collagen that must be converted to gelatin during cooking.

The flavour of wild boar shoulder is more intense and gamey than farmed pork, with notes of forest herbs and earthiness from the animal's varied diet. The high collagen content makes it unsuitable for quick, high-heat methods — it is exclusively a slow-roast or braise cut. Minimum collagen conversion temperature: 80+ °C; optimal pull for fall-apart texture: 85–92 °C.

## Styckesprofil

Vildsvinsskuldra är framdelen med skulderbladet och tät bindväv; vildsvinet rör sig mer än tamgrisen och bygger därför mer bindväv, vilket kräver längre bräserings tid. Bräsera den i rödvin, vildfond, enbär, rosmarin, lök och morötter i täckt form tills köttet faller från benet. Vildsvin ska vara genomstekt om det inte trikintestats, men det är bindväven, inte temperaturen, som avgör när skuldan är klar. Sond i den tjockaste muskeldelen borta från skulderbladsbenet.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Oven roast | [wild_boar_shoulder-oven_roast.md](./wild_boar_shoulder-oven_roast.md) | 3 sources — below the gate, no group label, no temperature discussion |
| Braise | [wild_boar_shoulder-braise.md](./wild_boar_shoulder-braise.md) | 4 sources, Group B — 300 °F, 2–4½ h, pull 180–195 °F |
| Slow cooker | [wild_boar_shoulder-slow_cooker.md](./wild_boar_shoulder-slow_cooker.md) | 5 sources, Group B — LOW 7–10 h, fork test, no probe anywhere |
| Smoker | [wild_boar_shoulder-smoker.md](./wild_boar_shoulder-smoker.md) | empty — no records |

## Improvement potential

**2199** — the base for this category is 3455. The improvement potential falls as the file gains data, so a lower number means less
is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 288 leaves (three at the gate, the smoker leaf empty), 384 records (twelve), 64
culinary groups (two labelled instances), 128 method descriptions, 64 numeric temperature sections, 64 cut
temperatures, 32 safe temperature, 96 behaviour (both profiles reason across the 80 °C collagen point and the
85–92 °C pull band).

What is open, and where the next pass would gain most:

1. **The oven leaf is below the gate.** Three records, no culinary-group label and no temperature discussion. It is
   the oldest leaf in the cut and the weakest.
2. **The smoker leaf is empty.** Either four fetched records or delete it and drop `smoker`.
3. **No slow-cooker page states a temperature.** Five records and zero probes, while the braise leaf next door gives
   180 °F and 195 °F. The cut file's 190–205 °F band rests on two Italian oven pages only.
4. **Groups A and C are still missing.** Every record in the two new leaves is Group B. A Levantine or North African
   boar or pork-shoulder braise would be the first non-European page.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
