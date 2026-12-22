<!-- KCE:CUT
type: cut
slug: chicken_leg
name: Chicken Leg / Drumstick
name_sv: Kycklingklubba
name_da: Kyllingeunderlår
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
- simmer
- slow_cooker
- smoker
- sous_vide
- steam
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
cooking_methods_researched: 21 # 2026-12-21: all 24 sibling methods present in the recipe tree surveyed, one researcher per method (English, with Swedish, Danish, Norwegian, German, French, Italian, Spanish, Polish, Russian, Chinese, Turkish, Arabic and other searches across the leaves). Leafed (21): air_fryer, boil, braise, charcoal_grill, confit, cure, deep_fry, grill, oven_bake, oven_broil, oven_roast, pan_fry, pan_sear, poach, pressure_cooker, salt_bake, simmer, slow_cooker, smoker, sous_vide, steam. Honest negatives (no leaf): saute, stir_fry, whole_roast.
quality_assessed: 2026-12-21
rest_time_min: 3
rest_time_max: 5
carryover_temp_c: 3
culinary_groups: [A, B, C, D]
-->
# Chicken Leg / Drumstick — Cut Overview

## Cut profile

The chicken leg comprises the thigh (femur bone and surrounding muscle) and the drumstick (tibiotarsus bone and surrounding muscle). In retail, *drumstick* refers specifically to the lower section below the knee joint; *leg quarter* includes the thigh. Both are dark meat, characterised by higher myoglobin content, more intramuscular fat, and significantly more connective tissue (collagen) than breast. This composition makes the leg the most forgiving chicken cut to cook: it does not dry out at safe temperatures, and improves in texture as temperature rises from 165 °F (74 °C) to 175–180 °F (79–82 °C) as collagen converts to gelatin. The drumstick has a single bone with a club-shaped muscle mass around it; the bone conducts heat and can make the innermost meat near the joint run slightly below the surface temperature.

**Cut form and sibling cuts.** The counted cut is the bone-in chicken leg — whole leg, leg quarter or drumstick, skin-on or skinless. Boneless leg meat is the `chicken_thigh` cut, the breast is `chicken_breast`, wings are `chicken_wing`, and a whole bird is `whole_chicken`; a breaded whole breast fillet sold as a "burger" is not this cut. Twenty-one methods have a leaf; three sibling methods have **no leaf**: `saute`, `stir_fry` and `whole_roast` (see the Method sweep and Open gaps). They are not in `methods:`. Every record sits inside Culinary Groups A–D (A ×49, B ×92, C ×30, D ×43).

**Relationship to sibling cuts and overlaps.** Three old URLs carried from HEAD are declared pre-existing overlaps with other cuts and kept: `https://airfriers.org/guides/air-fryer-chicken` (`air_fryer` 5, also `chicken_breast_bone_in-air_fryer.md` and `whole_chicken-air_fryer.md`), `https://www.safeway.com/shopping-guides/how-to-cook/grill-chicken` (`grill` 3, also `chicken_breast_bone_in-grill.md` and `whole_chicken-grill.md`) and `https://www.indianhealthyrecipes.com/tandoori-chicken-recipe/` (`oven_roast` 4, also `chicken_breast-oven_bake.md`). No other URL is shared with another cut or leaf, and there is no duplicate URL inside the cut: **214 records stand on 214 distinct URLs** (tree-wide grep, 2026-12-21). Two candidate URLs held in other leaves were deliberately not counted here (`onolicious.net` steamed legs in `chicken_thigh_bone_in-steam.md`, `umamidays.com` Hainanese legs in `chicken_thigh_bone_in-poach.md`), and one Tasting Table confit-style card that appeared in both `confit` and `cure` is held only in `confit`.

**Temperature target and numeric convention.** The cut has two bands: `safe` (**74–77 °C, target 74 °C / 165 °F**) and `dark_meat_optimal` (**77–82 °C, target 77 °C / 170 °F**; `recommended_doneness: dark_meat_optimal`, `usda_safe_c: 74` / `usda_safe_f: 165`), with a declared rest of 3–5 minutes and 3 °C carryover. For this cut a numeric source states a pull (or core-check) figure and a separate served or rested temperature; a single pull, core or bath figure is a source with a pull/core or bath figure, not a numeric source. Across the cut: **7 numeric records, 113 single pull or core figures, 11 bath figures (10 in `sous_vide`, 1 in `cure`), and 83 records that print no meat temperature** (7 + 113 + 11 + 83 = 214). Only `smoker` reaches the 3-numeric-source gate and opens `## Temperature consensus` (served 165–170 °F / 74–77 °C); the other 20 leaves keep `## Temperature evidence — the consensus gate is not met`. The figures are not averaged across leaves.

**Probe placement**: insert the probe from the meaty end along the bone axis, into the largest muscle mass, avoiding the bone itself (a probe against the bone reads false-low; one Swedish and one Danish card read at the bone and report 80–82 °C). Pull at 74 °C (165 °F) as the floor, or at 77–82 °C for the collagen-softened dark-meat texture, and rest 3–5 minutes.

## Styckesprofil

Kycklingklubban är hela benet — låret kring lårbenet och den smalare underdelen kring skenbenet — och räknas som mörkt kött. Det har mer myoglobin, mer fett och betydligt mer bindväv än bröstet, vilket gör klubban till den mest förlåtande delen av kycklingen: den torkar inte vid måltemperaturen och blir mörare, inte sämre, när temperaturen stiger och bindväven övergår till gelé. I svensk butik säljs den färsk eller fryst, ofta marinerad, och skinnet ska sitta kvar — det är där fettet och krispet finns. Måltemperatur i appen är 74 °C som lägsta nivå, 79 °C om du vill ha den riktigt mör. Sond i den köttigaste delen, längs benet men inte emot det.

## Summary

The chicken leg cut — bone-in whole leg, leg quarter or drumstick — is cooked in 21 distinct methods across four culinary groups in 214 fetched recipes. The old cut held 3 leaves and 13 records, all Group B; this pass rebuilt those three and added 18 new leaves, from air-fryer, grill and oven-roast through boil, braise, charcoal grill, confit, cure, deep-fry, covered oven bake, oven broil, pan-fry, pan-sear, poach, pressure cooker, salt bake, simmer, slow cooker, smoker, sous vide and steam. The smallest leaves are `oven_broil` and `salt_bake` (5 records each) and the largest `grill` (17) and `braise`, `charcoal_grill` and `pan_sear` (14 each).

The temperature picture is dark-meat specific: most sources give **74 °C / 165 °F** as the safety floor and many Swedish, Danish, Turkish and US dark-meat cards aim higher, **77–82 °C (170–180 °F)**, which is the cut's `dark_meat_optimal` band and the reason the band exists. `smoker` is the only leaf with 3 numeric sources (pulls 160–165 °F resting to 165–170 °F) and the only one with a `## Temperature consensus`. Figures outside the bands are flagged, not hidden: low pulls and baths include `air_fryer` 9 (70 °C), `braise` 3 (73 °C) and 6 (161 °F), `charcoal_grill` 2 (160 °F / 71 °C), `deep_fry` Köket.se (70 grader) and record 7 pull (160 °F), `grill` 14 (72 grader), `pan_sear` 1 (70–75 °C range), `steam` 1 (71 °C in a 160–165 °F range), `cure` 3 bath (68 °C) and `sous_vide` six baths (63–71 °C); high preferences include `oven_bake` 4 and `oven_roast` 10 (185–195 °F), `pan_sear` 12 (185–190 °F), `deep_fry` (175–185 °F), `grill` 10 and `charcoal_grill` 12 (80–83 °C / 175–180 °F) and `smoker` 2 and 10 (180–190 °F) and `smoker` 6 (175–185 °F). The `doneness:` block is unchanged from HEAD.

## Temperature evidence

| Leaf | Records | Groups | Numeric sources (pull + served) | Other single pull/core figures | Bath figures | No figure | Stated targets |
|---|---|---|---|---|---|---|---|
| Air Fryer | 10 | A1, B5, C1, D3 | 0 | 8 | 0 | 2 | 165 °F / 74 °C floor (records 1–5); 82 °C at the bone (records 8, 10); 70 °C (record 9) flagged below the band |
| Boil | 7 | B4, C1, D2 | 0 | 5 | 0 | 2 | 74–75 °C / 165–167 °F (records 2–6); record 2 prints 74 °C in the body and a 165/75 °C typo; two records with no figure |
| Braise | 14 | A4, B4, C3, D3 | 0 | 5 | 0 | 9 | 165 °F / 74 °C (records 7 and 10; record 8 as the safe floor with a 175 °F aim); 73 °C (record 3) and 161 °F (record 6) flagged below the band |
| Charcoal Grill | 14 | A3, B4, C5, D2 | 1 | 11 | 0 | 2 | 160 °F pull rising to 165 °F (record 5, numeric); 165 °F / 74 °C floor; 80–83 °C / 175–180 °F recommended (record 12, 83 °C top flagged 1 °C above the band); 160 °F / 71 °C (record 2) flagged below the band |
| Confit | 10 | B7, D3 | 0 | 1 | 0 | 9 | 82 °C at the bone (record 8) — top of `dark_meat_optimal`; others no meat figure (fat/oil temperatures only) |
| Cure | 6 | A2, B4 | 1 | 1 | 1 | 3 | 80 °C pull, carryover estimate about 83 °C (record 1, numeric); 75–80 °C (record 2); 68 °C bath (record 3) flagged below the band |
| Deep Fry | 13 | A3, B5, C2, D3 | 1 | 8 | 0 | 4 | 160 °F pull rising to 165 °F (record 7, numeric); 165 °F / 74 °C floor; Köket.se 70 grader and 175–185 °F preference flagged |
| Grill | 17 | A4, B4, C3, D6 | 0 | 16 | 0 | 1 | 165 °F / 74 °C floor (records 1–4, 7, 9, 15); 175–185 °F chef practice (record 3); 80–83 °C / 175–180 °F (record 10, top 1 °C above the band) and 72 grader (record 14) flagged below the band |
| Oven Bake | 11 | A2, B5, C1, D3 | 0 | 5 | 0 | 6 | 165 °F / 74 °C (records 1–3, 5); 185–190 °F / 85–88 °C (record 4) flagged above the band |
| Oven Broil | 5 | B3, D2 | 0 | 3 | 0 | 2 | 165 °F / 74 °C (record 3); 82 °C at the bone (record 4); 75 °C (record 5) |
| Oven Roast | 11 | A1, B5, C3, D2 | 1 | 8 | 0 | 2 | 165–170 °F pull resting to 170–175 °F (record 4, numeric); 170–175 °F (records 1–2); ≥74 °C (record 3); 82 °C at the bone (records 6, 9); 185–195 °F (record 10) flagged above the band |
| Pan Fry | 8 | A1, B4, C1, D2 | 0 | 6 | 0 | 2 | 165 °F / 74 °C floor (records 2, 4, 6); 170–175 °F preference (record 3); 180 °F (record 1) at the top of the band; records 5 and 6 print 75 °C with 165 °F |
| Pan Sear | 14 | B8, C1, D5 | 0 | 9 | 0 | 5 | 165 °F / 74 °C (records 7–14); 80 °C and 82 °C at the bone (records 3–4); 70–75 °C range (record 1) flagged; 185–190 °F (record 12) above the band |
| Poach | 9 | A7, B2 | 0 | 3 | 0 | 6 | ≥165 °F / 74 °C (record 4); 165 °F (record 7); 74 °C with a 10-min rest, no rested figure (record 9); no target in `dark_meat_optimal` |
| Pressure Cooker | 10 | A2, B6, C1, D1 | 0 | 4 | 0 | 6 | 170 °F (records 1–2); 165 °F / 74 °C (records 4–5); six records with no meat figure |
| Salt Bake | 5 | A4, C1 | 0 | 0 | 0 | 5 | no page prints an internal temperature; heat level and time only |
| Simmer | 10 | A4, B2, C2, D2 | 0 | 5 | 0 | 5 | 165 °F / 74 °C in five records; one names 175–180 °F for dark meat; five records with no figure |
| Slow Cooker | 11 | A3, B4, C3, D1 | 0 | 6 | 0 | 5 | 165 °F / 74 °C (records 1–4, 8, 9); no rested figure and no target in `dark_meat_optimal` |
| Smoker | 10 | B7, C2, D1 | 3 | 7 | 0 | 0 | 160–165 °F pulls resting to 165–170 °F (records 1, 4, 5, numeric); 72 °C cores (records 8–9) flagged; 175–190 °F preferences (records 2, 6, 10) above the band |
| Sous Vide | 10 | B8, D2 | 0 | 0 | 10 | 0 | baths 63–74 °C: four at 74 °C (records 1–3, 7); six below the band at 63–71 °C (records 4–6, 8–10) flagged |
| Steam | 9 | A8, B1 | 0 | 2 | 0 | 7 | 160–165 °F / 71–74 °C range (record 1, lower bound flagged); 165 °F / 74 °C (record 2); seven records with no figure |
| **Total** | **214** | **A49, B92, C30, D43** | **7** | **113** | **11** | **83** | 7 + 113 + 11 + 83 = 214 |

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Air Fryer | `chicken_leg-air_fryer.md` | 10 records (A1, B5, C1, D3), 0 numeric, 8 pull/core, 0 bath, 2 none — collection floor met (all four groups); rebuilt old leaf (5 old records kept, 5 added); new records from Chinese, Turkish and Swedish cards; all four groups; 0 numeric, no consensus; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Boil | `chicken_leg-boil.md` | 7 records (B4, C1, D2), 0 numeric, 5 pull/core, 0 bath, 2 none — collection floor met (Group A absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Braise | `chicken_leg-braise.md` | 14 records (A4, B4, C3, D3), 0 numeric, 5 pull/core, 0 bath, 9 none — collection floor met (all four groups); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Charcoal Grill | `chicken_leg-charcoal_grill.md` | 14 records (A3, B4, C5, D2), 1 numeric, 11 pull/core, 0 bath, 2 none — collection floor met (all four groups); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Confit | `chicken_leg-confit.md` | 10 records (B7, D3), 0 numeric, 1 pull/core, 0 bath, 9 none — collection floor met (Groups A and C absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Cure | `chicken_leg-cure.md` | 6 records (A2, B4), 1 numeric, 1 pull/core, 1 bath, 3 none — collection floor met (Groups C and D absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Deep Fry | `chicken_leg-deep_fry.md` | 13 records (A3, B5, C2, D3), 1 numeric, 8 pull/core, 0 bath, 4 none — collection floor met (all four groups); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Grill | `chicken_leg-grill.md` | 17 records (A4, B4, C3, D6), 0 numeric, 16 pull/core, 0 bath, 1 none — collection floor met (all four groups); rebuilt old leaf (4 old records kept, 13 added); all four groups; Thai, Canadian, Moroccan, Swedish and Polish records added; declares pre-existing Safeway overlap carried from HEAD; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Oven Bake | `chicken_leg-oven_bake.md` | 11 records (A2, B5, C1, D3), 0 numeric, 5 pull/core, 0 bath, 6 none — collection floor met (all four groups); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Oven Broil | `chicken_leg-oven_broil.md` | 5 records (B3, D2), 0 numeric, 3 pull/core, 0 bath, 2 none — collection floor met (Groups A and C absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Oven Roast | `chicken_leg-oven_roast.md` | 11 records (A1, B5, C3, D2), 1 numeric, 8 pull/core, 0 bath, 2 none — collection floor met (all four groups); rebuilt old leaf (4 old records kept and labelled with Traditional groups, 7 added); Turkish, Nigerian, Persian and Swedish records added; declares pre-existing tandoori overlap carried from HEAD; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Pan Fry | `chicken_leg-pan_fry.md` | 8 records (A1, B4, C1, D2), 0 numeric, 6 pull/core, 0 bath, 2 none — collection floor met (all four groups); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Pan Sear | `chicken_leg-pan_sear.md` | 14 records (B8, C1, D5), 0 numeric, 9 pull/core, 0 bath, 5 none — collection floor met (Group A absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Poach | `chicken_leg-poach.md` | 9 records (A7, B2), 0 numeric, 3 pull/core, 0 bath, 6 none — collection floor met (Groups C and D absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Pressure Cooker | `chicken_leg-pressure_cooker.md` | 10 records (A2, B6, C1, D1), 0 numeric, 4 pull/core, 0 bath, 6 none — collection floor met (all four groups); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Salt Bake | `chicken_leg-salt_bake.md` | 5 records (A4, C1), 0 numeric, 0 pull/core, 0 bath, 5 none — collection floor met (Groups B and D absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Simmer | `chicken_leg-simmer.md` | 10 records (A4, B2, C2, D2), 0 numeric, 5 pull/core, 0 bath, 5 none — collection floor met (all four groups); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Slow Cooker | `chicken_leg-slow_cooker.md` | 11 records (A3, B4, C3, D1), 0 numeric, 6 pull/core, 0 bath, 5 none — collection floor met (all four groups); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Smoker | `chicken_leg-smoker.md` | 10 records (B7, C2, D1), 3 numeric, 7 pull/core, 0 bath, 0 none — collection floor met (Group A absent); `## Temperature evidence — the consensus gate is not met` and `## Temperature consensus` opened over the 3 numeric sources (2026-12-21) |
| Sous Vide | `chicken_leg-sous_vide.md` | 10 records (B8, D2), 0 numeric, 0 pull/core, 10 bath, 0 none — collection floor met (Groups A and C absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Steam | `chicken_leg-steam.md` | 9 records (A8, B1), 0 numeric, 2 pull/core, 0 bath, 7 none — collection floor met (Groups C and D absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Reviewer sign-off | Signed off 2026-12-21, Reviewer round 2 — cut and 21 leaves conform, 0 blocking items (round 1: WITHHELD with 5 small mechanical items — duplicate evidence row in `cure`, wrong record references in the cut Braise/Grill/Oven Roast/Smoker rows and Summary/Open gaps, two mean clauses in `smoker` consensus, missing 83 °C flag on `charcoal_grill` 12 and an unverified Danish name in the language index — all applied and verified; round 2: 0 items, SIGN-OFF, no round 3). |

## Names for this cut in other languages — reference index

| Group | Language / region | Name | What the source says it is | Status |
|-------|-------------------|------|----------------------------|--------|
| D | Swedish | kycklingklubba, kycklingklubbor | cut's `name_sv`; record titles and ingredient lines across `air_fryer`, `boil`, `pan_sear`, `simmer`, `slow_cooker` | this cut |
| D | Danish | kyllingeunderlår, kyllingestok | cut's `name_da` is `Kyllingeunderlår`; `air_fryer` verified names | this cut |
| D | Polish | udka kurczaka | `pressure_cooker` 10 (ELDOM, *Udka kurczaka na ryżu*); Polish records in `confit`, `oven_bake` | this cut |
| D | Russian | куриные голени | `boil` 7 (Шуба, *Вареные куриные голени с овощами*); Russian records in `charcoal_grill`, `pan_fry` | this cut |
| B | German | Hähnchenkeulen, Kasslerhähnchen | `cure` 1–2 (*Kasslerhähnchen*), `smoker` 9, German records in `oven_bake` and `confit` | this cut, cured and smoked forms |
| B | French | cuisse de poulet, confit de cuisse de poulet | `cure` 3 (*Confit de cuisse de poulet fermier*), `confit` records | this cut, confit form |
| B | English | chicken leg, drumstick, leg quarter | most US, British, Canadian and Australian records across the leaves | this cut |
| C | Turkish | tavuk but, tavuk baget | `oven_roast` 5 (Give Recipe, *Tavuk But*); Turkish cards in `air_fryer`, `oven_bake`, `salt_bake` (*Tuzda Tavuk Budu*) | this cut |
| A | Chinese | 鸡腿, 鸡全腿, 腊鸡腿, 盐焗鸡腿 | `cure` 5–6 (*腊鸡腿*), `salt_bake` 1–2 (*盐焗鸡腿*), `poach` and `steam` titles | this cut, fresh and preserved forms |
| A | Chinese | kou shui ji (口水鸡) | `poach` 1 (Red House Spice) — poached legs served cold in chilli oil sauce | this cut, poached form |

**Evidence and caveats.** The rows are taken from record-level names and titles in the leaves of this cut fetched 2026-12-21; no name was invented. Transliterations are the article titles.

## Method sweep (2026-12-21)

All 24 sibling methods present in the recipe tree were surveyed, one research agent per method. Twenty-one have a leaf: `air_fryer` (10), `boil` (7), `braise` (14), `charcoal_grill` (14), `confit` (10), `cure` (6), `deep_fry` (13), `grill` (17), `oven_bake` (11), `oven_broil` (5), `oven_roast` (11), `pan_fry` (8), `pan_sear` (14), `poach` (9), `pressure_cooker` (10), `salt_bake` (5), `simmer` (10), `slow_cooker` (11), `smoker` (10), `sous_vide` (10) and `steam` (9). Three are honest negatives with no leaf and are not in `methods:`:

- `saute`: 0 qualifying records for a cut-up sauté of bone-in leg pieces. Whole legs turned in a skillet are `pan_fry`, legs browned then finished with liquid are `braise`/`simmer`, oil-finished legs are `deep_fry`, and boneless sauté pieces are other cuts or `stir_fry`. Searches: English, Turkish, Italian, French, Swedish, Danish, Norwegian, German, Chinese.
- `stir_fry`: 0 qualifying records for bone-in leg pieces stir-fried in a wok. Wok-seared drumstick pieces are finished with liquid (`braise`/`simmer`), 辣子鸡 and 干锅 cards deep-fry first or use boneless leg dice (`chicken_thigh`), and whole drumsticks in a pan are `pan_fry`. Searches: English, Chinese, Vietnamese, Korean, Turkish, Thai.
- `whole_roast`: 0 qualifying records. Whole-animal roasting is the `whole_chicken` cut; leg-piece spit/rotisserie cards exist but only 2 were found (below the 4-record floor), and oven or air-fryer "rotisserie-style" leg cards are `oven_roast`/`air_fryer`. Searches: English, Swedish.

## What this pass changed (2026-12-21)

- Cut: rebuilt in the current format — added Summary, the 21-row temperature evidence table, the 21-row status table with a reviewer row, the language reference index, the Method sweep and this pass summary; rewrote the Cut profile and Open gaps; removed the old bullet link list, old Data state table, ledger comment, and old Improvement priorities. `## Styckesprofil`, `name_sv: Kycklingklubba`, `name_da: Kyllingeunderlår` (unchanged from HEAD), the `doneness:` block (both `safe` and `dark_meat_optimal`), `recommended_doneness: dark_meat_optimal`, `usda_safe_c`/`usda_safe_f`, rest 3–5 and carryover 3 are unchanged from HEAD.
- Three old-format leaves rebuilt with their own HEAD `## Styckesprofil` prose: `air_fryer` 5 → 10, `grill` 4 → 17, `oven_roast` 4 → 11. Old `## Tree position` sections and old temperature discussion blocks removed; old records kept (the `oven_roast` records gained their missing Tradition and group labels).
- Eighteen new leaves: `boil` 7, `braise` 14, `charcoal_grill` 14, `confit` 10, `cure` 6, `deep_fry` 13, `oven_bake` 11, `oven_broil` 5, `pan_fry` 8, `pan_sear` 14, `poach` 9, `pressure_cooker` 10, `salt_bake` 5, `simmer` 10, `slow_cooker` 11, `smoker` 10, `sous_vide` 10, `steam` 9.
- `methods:` 3 → 21; `cooking_methods_researched` 3 → 21; `quality_assessed` 2026-04-29 → 2026-12-21; `culinary_groups: [A, B, C, D]` added.
- Records 13 → 214 on 214 distinct URLs; no intra-cut duplicate; 3 declared pre-existing cross-cut overlaps carried from HEAD; all 13 old URLs kept.
- At cut assembly: a Tasting Table confit-style card that stood in both `confit` and `cure` was removed from `cure` (7 → 6 records) and logged there; `smoker` is the only leaf to open `## Temperature consensus`.
- Every leaf has `culinary_groups`, Tradition lines with a group letter, a temperature section with the consensus-gate wording, a search log with negative searches and the closing conformance marker.

## Open gaps

### Improvement priorities

1. **Three sibling methods have no leaf.** `saute`, `stir_fry` and `whole_roast` are honest negatives below the 4-record floor (see the Method sweep). They are not in `methods:`.
2. **Only `smoker` reaches a consensus.** `smoker` has 3 numeric sources and opens `## Temperature consensus`; four other leaves hold 1 numeric record each (`charcoal_grill`, `cure`, `deep_fry`, `oven_roast`) and `cure`'s numeric pair carries an author carryover estimate, not a measured rested figure. 113 records carry a single pull/core figure, 11 a bath figure and 83 no meat temperature.
3. **Low and conflicting figures are flagged.** Below the 74 °C safe minimum: `air_fryer` 9 (70 °C), `braise` 3 (73 °C) and 6 (161 °F), `charcoal_grill` 2 (160 °F / 71 °C), `cure` 3 bath (68 °C), `deep_fry` Köket.se (70 grader) and record 7 pull (160 °F), `grill` 14 (72 grader), `pan_sear` 1 (70–75 °C range), `steam` 1 (71 °C in a 160–165 °F range), `sous_vide` 4–6 and 8–10 (63–71 °C baths). Above the 82 °C `dark_meat_optimal` top: `oven_bake` 4 (185–190 °F), `oven_roast` 10 (185–195 °F), `pan_sear` 12 (185–190 °F), `deep_fry` (175–185 °F preference), `grill` 10 and `charcoal_grill` 12 (80–83 °C / 175–180 °F, top 1 °C above the band), `smoker` 2 and 10 (180–190 °F) and `smoker` 6 (175–185 °F). The `doneness:` block is unchanged; changing it would need a cut-level decision.
4. **Group coverage is uneven.** Group A in 49 records, B in 92, C in 30, D in 43. All four groups: `air_fryer`, `braise`, `charcoal_grill`, `deep_fry`, `grill`, `oven_bake`, `oven_roast`, `pan_fry`, `pressure_cooker`, `simmer`, `slow_cooker`. Missing groups: `boil` lacks A; `confit` lacks A and C; `cure` lacks C and D; `oven_broil` lacks A and C; `pan_sear` lacks A; `poach` and `sous_vide` lack C and D; `salt_bake` lacks B and D; `smoker` lacks A; `steam` lacks C and D.
5. **Thin leaves and thin sources.** `oven_broil` and `salt_bake` hold 5 records, `cure` 6, `boil` 7. Many leaves print no meat figure in most records: `salt_bake` 5 of 5, `sous_vide` 10 of 10 (bath only), `confit` 9 of 10, `braise` 9 of 14, `poach` 6 of 9, `steam` 7 of 9, `pan_sear` 5 of 14, `oven_bake` 6 of 11, `pressure_cooker` 6 of 10, `oven_broil` 2 of 5. `salt_bake` has no figure at all. `cure`'s numeric pair rests on the author's carryover estimate (83 °C) and one record prints a 68 °C bath below the band. `smoker`'s three numeric sources include a pull pair assembled from the card body plus a tips section (record 1).
6. **Boundary forms.** Declared in the leaves: multi-fuel grill cards counted on charcoal (`charcoal_grill`), sear-then-oven (`pan_sear`), covered/foil/bag/dish bakes (`oven_bake`) kept apart from open high-heat tray roasts (`oven_roast`), breaded and butter-browned oven-fried leg (`pan_sear` 13), wok-seared or braise-finished legs excluded from `stir_fry`, pan-fry-then-covered-water (`pan_fry` 5), poach of Chinese white-cut legs kept apart from `boil`, cures with a following smoke/confit/sous-vide/steam cook (`cure`), confit with a following finish, salt-coated foil parcel (`oven_bake` 10 declared against `salt_bake`), salt-bed paper-wrapped legs (`salt_bake` 1–4) and legs buried directly in salt (`salt_bake` 5), reverse-sear/broiler finishes in `smoker` 3, 4, 5, 7, cured-and-parboiled smoker card (`smoker` 8, flagged against `cure`/`boil`).
7. **Lead and verification limits.** Several leaves record pages read from search extracts where live fetches were rate-limited (for example `air_fryer` records 7 and 10, and notes in other leaves): see each leaf's Collection status. `poach` and `steam` each dropped one viable card because its URL already stood in another `chicken_thigh_bone_in` leaf. `oven_roast` old records 1–4 and the other old records were not re-fetched (trust rule). No page prints a pull-and-rest pair for a grilled, fried or braised leg; the numeric pairs are in `smoker` (3), and one each in `charcoal_grill`, `deep_fry`, `oven_roast` and `cure` (where the carryover is an author estimate).
8. **Overlaps declared.** Three URLs are shared with other cuts as pre-existing overlaps carried from HEAD (`airfriers.org` in `air_fryer` 5, `safeway.com` in `grill` 3, `indianhealthyrecipes.com` in `oven_roast` 4). No duplicate URL inside the cut; no other URL shared with another cut or leaf (tree-wide grep, 2026-12-21).
9. **No verified safe-temperature authority fetched in this pass.** The `safe` and `dark_meat_optimal` bands come from the cut's data contract and from leaf sources that print them. No USDA or Livsmedelsverket page was fetched this pass.
10. **Verification limits.** All 214 records were opened and read on 2026-12-21 by the research agents, except pages read from full search extracts and stated in the leaves. Other limits, negative searches and excluded leads are stated per leaf.
