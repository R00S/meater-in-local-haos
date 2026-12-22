<!-- KCE:CUT
type: cut
slug: chicken_thigh
name: Chicken Thigh
name_sv: Kycklinglår
name_da: Kyllingeoverlår
category: poultry
meat: chicken
cut_type: Dark Meat
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: dark_meat_optimal
methods:
- air_fryer
- boil
- braise
- charcoal_grill
- confit
- cure
- deep_fry
- grill
- oven_bake
- oven_broil
- oven_roast
- pan_fry
- pan_sear
- poach
- pressure_cooker
- salt_bake
- saute
- simmer
- slow_cooker
- smoker
- sous_vide
- steam
- stir_fry
- whole_roast
doneness:
- name: safe
  target_c: 74
  target_f: 165
  min_c: 74
  min_f: 165
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
- name: dark_meat_optimal
  target_c: 77
  target_f: 170
  min_c: 74
  min_f: 165
  max_c: 82
  max_f: 180
  usda_safe: true
  recommended: true
cooking_methods_researched: 24 # 2026-12-22: all 24 sibling methods present in the recipe tree surveyed, one researcher per method (English, with Swedish, Danish, Norwegian, German, French, Italian, Spanish, Polish, Russian, Chinese, Turkish, Arabic, Japanese and other searches across the leaves). Leafed (24): all 24. Honest negatives (no leaf): none.
quality_assessed: 2026-12-22
rest_time_min: 3
rest_time_max: 5
carryover_temp_c: 3
culinary_groups: [A, B, C, D]
-->
# Chicken Thigh — Cut Overview

## Cut profile

The cut is the chicken thigh — the upper part of the leg, the muscle around the femur (Swedish *kycklinglår*, *lårfilé*; Danish *kyllingeoverlår*; Thai *สะโพกไก่*; Turkish *tavuk but*; Japanese 鶏もも肉; Chinese 鸡腿肉). It is dark meat with fat in the muscle and collagen around it, so it tolerates a wide range of end temperatures and improves in texture from 165 °F (74 °C) to 175–180 °F (79–82 °C) as the collagen converts to gelatin. In this cut the thigh is most often **boneless** (skin-on or skinless, sold as *kycklinglårfilé* in Sweden); the separate cut `chicken_thigh_bone_in` holds the bone-in thigh leaves, so a bone-in record is counted here only as a declared boundary and every such record says so. Old records are kept as written under the trust rule, and several of them use bone-in thighs; each is declared in its leaf.

**What this cut holds.** Twenty-four method leaves and **247 records on 247 distinct URLs**, across four culinary groups (A ×82, B ×102, C ×26, D ×37). The old cut held five leaves with 22 records in the old format and a 0-record `smoker` stub; this pass rebuilt those six leaves (`air_fryer` 4 → 8, `braise` 5 → 12, `grill` 4 → 15, `oven_roast` 4 → 10, `pan_fry` 5 → 18, `smoker` 0 → 10) and added 18 new leaves (`boil`, `charcoal_grill`, `confit`, `cure`, `deep_fry`, `oven_bake`, `oven_broil`, `pan_sear`, `poach`, `pressure_cooker`, `salt_bake`, `saute`, `simmer`, `slow_cooker`, `sous_vide`, `steam`, `stir_fry`, `whole_roast`). All 24 sibling methods surveyed returned enough records for a leaf, so the cut has no honest-negative method. The smallest leaves are `oven_broil` (5 records) and `cure` and `saute` (6 each); the largest are `pan_fry` (18), `grill` (15) and `charcoal_grill` (14).

**Relationship to sibling cuts and overlaps.** Four old URLs carried from HEAD are declared pre-existing cross-cut overlaps and kept: `https://natashaskitchen.com/air-fryer-chicken-thighs/` (`air_fryer` 1, also `chicken_breast.md` and `chicken_breast-air_fryer.md`), `https://www.bbcgoodfood.com/recipes/air-fryer-chicken-thighs` (`air_fryer` 3, also `chicken_thigh_bone_in-air_fryer.md`), `https://hot-thai-kitchen.com/ultimate-bbq-chicken/` (`grill` 3, also `chicken_breast-grill.md` and `chicken_breast.md`) and `https://www.themediterraneandish.com/baked-chicken-thighs/` (`oven_roast` 4, also `chicken_thigh_bone_in-oven_roast.md`, `chicken_breast_bone_in-oven_roast.md` and `chicken_breast_bone_in.md`). The HEAD leaf set also held one intra-cut duplicate: `https://natashaskitchen.com/juicy-barbecued-chicken-thighs-recipe/` stood in both `grill` (old record 2) and `oven_roast` (record 1); at cut assembly it was removed from `grill` (the leaf with more records, 16 → 15) and is held in `oven_roast` only, logged in both leaves. No other URL is shared with another cut or leaf, and there is no duplicate URL inside the cut: **247 records stand on 247 distinct URLs** (tree-wide grep, 2026-12-22). `cure` record 4 (Texas Monthly's smoked chicken thighs confit) is held in `cure` only; `confit` names it under examined-and-not-held.

**Temperature target and numeric convention.** The cut has two bands: `safe` (**74–77 °C, target 74 °C / 165 °F**) and `dark_meat_optimal` (**77–82 °C, target 77 °C / 170 °F**; `recommended_doneness: dark_meat_optimal`, `usda_safe_c: 74` / `usda_safe_f: 165`), with a declared rest of 3–5 minutes and 3 °C carryover. For this cut a numeric source states a pull (or core-check) figure and a separate served or rested temperature; a single pull, core or bath figure is a source with a pull/core or bath figure, not a numeric source. Across the cut: **4 numeric records, 120 single pull or core figures, 13 bath figures (12 in `sous_vide`, 1 in `cure`), and 110 records that print no meat temperature** (4 + 120 + 13 + 110 = 247). No leaf reaches the 3-numeric-source gate; all 24 keep `## Temperature evidence — the consensus gate is not met` and none opens `## Temperature consensus`. The figures are not averaged across leaves.

**Probe placement**: insert the probe into the thickest part of the thigh, away from the bone where a bone is present; pull at 74 °C (165 °F) as the floor, or at 77–82 °C for the collagen-softened dark-meat texture, and rest 3–5 minutes.

## Styckesprofil

Kycklinglår är överlåret på kycklingen — en förlåtande, smakrik detalj av mörkt kött med fett insprängt i muskulaturen. Fettet gör att låret tål högre temperatur än bröstet utan att torka, och bindväven blir mörare ju längre temperaturen hålls kring målet. Det säljs benfritt eller med ben, med skinn, och passar lika bra i air fryer som i ugn eller panna — skinnet behöver torr värme för att bli krispigt. Måltemperatur i appen är 74 °C som lägsta nivå, 79 °C för den möraste texturen. Sond i den tjockaste delen av muskulaturen, borta från benet.

## Summary

The chicken thigh cut — boneless thigh, skin-on or skinless, with bone-in records kept only as declared boundaries — is cooked in 24 distinct methods across four culinary groups in 247 fetched recipes. The old cut held 5 leaves and 22 records plus the empty `smoker` stub; this pass rebuilt all six and added 18 new leaves, from air fryer, braise, grill and pan fry through boil, charcoal grill, confit, cure, deep-fry, covered oven bake, oven broil, pan-sear, poach, pressure cooker, salt bake, sauté, simmer, slow cooker, smoker, sous vide, steam, stir-fry and rotisserie/whole roast.

The temperature picture is dark-meat specific: most sources give **74 °C / 165 °F** as the safety floor and several aim higher, **77–82 °C (170–180 °F)**, which is the cut's `dark_meat_optimal` band. Only four records are numeric (`grill` 6, `oven_roast` 4, `pan_sear` 3, `whole_roast` 1) and none of those leaves reaches the 3-source gate; the remaining evidence is 120 single pull or core figures, 13 bath figures and 110 records with no meat temperature. Figures outside the bands are flagged, not hidden: below the 74 °C floor are `air_fryer` 5 (72 °C), `deep_fry` 8 (72 grader), `grill` 14 (72 °C), `pan_fry` 17 (72 grader), `pan_sear` 10–11 (72 °C), `whole_roast` 1's pull (160 °F), intermediate pulls in `cure` 4–5 and `grill` 6, nine `sous_vide` baths at 63–71 °C and `cure` 3's 70 °C bath; above the 82 °C top are `braise` 5 (195 °F), `boil` 5 (88 °C tender aim), `pressure_cooker` 5 (180–190 °F), `cure` 6 (175–185 °F) and `charcoal_grill` 1 (85 °C top). The `doneness:` block is unchanged from HEAD.

## Temperature evidence

| Leaf | Records | Groups | Numeric sources (pull + served) | Other single pull/core figures | Bath figures | No figure | Stated targets |
|---|---|---|---|---|---|---|---|
| Air Fryer | 8 | A3, B3, C1, D1 | 0 | 5 | 0 | 3 | 165 °F / 74 °C floor and 175 °F / 79 °C preferred (records 1–2); 165–170 °F (record 4); 75 °C (record 6); 72 °C (record 5) flagged 2 °C below the band; records 3, 7, 8 no figure |
| Boil | 8 | A3, B4, C1 | 0 | 5 | 0 | 3 | 165 °F / 74 °C (records 4, 6, 7); 175–190 °F tender aim (record 5, top 88 °C flagged); record 8 prints 165 °F / 75 °C slip; records 1–3 no figure |
| Braise | 12 | A3, B5, C2, D2 | 0 | 5 | 0 | 7 | 175 °F / 79 °C (records 1–2); 165 °F / 74 °C (records 4, 6); 195 °F texture target (record 5, flagged 9 °C above the band); record 6 prints 165 °F / 75 °C slip |
| Charcoal Grill | 14 | A3, B5, C3, D3 | 0 | 10 | 0 | 4 | 165 °F / 74 °C floor (records 2, 4, 5, 7, 8, 11, 12); 175–185 °F / 80–85 °C (record 1, 85 °C top flagged); record 6 prints 165 °F / 75 °C slip; records 3, 10, 13, 14 no figure |
| Confit | 12 | A3, B5, C1, D3 | 0 | 1 | 0 | 11 | about 80 °C or more (record 5, near the top of `dark_meat_optimal`); eleven records print only fat or oven temperatures |
| Cure | 6 | A1, B5 | 0 | 4 | 1 | 1 | 180 °F / 82 °C end point (record 1, top edge of the band); 160 °F / 71 °C pulls (records 4–5, flagged below the band); 165 °F floor and 175–185 °F preferred (record 6, top flagged); 70 °C bath (record 3, flagged); record 2 no figure |
| Deep Fry | 10 | A4, B3, D3 | 0 | 8 | 0 | 2 | 165 °F / 74 °C (records 1–7); 72 grader (record 8, flagged 2 °C below the band); records 9–10 no figure (oil 180 grader) |
| Grill | 15 | A4, B2, C5, D4 | 1 | 13 | 0 | 1 | 160 °F pull rising to 165 °F (record 6, numeric; pull flagged); 165–170 °F / 74–77 °C (record 1); 165 °F / 74 °C (records 2, 4, 5, 8–11, 13, 15); 175 °F / 80 °C (record 3); 72 °C (record 14, flagged); record 7 no figure |
| Oven Bake | 8 | A4, B4 | 0 | 4 | 0 | 4 | 165 °F / 74 °C (records 5–8); Japanese foil bakes records 1–4 print no figure |
| Oven Broil | 5 | B5 | 0 | 5 | 0 | 0 | 165 °F / 74 °C at the end (records 1–5); no figure in `dark_meat_optimal` |
| Oven Roast | 10 | A3, B3, C1, D3 | 1 | 8 | 0 | 1 | 165 °F probe resting to 165–170 °F (record 4, numeric); 175 °F / 79 °C (records 1–2 ideal); 75 °C (record 3); 74 °C (records 5–7); 72–75 °C (record 8, lower bound flagged); ≥75 °C best 80 °C (record 9; article notes 80–85 °C, top flagged); record 10 no figure |
| Pan Fry | 18 | A5, B8, C1, D4 | 0 | 10 | 0 | 8 | 175 °F / 79 °C (record 1); 165 °F / 74 °C (records 2–9); 170 °F / 77 °C (record 2, record 6 article text flagged mismatch); 72 grader in FAQ (record 17, flagged); records 10–16 and 18 no figure |
| Pan Sear | 13 | A2, B3, C3, D5 | 1 | 7 | 0 | 5 | 162 °F pull resting to 165 °F (record 3, numeric; pull flagged 2 °C below the band); 165 °F / 74 °C (records 1, 2, 6–8); 72 °C (records 10–11, flagged); records 4, 5, 9, 12, 13 no figure |
| Poach | 9 | A6, B2, D1 | 0 | 1 | 0 | 8 | 82 °C / 180 °F internal (record 8, top edge of the band); eight records with time cues only |
| Pressure Cooker | 12 | A3, B7, C2 | 0 | 4 | 0 | 8 | 175 °F / 79 °C (record 1); 165 °F / 74 °C (records 3, 8); 180–190 °F / 82–88 °C (record 5, top 6 °C above the band, flagged); eight records no meat figure |
| Salt Bake | 8 | A7, B1 | 0 | 0 | 0 | 8 | no page prints an internal temperature; heat level and time only |
| Saute | 6 | A3, B3 | 0 | 1 | 0 | 5 | 165 °F printed with a 75 °C slip (record 1); five records with time and colour cues only |
| Simmer | 11 | A2, B3, C3, D3 | 0 | 6 | 0 | 5 | 165 °F / 74 °C (records 1, 3–7); five records with time cues only |
| Slow Cooker | 12 | A4, B3, C2, D3 | 0 | 4 | 0 | 8 | 165 °F / 74 °C (records 1–3); about 75 °C / 165 °F loose conversion (record 10, flagged); eight records no figure |
| Smoker | 10 | B10 | 0 | 10 | 0 | 0 | 165 °F / 74 °C (records 1–5, 7); 165–170 °F / 74–77 °C (record 6); 165 °F then 175 °F (record 8, flagged); 75 °C / 167 °F (records 9–10); records 2 and 5 print 75 °C slips; record 7 introduction 160 °F flagged |
| Sous Vide | 12 | A3, B8, D1 | 0 | 0 | 12 | 0 | baths 74–75 °C in the safe band (records 1, 5, 6); nine baths at 63–71 °C (records 2–4, 7–12) flagged below the band; no bath reaches 77 °C |
| Steam | 11 | A11 | 0 | 2 | 0 | 9 | 165 °F / 74 °C (records 3, 11); nine records print no meat temperature |
| Stir Fry | 9 | A5, B3, D1 | 0 | 0 | 0 | 9 | no page prints an internal temperature; time, colour and texture cues only |
| Whole Roast | 8 | B7, C1 | 1 | 7 | 0 | 0 | 160 °F pull resting to 165 °F (record 1, numeric; pull flagged 3 °C below the band); 165 °F / 74 °C (records 2–8) |
| **Total** | **247** | **A82, B102, C26, D37** | **4** | **120** | **13** | **110** | 4 + 120 + 13 + 110 = 247 |

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Air Fryer | `chicken_thigh-air_fryer.md` | 8 records (A3, B3, C1, D1), 0 numeric, 5 pull/core, 0 bath, 3 none — collection floor met (all four groups); rebuilt old leaf (4 old records kept and labelled, 4 added: Swedish, Japanese and Chinese cards); declares pre-existing overlaps carried from HEAD (records 1 and 3); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21/22) |
| Boil | `chicken_thigh-boil.md` | 8 records (A3, B4, C1), 0 numeric, 5 pull/core, 0 bath, 3 none — collection floor met (Group D absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Braise | `chicken_thigh-braise.md` | 12 records (A3, B5, C2, D2), 0 numeric, 5 pull/core, 0 bath, 7 none — collection floor met (all four groups); rebuilt old leaf (5 old records kept and labelled, 7 added: Cantonese, Chinese, Moroccan and Swedish cards; 195 °F ATK record explained as a texture choice); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21/22) |
| Charcoal Grill | `chicken_thigh-charcoal_grill.md` | 14 records (A3, B5, C3, D3), 0 numeric, 10 pull/core, 0 bath, 4 none — collection floor met (all four groups); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Confit | `chicken_thigh-confit.md` | 12 records (A3, B5, C1, D3), 0 numeric, 1 pull/core, 0 bath, 11 none — collection floor met (all four groups); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Cure | `chicken_thigh-cure.md` | 6 records (A1, B5), 0 numeric, 4 pull/core, 1 bath, 1 none — collection floor met (Groups C and D absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Deep Fry | `chicken_thigh-deep_fry.md` | 10 records (A4, B3, D3), 0 numeric, 8 pull/core, 0 bath, 2 none — collection floor met (Group C absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Grill | `chicken_thigh-grill.md` | 15 records (A4, B2, C5, D4), 1 numeric, 13 pull/core, 0 bath, 1 none — collection floor met (all four groups); rebuilt old leaf (3 old records kept and labelled, 12 added: Filipino, Thai, Turkish, Moroccan, Lebanese, Polish and Swedish cards); declares pre-existing overlap carried from HEAD (record 3); the HEAD duplicate URL was removed here at cut assembly and held in `oven_roast`; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21/22) |
| Oven Bake | `chicken_thigh-oven_bake.md` | 8 records (A4, B4), 0 numeric, 4 pull/core, 0 bath, 4 none — collection floor met (Groups C and D absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Oven Broil | `chicken_thigh-oven_broil.md` | 5 records (B5), 0 numeric, 5 pull/core, 0 bath, 0 none — collection floor met (Groups A, C and D absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Oven Roast | `chicken_thigh-oven_roast.md` | 10 records (A3, B3, C1, D3), 1 numeric, 8 pull/core, 0 bath, 1 none — collection floor met (all four groups); rebuilt old leaf (4 old records kept and labelled, 6 added: Chinese, Indian and Swedish/Polish cards); holds the HEAD duplicate URL from `grill` as record 1; declares pre-existing overlap carried from HEAD (record 4); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Pan Fry | `chicken_thigh-pan_fry.md` | 18 records (A5, B8, C1, D4), 0 numeric, 10 pull/core, 0 bath, 8 none — collection floor met (all four groups); rebuilt old leaf (5 old records kept and labelled, 13 added: American, Turkish, Chinese, Japanese, Russian and Swedish cards); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Pan Sear | `chicken_thigh-pan_sear.md` | 13 records (A2, B3, C3, D5), 1 numeric, 7 pull/core, 0 bath, 5 none — collection floor met (all four groups); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Poach | `chicken_thigh-poach.md` | 9 records (A6, B2, D1), 0 numeric, 1 pull/core, 0 bath, 8 none — collection floor met (Group C absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Pressure Cooker | `chicken_thigh-pressure_cooker.md` | 12 records (A3, B7, C2), 0 numeric, 4 pull/core, 0 bath, 8 none — collection floor met (Group D absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Salt Bake | `chicken_thigh-salt_bake.md` | 8 records (A7, B1), 0 numeric, 0 pull/core, 0 bath, 8 none — collection floor met (Groups C and D absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Saute | `chicken_thigh-saute.md` | 6 records (A3, B3), 0 numeric, 1 pull/core, 0 bath, 5 none — collection floor met (Groups C and D absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Simmer | `chicken_thigh-simmer.md` | 11 records (A2, B3, C3, D3), 0 numeric, 6 pull/core, 0 bath, 5 none — collection floor met (all four groups); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Slow Cooker | `chicken_thigh-slow_cooker.md` | 12 records (A4, B3, C2, D3), 0 numeric, 4 pull/core, 0 bath, 8 none — collection floor met (all four groups); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Smoker | `chicken_thigh-smoker.md` | 10 records (B10), 0 numeric, 10 pull/core, 0 bath, 0 none — collection floor met (Groups A, C and D absent); filled the 0-record stub (10 added: US smoker cards, one Australian and one New Zealander); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Sous Vide | `chicken_thigh-sous_vide.md` | 12 records (A3, B8, D1), 0 numeric, 0 pull/core, 12 bath, 0 none — collection floor met (Group C absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Steam | `chicken_thigh-steam.md` | 11 records (A11), 0 numeric, 2 pull/core, 0 bath, 9 none — collection floor met (Groups B, C and D absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Stir Fry | `chicken_thigh-stir_fry.md` | 9 records (A5, B3, D1), 0 numeric, 0 pull/core, 0 bath, 9 none — collection floor met (Group C absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Whole Roast | `chicken_thigh-whole_roast.md` | 8 records (B7, C1), 1 numeric, 7 pull/core, 0 bath, 0 none — collection floor met (Groups A and D absent); rotisserie and vertical-spit shawarma/gyro thighs, no whole bird; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Reviewer sign-off | Signed off 2026-12-22, Reviewer round 2 — cut and 24 leaves conform, 0 blocking items (round 1: WITHHELD with 6 small mechanical items — Summary low/high figure split, Open gaps item 7 pull-and-rest wording, Open gaps item 5 group wording, language index Norwegian row rewrite and German row removal, Pan Fry status-row added-card list, and the Sugarfreechic record number in `cure` — all applied and verified; round 2: 0 items, SIGN-OFF, no round 3). |

## Names for this cut in other languages — reference index

| Group | Language / region | Name | What the source says it is | Status |
|-------|-------------------|------|----------------------------|--------|
| D | Swedish | kycklinglår, kycklinglårfilé, lårfilé | cut's `name_sv` is `Kycklinglår`; `air_fryer` 5 (Arla), `braise` 11–12, `deep_fry` 8–10, `grill` 14, `pan_fry`, `pan_sear` ICA cards, `stir_fry` 9 (`kycklingwok`), `steam` | this cut, boneless fillet in most cards |
| D | Danish | kyllingeoverlår, kyllingelår | cut's `name_da` is `Kyllingeoverlår`; `sous_vide` 9 (GastroFun) | this cut |
| D | Norwegian | kyllinglår, kyllinglårfilé | `confit` 6 (*Kyllingconfit – konfiterte kyllinglår*, Godt.no), `confit` 7 (*Confitert kyllinglår*, Den stolte Hane), `pan_sear` 13 (*Kylling og epler i form*, Godt.no) | this cut, bone-in form in the confit cards |
| D | Polish | udka z kurczaka, udka z kurczaka bez kości | `grill` 12, 13, 15, `charcoal_grill` 14, `oven_roast` 9 | this cut; bone-in forms declared against `chicken_thigh_bone_in` |
| D | Russian | куриные бёдра, филе куриных бёдер, бедра без кости, мангал, шашлык | `charcoal_grill` 12–13, `pan_fry` records | this cut; charcoal records |
| B | French | cuisse de poulet | `poach` 8 (*Cuisses de poulet pochées*), `confit` 2–3 | this cut |
| B | English | chicken thigh, boneless chicken thigh, chicken thigh fillet, inasal, karaage, Korean fried chicken, rotisserie, shawarma, gyro | most US, British, Canadian, Australian and New Zealand records across the leaves | this cut |
| A | Chinese | 鸡腿肉, 鸡腿, 去骨, 白切鸡, 口水鸡, 盐焗鸡, 蒸鸡, 香菇蒸鸡, 老姜鸡, 老姜, 鸡腿肉 | `air_fryer` 7–8, `braise` 6 (si yau gai), `poach` 1–4, `salt_bake`, `steam` 1–5, `stir_fry` 6 and 8, `deep_fry` records | this cut |
| A | Cantonese | si yau gai (soy sauce chicken), geung chung gai | `braise` 6, `stir_fry` 8 | this cut, braised and stir-fried forms |
| A | Japanese | 鶏もも肉, 茹で鶏 / ゆで鶏, 白切鶏, 余熱, 唐揚げ, 蒸し鶏, ソテー, 一口大, 圧力鍋, 低温調理 | `air_fryer` 6, `boil` 1–3, `deep_fry` 4, `steam` 6–9, `saute` 4–5, `pressure_cooker`, `sous_vide` 10–12, `charcoal_grill` 3 | this cut, many forms |
| A | Korean (dish names in English) | Korean fried chicken, gochujang, dakgalbi-style dish call | `deep_fry` 1, `charcoal_grill` 2, `pressure_cooker` 12 | this cut |
| A | Thai | สะโพกไก่, ไก่ย่าง (gai yang), gai pad king, pad prik king | `grill` 3, `stir_fry` 4–5 | this cut |
| A | Filipino | inasal, achuete / annatto oil | `grill` 4, 6 | this cut |
| C | Turkish | tavuk but, tavuk şiş, mangalda tavuk, mangal | `charcoal_grill` 9–11, `grill` 7 | this cut |
| C | Arabic (transliterated) | shish taouk, shish tawook, shawarma, gyro | `grill` 9–10, `whole_roast` 1–8 | this cut |
| C | Moroccan / North African | tagine, chermoula dish calls | `charcoal_grill` 8, `braise` 9–10, `slow_cooker` 9–10, `pan_sear` records | dish-tradition calls, declared |

**Evidence and caveats.** The rows are taken from record-level names and titles in the leaves of this cut fetched 2026-12-21 and 2026-12-22; no name was invented. Transliterations are the article titles; dish-tradition calls (Group C on English-language sites) are declared in the leaves. Leaves without a verified-name section (`confit`, `oven_bake`, `oven_broil`, `oven_roast`, `pan_fry`, `pan_sear`, `salt_bake`) are shown only where a name is quoted in their titles.

## Method sweep (2026-12-22)

All 24 sibling methods present in the recipe tree were surveyed, one research agent per method. All 24 have a leaf: `air_fryer` (8), `boil` (8), `braise` (12), `charcoal_grill` (14), `confit` (12), `cure` (6), `deep_fry` (10), `grill` (15), `oven_bake` (8), `oven_broil` (5), `oven_roast` (10), `pan_fry` (18), `pan_sear` (13), `poach` (9), `pressure_cooker` (12), `salt_bake` (8), `saute` (6), `simmer` (11), `slow_cooker` (12), `smoker` (10), `sous_vide` (12), `steam` (11), `stir_fry` (9) and `whole_roast` (8). There are **no honest negatives**: every method returned four or more qualifying records. The old `smoker` stub was filled by Task 7 (10 records).

## What this pass changed (2026-12-22)

- Cut: rebuilt in the current format — added Summary, the 24-row temperature evidence table, the 24-row status table with a reviewer row, the language reference index, the Method sweep and this pass summary; rewrote the Cut profile and Open gaps; removed the old bullet link list, old Data state table, ledger comment and old Improvement priorities. `## Styckesprofil`, `name_sv: Kycklinglår`, `name_da: Kyllingeoverlår`, the `doneness:` block (both `safe` and `dark_meat_optimal`), `recommended_doneness: dark_meat_optimal`, `usda_safe_c`/`usda_safe_f`, rest 3–5 and carryover 3 are unchanged from HEAD.
- Six old-format leaves rebuilt with their own HEAD `## Styckesprofil` prose: `air_fryer` 4 → 8, `braise` 5 → 12, `grill` 4 → 15, `oven_roast` 4 → 10, `pan_fry` 5 → 18, and the 0-record `smoker` stub 0 → 10 with a fresh Styckesprofil. Old `## Tree position` sections and old temperature/tips blocks removed; old records kept (the old `air_fryer`, `grill`, `oven_roast`, `pan_fry` records gained their missing Tradition and group labels; the old `pan_fry` records declare their bone-in form against `chicken_thigh_bone_in`).
- Eighteen new leaves: `boil` 8, `charcoal_grill` 14, `confit` 12, `cure` 6, `deep_fry` 10, `oven_bake` 8, `oven_broil` 5, `pan_sear` 13, `poach` 9, `pressure_cooker` 12, `salt_bake` 8, `saute` 6, `simmer` 11, `slow_cooker` 12, `sous_vide` 12, `steam` 11, `stir_fry` 9, `whole_roast` 8.
- `methods:` 5 → 24; `cooking_methods_researched` 5 → 24; `quality_assessed` 2026-04-29 → 2026-12-22; `culinary_groups: [A, B, C, D]` added.
- Records 22 → 247 on 247 distinct URLs; no intra-cut duplicate; 4 declared pre-existing cross-cut overlaps carried from HEAD; all 22 old URLs kept.
- At cut assembly: the HEAD intra-cut duplicate `https://natashaskitchen.com/juicy-barbecued-chicken-thighs-recipe/` (in both `grill` old record 2 and `oven_roast` record 1) was removed from `grill` (the leaf with more records, 16 → 15) and is held in `oven_roast` only; both leaves log it.
- Every leaf has `culinary_groups`, Tradition lines with a group letter, a temperature section with the consensus-gate wording, a search log with negative searches and the closing conformance marker.

## Open gaps

### Improvement priorities

1. **No leaf reaches a temperature consensus.** Only four records are numeric (`grill` 6, `oven_roast` 4, `pan_sear` 3, `whole_roast` 1) and each sits alone in its leaf, so all 24 leaves keep `## Temperature evidence — the consensus gate is not met`. `oven_roast` 4's pull equals the safe target and `pan_sear` 3's pull (162 °F) is flagged 2 °C below the band; `grill` 6 and `whole_roast` 1 are intermediate-to-final pairs. 120 records carry a single pull/core figure, 13 a bath figure and 110 no meat temperature.
2. **Bath-only and figure-free leaves.** `sous_vide` has 12 bath figures and no meat pull; nine of its baths (63–71 °C) are below the 74 °C floor and flagged. `salt_bake` and `stir_fry` print no internal temperature at all (8 of 8 and 9 of 9 records); `confit` 11 of 12, `steam` 9 of 11, `poach` 8 of 9, `oven_bake` 4 of 8, `pan_fry` 8 of 18, `pressure_cooker` 8 of 12, `slow_cooker` 8 of 12, `simmer` 5 of 11 print no figure.
3. **Low and conflicting figures are flagged.** Below the 74 °C safe minimum: `air_fryer` 5 (72 °C), `cure` 3 bath (70 °C), 4 and 5 (160 °F / 71 °C pulls), `deep_fry` 8 (72 grader), `grill` 6 pull (160 °F) and 14 (72 °C), `oven_roast` 8 lower bound (72 °C), `pan_fry` 17 (72 grader), `pan_sear` 3 pull (162 °F) and 10–11 (72 °C), `smoker` 7 introduction (160 °F), `sous_vide` 2–4 and 7–12 (63–71 °C baths), `whole_roast` 1 pull (160 °F). Above the 82 °C `dark_meat_optimal` top: `braise` 5 (195 °F, explained as a shreddable-texture choice), `boil` 5 (88 °C tender aim), `charcoal_grill` 1 (85 °C top), `cure` 6 (175–185 °F preferred), `oven_roast` 9 (article notes 80–85 °C), `pressure_cooker` 5 (180–190 °F), `smoker` 8 (175 °F). Conversion slips flagged in `boil` 8, `braise` 6, `charcoal_grill` 6, `saute` 1 and `smoker` 2 and 5; card/article mismatch in `pan_fry` 6. The `doneness:` block is unchanged; changing it would need a cut-level decision.
4. **Group coverage is uneven.** Group A in 82 records, B in 102, C in 26, D in 37. All four groups: `air_fryer`, `braise`, `charcoal_grill`, `confit`, `grill`, `oven_roast`, `pan_fry`, `pan_sear`, `simmer`, `slow_cooker`. Missing groups: `boil` lacks D; `cure` lacks C and D; `deep_fry` lacks C; `oven_bake` lacks C and D; `oven_broil` lacks A, C and D; `poach` lacks C; `pressure_cooker` lacks D; `salt_bake` lacks C and D; `saute` lacks C and D; `smoker` lacks A, C and D; `sous_vide` lacks C; `steam` is Group A only (lacks B, C and D); `stir_fry` lacks C; `whole_roast` lacks A and D. Several Group A and C labels on English-language sites are declared dish-tradition calls.
5. **Thin leaves and thin sources.** `oven_broil` holds 5 records, `cure` and `saute` 6, `boil`, `oven_bake`, `salt_bake` and `whole_roast` 8. `oven_broil` is Group B only (lacks A, C and D) and `steam` is Group A only (lacks B, C and D, no non-Asian card found); `deep_fry` Group C searches, `oven_bake` and `smoker` Group C/D searches, and `salt_bake` Group C/D searches were partly left uncompleted by search rate limits rather than proven negatives (logged in each leaf). One `saute` record and one `boil` record have a byline/author-name conflict; several cards are publication-as-author.
6. **Boundary forms.** Declared in the leaves: bone-in thighs kept only as declared boundaries (`confit`, `cure` 4–6, `oven_broil` 5, `salt_bake` 1, 4, 7, 8, `pan_fry` old records 1–5, and others); sear-then-oven (`pan_sear`) kept apart from pan-fry (`pan_fry`); charcoal option on multi-fuel cards (`charcoal_grill`); foil/covered/dish bakes (`oven_bake`) kept apart from open high-heat tray roasts (`oven_roast`); poach (`poach`) kept apart from boil (`boil`) and steam (`steam`); Japanese pan-steam cards declared against boil/poach/simmer (`steam` 6–9); confit with a following finish and sous-vide confit left to its own methods; `saute` pieces (short covered finish in record 6) kept apart from `stir_fry` and from whole-thigh `pan_fry`; rotisserie/spit thighs (`whole_roast`) counted, whole birds left to `whole_chicken`; cure with a following smoke or confit cook (`cure` 4) counted on the cure; Hainanese one-pot thighs declared against `simmer` (`poach` 5–7).
7. **Lead and verification limits.** Several leaves record pages read from search extracts or via curl where the reader tool was rate-limited (for example `oven_roast` new records, `cure` 4, `deep_fry` 7, `pan_fry` record 6); see each leaf's Collection status. Old records were not re-fetched (trust rule) except `grill` record 3's page, re-opened to check its 175 °F / 80 °C figure. New records were fetched on 2026-12-21 or 2026-12-22 as printed in each record (the plan's date was 2026-12-21; records fetched after midnight UTC honestly state 2026-12-22). No page prints a pull-and-rest pair for an air-fried, boiled, braised, pan-fried, poached or steamed thigh; the four numeric pairs are in `grill`, `oven_roast`, `pan_sear` and `whole_roast`.
8. **Overlaps declared.** Four URLs are shared with other cuts as pre-existing overlaps carried from HEAD (`natashaskitchen.com/air-fryer-chicken-thighs/` in `air_fryer` 1, `bbcgoodfood.com/recipes/air-fryer-chicken-thighs` in `air_fryer` 3, `hot-thai-kitchen.com/ultimate-bbq-chicken/` in `grill` 3, `themediterraneandish.com/baked-chicken-thighs/` in `oven_roast` 4). No duplicate URL inside the cut; no other URL shared with another cut or leaf (tree-wide grep, 2026-12-22).
9. **No verified safe-temperature authority fetched in this pass.** The `safe` and `dark_meat_optimal` bands come from the cut's data contract and from leaf sources that print them. No USDA or Livsmedelsverket page was fetched this pass.
10. **Verification limits.** All 247 records were read by the research agents on 2026-12-21 or 2026-12-22, except pages read from full search extracts and stated in the leaves. Other limits, negative searches and excluded leads are stated per leaf.
