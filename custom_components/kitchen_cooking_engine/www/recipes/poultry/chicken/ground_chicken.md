<!-- KCE:CUT
type: cut
slug: ground_chicken
name: Ground Chicken
name_sv: Kycklingfärs
name_da: Hakket kyllingekød
category: poultry
meat: ground_poultry
cut_type: Ground
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: safe
methods:
- air_fryer
- boil
- braise
- charcoal_grill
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
cooking_methods_researched: 21 # 2026-12-22: 21 counted methods have a leaf; confit, salt_bake and whole_roast surveyed as honest negatives
quality_assessed: 2026-12-22
rest_time_min: 2
rest_time_max: 3
carryover_temp_c: 2
culinary_groups: [A, B, C, D]
-->
# Ground Chicken — Cut Overview

## Cut profile

Ground chicken (kycklingfärs) is lean meat from thigh and skin, minced so that every part of the mass must reach the ground-poultry target. Minced poultry has no pink window: the mince is mixed through, so surface bacteria are spread through the whole mass and the centre of the thickest clump or shaped piece must reach 74 °C / 165 °F. Loose mince takes a brown-then-sauce cook (braise, simmer, sauté, stir-fry, pan-fry crumble) or goes into soups, sauces, fillings and steamed cakes; shaped mince in this cut is limited to non-patty forms such as skewer logs, loaves, quenelles, dumplings, sausages and stuffed vegetables. **Patties and balls (burgers, meatballs, köfte balls, tsukune) belong to the sibling cut `chicken_burger`** and are not counted here; the HEAD braise and pan-fry records that shape mince into meatballs or patties are kept as written under the trust rule and are declared in their leaves.

Target internal temperature: **165 °F (74 °C)** — USDA minimum for ground poultry; visual: no pink inside

Livsmedelsverket, the Swedish food authority, treats minced meat as cooked through at 70 °C; the USDA threshold for ground poultry is 74 °C (165 °F). The Swedish profile quotes the Swedish figure and keeps the file's 74 °C as the app's target.

**What this cut holds.** 21 method leaves and **169 records on 169 distinct URLs**, across four culinary groups (A ×66, B ×67, C ×12, D ×24). The old cut held 3 leaves — `braise` (4 records), `grill` (4) and `pan_fry` (4) — with 12 records in the old leaf format. Every leaf is now in the current format. All 24 sibling methods present in the recipe tree were surveyed; 21 have a leaf and 3 are honest negatives with no leaf: `confit`, `salt_bake` and `whole_roast` (not in `methods:`).

**Relationship to sibling cuts and overlaps.** The counted URLs of all 21 leaves are unique across the whole recipe tree (tree-wide grep in `www/recipes/`, 2026-12-22): no ground-chicken record URL is counted in another leaf or cut, including the 17 `chicken_burger-*.md` leaves that own patties and balls. Intra-cut duplicates: the HEAD duplicate `https://natashaskitchen.com/chicken-meatballs/` (old `braise` record 1 and old `pan_fry` record 2) is counted in `braise` only. At assembly, two new-pass duplicates were resolved: the SBS chargrilled banana-leaf card is counted in `charcoal_grill` only (`grill` 8 → 7), and three of the five uncovered meatloaf cards are counted in `oven_roast` only and two (A Spicy Perspective, ICA Kycklingfärslimpa) are counted in no leaf (`oven_bake` 10 → 5); both leaves log the resolution.

**Temperature target and numeric convention.** The cut has a single band, unchanged from HEAD: `safe` (**74–77 °C, target 74 °C / 165 °F**). A *numeric source* prints a pull or core figure **and** a separate served or rested figure; a single pull or core figure is counted as pull/core; a sous-vide bath is counted as a bath figure; a record with neither is counted as no figure. Every figure below 74 °C or above 77 °C is flagged in its leaf. 2 records are numeric sources (`pan_fry` record 3: 160 °F pull → 165 °F rested; `oven_roast` record 2: 160 °F pull → 165 °F rested), below the 3-source gate, so all 21 leaves keep `## Temperature evidence — the consensus gate is not met`.

**Probe placement**: ground chicken cannot be probed like a whole muscle. Insert an instant-read thermometer into the centre of the thickest clump, loaf or shaped piece and read the centre of the mass. Pull at 74 °C (165 °F) as the floor; 77 °C (170 °F) is the top of the band, and figures above 77 °C are flagged.

## Styckesprofil

Kycklingfärs är mald kyckling — oftast av lår och skinn, eftersom bröstfärs blir torr — och säljs färsk eller fryst i svenska butiker. Färs är blandad rakt igenom, till skillnad från en hel bit, så hela massan måste upp i temperatur; det gör färsen till den del av kycklingen där temperaturen är minst förhandlingsbar. Bräserad i vätska hålls den under kokpunkten och blir saftig, medan pannan kräver omrörning och korta steg. Livsmedelsverket räknar färs som genomstekt vid 70 °C. Appens måltemperatur är 74 °C.

## Summary

Ground chicken is cooked in **21 distinct methods** across four culinary groups in **169 fetched recipes** (21 leaves: Air Fryer 10, Boil 9, Braise 8, Charcoal Grill 6, Cure 9, Deep Fry 8, Grill 7, Oven Bake 5, Oven Broil 7, Oven Roast 9, Pan Fry 9, Pan Sear 10, Poach 8, Pressure Cooker 9, Sauté 8, Simmer 11, Slow Cooker 8, Smoker 6, Sous Vide 5, Steam 8, Stir Fry 9). Groups: A ×66, B ×67, C ×12, D ×24. Every record was fetched and read on 2026-12-22 apart from the 11 old records carried from HEAD (4 in `braise`, 4 in `grill`, 3 in `pan_fry`), which are kept as written under the trust rule.

Minced poultry has no pink window, and the sources that print a figure agree on the **74 °C / 165 °F** floor: 44 records print a single internal figure, most at 165 °F / 74 °C, and 5 `sous_vide` records print only a bath temperature, four of them below 74 °C and flagged. 2 records print a pull figure with a separate served or rested figure (`pan_fry`, `oven_roast`), so the numeric count is 2 and no leaf opens a `## Temperature consensus`. 118 records print no figure at all, using colour, time, float or texture cues instead. Figures outside the 74–77 °C band are flagged in 5 leaves (11 records): `cure`, `oven_roast`, `pan_fry`, `smoker`, `sous_vide`.

## Temperature evidence

| Leaf | Records | Groups | Numeric sources (pull + served) | Other single pull/core figures | Bath figures | No figure | Stated targets (derived from the leaf evidence rows) |
|---|---|---|---|---|---|---|---|
| Air Fryer | 10 | A4, B6 | 0 | 4 | 0 | 6 | 1: 165 °F / 74 °C in the centre; 2: 165 °F / 74 °C internal; 3: 165 °F / 74 °C cooked through; 4: at least 74 °C / 165 °F in the middle; no figure: records 5, 6, 7, 8, 9, 10 |
| Boil | 9 | A4, B2, D3 | 0 | 0 | 0 | 9 | no figure: records 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| Braise | 8 | A2, B2, C1, D3 | 0 | 3 | 0 | 5 | 1: 165 °F / 74 °C internal target, no pink; 2: 165 °F / 74 °C internal target; 3: 165 °F / 74 °C in the largest clump, no pink; no figure: records 4, 5, 6, 7, 8 |
| Charcoal Grill | 6 | A6 | 0 | 0 | 0 | 6 | no figure: records 1, 2, 3, 4, 5, 6 |
| Cure | 9 | A2, B3, C1, D3 | 0 | 3 | 0 | 6 | 4: 160 °F / 71 °C internal — flagged 3 °C below the 74 °C floor; 5: 160 °F / 72 °C internal — flagged 2 °C below the 74 °C floor; 7: 68–72 °C inside — flagged 2–6 °C below the 74 °C floor; no figure: records 1, 2, 3, 6, 8, 9 |
| Deep Fry | 8 | A4, B2, C1, D1 | 0 | 2 | 0 | 6 | 3: 165 °F / 74 °C in the centre — the cut's `safe` target; 4: 165 °F / 74 °C in the filling (FAQ and notes); no figure: records 1, 2, 5, 6, 7, 8 |
| Grill | 7 | A3, B1, C3 | 0 | 4 | 0 | 3 | 1: 74 °C / 165 °F target; final 74–76 °C / 165–169 °F; 2: 74 °C / 165 °F; 3: 74 °C / 165 °F probe target; 4: 74 °C / 165 °F probe target; no figure: records 5, 6, 7 |
| Oven Bake | 5 | A2, C1, D2 | 0 | 0 | 0 | 5 | no figure: records 1, 2, 3, 4, 5 |
| Oven Broil | 7 | A3, C3, D1 | 0 | 4 | 0 | 3 | 1: 165 °F / 74 °C (FAQ); 2: 165 °F / 74 °C or higher; 5: 165 °F / 74 °C; 7: 75 °C core temperature; no figure: records 3, 4, 6 |
| Oven Roast | 9 | B7, D2 | 1 | 5 | 0 | 3 | 1: 165 °F / 74 °C in the thickest part of the loaf; 2: 160 °F / 71 °C pull — flagged 3 °C below the 74 °C floor; 3: 165 °F / 74 °C internal; 4: 165 °F / 74 °C internal; 5: 165 °F / 74 °C at the centre; 6: 165 °F / 74 °C internal; no figure: records 7, 8, 9 |
| Pan Fry | 9 | A1, B6, D2 | 1 | 5 | 0 | 3 | 1: 160–165 °F / 71–74 °C at the centre (patties) — lower end flagged 3 °C below the 74 °C floor; 165 °F / 74 °C throughout (crumbled); 2: 165 °F / 74 °C at the centre; 3: 160 °F / 71 °C pull — flagged 3 °C below the 74 °C floor; 4: 165 °F / 74 °C on a meat thermometer; 6: 165 °F / 74 °C (FAQ); card cue is uniform white, no pink; 7: 165 °F / 74 °C (FAQ); cue no pink remaining; no figure: records 5, 8, 9 |
| Pan Sear | 10 | A1, B6, C2, D1 | 0 | 1 | 0 | 9 | 1: 165 °F / 74 °C in the pan, and in the centre before serving; no figure: records 2, 3, 4, 5, 6, 7, 8, 9, 10 |
| Poach | 8 | A2, B4, D2 | 0 | 1 | 0 | 7 | 3: 74 °C / 165 °F internal; no figure: records 1, 2, 4, 5, 6, 7, 8 |
| Pressure Cooker | 9 | A5, B4 | 0 | 0 | 0 | 9 | no figure: records 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| Sauté | 8 | A8 | 0 | 1 | 0 | 7 | 6: 165 °F / 74 °C when cooked through; no figure: records 1, 2, 3, 4, 5, 7, 8 |
| Simmer | 11 | A3, B6, D2 | 0 | 3 | 0 | 8 | 3: 165 °F / 74 °C at the end of the coconut-milk cook; 4: 165 °F / 74 °C after the 30–40 min uncovered simmer; 6: 165 °F / 74 °C once the chicken is no longer pink; no figure: records 1, 2, 5, 7, 8, 9, 10, 11 |
| Slow Cooker | 8 | A2, B5, D1 | 0 | 2 | 0 | 6 | 1: 165 °F / 74 °C safety target in the notes ("safe to eat when it reaches an internal temperature of 165℉"); 7: 165 °F / 74 °C safety target in the tips and notes ("once it reaches an internal temperature of 165℉"; "center point of the slow cooker has reached 165℉"); no figure: records 2, 3, 4, 5, 6, 8 |
| Smoker | 6 | B6 | 0 | 5 | 0 | 1 | 1: 165 °F / 74 °C in the centre of the stuffed filling; 2: 75 °C internal; 4: 145–150 °F / 63–66 °C internal — flagged 8–11 °C below the 74 °C floor; 5: 165 °F / 74 °C internal; 6: 165 °F / 74 °C internal (smoke stage at 150 °F / 65 °C chamber); no figure: records 3 |
| Sous Vide | 5 | A2, B3 | 0 | 0 | 5 | 0 | 1 bath: 151 °F / 66 °C, 1 h — flagged 8 °C below the 74 °C floor; 2 bath: 68 °C, 1 h 30 min — flagged 6 °C below the 74 °C floor; page header prints a "24 hours" cook time (discrepancy logged); 3 bath: 165 °F / 74 °C, 1 h — inside the band, at the 74 °C target; 4 bath: 64 °C, 1 h 40 min (rolls 3 cm thick) — flagged 10 °C below the 74 °C floor; 5 bath: 63 °C, 1 h 40 min (pouches 3 cm thick) — flagged 11 °C below the 74 °C floor |
| Steam | 8 | A5, B2, D1 | 0 | 1 | 0 | 7 | 3: 165 °F / 74 °C in the centre — the cut's `safe` target; no figure: records 1, 2, 4, 5, 6, 7, 8 |
| Stir Fry | 9 | A7, B2 | 0 | 0 | 0 | 9 | no figure: records 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| **Total** | **169** | **A66, B67, C12, D24** | **2** | **44** | **5** | **118** | 2 + 44 + 5 + 118 = 169 |

## Research files by cooking method

| Method | Leaf file | Status |
|---|---|---|
| Air Fryer | `ground_chicken-air_fryer.md` | 10 records (A4, B6), 0 numeric, 4 pull/core, 0 bath, 6 none — 4-record floor met; Group C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Boil | `ground_chicken-boil.md` | 9 records (A4, B2, D3), 0 numeric, 0 pull/core, 0 bath, 9 none — 4-record floor met; Group C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Braise | `ground_chicken-braise.md` | 8 records (A2, B2, C1, D3), 0 numeric, 3 pull/core, 0 bath, 5 none — 4-record floor met; all four groups; rebuilt old leaf (4 old kept and labelled, 4 added); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Charcoal Grill | `ground_chicken-charcoal_grill.md` | 6 records (A6), 0 numeric, 0 pull/core, 0 bath, 6 none — 4-record floor met; Group B, C, D absent; new leaf (all records fetched 2026-12-22; holds the SBS banana-leaf card moved here from `grill` at assembly); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Cure | `ground_chicken-cure.md` | 9 records (A2, B3, C1, D3), 0 numeric, 3 pull/core, 0 bath, 6 none — 4-record floor met; all four groups; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Deep Fry | `ground_chicken-deep_fry.md` | 8 records (A4, B2, C1, D1), 0 numeric, 2 pull/core, 0 bath, 6 none — 4-record floor met; all four groups; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Grill | `ground_chicken-grill.md` | 7 records (A3, B1, C3), 0 numeric, 4 pull/core, 0 bath, 3 none — 4-record floor met; Group D absent; rebuilt old leaf (4 old kept and labelled, 3 added); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Oven Bake | `ground_chicken-oven_bake.md` | 5 records (A2, C1, D2), 0 numeric, 0 pull/core, 0 bath, 5 none — 4-record floor met; Group B absent; new leaf (all records fetched 2026-12-22; its 5 meatloaf records were reassigned at assembly: 3 counted in `oven_roast`, 2 dropped); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Oven Broil | `ground_chicken-oven_broil.md` | 7 records (A3, C3, D1), 0 numeric, 4 pull/core, 0 bath, 3 none — 4-record floor met; Group B absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Oven Roast | `ground_chicken-oven_roast.md` | 9 records (B7, D2), 1 numeric, 5 pull/core, 0 bath, 3 none — 4-record floor met; Group A, C absent; new leaf (all records fetched 2026-12-22; holds three uncovered meatloaf cards first gathered by `oven_bake`); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Pan Fry | `ground_chicken-pan_fry.md` | 9 records (A1, B6, D2), 1 numeric, 5 pull/core, 0 bath, 3 none — 4-record floor met; Group C absent; rebuilt old leaf (3 old kept and labelled, 1 HEAD duplicate dropped as an overlap held in `braise`, 6 added); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Pan Sear | `ground_chicken-pan_sear.md` | 10 records (A1, B6, C2, D1), 0 numeric, 1 pull/core, 0 bath, 9 none — 4-record floor met; all four groups; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Poach | `ground_chicken-poach.md` | 8 records (A2, B4, D2), 0 numeric, 1 pull/core, 0 bath, 7 none — 4-record floor met; Group C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Pressure Cooker | `ground_chicken-pressure_cooker.md` | 9 records (A5, B4), 0 numeric, 0 pull/core, 0 bath, 9 none — 4-record floor met; Group C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Sauté | `ground_chicken-saute.md` | 8 records (A8), 0 numeric, 1 pull/core, 0 bath, 7 none — 4-record floor met; Group B, C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Simmer | `ground_chicken-simmer.md` | 11 records (A3, B6, D2), 0 numeric, 3 pull/core, 0 bath, 8 none — 4-record floor met; Group C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Slow Cooker | `ground_chicken-slow_cooker.md` | 8 records (A2, B5, D1), 0 numeric, 2 pull/core, 0 bath, 6 none — 4-record floor met; Group C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Smoker | `ground_chicken-smoker.md` | 6 records (B6), 0 numeric, 5 pull/core, 0 bath, 1 none — 4-record floor met; Group A, C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Sous Vide | `ground_chicken-sous_vide.md` | 5 records (A2, B3), 0 numeric, 0 pull/core, 5 bath, 0 none — 4-record floor met; Group C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Steam | `ground_chicken-steam.md` | 8 records (A5, B2, D1), 0 numeric, 1 pull/core, 0 bath, 7 none — 4-record floor met; Group C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Stir Fry | `ground_chicken-stir_fry.md` | 9 records (A7, B2), 0 numeric, 0 pull/core, 0 bath, 9 none — 4-record floor met; Group C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Reviewer sign-off | Signed off 2026-12-22, Reviewer round 2 — cut and 21 leaves conform, 0 blocking items (round 1: WITHHELD with 5 small mechanical items — meatloaf duplicate-resolution statements in the cut and `oven_bake`, `Indonesian / Dutch` names row, negative-bullet names in the Chinese and Vietnamese rows, Russian row junk terms, Charcoal Grill status wording) | — |

## Names for this cut in other languages — reference index

| Group | Language / region | Name | Leaf and records | Status |
|-------|-------------------|------|------------------|--------|
| A | Chinese | 雞茸粟米羹; 鸡茸粟米羹; 粟米; 羹; ji douhua; 鸡豆花; 雞豆花; 鸡脯肉; 雞胸肉; 去皮; 鸡浆; 肉漿; 清汤; 澄清雞湯; 蛋清; 火腿; 金華火腿; 菜心; doubanjiang | `boil` 7, 8; `poach` 1, 2; `stir_fry` 5 | this cut |
| A | Filipino | longganisa; singkamas; giniling | `cure` 9; `simmer` 1 | this cut |
| A | Hindi | keema; mirch; bhuno; kheema; matar | `pan_sear` 7; `pressure_cooker` 1; `slow_cooker` 4 | this cut |
| A | Hindi/Urdu | seekh; seekh kebab; seekh kabab; keema; garam masala | `oven_broil` 2, 5, 6; `simmer` 2, 3 | this cut |
| A | Indonesian | sate lilit ayam; daging ayam cincang; bara api; arang; daun sirih; serai; kelapa parut; base gede; bumbu; otak-otak; otak otak; sate lilit; satay lilit; rempah; gula Melaka | `charcoal_grill` 3, 4, 5, 6; `grill` 5, 7 | this cut |
| A | Indonesian / Dutch | kipgehakt in vuurvaste schotel; kipgehakt; minced chicken | `oven_bake` 4 | this cut |
| A | Japanese | 鶏ひき肉; soboro; そぼろ; そぼろ丼; そぼろどん; 鶏ももひき肉; ロール白菜; 巾着煮; ひじき; タネ; chawanmushi; 茶碗蒸し; 絹さや; 生しいたけ; チキンスープ | `oven_bake` 3; `saute` 1, 2, 3, 4, 5; `sous_vide` 4, 5; `steam` 4 | this cut |
| A | Korean | gochujang; gochugaru; dak bulgogi | `stir_fry` 7 | this cut |
| A | Thai | larb; larb gai; laab; laab gai; pad kra pao; pad krapow gai; gai pad krapow; pad gra pow; krapow; holy basil; kai dao | `saute` 6, 7, 8; `stir_fry` 1, 2, 3, 4 | this cut |
| A | Vietnamese | bò lá lốt; Bo La Lot; tương ớt xả | `charcoal_grill` 5 | this cut |
| B | English | ground chicken; ground chicken breast; chicken mince; minced chicken; chicken keema; keema; chicken meat; ground poultry; ground chicken or turkey; minced chicken meat; banana leaf; minced chicken satay; chicken meat with skins and fat; cure #1; prague powder #1; chicken longganisa; wonton; fried wonton; lumpia; lumpiang shanghai; spring rolls; samosa; samosa patti; chebureki; chicken patties; Mediterranean Turkey Burgers; chicken pie; ground chicken kefta kabob; chicken seekh kebab; kebab; chicken seekh kabab; chicken koobideh; chicken kofta on skewers; meatloaf; stuffed bell peppers; stuffed peppers; ground chicken thighs; crumbled; ground chicken leg meat; minced meat; empanadas; kheema; qeema; pav; bhunai; keema matar; donburi; ground chicken chili; ground chicken bolognese; ground chicken sloppy joes; chicken giniling; chicken keema / minced chicken curry; ground white meat chicken; ground chicken (90/10); slow cooker; crockpot; chili; sloppy Joes; taco filling; ragu; chicken thighs; chicken sausage; hog casings; roulade; steamed chicken cake; embutido; steamed chicken dumplings; dumplings; salted fish; ground or diced chicken | `air_fryer` 1, 2, 3, 4, 5, 6, 7, 8, 9, 10; `boil` 4, 5, 7, 8, 9; `braise` 1, 2, 3, 4; `charcoal_grill` 1, 2, 4, 5, 6; `cure` 1, 2, 3, 4, 5, 6, 9; `deep_fry` 1, 2, 3, 4, 5, 6, 7, 8; `grill` 2, 3, 4, 5, 6, 7; `oven_bake` 3, 4, 5; `oven_broil` 1, 2, 3, 4, 5, 6, 7; `oven_roast` 1, 2, 3, 4, 5, 6, 7; `pan_fry` 1, 3, 4, 5, 6, 7; `pan_sear` 1, 3, 4, 5, 6, 7, 8, 9; `pressure_cooker` 1, 2, 3, 4, 5, 6, 7, 8, 9; `saute` 1, 2, 3, 4, 5, 6, 7, 8; `simmer` 1, 2, 3, 4, 5, 6, 7, 8, 9; `slow_cooker` 1, 2, 3, 4, 5, 7, 8; `smoker` 1, 2, 3, 4, 5, 6; `sous_vide` 1, 2, 3; `steam` 1, 2, 3, 5, 6, 7; `stir_fry` 1, 2, 3, 4, 5, 6, 7, 8, 9 | this cut |
| B | French | quenelles de volaille; quenelles de volaille gratinées; quenelle de volaille à la Gaston-Gérard; blanc de poulet; bouillon de volaille; farce; mousseline | `poach` 3, 4, 5, 6 | this cut |
| C | Persian | koobideh | `oven_broil` 3, 4 | this cut |
| C | Turkish | tavuk kıyması; yağlaması; salça; Izgara Tavuk Köftesi | `braise` 8; `grill` 1 | this cut |
| D | Danish | kyllingekofta; Kyllingekofta på spyd med koriander og syltede løg | `oven_broil` 7 | this cut |
| D | Russian | куриный фарш; томиться на слабом огне; мясорубка; куриные бедра; сало; нитритная соль; коллагеновая оболочка; куриное филе; куриная ветчина; фарш; чебуреки; куриного фарша; запеканка; сковороде; фарш куриный; картофельная запеканка; кнели из курицы; кнели; куриный бульон; сливки; яичные белки; Манты с куриным фаршем; чеснок | `braise` 7; `cure` 7, 8; `deep_fry` 8; `oven_bake` 2; `pan_fry` 9; `pan_sear` 10; `poach` 7, 8; `steam` 8 | this cut |
| D | Swedish | kycklingbröst; hönsbuljong; kycklingbuljong; purjolök; kycklingfärs; kycklingfärssås; kycklingfilé eller lårfilé; limpa; långpanna; ugnsfast form; genomstekt; pannan; kycklingbolognese; köttfärssås; krossade tomater; småkoka; sjuda; vitlöksklyftor; låg/hög | `boil` 1, 2, 3; `braise` 5, 6; `oven_roast` 8, 9; `pan_fry` 8; `simmer` 10, 11; `slow_cooker` 6 | this cut |

**Evidence and caveats.** The rows are generated from the `## Verified language names` bullets of the 21 leaves (compiled 2026-12-22): each name is a term printed in a counted record (dish names, cut names, and where a leaf printed them in the same item, ingredient or technique terms such as *garam masala* or 蛋清), and the leaf list gives the record numbers where the bullet cites them. Where a leaf's bullet printed a name without a record number, or printed a name only in search terms or a negative sentence, the row does not cite it. No name was invented. The cut's `name_sv` is `Kycklingfärs` and `name_da` is `Hakket kyllingekød`.

## Method sweep (2026-12-22)

All 24 sibling methods present in the recipe tree were surveyed, one Research agent per method. 21 have a leaf: `air_fryer` (10), `boil` (9), `braise` (8), `charcoal_grill` (6), `cure` (9), `deep_fry` (8), `grill` (7), `oven_bake` (5), `oven_broil` (7), `oven_roast` (9), `pan_fry` (9), `pan_sear` (10), `poach` (8), `pressure_cooker` (9), `saute` (8), `simmer` (11), `slow_cooker` (8), `smoker` (6), `sous_vide` (5), `steam` (8), `stir_fry` (9). Three are honest negatives with no leaf and are not in `methods:`: **`confit`** (only whole-cut confit and rillettes cards exist; no card submerges mince in fat), **`salt_bake`** (only whole-bird and whole-cut salt-baked or salt-crust chicken exists in Chinese, English, Japanese and Swedish searches) and **`whole_roast`** (rotisserie and vertical-spit chicken cards use whole thighs or breast; the ground-meat spit loaves found are lamb or beef, and ground-chicken gyro/shawarma loaves are oven bakes already covered by `oven_roast` and `oven_bake`). See Open gaps.

## What this pass changed (2026-12-22)

- Rebuilt the 3 old-format leaves in the current format with their HEAD `## Styckesprofil` prose kept byte-identical and their 11 unique HEAD records kept: `braise` 4 → 8, `grill` 4 → 7 (one overlap dropped), `pan_fry` 4 → 9 (one HEAD duplicate held in `braise`, 6 added).
- Added 18 new leaves fetched 2026-12-22: `air_fryer` (10), `boil` (9), `charcoal_grill` (6), `cure` (9), `deep_fry` (8), `oven_bake` (5), `oven_broil` (7), `oven_roast` (9), `pan_sear` (10), `poach` (8), `pressure_cooker` (9), `saute` (8), `simmer` (11), `slow_cooker` (8), `smoker` (6), `sous_vide` (5), `steam` (8), `stir_fry` (9).
- Method survey complete: `methods:` 3 → 21 (sorted), `cooking_methods_researched` 0 → 21; `quality_assessed` → 2026-12-22; `culinary_groups: [A, B, C, D]` added; HEAD `name_sv`/`name_da`/`doneness:`/`usda_safe_*`/`recommended_doneness`/rest/carryover unchanged.
- Resolved the HEAD intra-cut duplicate (`natashaskitchen.com/chicken-meatballs/`, old `braise` 1 and old `pan_fry` 2): counted in `braise` only. At assembly, two new-pass duplicates were resolved: `grill` gave the SBS banana-leaf card to `charcoal_grill` (8 → 7), and `oven_bake` had its five uncovered meatloaf records reassigned (3 to `oven_roast`, 2 dropped; 10 → 5); both leaves log it.
- Every leaf states its groups in `culinary_groups` and its numeric evidence in the evidence table; the two numeric leaves (`pan_fry`, `oven_roast`) have one numeric source each and stay below the 3-numeric-source gate, so all 21 leaves keep the gate-not-met heading.
- The cut's evidence table and names index are generated by script from the leaves' evidence tables, count lines and `## Verified language names` bullets (script removed after generation).

## Open gaps

### Improvement priorities

1. **Numeric evidence is thin.** 2 numeric sources in the whole cut (`pan_fry` record 3 and `oven_roast` record 2, both 160 °F pull → 165 °F rested); no leaf reaches the 3-source gate and no `## Temperature consensus` is opened. 44 records print one internal figure, 5 are `sous_vide` bath figures and 118 print no figure.
2. **Flagged figures.** 11 records in 5 leaves print a figure outside the 74–77 °C band: `cure`, `oven_roast`, `pan_fry`, `smoker`, `sous_vide`. `cure` prints 68–72 °C, `smoker` 145–150 °F / 63–66 °C, and `sous_vide` baths sit at 63–68 °C except record 3 (74 °C); all are flagged below the floor.
3. **Group coverage.** A ×66, B ×67, C ×12, D ×24. Group A is absent from `oven_roast`, `smoker`; Group B is absent from `charcoal_grill`, `oven_bake`, `oven_broil`, `saute`; Group C is absent from `air_fryer`, `boil`, `charcoal_grill`, `oven_roast`, `pan_fry`, `poach`, `pressure_cooker`, `saute`, `simmer`, `slow_cooker`, `smoker`, `sous_vide`, `steam`, `stir_fry`; Group D is absent from `air_fryer`, `charcoal_grill`, `grill`, `pressure_cooker`, `saute`, `smoker`, `sous_vide`, `stir_fry`. Single-group leaves: `charcoal_grill` (A6), `saute` (A8), `smoker` (B6).
4. **Thin leaves.** Below 6 records: `oven_bake` (5), `sous_vide` (5). `oven_bake` was reduced at assembly from 10 to 5 records (3 meatloaf cards moved to `oven_roast`, 2 dropped) and `sous_vide` met only the 4-record floor (5) with no meat pull figure anywhere.
5. **Honest negatives — `confit`, `salt_bake`, `whole_roast`.** No leaf for any of the three and none in `methods:`. `confit`: no card submerges ground chicken in fat (only whole-cut confit and rillettes). `salt_bake`: salt-baked chicken is a whole-bird or whole-cut technique in Chinese and English sources. `whole_roast`: no rotisserie or spit ground-chicken roast with 4 qualifying records; the ground-meat spit loaves found are lamb or beef, and ground-chicken gyro loaves are oven bakes.
6. **Boundary with `chicken_burger`.** Patties and balls (burgers, meatballs, köfte, tsukune) are owned by the 17 `chicken_burger-*.md` leaves. HEAD records that shape mince into meatballs or patties (`braise` record 1, `pan_fry` records 1–2) are kept as written. New leaves count only loose mince or non-patty, non-ball forms (skewers, loaves, dumplings, quenelles, sausages, stuffed vegetables).
7. **Searches not completed.** Several leaves log unsearched or rate-limited queries as unproven rather than proven negatives (for example Korean, Chinese-language and Polish queries in some leaves; Swedish/Danish cards are absent from most leaves). Per-leaf examined-and-not-used lists name the rejected cards and URLs.
8. **Old records not re-opened.** The 11 HEAD records in `braise`, `grill` and `pan_fry` were kept as written under the trust rule; their pages were not fetched again this pass.

