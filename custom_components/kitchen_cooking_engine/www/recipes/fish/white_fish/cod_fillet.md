<!-- KCE:CUT
type: cut
slug: cod_fillet
name: Cod Fillet
name_sv: Torskfilé
name_da: Torskefilet
category: fish
meat: white_fish
cut_type: White Fish
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- air_fryer
- oven_bake
- oven_roast
- pan_fry
- smoker
doneness:
- name: medium
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
- name: well_done
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 66
  max_f: 150
  usda_safe: true
  recommended: true
improvement_potential: 1622
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-05-31
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 2
-->
# Cod Fillet — Cut Overview

## Cut profile

Atlantic cod (*Gadus morhua*) fillet is cut from the sides of the fish; the flesh is firm, bright white when raw and milky white when cooked, with large moist flakes separated by thin layers of connective tissue. Cod is lean (less than 1% fat), which means it has no internal fat to provide self-basting protection during high-heat cooking; the natural moisture and gelatin in the connective tissue are the primary sources of perceived juiciness. Pan frying is a very common preparation — the high heat of the pan produces a golden-brown crust on the thin, flour- or breadcrumb-coated exterior while the interior cooks gently. Battered cod (fish and chips) uses the batter as insulation; simple pan-fried cod relies on a light coating of seasoned flour or the naked flesh. Carryover is minimal (2–3 °C) given the lean composition; the flesh transitions from moist-and-flaky to dry-and-crumbly rapidly above 65 °C.

## Styckesprofil

Torskfilén skärs från sidorna av atlantisk torsk (*Gadus morhua*): fast, klart vitt kött som kokt delar sig i stora, saftiga flagor åtskilda av tunna bindvävshinnor. Torsken är mager (under 1 % fett), så den har inget eget fett som bastar den vid hög värme — saftigheten kommer från vattnet i köttet och från gelatinet i bindväven. Pannstekning är den vanligaste svenska beredningen: en het panna ger gyllenbrun yta på den mjölade eller panerade filén medan insidan blir klar varsamt, och en panering fungerar som isolering precis som i panerad fisk. Filén går snabbt från saftig och flagig till torr och smulig, så ta den av värmen i tid och lita på att den fortsätter uppåt ett par grader. Sonden sätts i den tjockaste delen, från sidan.

## Research files by cooking method

- [Air Fryer](./cod_fillet-air_fryer.md)
- [Oven Bake](./cod_fillet-oven_bake.md)
- [Oven Roast](./cod_fillet-oven_roast.md) — 4 sources: Norrmejerier (Swedish, 175 °C, about 15 minutes), El Mundo (Spanish, 190 °C, 10–12 minutes on fried tomato), Teleculinária (Portuguese, 185 °C until golden) and GialloZafferano (Italian, 200 °C, 35–40 minutes). Groups B and D. None of the four states an internal temperature
- [Pan Fry](./cod_fillet-pan_fry.md)
- [Smoker](./cod_fillet-smoker.md)

## Improvement potential

**1622** under `IMPROVEMENT_POTENTIAL_SYSTEM.md` (base 3350 for fish): cut file 128, five leaves at 480
(all five carry four or five records and pass the four-source gate), 23 leaf records 736, leaf
culinary-group bonuses 64 (Group B and Group D in the new oven roast leaf; the four older leaves name
no group), five leaf method descriptions 160, two leaf temperature sections 64 (oven roast and smoker),
cut preferred temperatures 64, safe temperature 32, behaviour 0 (the profile gives one threshold, 65 °C,
and never compares the fish at two temperatures).

Methods survey incomplete — `cooking_methods_researched: 0` still stands: this pass confirmed oven
roasting and found no method the tree lacks, but a full survey has not been written down here.

### Improvement priorities

1. Four of the five leaves have no temperature section — the air fryer, oven bake and pan fry leaves conclude with recipes only, so their findings are not summarised where a reader looks
2. The records in the air fryer, oven bake, pan fry and smoker leaves carry no `Culinary Group` label, so those 19 records count zero groups
3. The new oven roast leaf states in so many words that no source gives an internal temperature; the 63 °C `well_done` figure therefore rests on the oven bake leaf and USDA alone
4. Groups A and C are missing from all five leaves

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
