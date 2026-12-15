<!-- KCE:CUT
type: cut
slug: beef_shank
name: Beef Shank / Osso Buco
name_sv: Oxlägg
name_da: Okseskank / osso buco
category: beef
meat: cow
cut_type: Braising Cuts
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: pulled
methods:
- braise
- slow_cooker
- pressure_cooker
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
improvement_potential: 1855
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 10
rest_time_max: 15
carryover_temp_c: 3
-->
# Beef Shank / Osso Buco — Cut Overview

## Cut profile

Beef shank is the lower portion of the front (foreshank) or hind (hindshank) leg, structurally one of the most aggressively-worked muscles in the carcass: the constant motion of walking and standing builds dense bundles of muscle fibre wrapped in thick sheets of connective tissue, with a substantial central marrow bone running through cross-cut steaks (the *osso buco* preparation). Raw shank is among the toughest cuts in the animal; braised slowly for 3–4 hours at 85–95 °C, the connective tissue dissolves into rich gelatin, the marrow renders into the sauce, and the muscle becomes pull-apart tender. The bone-in cross-cut section holds shape because the connective-tissue ring around the muscle keeps it bound during the cook. Carryover is negligible — the surrounding liquid buffers temperature swings.

## Styckesprofil

Oxlägg är läggen från frambenet — i svensk styckning framlägget, alltså den nedre delen av benet där senor och bindväv dominerar och köttet sitter i täta knippen kring märgbenet. Det är en av de mest arbetade musklerna på djuret och därför en av de segaste detaljerna i rå form. Vid lång brässering, tre till fyra timmar i 85–95 °C, löses bindväven till gelatin, märgen smälter ut i såsen och köttet blir trådigt och lätt att dra isär. Skivor med ben — det italienska snittet för osso buco — håller formen tack vare bindvävsringen runt muskelköttet. Eftervärmningen är försumbar eftersom den omgivande vätskan jämnar ut temperaturen.

## Research files by cooking method

- [Braise](./beef_shank-braise.md)
- [Slow Cooker](./beef_shank-slow_cooker.md)
- [Pressure Cooker](./beef_shank-pressure_cooker.md)
## Improvement potential

**1855** — the base for this category is 3455. The improvement potential falls as the file gains data, so a lower number means less
is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 288 leaves (three at the gate), 416 records (thirteen), 288 culinary groups (nine
labelled instances), 96 method descriptions, 96 numeric temperature sections, 96 leaf behaviour, 64 cut
temperatures, 32 safe temperature, 96 cut behaviour (both profiles reason across the 85–95 °C pot and the way the
collagen converts at 91–94 °C).

What is open, and where the next pass would gain most:

1. **The pressure-cooker leaf has no probe figure anywhere.** Five fetched pages, five timings from 30 to 45
   minutes, and every one of them tests with a fork. No page in the tree says what a shank reads after 35 minutes
   under pressure — the single biggest silence this cut carries.
2. **The slow-cooker leaf has no Group C record.** Braise covers A, B, C and D; the slow cooker covers A, B and D.
   A Moroccan or West African slow-cooked shank would close it.
3. **The method survey is not finished.** `cooking_methods_researched` stays 0: braise, slow cooker and pressure
   cooker are written up, but nobody has asked whether shank is boiled for soup, steamed, or cooked in an air
   fryer, and those questions are cheaper to answer than another leaf on the three methods already here.
4. **The two routes are never compared in the cut profile.** Three to four hours at 150–165 °C and 35 minutes at
   full pressure reach the same 91–94 °C, and the profile describes only the first.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
