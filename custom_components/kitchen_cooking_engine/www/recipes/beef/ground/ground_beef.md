<!-- KCE:CUT
type: cut
slug: ground_beef
name: Ground Beef
name_sv: Nötfärs
name_da: Hakket oksekød
category: beef
meat: cow
cut_type: Ground
usda_safe_c: 71
usda_safe_f: 160
recommended_doneness: well_done
methods:
- braise
- grill
- pan_fry
doneness:
- name: well_done
  target_c: 71
  target_f: 160
  min_c: 68
  min_f: 155
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
improvement_potential: 1887
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 2
rest_time_max: 5
carryover_temp_c: 2
-->
# Ground Beef — Cut Overview

## Cut profile

Ground beef (minced beef) is made by grinding beef, most commonly from the chuck primal or a blend of trimmings. The fat-to-lean ratio is the primary quality variable: 80/20 is standard for most preparations; 85/15 is leaner; 70/30 is richer and juicier. Because grinding ruptures muscle cells and distributes surface bacteria throughout the mass, the USDA and equivalent international food-safety authorities require a minimum internal temperature of 71°C (160°F) — there is no medium-rare option for ground beef the way there is for whole steaks. Carryover is minimal (1–2°C) given the fine grind and rapid heat transfer.

## Styckesprofil

Nötfärs är i svensk butik en egen styckdetalj och märks efter fetthalt — vanligast 5, 12, 15 eller 20 % fett. Den mals av sådant som inte blir stek eller biff, i praktiken framdelskött som bog, bringa, lägg och nacke, och svensk färs omfattas dessutom av kravet att förhållandet mellan kollagen och köttprotein ska ligga under 15 %, vilket begränsar hur mycket senor och puts som får följa med i malen. Fetthalten styr användningen: 12 % är standarden för köttfärssås, köttbullar och tacos, 15–20 % ger saftigare burgare medan 5 % kräver att man tillsätter fett i pannan. Eftersom malningen fördelar bakterierna från köttets yta genom hela massan måste nötfärs vara genomstekt, till 70 °C i kärnan enligt Livsmedelsverket — till skillnad från en hel biff, som kan serveras rosa. Eftervärmningen är liten, 1–2 °C, eftersom den fint malda massan snabbt tar upp och avger värme.


## Swedish safety temperature — Livsmedelsverket

Livsmedelsverket: "För att vara genomstekt ska köttfärs ha nått 70 graders
innertemperatur" — the colour of the meat is not a safe guide
([köttfärs](https://www.livsmedelsverket.se/matvanor-halsa--miljo/matsvinn/svinnkoll/kottfars)).
The frontmatter keeps USDA's 71 °C because the temperature model is built on it;
the Swedish `## Styckesprofil` states the Swedish 70 °C, as a Swedish cook will
follow Livsmedelsverket rather than USDA.

## Research files by cooking method

- [Braise](./ground_beef-braise.md)
- [Grill](./ground_beef-grill.md)
- [Pan Fry](./ground_beef-pan_fry.md)
## Improvement potential

**1887** — the base for this category is 3455. The improvement potential falls as the file gains data, so a lower number means less
is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 288 leaves (three at the gate), 384 records (twelve), 288 culinary groups (nine
labelled instances), 96 method descriptions, 96 numeric temperature sections, 96 leaf behaviour, 64 cut
temperatures, 32 safe temperature, 96 cut behaviour (both profiles reason across the 70–74 °C window and the
drying that starts above it).

What is open, and where the next pass would gain most:

1. **The grill leaf has no Group D record.** Two Levantine pages, one Pakistani and one Canadian: three groups but
   nothing from the Nordic or Slavic side, where ground meat is shaped and grilled as well.
2. **The braise leaf measures the sauce, not the meat.** Its 86–92 °C band is a simmer temperature, and no record
   says how far past the 71 °C floor the beef actually went. A page that probes a ragù would be new information.
3. **Nobody states a pan temperature**, in any leaf. Four pan-fry records say "hot" or "shimmering" and give no
   surface reading, which is the one number the method turns on.
4. **The method survey is not finished.** `cooking_methods_researched` stays 0: braise, grill and pan fry are
   written up, but oven bake, smoker and air fryer are unasked — and the Lebanese page describes an oven and an air
   fryer route that belong in their own leaves, not in the grill leaf.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
