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
cooking_methods_researched: 0 # Partial survey 2026-12-15: confirmed and leafed grill, oven_roast, pan_fry. Enum-wide survey not yet complete (braise, air_fryer, smoker, steam, poach, sous_vide still unchecked).
quality_assessed: 2026-04-27
rest_time_min: 2
rest_time_max: 5
carryover_temp_c: 2
culinary_groups: []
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
| Grill | [grill](./pork_sausage-grill.md) | 3 | 155–160 °F (TH); 160 °F/71 °C (ZA); 72 °C core (DE salsiccia); Chefkoch and Madensverden are source rows, not recipes | 68–72 °C | ⚠️ COLLECTION INCOMPLETE — 3 recipes below 4–6 gate; Groups A/B/C |
| Oven roast | [oven_roast](./pork_sausage-oven_roast.md) | 6 | 72 °C stated (SE ICA); 160 °F/71 °C stated (DE Quick German Recipes); 180–225 °C for about 35–45 min in four time-only sources | 71–72 °C | ⚠️ Groups B/C/D, no Group A |
| Pan fry | [pan_fry](./pork_sausage-pan_fry.md) | 3 | No fetched source states an internal temperature; PL 8–12 min and PH no internal temp; ichkoche.at and Chefkoch are source rows, not recipes | 71 °C cut floor (no fetched proof temperature) | ⚠️ COLLECTION INCOMPLETE — 3 recipes below 4–6 gate; Groups A/D; Group C open |

## Research files by cooking method

- [Grill](./pork_sausage-grill.md) — 3 recipe records (South African braai, Thai, Germany) + Chefkoch and Madensverden source rows; ⚠️ COLLECTION INCOMPLETE (3 recipes); Groups A/B/C; adapted spare-rib record removed
- [Oven Roast](./pork_sausage-oven_roast.md) — 6 sources (Sweden ×2, Australia, UK, South Africa, Germany); ⚠️ Groups B/C/D, no Group A
- [Pan Fry](./pork_sausage-pan_fry.md) — 3 recipe records (DK, Poland, Philippines) + ichkoche.at and Chefkoch source rows; ⚠️ COLLECTION INCOMPLETE (3 recipes); Groups A/D; Group C open

## Open gaps

Method sweep is still open (`cooking_methods_researched: 0`): grill, oven_roast and pan_fry are confirmed and leafed; braise/simmer, air-fryer, hot-smoking, steaming, poaching and sous-vide are unresearched (no braise leaf exists, and the ICA beer-baked oven record is flagged as close to a braise).
Group coverage across the three leaves is A, B, C and D with gaps: Group A is missing from oven_roast and Groups B and C from pan_fry (the demoted Austrian and German source rows are not recipes). The only source-stated post-cook rest is sai ua's 5 minutes in the grill leaf (Meatwave); the Online Grill's 2-hour rest is for the raw filling, not the cooked sausage. No regulator source was fetched this stint — the 71 °C (160 °F) floor is carried forward from the cut file.
Two pan_fry records (ichkoche.at, Chefkoch) and one grill record (Chefkoch) are demoted to source rows because they have no fetchable recipe page, quantities or numbered steps; the Madensverden grill guide is also a source row. The grill leaf holds 3 recipe records (Groups A/B/C) and the pan_fry leaf holds 3 recipe records (Groups A/D), so both carry a restored COLLECTION INCOMPLETE warning; the Polish, Filipino and South African traybake records publish no internal temperature, and the South African boerewors traybake is a Group C oven record but boerewors itself is a mixed beef-and-pork sausage.
