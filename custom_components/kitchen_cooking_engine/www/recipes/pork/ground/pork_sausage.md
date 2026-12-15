<!-- KCE:CUT
type: cut
slug: pork_sausage
name: Pork Sausage
name_sv: Fläskkorv
name_da: Svinepølse
category: pork
meat: pig
cut_type: Ground
usda_safe_c: 71
usda_safe_f: 160
recommended_doneness: well_done
methods:
- grill
- oven_roast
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
improvement_potential: 1823
cooking_methods_researched: 0 # Partial survey 2026-12-15: confirmed and leafed grill, oven_roast, pan_fry. Enum-wide survey not yet complete (braise, air_fryer, smoker, steam, poach, sous_vide still unchecked).
quality_assessed: 2026-04-27
rest_time_min: 2
rest_time_max: 5
carryover_temp_c: 2
-->
# Pork Sausage — Cut Overview

## Cut profile

Pork sausage is a processed meat product made from finely minced or coarsely ground pork, seasoned with salt, pepper, herbs and spices, and encased in natural pig intestine or synthetic collagen casing. Fat content is typically 20–30%, essential for juiciness and flavour development. Fresh sausages require cooking to a minimum internal temperature of 71°C (160°F); pre-cooked or smoked sausages require only reheating to serving temperature (60–65°C). At 65°C the centre of a fresh sausage is still raw; at 71–72°C it is safe and juicy; above 80°C the fat and juices escape, the casing splits and the sausage turns dry and crumbly. Pricking or cutting small slits before cooking lets steam out and reduces bursting. The casing is the critical monitoring challenge: if it ruptures early, moisture and fat escape and the sausage dries out. Probing from one end into the centre avoids puncturing the casing mid-body. Carryover is 2–3°C.

Target internal temperatures (grill):
- Fully cooked/safe: **71–75 °C (160–167 °F)**
- ⚠️ Do not pull before 71 °C — pork sausage must be fully cooked

## Styckesprofil

Fläskkorv är en förädlad produkt av finhackat eller grovmalet fläsk, kryddad och stoppad i fjälster eller formad till stång. I svensk butik är den en husmanskostklassiker: falukorv, prinskorv, isterband och grillkorv bygger alla på fläsk, och många av dem på bindemedel som mjöl eller potatis. Eftersom korven är malen och ofta rimmad ska den alltid värmas genomgående — rå korv ska genomstekas enligt Livsmedelsverket, medan färdigkokt korv bara behöver bli varm. Vid 65 °C är mitten av färsk korv fortfarande rå; vid 71–72 °C är den genomkokt och saftig, och över 80 °C smälter fettet ut, fjälstret brister och korven blir torr.

## Per-method temperature application (researched 2026-12-15)

| Method | Leaf | Sources | Observed numerical evidence | Measured band | Gate status |
|---|---|---|---|---|---|
| Grill | [grill](./pork_sausage-grill.md) | 5 | 155–160 °F (TH); 160 °F/71 °C (ZA); 71–75 °C in DK/AT/DE records; one adapted record | 68–75 °C | ✅ 5 sources, Groups A/B/C |
| Oven roast | [oven_roast](./pork_sausage-oven_roast.md) | 4 | 72 °C stated (SE ICA); 200–225 °C for 20–45 min in three time-only sources | 72 °C | ⚠️ Groups B/D; Sweden ×2 |
| Pan fry | [pan_fry](./pork_sausage-pan_fry.md) | 4 | 71–75 °C in DK/AT/DE records; PL time-only 8–12 min | 71–75 °C | ✅ 4 sources, Groups B/D; Groups A/C open |

## Research files by cooking method

- [Grill](./pork_sausage-grill.md) — 5 sources (DK, AT, DE, South African braai, Thai); ✅ Groups A/B/C; one adapted spare-rib record flagged
- [Oven Roast](./pork_sausage-oven_roast.md) — 4 sources (Sweden ×2, Australia, UK); ⚠️ Groups B/D, Swedish duplication
- [Pan Fry](./pork_sausage-pan_fry.md) — 4 sources (DK, AT, DE, Poland); ✅ count met, Groups B/D

## Improvement potential

**Improvement potential: 1823** (base 3455, meat). Deducted: 128 cut file; 3 finished leaves × 96 = 288; 13 leaf recipes × 32 = 416; 7 culinary-group placements × 32 = 224; preferred temperatures 64; safe temperature 32; behaviour description EN + SV 192; leaf certificates 3 × 96 = 288. Cut file carries no recipes of its own. Total deducted 1632.

The improvement potential counted: cut file reduction, three finished leaves (grill, oven_roast, pan_fry), their 13 recipe records and 7 group placements (grill A/B/C, oven_roast B/D, pan_fry B/D), cut-level preferred and safe temperatures, cut behaviour rows in English and Swedish, and one 96 certificate for each finished leaf.

### Improvement priorities

1. Complete the enum-wide method survey before setting `cooking_methods_researched: 1`: check braise (sausage casserole/stew), air_fryer, smoker, steam/poach and sous_vide with fetched sources; leaf any confirmed method with 4–6 recipes.
2. Oven-roast leaf needs one non-Swedish European source and one Group A or C recipe; the Swedish pair currently leaves the distinct row open.
3. Pan-fry leaf has Groups B and D only — add a Group A (e.g. Chinese or Thai sausage) and a Group C recipe.
4. Grill leaf now carries Group A (sai ua) and C (boerewors) records; replace the adapted ichkoche spare-rib record with a true grilled pork-sausage recipe when one is fetched, and add one more Group D source.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
