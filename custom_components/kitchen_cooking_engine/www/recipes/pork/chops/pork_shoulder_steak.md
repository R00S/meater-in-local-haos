<!-- KCE:CUT
type: cut
slug: pork_shoulder_steak
name: Pork Shoulder Steak
name_sv: Bogskiva
name_da: Nakkekotelet
category: pork
meat: pig
cut_type: Chops & Tenderloin
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- air_fryer
- braise
- grill
- oven_broil
- oven_roast
- pan_fry
- sous_vide
doneness:
- name: medium
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 66
  max_f: 150
  usda_safe: true
- name: well_done
  target_c: 71
  target_f: 160
  min_c: 68
  min_f: 155
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
improvement_potential: 471
cooking_methods_researched: 1 # Enum-wide survey of every CookingMethod against fetched sources for this exact cut, completed 2026-10-26. Confirmed+leafed: pan_fry, grill, braise, oven_roast, air_fryer, sous_vide, oven_broil. Queued single-source leads (widening before leafing): pan_sear (eat.de braten already in pan_fry; LUMA Delikatessen CH has ambiguous cut form), charcoal_grill (Smithfield churrasco US, White On Rice Vietnamese-style US), smoker (Blackberry Babe's low-slow charcoal is leafed under grill), slow_cooker (The Greek Foodie publishes a slow-cooker variation of its braise), pressure_cooker (none found for this cut). Documented negatives 2026-10-26: steam (Thai Betagro steamed-pork-neck page returns server error; Chinese steamed-pork results are ground patty, not steak), poach, simmer (no cut-specific recipe found in any tradition searched).
quality_assessed: 2026-10-26
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 3
-->
# Pork Shoulder Steak — Cut Overview

## Cut profile

Pork shoulder steak (*nakkesteak* in Danish, *Schweinenackensteak* / *Schopfsteak* in German/Austrian, *karkówka w plastrach* in Polish, *bogskiva* in Swedish) is cut from the collar/neck section of the pork shoulder (*longissimus colli* and associated neck muscles), between the head and the loin chop. This section is more heavily marbled than loin cuts because the neck muscles work more than the back. The fat runs in well-distributed seams throughout the steak, making it the most forgiving pork steak to cook.

### Per-method temperature application (researched 2026-10-26)

| Method | Leaf | Sources | Observed numerical evidence | Measured band | Gate status |
|---|---|---|---|---|---|
| Pan fry | [pan_fry](./pork_shoulder_steak-pan_fry.md) | 4 | 65 °C "cooked through" (DE); ≥145 °F with up to 165 °F accepted (US) | 63–74 °C | ✅ CONFORMS (4 traditions) |
| Grill | [grill](./pork_shoulder_steak-grill.md) | 5 | 80–82 °C through-cooked (DE); 145 °F floor → 195 °F pull-apart (US) | 63–91 °C | ✅ CONFORMS (5 traditions) |
| Braise | [braise](./pork_shoulder_steak-braise.md) | 6 | 195–200 °F target (GR); five sources time+fork only | 90–93 °C | ⚠️ distinct-tradition row open |
| Oven roast | [oven_roast](./pork_shoulder_steak-oven_roast.md) | 4 | 145 °F floor, 170 °F "fine" (US) | 63–77 °C | ✅ CONFORMS (4 traditions) |
| Air fryer | [air_fryer](./pork_shoulder_steak-air_fryer.md) | 4 | ≥145 °F/63 °C check, 160 °F/71 °C preferred (US/UK-labelled) | 63–71 °C | ⚠️ attribution-judgment row open |
| Sous vide | [sous_vide](./pork_shoulder_steak-sous_vide.md) | 4 | bath settings only: 54 °C, 61 °C, 65 °C, 71 °C — no pull temperature published | 54–71 °C (bath, not meat) | ⚠️ US duplication noted; count row met |
| Oven broil | [oven_broil](./pork_shoulder_steak-oven_broil.md) | 2 | 145 °F (63 °C) one source; other time-only | 63 °C | ⚠️ count + distinct rows open |

## Styckesprofil

Bogskiva, eller halskotlett, skärs av grisens bog och nacke — det svenska framdelsköttet mellan karrén och bringan, som i amerikansk styckning kallas pork shoulder steak eller blade steak. Här sitter mer insprängt fett och mer bindväv än i kotlettraden, vilket gör skivan förlåtande: den tål hård värme utan att torka och blir smältande mjuk av längre tid i vätska. I svensk butik säljs den som bogskiva eller skivas ur fläskbogen, ibland rimmad. Skär den tvärs fibrerna vid servering.

## Research files by cooking method

- [Air Fryer](./pork_shoulder_steak-air_fryer.md) — 4 sources (US/UK label, UK, DE, HK); ⚠️ attribution-judgment row open
- [Braise](./pork_shoulder_steak-braise.md) — 6 sources (DE, Italian-American, PL, GR, US, DK); ⚠️ distinct row open (US ×2 publications)
- [Grill](./pork_shoulder_steak-grill.md) — 5 sources (DE, ZA, US, TH, Korean-style); ✅ both gates met
- [Oven Broil](./pork_shoulder_steak-oven_broil.md) — 2 sources (US ×2); ⚠️ count + distinct open
- [Oven Roast](./pork_shoulder_steak-oven_roast.md) — 4 sources (US, DE, DK, PL); ✅ both gates met
- [Pan Fry](./pork_shoulder_steak-pan_fry.md) — 4 sources (DE, US, Korean-style, NO); ✅ both gates met (rewritten 2026-10-26, pre-ToR version retired)
- [Sous Vide](./pork_shoulder_steak-sous_vide.md) — 4 sources (US ×2, DE, DK); ⚠️ US duplication noted, count row met

## Improvement potential

**Improvement potential: 471** (base 3455, meat). Deducted: 128 cut file; 6 finished leaves × 96 = 576; 1 short leaf (oven_broil, 2 sources) × 8 = 8; 29 leaf recipes × 32 = 928; 15 culinary-group placements × 32 = 480; preferred temperatures 64; safe temperature 32; behaviour description EN + SV 192; leaf certificates 6 × 96 = 576. Cut file carries no recipes of its own. Total deducted 2984.

The improvement potential counted: cut file reduction, six finished leaves (air_fryer, braise, grill, oven_roast, pan_fry, sous_vide), one short leaf stub (oven_broil), all 29 recipe records and 15 group placements, cut-level preferred and safe temperatures, cut behaviour rows in English and Swedish, and one 96 certificate for each finished leaf. The short oven_broil leaf earns no 96 leaf or certificate reduction.

### Improvement priorities

1. Oven broil is the last short leaf (2 US sources) — fetch two direct-broil pork shoulder/blade steak recipes, preferably from outside the US, to finish it.
2. Sous vide now has four sources (US ×2, DE, DK) but the US pair remains — one further non-US source clears the duplication.
3. One more unambiguous-country air-fryer source and one seventh-country braise source would settle the attribution questions on those leaves.
4. Queued leads to widen next pass: `pan_sear` (LUMA CH, ambiguous cut form), `charcoal_grill` (Smithfield, White On Rice), `slow_cooker` (Greek Foodie variation), `pressure_cooker` (none found), `steam`/`poach`/`simmer` documented negatives.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
