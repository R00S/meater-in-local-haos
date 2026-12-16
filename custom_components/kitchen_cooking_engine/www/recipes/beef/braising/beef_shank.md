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
- sous_vide
- boil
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
cooking_methods_researched: 0 # Method sweep still open: steam and air-fryer shank methods have not been researched; braise, slow_cooker, pressure_cooker, sous_vide and boil are leafed.
culinary_groups: [] # cut file holds no recipes of its own; the leaves carry A/B/C/D
quality_assessed: 2026-04-26
rest_time_min: 10
rest_time_max: 15
carryover_temp_c: 3
-->
# Beef Shank / Osso Buco — Cut Overview

## Cut profile

Beef shank is the lower portion of the front (foreshank) or hind (hindshank) leg, structurally one of the most aggressively-worked muscles in the carcass: the constant motion of walking and standing builds dense bundles of muscle fibre wrapped in thick sheets of connective tissue, with a substantial central marrow bone running through cross-cut steaks (the *osso buco* preparation). Raw shank is among the toughest cuts in the animal; braised slowly for 3–4 hours at 85–95 °C, the connective tissue dissolves into rich gelatin, the marrow renders into the sauce, and the muscle becomes pull-apart tender. The bone-in cross-cut section holds shape because the connective-tissue ring around the muscle keeps it bound during the cook. Carryover is negligible — the surrounding liquid buffers temperature swings.

The two main routes reach the same fork-tender end point by different clocks: an oven braise takes 2–4 hours at 150–165 °C, while a pressure cooker does the same collagen conversion in 30–60 minutes at full pressure. Sous vide instead holds the meat at a steady bath of 57–92 °C for 5–72 hours, keeping the marrow and juices in the bag, and boiling simmers the shank fully submerged for 1–8 hours, trading a crust and a reduced sauce for a clear, gelatin-rich broth.

## Styckesprofil

Oxlägg är läggen från frambenet — i svensk styckning framlägget, alltså den nedre delen av benet där senor och bindväv dominerar och köttet sitter i täta knippen kring märgbenet. Det är en av de mest arbetade musklerna på djuret och därför en av de segaste detaljerna i rå form. Vid lång brässering, tre till fyra timmar i 85–95 °C, löses bindväven till gelatin, märgen smälter ut i såsen och köttet blir trådigt och lätt att dra isär. Skivor med ben — det italienska snittet för osso buco — håller formen tack vare bindvävsringen runt muskelköttet. Eftervärmningen är försumbar eftersom den omgivande vätskan jämnar ut temperaturen.

## Research files by cooking method

| Method | Leaf | Records | Numeric | Non-numeric | Groups | Status |
|--------|------|---------|---------|-------------|--------|--------|
| `braise` | [Braise](./beef_shank-braise.md) | 7 | 5 pull figures | 2 | A, B, C, D | ⚠️ COLLECTION INCOMPLETE |
| `slow_cooker` | [Slow Cooker](./beef_shank-slow_cooker.md) | 7 | 6 | 1 | A, B, C, D | ⚠️ COLLECTION INCOMPLETE |
| `pressure_cooker` | [Pressure Cooker](./beef_shank-pressure_cooker.md) | 9 | 0 doneness | 9 (1 safety floor quoted) | A, B, C, D | ⚠️ COLLECTION INCOMPLETE |
| `sous_vide` | [Sous Vide](./beef_shank-sous_vide.md) | 6 | 6 bath targets | 0 | A, B, D | ⚠️ COLLECTION INCOMPLETE |
| `boil` | [Boil](./beef_shank-boil.md) | 6 | 0 | 6 | A, B, C, D | ⚠️ COLLECTION INCOMPLETE |

35 recipes across 5 methods.

## Temperature consensus

Derived from the records in the five leaves. No figures are averaged, and the cut's own probe target is shown separately from source-stated temperatures.

- **Braise:** 88–94 °C at the pull, set by the tissue rather than the cuisine; the four book records sit at 91–94 °C and the American Dolge record at 88–93 °C, while two records give only a fork-tender cue. Oven heat 150–165 °C.
- **Slow cooker:** the four book records pull at 92–94 °C after 8–9 hours on low; two Rumba Meats pages state 160 °F (71 °C), recorded as a disagreement and not averaged, and the Group C record states no internal temperature.
- **Pressure cooker:** no record states a doneness internal temperature; the leaf's nine timings run 30–60 minutes at high pressure plus 0–30 minutes natural release, and feel is the only test. The quoted USDA FSIS 145 °F is a safety floor, not an end point.
- **Sous vide:** all six records give bath temperatures (57–92 °C for 5–72 hours); a sealed bag cannot be probed, and none states a serving temperature. Group C is missing.
- **Boil:** none of the six records states an internal or pull temperature; the leaf gives a 1–8 hour simmer range with texture and time as the cues.

The cut's `pulled` probe band (88–96 °C / 190–205 °F, target 93 °C / 200 °F) is supported by the braise and slow-cooker records; the pressure-cooker and boil records reach the same fork-tender texture by time and feel without stating a temperature, and the sous-vide leaf uses bath temperatures as its target.

## Summary

- **Records:** 35 in **5** method leaves — `braise` 7, `slow_cooker` 7, `pressure_cooker` 9, `sous_vide` 6, `boil` 6.
- **Leaves:** 5; `methods:` lists `braise`, `slow_cooker`, `pressure_cooker`, `sous_vide`, `boil`.
- **Culinary groups present in the leaves:** **A, B, C, D** in braise, slow_cooker, pressure_cooker and boil; **A, B, D** in sous_vide. This cut file has no recipes of its own, so its `culinary_groups` is `[]`.
- **Numeric sources:** 5 pull figures in braise, 6 numeric records in slow_cooker, 0 doneness temperatures in pressure_cooker, 6 bath temperatures in sous_vide, 0 in boil.
- **Negative searches:** logged in each updated leaf (braise, slow_cooker, pressure_cooker, sous_vide, boil).
- **Sources accepted this stint:** braise 2, slow_cooker 2, pressure_cooker 1, sous_vide 6, boil 6; all fetched 2026-12-15. Earlier records are accepted as written and were not re-verified.
- **Reviewer sign-off:** 2026-12-16 (round 3, 0 items).

## Collection status

| Field | Value |
|-------|-------|
| Records | 35 (braise 7, slow_cooker 7, pressure_cooker 9, sous_vide 6, boil 6) |
| Method leaves | 5 (`braise`, `slow_cooker`, `pressure_cooker`, `sous_vide`, `boil`) |
| Culinary groups | A, B, C, D in four leaves; A, B, D in `sous_vide` |
| Numeric sources | braise 5 pull figures; slow_cooker 6; pressure_cooker 0; sous_vide 6 bath targets; boil 0 |
| Negative searches | logged in each updated leaf |
| `cooking_methods_researched` | 0 — method sweep still open (steam and air fryer not researched) |
| Leaf warning marker | ⚠️ COLLECTION INCOMPLETE |
| Reviewer sign-off | 2026-12-16 |

## Open gaps

What is open, and where the next pass would gain most:

1. **The pressure-cooker leaf still has no probe figure for doneness.** Nine records, timings from 30 to 60 minutes, and every one tests with a fork, tongs or knife. No page says what a shank reads after cooking under pressure; the only quoted regulator figure is the USDA FSIS 145 °F safety floor.
2. **The slow-cooker leaf's Group C record has no internal temperature.** The group spread is closed (A, B, C, D) by Chef Ali's Moroccan shank, but it gives only a fall-off-the-bone cue; the two Rumba Meats pages both state 160 °F (71 °C), recorded as a disagreement with the 92–94 °C band.
3. **The sous-vide leaf has no Group C record.** Searches in Turkish, Arabic and Moroccan sources found only sous-vide lamb shank and a braised beef shank tagine; no sous-vide beef shank recipe from a Group C tradition was accepted.
4. **The boil leaf has no numeric temperature at all.** All six records (Japanese, Filipino, French, German, Turkish, Russian) state time and texture cues only; no source in any searched language states an internal or pull temperature for boiled shank.
5. **The method survey is still open.** `cooking_methods_researched` stays 0: braise, slow cooker, pressure cooker, sous-vide and boil are written up, but steam and air-fryer shank have not been researched.
6. **The two routes are compared only at summary level.** The cut profile now states the braise, pressure, sous-vide and boil routes side by side from figures already in the leaves; no source in the leaves directly compares the methods in one recipe.
