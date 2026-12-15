<!-- KCE:CUT
type: cut
slug: ground_pork
name: Ground Pork
name_sv: Fläskfärs
name_da: Hakket svinekød
category: pork
meat: pig
cut_type: Ground
usda_safe_c: 71
usda_safe_f: 160
recommended_doneness: well_done
methods:
- braise
- grill
- pan_fry
- steam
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
improvement_potential: 1503
cooking_methods_researched: 0 # Partial survey 2026-12-15: confirmed and leafed braise, pan_fry, grill, steam. Enum-wide survey not yet complete (oven_roast, stir_fry, soup/boil, air_fryer, slow_cooker, pressure_cooker, sous_vide, smoke, poach still unchecked).
quality_assessed: 2026-04-26
rest_time_min: 2
rest_time_max: 5
carryover_temp_c: 2
-->
# Ground Pork — Cut Overview

## Cut profile

Ground pork (minced pork) is made by grinding pork shoulder, belly, or a blend of primal trimmings. Standard ground pork is typically 70–80% lean with 20–30% fat; the higher fat content gives it a juicy, cohesive texture when cooked and makes it more forgiving than ground beef or turkey. Ground pork is the basis of countless preparations worldwide — from Italian ragù and Swedish köttbullar to Chinese dumplings and Mexican chorizo. Because grinding distributes any surface bacteria throughout the mass, the USDA minimum safe internal temperature is 71°C (160°F). At 63–68°C the centre can still be pink and is not safe for ground meat; at 71°C it is safe and juicy; above 77°C the fat renders out and the crumbles turn dry and grainy. Carryover is negligible (about 2°C).

## Styckesprofil

Fläskfärs görs av bog, bringa eller trimmning från grisen och säljs i svensk butik med fetthalt angiven, oftast mellan tio och tjugo procent. Fettet ger en saftig, sammanhängande textur och gör färsen tolerant mot lite längre tillagning. Fläskfärs ska alltid genomstekas: Livsmedelsverket rekommenderar att köttfärs hettas upp ordentligt, och färgen är ingen garanti — mät i biffen. Vid 63–68 °C kan mitten ännu vara rosa och rå; vid 71 °C har färsen stelnat och är saftig, och över 77 °C smälter fettet ut och färsen blir torr och grynig. Färsen används i köttbullar, färslimpa, kål- och paprikafyllningar och i blandfärs.

## Per-method temperature application (researched 2026-12-15)

| Method | Leaf | Sources | Observed numerical evidence | Measured band | Gate status |
|---|---|---|---|---|---|
| Braise | [braise](./ground_pork-braise.md) | 4 | no internal temperatures; books and recipes give time-only wet phases | — (house 71 °C) | ⚠️ Groups A/B/D; source books, time-only |
| Pan fry | [pan_fry](./ground_pork-pan_fry.md) | 4 | 71–75 °C in DK/AT/ES records; SE record time-only | 71–75 °C | ✅ 4 sources, Groups B/D |
| Grill | [grill](./ground_pork-grill.md) | 4 | 160 °F/71 °C (VN ×2, BG); RO pulls 140–145 °F and notes 160 °F recommended | 71 °C | ⚠️ Groups A/D; Balkan records mix pork with beef |
| Steam | [steam](./ground_pork-steam.md) | 4 | no numerical internal temperatures; 10–20 min steam; house 71 °C | 10–15 min / 71 °C | ⚠️ Group A only |

## Research files by cooking method

- [Braise](./ground_pork-braise.md) — 4 sources (Italian, Vietnamese, British/Middle Eastern, Swedish); time-only, Group C not claimed
- [Grill](./ground_pork-grill.md) — 4 sources (Vietnamese ×2, Bulgarian, Romanian); ⚠️ Groups A/D, two mixed pork-and-beef
- [Pan Fry](./ground_pork-pan_fry.md) — 4 sources (DK, AT, ES/RO, SE); ✅ count met, Groups B/D
- [Steam](./ground_pork-steam.md) — 4 sources (Cantonese/Chinese ×4); ⚠️ Group A only

## Improvement potential

**Improvement potential: 1503** (base 3455, meat). Deducted: 128 cut file; 4 finished leaves × 96 = 384; 16 leaf recipes × 32 = 512; 8 culinary-group placements × 32 = 256; preferred temperatures 64; safe temperature 32; behaviour description EN + SV 192; leaf certificates 4 × 96 = 384. Cut file carries no recipes of its own. Total deducted 1952.

The improvement potential counted: cut file reduction, four finished leaves (braise, pan_fry, grill, steam), their 16 recipe records and 8 group placements (braise A/B/D, pan_fry B/D, grill A/D, steam A), cut-level preferred and safe temperatures, cut behaviour rows in English and Swedish, and one 96 certificate for each finished leaf (method description, method-specific temperatures, behaviour reasoning).

### Improvement priorities

1. Complete the enum-wide method survey before setting `cooking_methods_researched: 1`: check oven_roast, stir_fry, soup/boil, air_fryer, slow_cooker, pressure_cooker, sous_vide, smoke and poach with fetched sources; leaf any confirmed method with 4–6 recipes.
2. Grill leaf covers Groups A and D only, and both Balkan recipes mix pork with beef — fetch one Group B and one Group C grilled ground-pork recipe, preferably single-pork.
3. Steam leaf is four Cantonese/Chinese sources (Group A only) — fetch steamed ground-pork recipes from other traditions (e.g. Thai, Filipino, Japanese) or document them as unavailable.
4. Braise leaf is built from cookbook references and has no internal temperatures — add fetched online sources with method detail and, where available, a Group C recipe.
5. Oven roasting (meatballs, meatloaf, patties) is a plausible further method and is not yet leafed.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
