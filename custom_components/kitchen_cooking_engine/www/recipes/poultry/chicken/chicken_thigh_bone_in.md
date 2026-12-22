<!-- KCE:CUT
type: cut
slug: chicken_thigh_bone_in
name: Chicken Thigh (Bone-in)
name_sv: Kycklinglår med ben
name_da: Kyllingeoverlår med ben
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
- saute
- simmer
- slow_cooker
- smoker
- sous_vide
- steam
- stir_fry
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
  target_c: 79
  target_f: 175
  min_c: 74
  min_f: 165
  max_c: 85
  max_f: 185
  usda_safe: true
  recommended: true
cooking_methods_researched: 22 # 2026-12-22: all 24 sibling methods present in the recipe tree surveyed, one researcher per method (English, with Swedish, Danish, Norwegian, German, French, Italian, Spanish, Polish, Russian, Chinese, Turkish, Arabic, Japanese and other searches across the leaves). Leafed (22): air_fryer, boil, braise, charcoal_grill, confit, cure, deep_fry, grill, oven_bake, oven_broil, oven_roast, pan_fry, pan_sear, poach, pressure_cooker, saute, simmer, slow_cooker, smoker, sous_vide, steam, stir_fry. Honest negatives (no leaf): salt_bake, whole_roast.
quality_assessed: 2026-12-22
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 3
culinary_groups: [A, B, C, D]
-->
# Chicken Thigh (Bone-in) — Cut Overview

## Cut profile

The cut is the **bone-in chicken thigh** — the upper part of the leg with the femur still in place, skin-on or skinless (Swedish *kycklinglår med ben*, Danish *kyllingeoverlår med ben*, Japanese 骨付き鶏もも肉, Russian *куриные бёдра с косточкой*). It is dark meat: more intramuscular fat and collagen than breast, and the bone slows heat to the centre of the thickest part while adding flavour to a long liquid cook. The skin, exposed to dry heat, renders its fat and crisps. The boneless thigh is the separate cut `chicken_thigh`; a boneless alternative printed on a card is declared and not counted, and every bone-in record names its bone state.

**What this cut holds.** Twenty-two method leaves and **200 records on 200 distinct URLs**, across four culinary groups (A ×67, B ×81, C ×21, D ×31). The old cut held 18 leaves and 51 records in mixed old and current format, 17 methods in `methods:` plus a `charcoal_grill` variant leaf, and ten leaves below the four-record floor. This pass rebuilt all 18 leaves and filled every one to four records or more, registered `charcoal_grill` in `methods:` (11 records), and added four new leaves (`confit`, `cure`, `deep_fry`, `stir_fry`). Two methods are honest negatives with no leaf (`salt_bake`, `whole_roast`). The smallest leaves are `saute` (5 records) and `confit`, `cure` (6 each); the largest are `oven_roast` (15), `simmer` and `smoker` (12 each) and `braise`, `charcoal_grill`, `pan_fry` (11 each).

**Relationship to sibling cuts and overlaps.** Two old URLs carried from HEAD are declared pre-existing cross-cut overlaps and kept: `https://www.bbcgoodfood.com/recipes/air-fryer-chicken-thighs` (`air_fryer` 3, also `chicken_thigh-air_fryer.md`) and `https://www.themediterraneandish.com/baked-chicken-thighs/` (`oven_roast` 3, also `chicken_thigh-oven_roast.md`, `chicken_breast_bone_in-oven_roast.md` and `chicken_breast_bone_in.md`). The HEAD leaf set also held two intra-cut duplicates: `https://www.realfoodwithsarah.com/orzo-chicken-soup-with-bone-in-chicken-thighs/` (in both `boil` record 3 and `simmer` old record 5) and `https://www.cookedbyjulie.com/pan-seared-chicken-thighs/` (in both `pan_fry` old record 2 and `pan_sear` record 1). At cut assembly both were removed from the leaf with more records — `simmer` (13 → 12) and `pan_fry` (12 → 11) — with record numbers renumbered, and each is now held in `boil` and `pan_sear` only; all four leaves log it. `smoker` record 1 `https://heygrillhey.com/smoked-chicken-thighs` is a pre-existing overlap with `chicken_thigh-smoker.md` (boneless cut), declared in both leaves. No other URL is shared with another cut or leaf, and there is no duplicate URL inside the cut: **200 records stand on 200 distinct URLs** (tree-wide grep, 2026-12-22).

**Temperature target and numeric convention.** The cut has two bands, both taken unchanged from HEAD: `safe` (**74–77 °C, target 74 °C / 165 °F**) and `dark_meat_optimal` (**74–85 °C, target 79 °C / 175 °F**; `usda_safe_c: 74` / `usda_safe_f: 165`, `recommended_doneness: dark_meat_optimal`), with a declared rest of 5–10 minutes and 3 °C carryover. For this cut a numeric source states a pull (or core-check) figure and a separate served or rested temperature; a single pull, core or bath figure is recorded as a pull/core or bath figure, not a numeric source. Across the cut: **2 numeric records (`oven_roast` 3, `pan_sear` 3), 92 single pull or core figures, 10 bath figures (all in `sous_vide`), and 96 records that print no meat temperature** (2 + 92 + 10 + 96 = 200). No leaf reaches the 3-numeric-source gate; all 22 keep `## Temperature evidence — the consensus gate is not met` and none opens `## Temperature consensus`. The figures are not averaged across leaves.

**Probe placement**: insert the probe into the thickest part of the thigh muscle, parallel to the femur and at least 1 cm away from the bone; the bone reads false-low. Pull at 74 °C (165 °F) as the floor, or at 74–85 °C for the collagen-softened dark-meat texture, and rest 5–10 minutes.

## Styckesprofil

Kycklinglår med ben är överlåret med lårbenet kvar och skinnet intakt — ett mörkt, fett och bindvävsrikt snitt som är det mest förlåtande på hela kycklingen. Bindväven i låret övergår till gelé först en bit över måltemperaturen, så låret blir mörare av att gå längre än bröstet: vid 74 °C är det färdigt, kring 79 °C är det som bäst. Benet bromsar värmen och gör att köttet närmast benet ligger efter — mät i den tjockaste muskeldelen, parallellt med benet och minst en centimeter ifrån det. I svensk butik säljs det färskt eller fryst, ofta i familjeförpackningar.

## Summary

The bone-in chicken thigh is cooked in 22 distinct methods across four culinary groups in 200 fetched recipes, from air fryer, boil, braise, charcoal grill, confit, cure, deep-fry, grill, oven bake, oven broil, oven roast, pan fry, pan sear, poach, pressure cooker, sauté, simmer, slow cooker, smoker, sous vide, steam and stir-fry. The old cut held 18 leaves and 51 records; this pass filled every leaf to the four-record floor and added `confit`, `cure`, `deep_fry` and `stir_fry`. Two methods are honest negatives below the floor: `salt_bake` (1 qualifying record) and `whole_roast` (3 cards found, only 1 direct bone-in).

Bone-in dark meat is forgiving: most sources give **74 °C / 165 °F** as the safety floor, and the cut's own `dark_meat_optimal` band reaches **85 °C / 185 °F** (target 79 °C / 175 °F), which several Swedish, Russian and Turkish cards approach with figures of 80–85 °C read at the bone. Only two records are numeric (`oven_roast` 3: 165 °F probe and 165–168 °F final; `pan_sear` 3: 162–163 °F pull rising to 165 °F rested) and each sits alone in its leaf, so no leaf opens consensus. Figures outside the bands are flagged, not hidden: below the 74 °C floor are `air_fryer` 6 (70 °C near the bone), `boil` optional-sear tips (160 °F), `charcoal_grill` 3 (155–160 °F pull), `grill` 1 (160 °F / 71 °C) and 8 (70 °C oven alternative), `pan_sear` 3's pull (162–163 °F) and 9's lower bound (70 °C), `poach` 6's lower bound (160 °F), `smoker` 5 and 6 intermediate pulls (140 °F, 160 °F) and 12 (60 °C), `sous_vide` lower baths and options (65.6–72 °C); above the 85 °C top are `air_fryer` 4 (195 °F / 91 °C), `charcoal_grill` 4–5 (185–190 °F tops), `slow_cooker` 7 (note range top 185–190 °F), `smoker` 3 (205 °F / 96 °C) and `sous_vide` 3 (90 °C). The `doneness:` block is unchanged from HEAD.

## Temperature evidence

| Leaf | Records | Groups | Numeric sources (pull + served) | Other single pull/core figures | Bath figures | No figure | Stated targets |
|---|---|---|---|---|---|---|---|
| Air Fryer | 8 | A2, B3, C1, D2 | 0 | 6 | 0 | 2 | 165 °F / 74 °C (records 1, 8); 175 °F / 79 °C (record 7; record 8 notes 170–175 °F / 77–79 °C); 82 °C next to the bone (record 5); 195 °F / 91 °C (record 4, flagged 6 °C above the top); ≥70 °C near the bone (record 6, flagged 4 °C below the floor); records 2, 3 no figure |
| Boil | 8 | A1, B6, C1 | 0 | 4 | 0 | 4 | 165 °F / 74 °C (records 2, 4, 5, 6); optional-sear 160 °F tips (records 4, 5, flagged below the floor); records 1, 3, 7, 8 no figure |
| Braise | 11 | A3, B2, C3, D3 | 0 | 5 | 0 | 6 | 165 °F / 74 °C (records 4, 5, 6, 7); 82–85 °C at the bones (record 9, at the top edge flagged); records 1, 2, 3, 8, 10, 11 no figure |
| Charcoal Grill | 11 | A4, B6, C1 | 0 | 10 | 0 | 1 | 165 °F / 74 °C (records 1, 2, 7, 9, 11 — record 11 with a 75 °C slip, flagged); 165–170 °F / 74–77 °C (record 6); 175 °F / 79 °C preferred (record 2) and stated (record 8); 185–190 °F / 85–88 °C (records 4–5, tops flagged 3 °C above the top); 155–160 °F pull (record 3, flagged below the floor) and intermediate 160 °F pull (record 7, flagged); record 10 no figure |
| Confit | 6 | A2, B2, D2 | 0 | 0 | 0 | 6 | no page prints an internal meat temperature; oil/oven temperatures only (record 5 oil 95–100 °C) |
| Cure | 6 | A1, B5 | 0 | 5 | 0 | 1 | 165 °F / 74 °C (records 1, 2, 4, 5); 175–185 °F preferred (record 3) and 175–180 °F preferred (record 5); record 6 no figure |
| Deep Fry | 9 | A4, B4, C1 | 0 | 6 | 0 | 3 | 165 °F / 74 °C (records 3–5); 170 °F / 77 °C (record 2); 75 °C / 167 °F for at least 1 minute (record 6); 165 °F printed with a 75 °C slip (record 1, flagged); records 7–9 no figure (oil temperatures) |
| Grill | 8 | A1, B2, C1, D4 | 0 | 7 | 0 | 1 | 165 °F / 74 °C (records 3, 4); 75 °C (record 5); 80 °C next to the bone (record 6); 82 °C at the bone (record 7); 160 °F / 71 °C (record 1, flagged 3 °C below the floor) and 70 °C oven alternative (record 8, flagged 4 °C below the floor); record 2 no figure |
| Oven Bake | 9 | A1, B3, C2, D3 | 0 | 2 | 0 | 7 | 165 °F / 74 °C (record 1); 175–185 °F / 79–85 °C preference (record 3); seven records no figure |
| Oven Broil | 8 | A1, B7 | 0 | 7 | 0 | 1 | 165 °F / 74 °C (records 2–7); 170–175 °F / 77–79 °C (record 1); record 8 no figure |
| Oven Roast | 15 | A4, B3, C2, D6 | 1 | 4 | 0 | 10 | 165 °F probe resting to 165–168 °F (record 3, numeric); 75 °C (records 1, 7); 72 °C (record 6, flagged below the floor); 79 °C (record 12); records 2, 4, 5, 8–11, 13–15 no figure |
| Pan Fry | 11 | A3, B4, C2, D2 | 0 | 5 | 0 | 6 | 165 °F / 74 °C (records 1, 5, 6); 170 °F / 77 °C (record 4); 175 °F / 79 °C preference (record 5); 165 °F printed with a 75 °C slip (record 7, flagged); six records no figure |
| Pan Sear | 10 | A2, B6, D2 | 1 | 7 | 0 | 2 | 162–163 °F pull rising to 165 °F rested (record 3, numeric; pull flagged); 165 °F / 74 °C (records 1, 2, 5–7); 175 °F (record 4); 180 °F / 82 °C (record 8); 70–75 grader (record 9, lower bound flagged); records 8, 10 no figure |
| Poach | 8 | A4, B2, C1, D1 | 0 | 2 | 0 | 6 | 175 °F / 79 °C (record 4); 160–165 °F (record 6, lower bound flagged 3 °C below the floor); six records no figure |
| Pressure Cooker | 7 | A4, B2, C1 | 0 | 2 | 0 | 5 | 165 °F / 74 °C (records 5, 7); five records no figure |
| Saute | 5 | A3, B2 | 0 | 2 | 0 | 3 | 180 °F / 82 °C (record 1); 74 °C probe away from the bone (record 5); records 2–4 no figure |
| Simmer | 12 | A4, B5, C1, D2 | 0 | 6 | 0 | 6 | 165 °F / 74 °C (records 5, 9, 12); 170–175 °F / 77–79 °C (record 6); 80 °C at the bones (record 11); 165 °F / 75 °C slip (record 4, flagged); six records no figure |
| Slow Cooker | 10 | A4, B3, C3 | 0 | 3 | 0 | 7 | 165 °F / 74 °C (record 5); 165–175 °F (record 6); 185 °F at the band top, note range 185–190 °F top flagged (record 7); seven records no figure |
| Smoker | 12 | A3, B7, C1, D1 | 0 | 9 | 0 | 3 | 165 °F / 74 °C (records 4, 5, 7); 165 °F basting then 170–175 °F final (record 1); 175 °F / 79 °C (records 2, 6); 170 °F / 77 °C (record 8); 205 °F / 96 °C (record 3, flagged 11 °C above the top); intermediate 140 °F / 60 °C and 160 °F / 71 °C pulls (records 5, 6, flagged); 75 °C safety benchmark (record 10); 60 °C smoke (record 12, flagged); records 9, 11, 12 no meat figure |
| Sous Vide | 10 | A1, B7, D2 | 0 | 0 | 10 | 0 | baths 74 °C / 165 °F (records 1, 2, 4, 5, 7, 8); 90 °C (record 3, flagged 5 °C above the top); 71 °C (record 6, flagged below the floor); 72 °C and 66 °C option (record 9, flagged); 68 °C (record 10, flagged); 66 °C option (record 1, flagged) and mid-140s °F option (record 2, flagged); 65.6 °C option (record 7, flagged) |
| Steam | 9 | A8, D1 | 0 | 0 | 0 | 9 | no page prints an internal meat temperature; time and texture cues only |
| Stir Fry | 7 | A7 | 0 | 0 | 0 | 7 | no page prints an internal meat temperature; time, colour and texture cues only |
| **Total** | **200** | **A67, B81, C21, D31** | **2** | **92** | **10** | **96** | 2 + 92 + 10 + 96 = 200 |

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Air Fryer | `chicken_thigh_bone_in-air_fryer.md` | 8 records (A2, B3, C1, D2), 0 numeric, 6 pull/core, 0 bath, 2 none — collection floor met (all four groups); rebuilt old leaf (4 old kept and labelled, 4 added: Swedish and US cards); declares pre-existing overlap with `chicken_thigh-air_fryer.md` (record 3); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Boil | `chicken_thigh_bone_in-boil.md` | 8 records (A1, B6, C1), 0 numeric, 4 pull/core, 0 bath, 4 none — collection floor met (Group D absent); rebuilt (3 old kept and labelled, 5 added: US, Turkish and Japanese cards); holds the old `simmer` duplicate URL as record 3; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Braise | `chicken_thigh_bone_in-braise.md` | 11 records (A3, B2, C3, D3), 0 numeric, 5 pull/core, 0 bath, 6 none — collection floor met (all four groups); rebuilt old leaf (4 old kept and labelled, 7 added: Chinese, Swedish and Russian cards); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Charcoal Grill | `chicken_thigh_bone_in-charcoal_grill.md` | 11 records (A4, B6, C1), 0 numeric, 10 pull/core, 0 bath, 1 none — collection floor met (Group D absent); rebuilt old 3-record variant leaf (3 old kept and labelled, 8 added); registered in `methods:`; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Confit | `chicken_thigh_bone_in-confit.md` | 6 records (A2, B2, D2), 0 numeric, 0 pull/core, 0 bath, 6 none — collection floor met (Group C absent); new leaf; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Cure | `chicken_thigh_bone_in-cure.md` | 6 records (A1, B5), 0 numeric, 5 pull/core, 0 bath, 1 none — collection floor met (Groups C and D absent); new leaf; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Deep Fry | `chicken_thigh_bone_in-deep_fry.md` | 9 records (A4, B4, C1), 0 numeric, 6 pull/core, 0 bath, 3 none — collection floor met (Group D absent); new leaf; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Grill | `chicken_thigh_bone_in-grill.md` | 8 records (A1, B2, C1, D4), 0 numeric, 7 pull/core, 0 bath, 1 none — collection floor met (all four groups); rebuilt old leaf (4 old kept and labelled, 4 added: Swedish and Russian cards); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Oven Bake | `chicken_thigh_bone_in-oven_bake.md` | 9 records (A1, B3, C2, D3), 0 numeric, 2 pull/core, 0 bath, 7 none — collection floor met (all four groups); rebuilt (3 old kept, 6 added: Japanese, Russian, Turkish and Arabic cards); old records 1–3 declared against `oven_roast`; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Oven Broil | `chicken_thigh_bone_in-oven_broil.md` | 8 records (A1, B7), 0 numeric, 7 pull/core, 0 bath, 1 none — collection floor met (Groups C and D absent); rebuilt (3 old kept and labelled, 5 added: US cards and one Japanese oven-grill card); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Oven Roast | `chicken_thigh_bone_in-oven_roast.md` | 15 records (A4, B3, C2, D6), 1 numeric, 4 pull/core, 0 bath, 10 none — collection floor met (all four groups); rebuilt old 5-record leaf (5 old kept and normalised, 10 added: Swedish, Danish, Russian, Turkish, Indian and Japanese cards); declares pre-existing overlap with `chicken_thigh-oven_roast.md` etc. (record 3); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Pan Fry | `chicken_thigh_bone_in-pan_fry.md` | 11 records (A3, B4, C2, D2), 0 numeric, 5 pull/core, 0 bath, 6 none — collection floor met (all four groups); rebuilt old leaf (3 old kept and labelled, 8 added: US, Canadian, Japanese, Turkish and Russian cards); the HEAD duplicate URL was removed here at cut assembly and held in `pan_sear`; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Pan Sear | `chicken_thigh_bone_in-pan_sear.md` | 10 records (A2, B6, D2), 1 numeric, 7 pull/core, 0 bath, 2 none — collection floor met (Group C absent); rebuilt old 1-record leaf (1 old kept, 9 added: US, Indian, Japanese and Swedish cards); holds the old `pan_fry` duplicate URL as record 1; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Poach | `chicken_thigh_bone_in-poach.md` | 8 records (A4, B2, C1, D1), 0 numeric, 2 pull/core, 0 bath, 6 none — collection floor met (all four groups); rebuilt old leaf (4 old kept and labelled, 4 added: Swedish, Sino-American, US and Turkish cards); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Pressure Cooker | `chicken_thigh_bone_in-pressure_cooker.md` | 7 records (A4, B2, C1), 0 numeric, 2 pull/core, 0 bath, 5 none — collection floor met (Group D absent); rebuilt old 1-record leaf (1 old kept, 6 added: Japanese, Indian, US and Jamaican dish calls); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Saute | `chicken_thigh_bone_in-saute.md` | 5 records (A3, B2), 0 numeric, 2 pull/core, 0 bath, 3 none — collection floor met (Groups C and D absent); rebuilt old 1-record leaf (1 old kept, 4 added: Indian, Taiwanese and Spanish cards); all five declared sauté-and-covered hybrids; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Simmer | `chicken_thigh_bone_in-simmer.md` | 12 records (A4, B5, C1, D2), 0 numeric, 6 pull/core, 0 bath, 6 none — collection floor met (all four groups); rebuilt old leaf (4 old kept and labelled, 8 added: US, Nigerian and Swedish cards); the HEAD duplicate URL was removed here at cut assembly and held in `boil`; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Slow Cooker | `chicken_thigh_bone_in-slow_cooker.md` | 10 records (A4, B3, C3), 0 numeric, 3 pull/core, 0 bath, 7 none — collection floor met (Group D absent); rebuilt old 1-record leaf (1 old kept, 9 added: Korean, Indian, US and Caribbean jerk dish calls); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Smoker | `chicken_thigh_bone_in-smoker.md` | 12 records (A3, B7, C1, D1), 0 numeric, 9 pull/core, 0 bath, 3 none — collection floor met (all four groups); rebuilt old 1-record leaf (1 old kept, 11 added: US, Caribbean jerk, Russian and Japanese cards); declares pre-existing overlap with `chicken_thigh-smoker.md` (record 1); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Sous Vide | `chicken_thigh_bone_in-sous_vide.md` | 10 records (A1, B7, D2), 0 numeric, 0 pull/core, 10 bath, 0 none — collection floor met (Group C absent); rebuilt old 2-record leaf (2 old kept and labelled, 8 added: Japanese, US, Russian and Danish cards); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Steam | `chicken_thigh_bone_in-steam.md` | 9 records (A8, D1), 0 numeric, 0 pull/core, 0 bath, 9 none — collection floor met (Groups B and C absent); rebuilt old leaf (4 old kept and labelled, 5 added: Chinese-diaspora, Japanese and Russian cards); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Stir Fry | `chicken_thigh_bone_in-stir_fry.md` | 7 records (A7), 0 numeric, 0 pull/core, 0 bath, 7 none — collection floor met (Groups B, C and D absent); new leaf; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Reviewer sign-off | NOT SIGNED OFF — 3 Reviewer rounds (cap reached). Round 1 WITHHELD (7 items: malformed `pan_fry`/`simmer` evidence rows, Stated-targets record references in Grill/Deep Fry/Smoker/Sous Vide/Pan Fry/Cure, names-index rows, stale `salt_bake` sentence, missing `confit` in Group C, minor leftovers) — all fixed. Round 2 WITHHELD (8 items: Air Fryer/Charcoal Grill/Oven Broil cells, names index Japanese/Taiwanese/Turkish/Russian rows, group letters in `saute`/`stir_fry`/`oven_broil`) — all fixed. Round 3 WITHHELD (7 items, names-index rows: Swedish, Danish, Japanese, Chinese, Taiwanese, Turkish, Korean record references) — fixed mechanically after the cap; not re-reviewed. |

## Names for this cut in other languages — reference index

| Group | Language / region | Name | What the source says it is | Status |
|-------|-------------------|------|----------------------------|--------|
| D | Swedish | kycklinglår med ben, kycklinglår | cut's `name_sv` is `Kycklinglår med ben`; `air_fryer` 5–6 (ICA "4 kycklinglår", airfryer-receptbok "kycklinglår med ben och skinn"), `braise` 9 (`kycklinglår med skinn och ben`), `grill` 5–7, `pan_sear` 9–10, `simmer` 10–11, `oven_roast` 4, 6, 8, `poach` 5 | this cut |
| D | Danish | kyllingeoverlår med ben, kyllingelår | cut's `name_da` is `Kyllingeoverlår med ben`; `confit` 6 (*kyllingelår*, *confiteret kylling*), `sous_vide` 10 (`kyllingeoverlår`), `oven_roast` 7 (*kyllingeoverlår*) | this cut |
| D | Norwegian | kyllinglår | `confit` 5 (Den stolte Hane, *konfitert kyllinglår*) | this cut |
| D | Polish | udka z kurczaka | search term; Polish cards found were whole legs (`chicken_leg`) | no printed name in this leaf's records |
| D | Russian | куриные бёдра, бедра куриные, бедрышки, куриные бедра с косточкой | `braise` 10–11, `grill` 8, `steam` 9, `pan_fry` 11, `oven_roast` 9–10, `oven_bake` 5–7, `sous_vide` 9, `smoker` 9 (`горячее копчение`) | this cut |
| B | French | confit, cuisse de poulet, poulet au yassa | `confit` 1 (chef confit explanation), `braise` 4 (*poulet au yassa*, dish name) | this cut, confit form and dish name |
| B | German | Hähnchenschenkel (drumstick form, not this cut) | search term only | no printed name in this leaf's records |
| B | English | bone-in chicken thigh, bone-in skin-on chicken thighs, chicken thighs | most US, British, Canadian, Australian and New Zealand records across the leaves | this cut |
| A | Chinese | 鸡腿, 鸡腿肉, 豉油鸡 / See Yao Gai, Hong Shao Ji, 三杯雞, 干锅鸡, 辣子鸡, 土雞腿帶骨帶皮, 蒸雞 | `braise` 7–8, `stir_fry` 2–5 and 7, `steam` 1–5, `saute` 4 (三杯雞), `pressure_cooker` 4 (日式咖喱鸡) | this cut |
| A | Japanese | 骨付き鶏もも肉, 骨付きもも肉, 鶏もも肉（骨付き）, 唐揚げ, 蒸し鶏, コンフィ, 七輪, 炭火焼き | `air_fryer` 2, `boil` 8, `charcoal_grill` 10, `confit` 3–4, `cure` 6, `deep_fry` 6–9, `oven_roast` 13–15, `pressure_cooker` 2, 4, `sous_vide` 3, `steam` 6–8, `oven_broil` 8, `pan_fry` 8–9, `smoker` 10–12 | this cut, many forms |
| A | Korean | jjimdak, Andong jjimdak, dakbokkeumtang, dakjjim | `braise` 2 (Korean Bapsang), `pressure_cooker` 1 (*dakbokkeumtang*), `slow_cooker` 1 (*dakjjim*) | this cut, braised form |
| A | Taiwanese | 三杯雞 (three-cup chicken) | `stir_fry` 2, 3, 7, `saute` 4 (三杯雞 title) | this cut, stir-fried form |
| A | Thai | ผัดกะเพราไก่ (pad krapow gai) | `stir_fry` 6 | this cut, stir-fried form |
| A | Filipino | inasal na manok, annatto, calamansi | `charcoal_grill` 9 | this cut |
| C | Turkish | tavuk but, kemikli tavuk but, tavuk haşlama | `boil` 7, `pan_fry` 10, `oven_bake` 8, `poach` 8 (*tavuk haşlama*, *but*), `oven_roast` 11 (*fırında tavuk but*) | this cut |
| C | Arabic | (dish names) | `oven_bake` 9 (Arabic-language card) | this cut |
| C | Caribbean / Nigerian | jerk, yassa | `smoker` 7 and 8, `slow_cooker` 7–9, `braise` 4 (yassa) | dish-tradition calls, declared |

**Evidence and caveats.** The rows are taken from record-level names and titles in the leaves of this cut fetched 2026-12-22; no name was invented. Transliterations are the article titles; dish-tradition calls are declared in the leaves. Leaves without a verified-name section (`oven_bake`, `pan_sear`) are shown only where a name is quoted in their titles.

## Method sweep (2026-12-22)

All 24 sibling methods present in the recipe tree were surveyed, one research agent per method. Twenty-two have a leaf: `air_fryer` (8), `boil` (8), `braise` (11), `charcoal_grill` (11), `confit` (6), `cure` (6), `deep_fry` (9), `grill` (8), `oven_bake` (9), `oven_broil` (8), `oven_roast` (15), `pan_fry` (11), `pan_sear` (10), `poach` (8), `pressure_cooker` (7), `saute` (5), `simmer` (12), `slow_cooker` (10), `smoker` (12), `sous_vide` (10), `steam` (9) and `stir_fry` (7). Two are honest negatives with no leaf and are not in `methods:`:

- `salt_bake`: 1 qualifying tree-unique bone-in thigh record (a Japanese 塩釜 shiogama card, ぐんまアグリネット / 東京ガス料理教室). Four bone-in salt-bake records exist inside the boneless sibling `chicken_thigh-salt_bake.md` as declared boundaries, but their URLs are already counted there, so they cannot be duplicated here; the other hits were whole legs (`chicken_leg`), drumsticks, whole chicken or unquantified cards. Searches: Japanese, Chinese, Turkish, Spanish, Italian, English, Russian.
- `whole_roast`: 3 full cards for thighs on a real spit or rotisserie (1 direct bone-in: BBQ Pit Boys; 2 bone state not printed: Cooking With Ronco, Firebrand BBQ), below the four-record floor. Real bone-in thigh rotisserie cards do not exist in the traditions searched: boneless shawarma/gyro cards are in `chicken_thigh-whole_roast.md`, whole birds are `whole_chicken`, whole legs `chicken_leg`. Searches: English, German, Swedish, Polish, French, Italian, Spanish, Portuguese.

## What this pass changed (2026-12-22)

- Cut: rebuilt in the current format — added Summary, the 22-row temperature evidence table, the 22-row status table with a reviewer row, the language reference index, the Method sweep and this pass summary; rewrote the Cut profile and Open gaps; removed the old bullet status list, old Open gaps and old `cooking_methods_researched` note. `## Styckesprofil`, `name_sv: Kycklinglår med ben`, `name_da: Kyllingeoverlår med ben`, the `doneness:` block (`safe` 74–77 °C and `dark_meat_optimal` 74–85 °C, target 79 °C), `recommended_doneness: dark_meat_optimal`, `usda_safe_c`/`usda_safe_f`, rest 5–10 and carryover 3 are unchanged from HEAD.
- All 18 old leaves rebuilt in the current format with their own HEAD `## Styckesprofil` prose; every leaf below the floor was filled to 4+ records: `boil` 3 → 8, `charcoal_grill` 3 → 11, `oven_bake` 3 → 9, `oven_broil` 3 → 8, `sous_vide` 2 → 10, `pan_sear` 1 → 10, `saute` 1 → 5, `pressure_cooker` 1 → 7, `slow_cooker` 1 → 10, `smoker` 1 → 12; the leaves at or above the floor grew as well (`air_fryer` 4 → 8, `braise` 4 → 11, `grill` 4 → 8, `oven_roast` 5 → 15, `pan_fry` 4 → 11, `poach` 4 → 8, `simmer` 5 → 13 → 12, `steam` 4 → 9). Old `## Tree position` sections and legacy `## Temperature consensus` headings were removed; old records kept and labelled with Tradition and group letters.
- Four new leaves: `confit` 6, `cure` 6, `deep_fry` 9, `stir_fry` 7. Two honest negatives with no leaf: `salt_bake`, `whole_roast`.
- `methods:` 17 → 22 (`charcoal_grill`, `confit`, `cure`, `deep_fry`, `stir_fry` added); `cooking_methods_researched` 1 → 22; `quality_assessed` 2026-12-12 → 2026-12-22; `culinary_groups: [A, B, C, D]` added.
- Records 51 → 200 on 200 distinct URLs; no intra-cut duplicate; 2 declared pre-existing cross-cut overlaps carried from HEAD plus one declared pre-existing overlap with `chicken_thigh-smoker.md`; all 51 old URLs kept.
- At cut assembly: the two HEAD intra-cut duplicates were removed from the leaf with more records — `simmer` 13 → 12 (URL held in `boil` record 3) and `pan_fry` 12 → 11 (URL held in `pan_sear` record 1) — with record numbers renumbered and logged in all four leaves.
- Every leaf has `culinary_groups`, Tradition lines with a group letter, a temperature section with the consensus-gate wording, a search log with negative searches and the closing conformance marker.

## Open gaps

### Improvement priorities

1. **No leaf reaches a temperature consensus.** Only two records are numeric (`oven_roast` 3: 165 °F probe and 165–168 °F final; `pan_sear` 3: 162–163 °F pull rising to 165 °F rested), each alone in its leaf, so all 22 leaves keep `## Temperature evidence — the consensus gate is not met`. 92 records carry a single pull/core figure, 10 a bath figure and 96 no meat temperature.
2. **Bath-only and figure-free leaves.** `sous_vide` has 10 bath figures and no meat pull; 6 baths are at 74 °C and the lower baths and options (65.6–72 °C) and the 90 °C bath are flagged. `stir_fry` prints no internal temperature at all (7 of 7 records); `confit` 6 of 6, `oven_bake` 7 of 9, `simmer` 6 of 12, `pan_fry` 6 of 11, `poach` 6 of 8, `slow_cooker` 7 of 10, `pressure_cooker` 5 of 7, `saute` 3 of 5 print no figure.
3. **Low and conflicting figures are flagged.** Below the 74 °C safe minimum: `air_fryer` 6 (70 °C near the bone), `boil` optional-sear tips (160 °F), `charcoal_grill` 3 (155–160 °F pull), `grill` 1 (160 °F / 71 °C) and 8 (70 °C oven alternative), `oven_roast` 6 (72 °C), `pan_sear` 3 pull (162–163 °F) and 9 lower bound (70 °C), `poach` 6 (160 °F lower bound), `smoker` 5 and 6 intermediate pulls (140 °F, 160 °F) and 12 (60 °C), `sous_vide` lower baths and options (65.6–72 °C). Above the 85 °C `dark_meat_optimal` top: `air_fryer` 4 (195 °F / 91 °C), `charcoal_grill` 4–5 (185–190 °F tops), `slow_cooker` 7 (note range top 185–190 °F), `smoker` 3 (205 °F / 96 °C), `sous_vide` 3 (90 °C). Conversion slips flagged in `charcoal_grill` 11, `deep_fry` 1, `pan_fry` 7 and `simmer` 4. The `doneness:` block is unchanged; changing it would need a cut-level decision.
4. **Group coverage is uneven.** Group A in 67 records, B in 81, C in 21, D in 31. All four groups: `air_fryer`, `braise`, `grill`, `oven_bake`, `oven_roast`, `pan_fry`, `poach`, `simmer`, `smoker`. Missing groups: `boil` lacks D; `charcoal_grill` lacks D; `confit` lacks C; `cure` lacks C and D; `deep_fry` lacks D; `oven_broil` lacks C and D; `pan_sear` lacks C; `pressure_cooker` lacks D; `saute` lacks C and D; `slow_cooker` lacks D; `sous_vide` lacks C; `steam` lacks B and C; `stir_fry` is Group A only. Several Group A and C labels on English-language sites are declared dish-tradition calls; Group C rests on one record in `charcoal_grill`, `pressure_cooker`, `poach`, `simmer`, `smoker`, and `confit` and `cure` have none.
5. **Thin leaves and thin sources.** `saute` 5 records, `confit` and `cure` 6 each, `pressure_cooker` and `stir_fry` 7 each. Group D is thin in `confit` (2), `oven_roast` (6 only). `oven_broil` is US-only plus one Japanese card; `stir_fry` and `steam` are Asian-only. Rate-limited searches left some gaps uncompleted rather than proven negative (for example `oven_roast` Chinese/Korean, `oven_bake` Chinese/Korean/Polish/Norwegian, `oven_broil` and `air_fryer` Turkish, `deep_fry` Turkish/Chinese/Korean, `cure` and `slow_cooker` Polish/Russian/Japanese), logged in each leaf.
6. **Boundary forms.** Declared in the leaves: boneless alternatives counted only on the bone-in form and declared against `chicken_thigh`; `charcoal_grill` split from `grill` (gas/indirect grill cards in `grill`, charcoal-only in `charcoal_grill`, multi-fuel cards declared); covered/foil/dish bakes (`oven_bake`) kept apart from open tray roasts (`oven_roast`); sear-then-oven or sear-then-covered (`pan_sear`) kept apart from hob pan-fry (`pan_fry`); `saute` is cut pieces or bone-in pieces browned with aromatics and covered, declared against `braise`/`simmer`; `simmer` kept apart from `boil`, `poach` and `steam`; `cure` counted on the cure with a following smoke cook (`cure` 1–5); boil-then-smoke (`smoker` record 12 declared against `boil`); `confit` with oil temperature `confit` 5 (95–100 °C) recorded as a medium figure; whole-bird cut-ups counted on thigh pieces (`simmer` 11), half-chicken and chicken-legs cards kept under the trust rule and declared (`steam` 3–4).
7. **Lead and verification limits.** Old records were not re-fetched (trust rule). New records were fetched and read on 2026-12-22 except pages read from HTML via curl or full search extracts, stated in the leaves (`air_fryer` 7, `pan_fry` 9, `oven_roast` 3, `pan_sear` 7, `cure` 4, and others). No page prints a pull-and-rest pair for a boiled, braised, roasted or steamed bone-in thigh; the two numeric pairs are in `oven_roast` and `pan_sear`. `smoker` record 2's 180 °F rise is an author's carryover estimate, counted as pull/core and not numeric.
8. **Overlaps declared.** Two URLs are shared with other cuts as pre-existing overlaps carried from HEAD (`bbcgoodfood.com/recipes/air-fryer-chicken-thighs` in `air_fryer` 3, `themediterraneandish.com/baked-chicken-thighs` in `oven_roast` 3); `heygrillhey.com/smoked-chicken-thighs` in `smoker` 1 is a pre-existing overlap with the boneless sibling `chicken_thigh-smoker.md`. No duplicate URL inside the cut; no other URL shared with another cut or leaf (tree-wide grep, 2026-12-22).
9. **Honest negatives and their leads.** `salt_bake`: 1 qualifying record (Gunma/Tokyo Gas shiogama bone-in thigh); four bone-in salt-bake cards are held as declared boundaries inside `chicken_thigh-salt_bake.md` and their URLs cannot be duplicated; strong leads left for a future pass (`matprat.no` and `nrk.no` confit cards in `confit`; `eatingwell.com` dry-pot chicken in `stir_fry`; Gunma agrinet URL). `whole_roast`: 3 cards found (BBQ Pit Boys direct bone-in; Cooking With Ronco and Firebrand BBQ bone state not printed); real bone-in rotisserie thigh cards are rare: boneless shawarma/gyro cards are in `chicken_thigh-whole_roast.md`.
10. **No verified safe-temperature authority fetched in this pass.** The `safe` and `dark_meat_optimal` bands come from the cut's data contract and from leaf sources that print them. No USDA or Livsmedelsverket page was fetched this pass.
