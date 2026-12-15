<!-- KCE:CUT
type: cut
slug: rabbit_legs
name: Rabbit Legs
name_sv: Kaninlår
name_da: Kaninlår
category: game
meat: rabbit
cut_type: Rabbit
usda_safe_c: 71
usda_safe_f: 160
recommended_doneness: dark_meat_optimal
methods:
- braise
- oven_roast
doneness:
- name: well_done
  target_c: 71
  target_f: 160
  min_c: 68
  min_f: 155
  max_c: 77
  max_f: 170
  usda_safe: true
- name: dark_meat_optimal
  target_c: 77
  target_f: 170
  min_c: 74
  min_f: 165
  max_c: 82
  max_f: 180
  usda_safe: true
  recommended: true
- name: pulled
  target_c: 93
  target_f: 200
  min_c: 88
  min_f: 190
  max_c: 96
  max_f: 205
  usda_safe: true
improvement_potential: 2367
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 3
-->
# Rabbit Legs — Cut Overview

## Cut profile

Rabbit (*Oryctolagus cuniculus*) legs (front and hind) are the most commonly braised cut. The hind legs carry more meat and are the prime braising cut; the front legs are often included for flavour. Rabbit is lean, low in fat, and prone to drying if overcooked — braising in wine, stock, or cream keeps the meat moist while allowing the connective tissue to break down.

The French tradition (lapin aux pruneaux, lapin à la moutarde) is the most internationally recognised; German, Italian, and British traditions also have strong recipes. Braising time: 45–75 minutes. The meat should be fork-tender and pulling away from the bone.

Target internal temperature: **74–77 °C (165–175 °F)** — rabbit, like chicken, should be cooked through. Fork-tender braised rabbit reads 74–80 °C.

## Styckesprofil

Kaninlår är fram- och bakbenen på kaninen, och bakbenen bär mest kött och är det snitt som används mest. Kaninen är mycket mager och torkar ut lätt, så benen blir bäst bräserade i vätska med vin, fond, lök, morötter, rosmarin och vitlök. Sonden visar 71 °C när köttet är färdigt, och eftervärmningen är omkring 3 °C — mät i den tjockaste köttmassan i bakbenet. En slow cooker kan låta benen stå på låg värme i flera timmar med minimal tillsyn.

## Research files by cooking method

| Method | Leaf | Records | Culinary groups | Gate status |
|---|---|---|---|---|
| Braise | [braise](./rabbit_legs-braise.md) | 4 | B (German, British, Italian), A (Chinese) | ✅ count met, distinct met |
| Oven roast | [oven_roast](./rabbit_legs-oven_roast.md) | 4 | B (British, German, Danish), D (Swedish) | ✅ count met, distinct met |

## Improvement potential

**2367** — the base for this category is 3455. The improvement potential falls as the file gains data, so a lower number means less is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 192 leaves (braise and oven roast, 96 each), 256 records (four in each leaf at 32 each), 128 culinary groups (two in each leaf — Group B plus one other), 64 cut temperatures, 32 safe temperature, 96 cut behaviour (the profile reasons from a 74 °C floor to the 80 °C slice-to-shred line), and 192 leaf certificate rows (96 for each leaf).

### What is open

1. `cooking_methods_researched` stays 0. Both leaves are now four records deep, but no method sweep was run on 2026-12-14 — stew, grill, sous vide, slow cooker and pressure cooker were not searched.
2. **The oven roast leaf carries two bands 17 °C apart**: 74 °C from Britain, Germany and Denmark, and 57 °C with a 60 °C ceiling from a Swedish professional-kitchen page. The cut's own doneness model uses the 74 °C figure. Settling this is a doneness decision for the cut, not a leaf-level one.
3. **The cut file has no recipes of its own.** All eight records live in the leaves, so the 64-per-record cut row and its 32-per-group bonus are untouched.
4. Culinary Group C has no record on either leaf. No African, Caribbean, Arabic or Persian rabbit recipe in a form the TOR accepts was found on 2026-12-14.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
