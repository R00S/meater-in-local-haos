<!-- KCE:CUT
type: cut
slug: chicken_breast
name: Chicken Breast
name_sv: Kycklingfilé
name_da: Kyllingebryst
category: poultry
meat: chicken
cut_type: Breast
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: safe
methods:
- air_fryer
- boil
- braise
- charcoal_grill
- confit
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
doneness: safe
methods:
- air_fryer
- grill
- oven_bake
- oven_roast
- pan_sear
- sous_vide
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
cooking_methods_researched: 21 # 2026-12-21: all 24 sibling methods present in the recipe tree surveyed (English, with Swedish, Danish, Norwegian, German, French, Japanese, Chinese, Thai, Vietnamese and other searches across the leaves). Leafed (21): air_fryer, boil, braise, charcoal_grill, confit, deep_fry, grill, oven_bake, oven_broil, oven_roast, pan_fry, pan_sear, poach, pressure_cooker, saute, simmer, slow_cooker, smoker, sous_vide, steam, stir_fry. Honest negatives (no leaf): cure, salt_bake, whole_roast.
quality_assessed: 2026-12-21
rest_time_min: 3
rest_time_max: 5
carryover_temp_c: 3
culinary_groups: [A, B, C, D]
-->
# Chicken Breast — Cut Overview

## Cut profile

The cut is the boneless chicken breast — the *pectoralis major* muscles on either side of the breastbone, sold skinless and boneless (Swedish *kycklingfilé*, Danish *kyllingebryst*, German *Hähnchenbrustfilet*, French *filet de poulet*). The muscle has almost no intramuscular fat and almost no collagen, so it is lean white meat with a mild flavour and a narrow margin between done and dry. Typical uncooked weight is 170–280 g per single breast; a thick end and a thin end cook at different speeds, so pounding or butterflying to an even thickness is the common response in the sources.

**Cut form and sibling cuts.** This cut is the boneless breast only. Bone-in breast is the separate cut `chicken_breast_bone_in`; chicken thigh (`chicken_thigh`), leg (`chicken_leg`), wing and the whole bird (`whole_chicken`) are different cuts and are not counted here. Twenty-one methods have a leaf; three sibling methods have **no leaf**: `cure`, `salt_bake` and `whole_roast` (see the Method sweep and Open gaps). They are not in `methods:`. Every record sits inside Culinary Groups A–D (A ×43, B ×96, C ×20, D ×32).

**Relationship to sibling cuts and overlaps.** Three record URLs are shared with other cuts as pre-existing overlaps carried from HEAD: `https://www.indianhealthyrecipes.com/tandoori-chicken-recipe/` (`oven_bake` 4, also `chicken_leg-oven_roast.md`), `https://natashaskitchen.com/air-fryer-chicken-thighs/` (`air_fryer` 2, also `chicken_thigh-air_fryer.md`, a thigh comparator page) and `https://hot-thai-kitchen.com/ultimate-bbq-chicken/` (`grill` 4, also `chicken_thigh-grill.md`). They are kept and declared in the leaves. Inside the cut, `https://www.skinnytaste.com/grilled-chicken-breast/` stands twice: `grill` 1 and `pan_sear` 2 (the same article's grilled cutlet adapted to a skillet); both are kept and declared. No other URL is shared with any other cut or leaf in the recipe tree (checked 2026-12-21). The 23 distinct old URLs carried from HEAD (24 records; one old intra-cut repeat, see below) are all kept; no URL from HEAD was deleted.

**Temperature target and numeric convention.** The cut's single band is `safe` (**74–77 °C, target 74 °C / 165 °F**; `usda_safe_c: 74` / `usda_safe_f: 165`), with a declared rest of 3–5 minutes and 3 °C carryover. For this cut a numeric source states a pull (or core-check) figure and a separate served or rested temperature; a single pull, core or bath figure is a source with a pull/core or bath figure, not a numeric source. Across the cut: **20 numeric records, 75 carry a single pull or core figure, 9 carry a bath figure (all in `sous_vide`), and 87 print no meat temperature** (20 + 75 + 9 + 87 = 191). Four leaves meet the 3-source gate and open `## Temperature consensus`: `air_fryer` (3 numeric), `charcoal_grill` (3), `grill` (3) and `smoker` (4); the other 17 keep `## Temperature evidence — the consensus gate is not met`. The numeric sources mostly rest to the 74 °C / 165 °F target, with two exceptions flagged in their leaves (`grill` record 10 serves at 72 °C; `smoker` record 4 pulls at 75 °C and rises to about 77–78 °C). The figures are not averaged across leaves.

**Probe placement**: insert the probe into the thickest part of the breast from the side, clear of the bone on the bone-in variants that appear as declared boundaries. Pull at or a few degrees below 74 °C and rest 3–5 minutes; the pages that pull early (68–71 °C) rely on carryover to reach 74 °C.

## Styckesprofil

Kycklingfilé är bröstmuskeln (*pectoralis major*) på kycklingen — den stora, vita muskel som ligger på bröstbenet. Den har varken bindväv eller insprängt fett att tala om, vilket är både dess styrka och dess svaghet: filén är mild och mör, men tål knappt någon överkokning. I svensk butik säljs den benfri och skinnfri, oftast i bitar på 170–280 gram, och den tjocka änden blir lätt torr innan den tunna är färdig. Måltemperatur i appen är 74 °C, mätt i den tjockaste delen — ta ut filén där och låt eftervärmen ta det sista. Enligt Livsmedelsverket är det för helt kött ytan som avgör säkerheten, medan innertemperaturen är en smakfråga.

## Summary

Twenty-one leaves record 191 source recipes for the boneless chicken breast across Culinary Groups A, B, C and D. The largest sets are `slow_cooker` (12), `grill`, `oven_bake` and `oven_roast` (11 each), `air_fryer`, `boil`, `braise`, `oven_broil` and `smoker` (10 each), `pan_fry`, `pressure_cooker` and `sous_vide` (9 each), `deep_fry`, `pan_sear`, `poach`, `saute`, `simmer`, `steam` and `stir_fry` (8 each), `confit` (7) and `charcoal_grill` (6). Every leaf meets the 4-record floor. Three methods are documented honest negatives with no leaf: `cure`, `salt_bake` and `whole_roast`. Six old leaves were rebuilt in the current format and 15 leaves are new. The cut holds 20 numeric records, 75 single pull or core figures, 9 bath figures and 87 records with no figure; four leaves open a temperature consensus: the numeric sources rest to the cut's 74 °C / 165 °F target in `air_fryer`, `charcoal_grill` and the two US `grill` records, while `grill` record 10 rests at 72 °C (flagged below the target) and `smoker` record 4 pulls at 75 °C and rises to about 77–78 °C.

## Temperature evidence

| Leaf | Records | Groups | Numeric sources (pull + served) | Other single pull/core figures | Bath figures | No figure | Stated targets |
|---|---|---|---|---|---|---|---|
| Air Fryer | 10 | A2, B5, C1, D2 | 3 | 7 | 0 | 0 | 165 °F / 74 °C at the target; 75 °C inside the band; 70 °C flagged below the band; early pulls 68–71 °C with 74 °C rested; consensus opened |
| Boil | 10 | A4, B3, C1, D2 | 0 | 4 | 0 | 6 | 165 °F / 74 °C and 75 °C; no rest figure printed |
| Braise | 10 | A3, B2, C3, D2 | 0 | 2 | 0 | 8 | 165 °F / 74 °C in one record and a 74 °C article tip; none printed in the rest |
| Charcoal Grill | 6 | A1, B5 | 3 | 3 | 0 | 0 | 165 °F / 74 °C at the target; early pulls rest to 74 °C; consensus opened |
| Confit | 7 | A1, B5, D1 | 0 | 1 | 0 | 6 | 72 °C core (record 6) flagged below the band; fat and oven settings otherwise |
| Deep Fry | 8 | A1, B4, D3 | 1 | 3 | 0 | 4 | 160 °F / 71 °C pull resting to 165 °F / 74 °C; 165 °F direct; about 68 °C (record 7) flagged below the band |
| Grill | 11 | A3, B3, C2, D3 | 3 | 6 | 0 | 2 | 165 °F / 74 °C at the target; early pulls rest to 74 °C; consensus opened |
| Oven Bake | 11 | A2, B6, C1, D2 | 0 | 8 | 0 | 3 | 165 °F / 74 °C; 160–165 °F / 71–74 °C (lower bound flagged); 75 °C; 165–170 °F / 74–77 °C |
| Oven Broil | 10 | B7, C2, D1 | 0 | 9 | 0 | 1 | 165 °F / 74 °C; 165 °F / 73 °C as printed; 62 °C core guide (record 7) flagged below the band |
| Oven Roast | 11 | A2, B6, C1, D2 | 2 | 9 | 0 | 0 | 165 °F / 74 °C and 75 °C direct; 160–162 °F pulls resting to 165 °F / 74 °C; no figure below the band |
| Pan Fry | 9 | A2, B4, D3 | 0 | 4 | 0 | 5 | 165 °F / 74 °C; 70 °C and 72 °C (records 6, 7) flagged below the band |
| Pan Sear | 8 | A2, B4, C1, D1 | 1 | 4 | 0 | 3 | 165 °F / 74 °C; 160–165 °F (lower bound flagged); 162–163 °F pull resting to 165 °F; 72 °C (record 5) flagged below it |
| Poach | 8 | A1, B4, C1, D2 | 0 | 2 | 0 | 6 | 165 °F / 74 °C and a cited 75 °C standard; 155 °F / 68 °C (record 8) flagged below the band |
| Pressure Cooker | 9 | A2, B5, C2 | 2 | 1 | 0 | 6 | 156–157 °F pull resting to 165 °F; 163 °F conditional reading resting to 165 °F; 165 °F direct |
| Saute | 8 | B7, C1 | 0 | 0 | 0 | 8 | none stated |
| Simmer | 8 | A4, B1, C1, D2 | 0 | 1 | 0 | 7 | 165 °F / 74 °C in record 1; others none |
| Slow Cooker | 12 | A2, B6, C1, D3 | 0 | 5 | 0 | 7 | 165 °F / 74 °C in four records; 72 °C (record 8) flagged below the band |
| Smoker | 10 | A1, B7, C2 | 4 | 3 | 0 | 3 | early pulls (about 150–162 °F) rest to 165 °F / 74 °C; consensus opened |
| Sous Vide | 9 | A2, B5, D2 | 0 | 0 | 9 | 0 | baths 60–71 °C, all flagged below the cut's 74 °C `safe` band |
| Steam | 8 | A3, B4, D1 | 1 | 2 | 0 | 5 | 150 °F pull rising 2–3 °F (flagged below the band); 165 °F / 74 °C direct; 72–74 °C core tip (72 °C end flagged) |
| Stir Fry | 8 | A5, B3 | 0 | 1 | 0 | 7 | 75 °C probe check in record 8; others none |

Four leaves meet the 3-numeric-source gate on fetched pages and open `## Temperature consensus`: `air_fryer` (records 5, 6 and 8), `charcoal_grill` (1, 3 and 4), `grill` (5, 6 and 10) and `smoker` (1–4). The numeric sources pull early (about 70–75 °C / 158–167 °F) and rest or carry over: to **165 °F / 74 °C** in `air_fryer` 5, 6, 8, `charcoal_grill` 1, 3, 4, `grill` 5 and 6, and `smoker` 1–3; `grill` 10 serves at **72 °C / 162 °F** (flagged 2 °C below the target); `smoker` 4 pulls at 75 °C / 167 °F and rises to about **77–78 °C / 171–172 °C** (inside the band at the pull, above it after the rise). The other 17 leaves keep `## Temperature evidence — the consensus gate is not met`. Across the cut, 20 records are numeric, 75 carry a single pull or core figure, 9 carry a bath figure, and 87 print no meat temperature (20 + 75 + 9 + 87 = 191). The figures are not averaged across leaves.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Air Fryer | `chicken_breast-air_fryer.md` | 10 records (A2, B5, C1, D2), 3 numeric, 7 pull/core — collection floor met (4 old records carried from HEAD, one a carried thigh comparator declared as the overlap with `chicken_thigh-air_fryer.md`; Groups A, C as declared dish calls), `## Temperature consensus` opened over the 3 numeric sources (2026-12-21) |
| Boil | `chicken_breast-boil.md` | 10 records (A4, B3, C1, D2), 0 numeric, 4 pull/core — collection floor met (Japanese and Korean poaches, Western boiled dinners, Polish and Nigerian dishes), `## Temperature evidence`, no consensus (2026-12-21) |
| Braise | `chicken_breast-braise.md` | 10 records (A3, B2, C3, D2), 0 numeric, 2 pull/core — collection floor met (Japanese, Greek-American, American, Jamaican and Caribbean curries as declared C calls, Polish), `## Temperature evidence`, no consensus (2026-12-21) |
| Charcoal Grill | `chicken_breast-charcoal_grill.md` | 6 records (A1, B5), 3 numeric, 3 pull/core — collection floor met (thin leaf; American barbecue pages plus one Indian tikka dish call; Groups C and D absent and stated in the leaf), `## Temperature consensus` opened over the 3 numeric sources (2026-12-21) |
| Confit | `chicken_breast-confit.md` | 7 records (A1, B5, D1), 0 numeric, 1 pull/core — collection floor met (fat- and oil-based confit in European traditions plus one Japanese dish call; Group C absent and stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Deep Fry | `chicken_breast-deep_fry.md` | 8 records (A1, B4, D3), 1 numeric, 3 pull/core — collection floor met (katsu, schnitzel and Southern fried cutlets; Swedish, Danish, American and Canadian sources), `## Temperature evidence`, no consensus (2026-12-21) |
| Grill | `chicken_breast-grill.md` | 11 records (A3, B3, C2, D3), 3 numeric, 6 pull/core — collection floor met (4 old records carried from HEAD, record 4 the declared overlap with `chicken_thigh-grill.md`; record 1 repeats the Skinnytaste page in `pan_sear` 2, declared), `## Temperature consensus` opened over the 3 numeric sources (2026-12-21) |
| Oven Bake | `chicken_breast-oven_bake.md` | 11 records (A2, B6, C1, D2), 0 numeric, 8 pull/core — collection floor met (3 old records carried from HEAD, record 4 the declared overlap with `chicken_leg-oven_roast.md`), `## Temperature evidence`, no consensus (2026-12-21) |
| Oven Broil | `chicken_breast-oven_broil.md` | 10 records (B7, C2, D1), 0 numeric, 9 pull/core — collection floor met (broiled breasts, jerk and Caribbean dishes as declared C calls; Group A absent and stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Oven Roast | `chicken_breast-oven_roast.md` | 11 records (A2, B6, C1, D2), 2 numeric, 9 pull/core — collection floor met (3 old records carried from HEAD; the old `## Temperature consensus` replaced by `## Temperature evidence`; Styckesprofil inherited degrees changed to “grader”), `## Temperature evidence`, no consensus (2026-12-21) |
| Pan Fry | `chicken_breast-pan_fry.md` | 9 records (A2, B4, D3), 0 numeric, 4 pull/core — collection floor met (katsu, schnitzel and breaded cutlets in US, British, Swedish and Norwegian sources; Group C absent and stated in the leaf; URLs added from the live pages at cut assembly), `## Temperature evidence`, no consensus (2026-12-21) |
| Pan Sear | `chicken_breast-pan_sear.md` | 8 records (A2, B4, C1, D1), 1 numeric, 4 pull/core — collection floor met (3 old records carried from HEAD; record 2 repeats the Skinnytaste grilled page in `grill` 1, declared), `## Temperature evidence`, no consensus (2026-12-21) |
| Poach | `chicken_breast-poach.md` | 8 records (A1, B4, C1, D2), 0 numeric, 2 pull/core — collection floor met (gentle sub-simmer poaches in French, Italian, Swedish, American and South African–Caribbean sources), `## Temperature evidence`, no consensus (2026-12-21) |
| Pressure Cooker | `chicken_breast-pressure_cooker.md` | 9 records (A2, B5, C2), 2 numeric, 1 pull/core — collection floor met (electric and stovetop pressure cookers; Indian, Indonesian, Caribbean and American sources), `## Temperature evidence`, no consensus (2026-12-21) |
| Saute | `chicken_breast-saute.md` | 8 records (B7, C1), 0 numeric, 0 pull/core — collection floor met (no page prints an internal temperature; Groups A and D absent and stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Simmer | `chicken_breast-simmer.md` | 8 records (A4, B1, C1, D2), 0 numeric, 1 pull/core — collection floor met (Thai, Vietnamese, Jamaican, American and Swedish soups and curries), `## Temperature evidence`, no consensus (2026-12-21) |
| Slow Cooker | `chicken_breast-slow_cooker.md` | 12 records (A2, B6, C1, D3), 0 numeric, 5 pull/core — collection floor met (slow-cooker curries, soups and shredded breasts across four groups), `## Temperature evidence`, no consensus (2026-12-21) |
| Smoker | `chicken_breast-smoker.md` | 10 records (A1, B7, C2), 4 numeric, 3 pull/core — collection floor met (3 old records carried from HEAD; American, German, British and South African sources plus Thai-curry and jerk dish calls; Group D absent and stated in the leaf), `## Temperature consensus` opened over the 4 numeric sources (2026-12-21) |
| Sous Vide | `chicken_breast-sous_vide.md` | 9 records (A2, B5, D2), 0 numeric, 9 bath figures — collection floor met (3 old records carried from HEAD; baths 60–71 °C all flagged below the cut's 74 °C `safe` band; record 3 is the bone-in breast carried from HEAD as a declared boundary; Group C absent and stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Steam | `chicken_breast-steam.md` | 8 records (A3, B4, D1), 1 numeric, 2 pull/core — collection floor met (Chinese, Japanese, Taiwanese, British, European, Canadian, German and Norwegian steam methods; Group C absent and stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Stir Fry | `chicken_breast-stir_fry.md` | 8 records (A5, B3), 0 numeric, 1 pull/core — collection floor met (Thai, Chinese, Canadian, British and American stir-fries; Groups C and D absent and stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Reviewer sign-off | Reviewer round 3 signed off 2026-12-21 — cut and 21 leaves conform; 0 blocking items (round 1: withheld with 9 items — cut text fixes (consensus claims for `grill` 10 and `smoker` 4, group-coverage counts A 19 / C 14 / D 16, old-URL count 23 distinct from 24 records, old leaf counts `oven_roast` 5 → 11 and `sous_vide` 3 → 9, old temperature-section wording, evidence-table target cells, language-index rows, Open gaps 3 and 5) — all applied and verified on disk; round 2: withheld with 3 cut text fixes (Group C count, Open gap 2 consensus wording, next-below-gate list) — applied and verified on disk; round 3: 0 items, SIGN-OFF, no round 4. At cut assembly: `pan_fry` URLs were added from the live pages (the leaf write lost its URL list); `oven_roast` inherited °C pair in Styckesprofil changed to “grader”.) |

## Names for this cut in other languages — reference index

An index kept for future passes. Only names printed at record level in the leaves (titles, Tradition lines or their “Verified language names” lines) are listed, except the cut's own catalog labels (`name_sv`, `name_da`).

| Group | Language / region | Name | What the source says it is | Status |
|-------|-------------------|------|----------------------------|--------|
| D | Swedish | *kycklingfilé*, *kycklingschnitzel*, *grillad kycklingfilé*, *confiterat kycklingbröst* | `pan_fry` 6, 8, `grill` 9, `charcoal_grill` 7, `confit` 6, the Swedish records of `oven_roast` and `slow_cooker` | this cut; the cut's `name_sv` is `Kycklingfilé` |
| D | Danish | *kyllingebryst*, *Kyllingebryst i airfryer*, *kyllingschnitzel* (Norwegian spelling in `pan_fry` 7) | `air_fryer` 7, `grill` 11, `pan_fry` 7, the Danish records of `oven_roast` and `air_fryer` | this cut; the cut's `name_da` is `Kyllingebryst` |
| D | Norwegian, Polish | *kyllingschnitzel*; *pierś z kurczaka* | `pan_fry` 7; `boil` 10, `oven_bake` 9–10, `braise` 9–10, `oven_roast` Polish records | this cut |
| B | German | *Hähnchenbrust*, *Geräucherte Hähnchenbrust*, *Hähnchenbrust* cutlet titles, *Hähnchenbrustfilet* | `smoker` 4, 6, `oven_broil` 7, `saute` 4–5, `air_fryer`, `confit`, `deep_fry`, `pressure_cooker`, `steam`, cut profile | this cut |
| B | French, British, American, Canadian | *filet de poulet*; *chicken breast*, *chicken cutlets*, *blanc de poulet* (cut-profile label) | `saute` French records, `air_fryer`, `pan_fry` 1–5, 9, `grill` 1–3 | this cut |
| A | Indian, Thai, Japanese, Chinese, Korean, Indonesian, Filipino | chicken tikka, tandoori chicken breast, *gai yang*, Thai green curry breast, Japanese- and Chinese-language breast titles; Korean and Indonesian dish names | `air_fryer` 4, `oven_bake` 4, `oven_roast` 6–7, `grill` 4–6, `smoker` 8, `stir_fry`, `simmer` | this cut; dish calls declared in the leaves |
| C | Caribbean, Latin American, African | Jamaican jerk chicken breast, Trinidadian, South African and Nigerian dishes | `air_fryer` 9, `grill` 7, `oven_bake` 11, `oven_broil` 9–10, `pan_sear` 6, `poach` 6, `simmer` 2, `smoker` 9–10, `slow_cooker`, `saute` 8 | this cut; dish calls declared in the leaves |

**Evidence and caveats.** The rows are taken from record-level names in the leaves and their “Verified language names” lines; no name was invented. No source states that the German *Hähnchenbrust*, French *filet de poulet* and Swedish *kycklingfilé* are the same cutting line beyond the shared boneless breast.

## Method sweep (2026-12-21)

All 24 sibling methods present in the recipe tree were surveyed, one research agent per leaf. Twenty-one have a leaf: `air_fryer` (10), `boil` (10), `braise` (10), `charcoal_grill` (6), `confit` (7), `deep_fry` (8), `grill` (11), `oven_bake` (11), `oven_broil` (10), `oven_roast` (11), `pan_fry` (9), `pan_sear` (8), `poach` (8), `pressure_cooker` (9), `saute` (8), `simmer` (8), `slow_cooker` (12), `smoker` (10), `sous_vide` (9), `steam` (8) and `stir_fry` (8). Three are honest negatives with no leaf and are not in `methods:`:

- `cure`: curing breast (salt curing, cold smoking or raw cured breast) is a cold preservation step with no cook heat and no probe target; the only raw-delicatessen records found were 2 served records with no usable temperature basis, below the 4-record floor. No chicken cut in the tree has a `cure` leaf. Searches: English, Swedish, Danish.
- `salt_bake`: salt-baked chicken is a whole-bird or bone-in dish (salt crust or salt bed around a whole chicken); only 1 real boneless breast record was found, below the 4-record floor. Searches: English, Swedish, Danish, Chinese.
- `whole_roast`: whole-animal roasting (whole roast chicken, rotisserie whole bird, spatchcocked whole chicken) is the `whole_chicken` cut, not a boneless breast method. Searches: English, Swedish, Danish.

## What this pass changed (2026-12-21)

- Cut: rewritten in the current format — added the Summary, the 21-row temperature evidence table, the 21-row status table with a reviewer row, the language reference index, the Method sweep and this pass summary; rewrote the Cut profile and Open gaps; removed the old 3-row bullet link list, the old “Improvement priorities” and the stale `ledger-state` comment. `## Styckesprofil`, `name_sv: Kycklingfilé`, `name_da: Kyllingebryst`, the `doneness:` block, `usda_safe_c`/`usda_safe_f`, rest and carryover values are unchanged from HEAD.
- All 6 existing leaves rebuilt from the older “Tree position” format to the current format, keeping their own `## Styckesprofil` prose (one inherited °C pair in `oven_roast` changed to “grader”): `air_fryer` 4 → 10, `grill` 4 → 11, `oven_bake` 4 → 11, `oven_roast` 5 → 11, `pan_sear` 4 → 8, `sous_vide` 3 → 9. The old `Temperature summary` sections in `air_fryer`, `grill`, `oven_bake` and `pan_sear` and the old `## Temperature discussion` sections in `oven_roast` and `sous_vide` were replaced by the gate-tested sections.
- 15 new leaves: `boil` 10, `braise` 10, `charcoal_grill` 6, `confit` 7, `deep_fry` 8, `oven_broil` 10, `pan_fry` 9, `poach` 8, `pressure_cooker` 9, `saute` 8, `simmer` 8, `slow_cooker` 12, `smoker` 10, `steam` 8, `stir_fry` 8.
- Old records: all 23 distinct URLs carried from HEAD (24 records; the Skinnytaste grilled page stood in both `grill` and `pan_sear` at HEAD and is still the one intra-cut repeat) were kept; the old URLs were re-opened and corrected to the printed page values where the page differed. Old inserted probe sentences and “Final serving temperature” lines not on the pages were removed.
- `methods:` 6 → 21; `cooking_methods_researched` 6 → 21; `quality_assessed` 2026-04-29 → 2026-12-21; `culinary_groups: [A, B, C, D]` added.
- Records 24 → 191 on 191 record URLs (190 distinct pages; one declared intra-cut repeat: `skinnytaste.com/grilled-chicken-breast` in `grill` 1 and `pan_sear` 2), 3 declared pre-existing cross-cut overlaps carried from HEAD, no other duplicates.
- Every leaf has `culinary_groups`, Tradition lines with a group letter, a temperature evidence section with the consensus-gate wording, a search log with negative searches and the closing conformance marker.

## Open gaps

### Improvement priorities

1. **Three sibling methods have no leaf.** `cure`, `salt_bake` and `whole_roast` are honest negatives below the 4-record floor (see the Method sweep). They are not in `methods:`.
2. **Consensus is reached in 4 of 21 leaves.** `air_fryer`, `charcoal_grill`, `grill` and `smoker` meet the 3-numeric-source gate and open `## Temperature consensus`; the numeric sources rest to 74 °C / 165 °F except `grill` 10 (72 °C, flagged) and `smoker` 4 (75 °C pull rising to about 77–78 °C). The other 17 leaves keep `## Temperature evidence — the consensus gate is not met`. Across the cut: 20 numeric, 75 single pull or core figures, 9 bath figures, 87 with no figure (20 + 75 + 9 + 87 = 191). Closest below the gate: `oven_roast` and `pressure_cooker` (2 each), then `deep_fry`, `pan_sear` and `steam` (1 each).
3. **The 74 °C `safe` band and low-temperature baths disagree in `sous_vide`.** The cut's band is 74–77 °C (target 74 °C), while the nine `sous_vide` baths run 60–71 °C and all sit below the band; they are flagged in the leaf. The pages that pull early (68–71 °C) in `air_fryer`, `charcoal_grill`, `grill`, `smoker`, `oven_roast` and `pressure_cooker` likewise sit below the band at the pull and rely on carryover. Below the band in end-checked or single figures: `air_fryer` 3 (70 °C), `confit` 6 (72 °C core), `deep_fry` 2 (71 °C pull), 7 (68 °C), `oven_bake` 3 (160 °F lower bound), `oven_broil` 7 (62 °C core guide), `pan_fry` 6 and 7 (70 °C, 72 °C), `pan_sear` 1 (160 °F lower bound) and 5 (72 °C), `poach` 8 (155 °F / 68 °C), `slow_cooker` 8 (72 °C), `steam` 1 (150 °F pull) and 7 (72 °C end of tip); `grill` 10 serves at 72 °C after a 70 °C pull. The `doneness:` block is unchanged; changing it would need a cut-level decision.
4. **Group coverage is uneven.** Group A in 19 leaves (43 records), Group B in 21 (96), Group C in 14 (20), Group D in 16 (32). No record sits outside A–D. All four groups: `air_fryer`, `boil`, `braise`, `grill`, `oven_bake`, `oven_roast`, `pan_sear`, `poach`, `simmer`, `slow_cooker`. Missing groups: `oven_broil` lacks A; `pressure_cooker` and `smoker` lack D; `charcoal_grill` and `stir_fry` lack C and D; `confit`, `deep_fry`, `pan_fry`, `sous_vide` and `steam` lack C; `saute` lacks A and D.
5. **Boundary forms.** Declared boundaries in the leaves: carried thigh and bone-in comparators (`air_fryer` 2, `sous_vide` 3); cubed, skewered or strip-cut breast (`air_fryer` 4, 10; `grill` 5, 6; `sous_vide` 8–9); cutlets pounded thin or halved (`pan_fry` 1–9, `pan_sear`, `deep_fry`); shallow-fried cutlets and katsu (`pan_fry`, `deep_fry`); lidded-pot steaming counted against `poach` (`steam` 2, 8); stovetop steamer basket and combi steam oven (`steam` 5–6); multi-method pages counted on their named method (see the leaves, for example the kettle, gas and dual-fuel options in `grill` and `charcoal_grill`); tea-smoked and rooibos-smoked breasts (`smoker` 7, 10); jerk, curry and tandoori dishes counted as declared A or C dish calls in the leaves named there.
6. **Thin or uneven sources.** `charcoal_grill` holds 6 records and `confit` 7, and `saute` prints no internal temperature at all (0 pull/core, 0 numeric); `deep_fry`, `pan_sear`, `poach`, `simmer`, `steam` and `stir_fry` hold 8 each, several with 5–7 records that print no figure. Records with no printed date or publication-as-author, unquantified amounts and card-versus-step inconsistencies are flagged in the leaves' Collection status sections; the leaves state their own limits (for example `air_fryer` 3 read from an archived copy after the live page printed only its header; `deep_fry` low figures flagged; `pan_sear` 5 prints 72 °C and 2 repeats the Skinnytaste page; `pan_sear` 3 prints no numbered steps and no probe figure). `pan_fry` URLs were added from the live pages at cut assembly (the leaf's first write lost its URL list); no record URL was removed.
7. **Overlaps declared.** Pre-existing cross-cut overlaps carried from HEAD: `https://www.indianhealthyrecipes.com/tandoori-chicken-recipe/` (`oven_bake` 4 ↔ `chicken_leg-oven_roast.md`), `https://natashaskitchen.com/air-fryer-chicken-thighs/` (`air_fryer` 2 ↔ `chicken_thigh-air_fryer.md`), `https://hot-thai-kitchen.com/ultimate-bbq-chicken/` (`grill` 4 ↔ `chicken_thigh-grill.md`). Intra-cut repeat: `https://www.skinnytaste.com/grilled-chicken-breast/` in `grill` 1 and `pan_sear` 2 (one article; both kept and declared). No other URL is shared with any other cut or leaf (checked 2026-12-21).
8. **No verified safe-temperature authority fetched in this pass.** The `safe` band (74–77 °C) comes from the cut's data contract (`usda_safe_c: 74`, `usda_safe_f: 165`, `doneness:` block) and from leaf sources that print it. No USDA or Livsmedelsverket page was fetched this pass.
9. **Verification limits.** All 191 records were opened and read on 2026-12-21 by the research agents, except pages that did not render live and were read from an archived copy or carried from HEAD as stated in the leaves (for example `air_fryer` 3 from the archived BBC Good Food copy). `pan_fry` URLs were recovered from the live pages at cut assembly; other limits, negative searches and excluded leads are stated per leaf. The Reviewer opened only the URLs listed in its round report.
