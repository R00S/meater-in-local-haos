<!-- KCE:CUT
type: cut
slug: goose_breast
name: Goose Breast
name_sv: Gåsbröst
name_da: Gåsebryst
category: poultry
meat: goose
cut_type: Goose
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: medium_rare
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
- whole_roast
doneness:
- name: medium_rare
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
  recommended: true
- name: medium
  target_c: 60
  target_f: 140
  min_c: 57
  min_f: 135
  max_c: 63
  max_f: 145
  usda_safe: false
- name: safe
  target_c: 74
  target_f: 165
  min_c: 74
  min_f: 165
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
cooking_methods_researched: 23 # 2026-12-22: 23 counted methods have a leaf; salt_bake surveyed as an honest negative
quality_assessed: 2026-12-22
rest_time_min: 10
rest_time_max: 15
carryover_temp_c: 5
culinary_groups: [A, B, C, D]
-->
# Goose Breast — Cut Overview

## Cut profile

Goose breast is a rich, deeply flavoured dark meat with a substantial fat layer, similar in character to duck breast but larger and more assertively flavoured. Like duck breast, it is often served medium-rare to medium (145–155 °F / 63–68 °C) by many European chefs, though USDA guidelines require 165 °F (74 °C). The oven-roast method for goose breast mirrors duck breast technique: stovetop fat rendering followed by oven finishing. Goose breast dries out at high oven temperatures, so a moderate 350–375 °F oven with careful temperature monitoring is essential.

Target internal temperature: **145–155 °F (63–68 °C)** — medium; pull at 140 °F and rest. USDA safe minimum: 165 °F (74 °C) — pull at 160 °F and rest.

**What this cut holds.** 23 method leaves and **154 records** on **154 distinct URLs**, across four culinary groups (A ×6, B ×119, C ×3, D ×26). The old cut held 2 leaves in `methods:` — `oven_roast` (3 records) and `pan_sear` (2 records) — with `cooking_methods_researched: 0`. Every leaf is now in the current format. All 24 sibling methods present in the recipe tree were surveyed; 23 have a leaf and 1 is an honest negative with no leaf: `salt_bake` (not in `methods:`).

**Relationship to sibling cuts and overlaps.** The sibling goose cuts own the whole goose (`whole_goose`), the goose leg (`goose_leg`) and the goose thigh (`goose_thigh`); this cut counts only the goose breast (the pectoral breast muscle, skin-on or skinless, boneless or bone-in; whole breast, half breast or a declared breast crown). No counted URL in this cut is counted in another leaf or cut: a tree-wide grep in `www/recipes/` (2026-12-22) finds 1 URL that appears only in an examined-and-not-counted list of another leaf, and none of those is counted there. Inside the cut there is no duplicate URL: 154 URLs over 154 records. Parallel-write overlaps were settled inside the cut: the Edible Delmarva grilled-breast page is counted in `charcoal_grill` only, and the Svensk Jakt grilled-breast page is counted in no leaf after the `grill` / `charcoal_grill` parallel write; the Mobile Kochkunst boiled-breast page and the Svensk Jakt boiled cured-breast page are counted in `poach`, and `boil` logs both as yielded.

**Temperature targets and numeric convention.** The three HEAD doneness bands are unchanged: `medium_rare` (**52–57 °C, target 54 °C / 130 °F**), `medium` (**57–63 °C, target 60 °C / 140 °F**) and `safe` (**74–77 °C, target 74 °C / 165 °F**). Any printed meat or bath figure below 52 °C or above 77 °C is flagged; a figure in 63–74 °C sits between the `medium` and `safe` bands and is not flagged; a figure in 52–57 °C is inside `medium_rare`, in 57–63 °C inside `medium`, in 74–77 °C inside `safe`. A **numeric source** prints a pull or core figure **and** a separate served or rested figure; a single internal figure is counted as **pull/core**; a water-bath figure as **bath**; none as **no figure**. Seven records are numeric sources (`charcoal_grill` 1, `grill` 5 and 7, `oven_roast` 3, `pan_sear` 1, `smoker` 8 and `whole_roast` 1), 31 print one pull/core figure, 8 a bath figure (all in `sous_vide`) and 108 print no figure. No leaf reaches the 3-source gate; all 23 leaves keep `## Temperature evidence — the consensus gate is not met`. 13 records in 7 leaves are flagged.

**Probe placement across the leaves.** The records name the thickest part of the breast clear of the bone, or the centre of the fillet; where a record names no spot, its leaf says so. Read every figure against the three bands `medium_rare` (52–57 °C), `medium` (57–63 °C) and `safe` (74–77 °C): the flagged figures are early pulls and baths below 52 °C (for example `sous_vide` record 2's 46.1 °C bath and the 125 °F / 51.7 °C pulls in `oven_roast` 6 and `smoker` 3, 0.3 °C under the floor) and well-done figures above 77 °C (`oven_roast` 4's 85–90 °C, `smoker` 7's 180–190 °F and the 80 °C tops in `air_fryer` 3, `oven_bake` 1 and 6, `pan_sear` 1, `smoker` 5 and `sous_vide` 5).

## Styckesprofil

Gåsbröst är fetare och kraftigare i smaken än ankbröst, med ett tjockt fettlager under skinnet och mörkt kött. Det tillagas som ankbröstet: skinnsidan ner i kall panna så att fettet smälter ut, sedan måttlig ugnsvärme tills köttet precis når målet — hög ugnstemperatur torkar ut gåsbröstet. Måltemperatur i appen är 54 °C till 60 °C beroende på hur rosa du vill ha det, med eftervärmen inräknad. Skär tunna skivor tvärs fibrerna. Enligt Livsmedelsverket är det för helt kött ytan som avgör säkerheten; innertemperaturen är en smakfråga.

## Summary

Goose breast is cooked in **23 distinct methods** across four culinary groups in **154 records** (23 leaves: Air Fryer 6, Boil 5, Braise 7, Charcoal Grill 7, Confit 8, Cure 8, Deep Fry 5, Grill 7, Oven Bake 7, Oven Broil 4, Oven Roast 8, Pan Fry 7, Pan Sear 7, Poach 5, Pressure Cooker 6, Saute 8, Simmer 6, Slow Cooker 7, Smoker 8, Sous Vide 8, Steam 4, Stir Fry 8, Whole Roast 8). Groups: A ×6, B ×119, C ×3, D ×26. Every record was fetched and read on 2026-12-22 apart from the 5 old records carried from HEAD (`oven_roast` records 1–3 and `pan_sear` records 1–2), which are kept verbatim under the trust rule with one `**Tradition**` line added to each; the 5 new `oven_roast` records (4–8), the 5 new `pan_sear` records (3–7) and all records in the other 21 leaves (139) were fetched and read on 2026-12-22.

The goose breast is a dense, dark breast muscle under a thick subcutaneous fat cap, eaten medium-rare to medium in most of these records and cooked through in only a few, so the 23 methods run from fast high-heat roasts, grills, air-fryer and pan cooks to slow oven, liquid, steam, smoker, pressure-cooker and slow-cooker cooks, plus cure, confit and broiler leaves. The 154 records print 7 numeric sources (`charcoal_grill` 1, `grill` 5 and 7, `oven_roast` 3, `pan_sear` 1, `smoker` 8, `whole_roast` 1), 31 single pull/core figures, 8 bath figures (all `sous_vide`) and 108 records with no figure. Figures below 52 °C or above 77 °C are flagged in 7 leaves (13 records). No leaf reaches the 3-source numeric gate; all 23 keep `## Temperature evidence — the consensus gate is not met`. One method is an honest negative with no leaf: `salt_bake`.

## Temperature evidence

| Leaf | Records | Groups | Numeric sources (pull + served) | Other single pull/core figures | Bath figures | No figure | Flagged records |
|---|---|---|---|---|---|---|---|
| Air Fryer | 6 | B6 | 0 | 3 | 0 | 3 | 3 |
| Boil | 5 | B4, D1 | 0 | 0 | 0 | 5 | — |
| Braise | 7 | B4, D3 | 0 | 0 | 0 | 7 | — |
| Charcoal Grill | 7 | B5, D2 | 1 | 3 | 0 | 3 | 1 |
| Confit | 8 | B4, D4 | 0 | 1 | 0 | 7 | — |
| Cure | 8 | B7, D1 | 0 | 0 | 0 | 8 | — |
| Deep Fry | 5 | B5 | 0 | 0 | 0 | 5 | — |
| Grill | 7 | B7 | 2 | 4 | 0 | 1 | — |
| Oven Bake | 7 | B3, C1, D3 | 0 | 2 | 0 | 5 | 1, 6 |
| Oven Broil | 4 | B4 | 0 | 0 | 0 | 4 | — |
| Oven Roast | 8 | A1, B5, D2 | 1 | 4 | 0 | 3 | 4, 6, 8 |
| Pan Fry | 7 | A1, B6 | 0 | 1 | 0 | 6 | — |
| Pan Sear | 7 | A1, B5, D1 | 1 | 2 | 0 | 4 | 1 |
| Poach | 5 | A1, B2, D2 | 0 | 1 | 0 | 4 | — |
| Pressure Cooker | 6 | B6 | 0 | 0 | 0 | 6 | — |
| Saute | 8 | B8 | 0 | 0 | 0 | 8 | — |
| Simmer | 6 | B3, D3 | 0 | 0 | 0 | 6 | — |
| Slow Cooker | 7 | B7 | 0 | 0 | 0 | 7 | — |
| Smoker | 8 | A1, B6, C1 | 1 | 6 | 0 | 1 | 3, 5, 7 |
| Sous Vide | 8 | B5, C1, D2 | 0 | 0 | 8 | 0 | 2, 5 |
| Steam | 4 | B4 | 0 | 0 | 0 | 4 | — |
| Stir Fry | 8 | A1, B7 | 0 | 0 | 0 | 8 | — |
| Whole Roast | 8 | B6, D2 | 1 | 4 | 0 | 3 | — |

**Totals.** 154 records on 154 distinct URLs; 7 numeric sources, 31 single pull/core figures, 8 bath figures, 108 records with no figure (7 + 31 + 8 + 108 = 154; each record counted once). No leaf opens `## Temperature consensus`: the most numeric sources in any leaf is two (`grill`), so all 23 keep `## Temperature evidence — the consensus gate is not met`. 13 records in 7 leaves print a meat or bath figure below 52 °C or above 77 °C and are flagged: `air_fryer` 3; `charcoal_grill` 1; `oven_bake` 1, 6; `oven_roast` 4, 6, 8; `pan_sear` 1; `smoker` 3, 5, 7; `sous_vide` 2, 5. **What the figures say.** The seven numeric sources are split between the cut's `medium_rare` / `medium` preference and its `safe` band: `grill` record 5 pulls at 58–60 °C and rests to 60–63 °C (inside `medium`); `grill` record 7 pulls at 60 °C and rests to about 62–63 °C (inside `medium`); `whole_roast` record 1 pulls at 58 °C / 146 °F off the spit and rests to 60–62 °C / 140–144 °F (inside `medium`); `smoker` record 8 pulls at 135 °F / 57.2 °C and rests to 140–145 °F / 60–62.8 °C (inside `medium`); `oven_roast` record 3 (HEAD record 3) prints 54 °C / 130 °F rare and 60 °C / 140 °F medium and serves 54–68 °C / 130–155 °F as chosen; `charcoal_grill` record 1 pulls at 120–125 °F / 49–52 °C (flagged below 52 °C) and rests to about 130 °F / 54 °C (inside `medium_rare`); `pan_sear` record 1 (HEAD record 1) prints 80 °C / 176 °F for both pull and serving (flagged 3 °C above the 77 °C top). The single pull/core figures cluster in the 55–68 °C `medium_rare` and `medium` range and at 74–77 °C in the `safe` band, with flagged outliers on both sides: below 52 °C, `oven_roast` records 6 (51.7 °C) and 8 (50 °C), `smoker` record 3's 125 °F low end (51.7 °C) and `sous_vide` record 2's 46.1 °C bath; above 77 °C, `air_fryer` record 3's 80 °C option, `oven_bake` records 1 (75–80 °C) and 6 (about 80 °C), `oven_roast` record 4 (85–90 °C), `pan_sear` record 1 (80 °C), `smoker` records 5 (80 °C option) and 7 (180–190 °F), and `sous_vide` record 5's 80 °C bath. The figures are not averaged.

## Research files by cooking method

| Method | Leaf file | Status |
|---|---|---|
| Air Fryer | `goose_breast-air_fryer.md` | 6 records (B6), 0 numeric, 3 pull/core, 0 bath, 3 none, 1 flagged — 4-record floor met; Groups A, C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Boil | `goose_breast-boil.md` | 5 records (B4, D1), 0 numeric, 0 pull/core, 0 bath, 5 none, no flagged record — 4-record floor met; Groups A, C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Braise | `goose_breast-braise.md` | 7 records (B4, D3), 0 numeric, 0 pull/core, 0 bath, 7 none, no flagged record — 4-record floor met; Groups A, C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Charcoal Grill | `goose_breast-charcoal_grill.md` | 7 records (B5, D2), 1 numeric, 3 pull/core, 0 bath, 3 none, 1 flagged — 4-record floor met; Groups A, C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Confit | `goose_breast-confit.md` | 8 records (B4, D4), 0 numeric, 1 pull/core, 0 bath, 7 none, no flagged record — 4-record floor met; Groups A, C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Cure | `goose_breast-cure.md` | 8 records (B7, D1), 0 numeric, 0 pull/core, 0 bath, 8 none, no flagged record — 4-record floor met; Groups A, C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Deep Fry | `goose_breast-deep_fry.md` | 5 records (B5), 0 numeric, 0 pull/core, 0 bath, 5 none, no flagged record — 4-record floor met; Groups A, C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Grill | `goose_breast-grill.md` | 7 records (B7), 2 numeric, 4 pull/core, 0 bath, 1 none, no flagged record — 4-record floor met; Groups A, C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Oven Bake | `goose_breast-oven_bake.md` | 7 records (B3, C1, D3), 0 numeric, 2 pull/core, 0 bath, 5 none, 2 flagged — 4-record floor met; Group A absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Oven Broil | `goose_breast-oven_broil.md` | 4 records (B4), 0 numeric, 0 pull/core, 0 bath, 4 none, no flagged record — 4-record floor met; Groups A, C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Oven Roast | `goose_breast-oven_roast.md` | 8 records (A1, B5, D2), 1 numeric, 4 pull/core, 0 bath, 3 none, 3 flagged — 4-record floor met; Group C absent; rebuilt old leaf (3 old kept verbatim with one Tradition line each, 5 added); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Pan Fry | `goose_breast-pan_fry.md` | 7 records (A1, B6), 0 numeric, 1 pull/core, 0 bath, 6 none, no flagged record — 4-record floor met; Groups C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Pan Sear | `goose_breast-pan_sear.md` | 7 records (A1, B5, D1), 1 numeric, 2 pull/core, 0 bath, 4 none, 1 flagged — 4-record floor met; Group C absent; rebuilt old leaf (2 old kept verbatim with one Tradition line each, 5 added); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Poach | `goose_breast-poach.md` | 5 records (A1, B2, D2), 0 numeric, 1 pull/core, 0 bath, 4 none, no flagged record — 4-record floor met; Group C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Pressure Cooker | `goose_breast-pressure_cooker.md` | 6 records (B6), 0 numeric, 0 pull/core, 0 bath, 6 none, no flagged record — 4-record floor met; Groups A, C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Saute | `goose_breast-saute.md` | 8 records (B8), 0 numeric, 0 pull/core, 0 bath, 8 none, no flagged record — 4-record floor met; Groups A, C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Simmer | `goose_breast-simmer.md` | 6 records (B3, D3), 0 numeric, 0 pull/core, 0 bath, 6 none, no flagged record — 4-record floor met; Groups A, C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Slow Cooker | `goose_breast-slow_cooker.md` | 7 records (B7), 0 numeric, 0 pull/core, 0 bath, 7 none, no flagged record — 4-record floor met; Groups A, C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Smoker | `goose_breast-smoker.md` | 8 records (A1, B6, C1), 1 numeric, 6 pull/core, 0 bath, 1 none, 3 flagged — 4-record floor met; Group D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Sous Vide | `goose_breast-sous_vide.md` | 8 records (B5, C1, D2), 0 numeric, 0 pull/core, 8 bath, 0 none, 2 flagged — 4-record floor met; Group A absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Steam | `goose_breast-steam.md` | 4 records (B4), 0 numeric, 0 pull/core, 0 bath, 4 none, no flagged record — 4-record floor met; Groups A, C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Stir Fry | `goose_breast-stir_fry.md` | 8 records (A1, B7), 0 numeric, 0 pull/core, 0 bath, 8 none, no flagged record — 4-record floor met; Groups C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Whole Roast | `goose_breast-whole_roast.md` | 8 records (B6, D2), 1 numeric, 4 pull/core, 0 bath, 3 none, no flagged record — 4-record floor met; Groups A, C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Salt Bake | — (no leaf) | Honest negative: fewer than 4 credible records — one borderline candidate (Anna Prokhorova, Delikateska.ru, goose breast laid on a coarse-salt bed, not buried or wrapped); salt-crust pages found were for duck breast, chicken or whole birds, and Hakka 盐焗 uses a whole chicken (2026-12-22) |
| Reviewer sign-off | — | Signed off 2026-12-22, Reviewer round 2 — cut and 23 leaves conform, 0 items (round 1: WITHHELD with 3 items — names-index fragment names from comma-containing italic names in `oven_broil` 2–4, dropped `panang` in `deep_fry`, dropped `中心达75°C` and the `poach` 4 English names; all fixed before round 2) |

## Names for this cut in other languages — reference index

| Group | Language / region | Name | Leaf and records | Status |
|-------|-------------------|------|------------------|--------|
| A | Chinese | 八分熟; 洋蔥; 炒鵝胸; 烏醋; 米酒; 紅辣椒; 花椒粒; 薑片; 青椒; 鵝胸; 鹽; 黑胡椒 | `stir_fry` 4 | this cut |
| A | Chinese (Simplified) | 南姜卤水鹅胸; 卤水; 炆汁; 细火盖煮; 连皮去骨鹅胸; 中心达75°C | `poach` 4 | this cut |
| A | Chinese (Traditional) | 沙拉油; 海鹽; 熟成鵝皮; 熟成鵝胸; 香煎蜜桃蘋果鵝胸; 香煎鵝胸; 鵝皮; 鵝胸; 鵝胸排; 黑胡椒 | `pan_fry` 6; `pan_sear` 2 | this cut |
| A | Japanese | ガチョウの広東風ロースト; ガチョウ胸肉; 広東風 | `oven_roast` 7 | this cut |
| B | Dutch | ganzenborst; ganzenborsten; vlees | `air_fryer` 4 | this cut |
| B | English | "medium well"; "well done"; air fryer; airfryer; blue goose; boneless goose breasts, skin on; boneless skinless goose breast; braised goose breast; breast meat from 2 geese, skinned; breast of goose; broiler; broiling; buttermilk fried goose; corned goose; corned goose breast; crockpot; crown of goose; cubed goose breast; curing salt; cutlets; deep fryer; finger steaks; five-spice powder; fork tender; goose bites; goose breast; goose breast fillet; goose breast fillets; goose breast, skinned and boned; goose breasts; goose cracklings; goose crown; goose fajitas; goose fingers; goose ham; goose prosciutto; goose soup; goose tenders; goose tidbits; grilled goose breast; hoisin sauce; hot grill; magret; medium grill; medium-rare; medium-rare to medium; natural release; oca; oven bag; pan seared goose breast; pan-roasted goose breasts; panang; parmesan; pho; pickling spice; pink curing salt #1; pulled; roasting tube; sandwich; sauce thickener; schnitzel; sliders; slow cooker; smoked goose; smoked goose breast; snow goose; snow goose breast; snow goose breasts; snow goose fajitas; specklebelly goose breasts; spätzle; stir fry; stir-fry; tempura; velveting; whole double goose breast; whole goose breasts; wild goose breast; wild goose breasts; Canada goose breast; Canada goose breasts; Chiu Chow marinated goose; Delta-style; Galangal soy-braised goose breast; Ganso Barbacoa; General Tso's; Holstein; Instant Pot; Jewish ham; Nordic goose soup; Pressure Cook; Pressure Cook High; tea-smoked Canada goose; Tender Quick; Wiener schnitzel | `air_fryer` 1, 2, 3, 4, 5, 6; `boil` 3, 4, 5; `braise` 1, 2, 3, 4, 5, 6, 7; `charcoal_grill` 1, 2, 3, 4, 8; `cure` 3, 4, 5, 6, 7; `deep_fry` 1, 2, 3, 4, 5; `grill` 1, 2, 3; `oven_bake` 1, 2, 3, 4, 5, 6, 7; `oven_broil` 1, 2, 3, 4; `oven_roast` 1, 2, 3, 6, 8; `pan_fry` 1, 2, 3, 4, 5, 7; `pan_sear` 3, 4, 5, 6, 7; `poach` 4; `pressure_cooker` 1, 2, 3, 4, 6; `saute` 1, 3, 4, 5, 6, 7, 8; `simmer` 6; `slow_cooker` 1, 2, 3, 4, 5, 6, 7; `smoker` 1, 2, 3, 4, 6, 7, 8; `sous_vide` 1, 2, 3, 4, 6; `stir_fry` 1, 2, 3, 4, 5, 6, 7, 8; `whole_roast` 2, 3, 4, 5, 6, 8 | this cut |
| B | French | aiguille à brider; bouillon de foin; bréchet; confit d'oie; filet d'oie; lardons; magret d'oie; poitrines d'oie; quartiers de confit; à petits bouillons | `confit` 1, 2; `poach` 2; `saute` 3 | this cut |
| B | German | durch; medium; ruhen; schmoren; ausgelöste Gänsebrüste ohne Karkasse; Beifuß; Brunnenkresse; Bräter; Butterrüben; Butterschmalz; Confierte Gänsebrust; Dampfgarer; Drehspieß; festliche Gänsebrust; Ganslbrust; Ganslsuppe; Garflüssigkeit; Gegrillte Gänsebrust mit Wacholder und Pfeffer; Gekochte Gänsebrust; Geschmorte Gänsebrust; Gewürzfond; Glut; Gänsebrust; Gänsebrust am Knochen; Gänsebrust aus dem Ofen; Gänsebrust aus der Pfanne; Gänsebrust confiert; Gänsebrust im Bratschlauch; Gänsebrust mit Haut; Gänsebrust mit Knochen; Gänsebrust Rezept; Gänsebrust sous-vide; Gänsebrust vom Grill; Gänsebrustfilet ohne Knochen; Gänsebrustfilets; Gänsebrustkrone; Gänsebrustschinken; Gänsebrüste; Gänsefett; Gänsefleisch; Gänseschmalz; Gänsesuppe; indirekte Hitze; Kalträuchern; Kerntemperatur; Kohle; Lebkuchengewürz; Majoran; Meerrettichsoße; Ober-/Unterhitze; pochierte Gänsebrust; Pökeln; rosa vom Grill; Rote Bete; Römertopf; Schlagobers; Schnellkochtopf; Schnitzel; Spickgans; Sud; Suppengemüse; Suppengrün; Teltower Rübchen; unter dem Siedepunkt ziehen lassen; unter Druck kochen; Varoma; Wiener Schnitzel | `air_fryer` 1, 2, 3; `boil` 1; `braise` 1, 2, 3; `charcoal_grill` 5; `confit` 3, 4; `cure` 1, 2; `grill` 4, 5, 6; `oven_bake` 1, 2, 3; `oven_roast` 4; `pan_fry` 1, 3; `pan_sear` 6; `poach` 1; `pressure_cooker` 5; `simmer` 1, 2; `smoker` 4, 5; `sous_vide` 5; `steam` 1, 2, 3, 4; `whole_roast` 1 | this cut |
| B | Italian | oca; prosciutto | `cure` 3 | this cut |
| C | Hebrew | חזה אווז; חזה אווז סו-ויד; סו-ויד | `sous_vide` 8 | this cut |
| C | Turkish | fırında kaz göğsü; kaz göğsü; üzeri kapalı | `oven_bake` 7 | this cut |
| D | Czech | bejlík; dušená; husí prsa; motýlek | `braise` 6 | this cut |
| D | Danish | braiseret gåsebryst; confit af gås/and; gås; gåsebryst; gåsebryster; kernetemperatur; røgflis; svinefedt; Gås i øl | `braise` 4; `charcoal_grill` 7; `confit` 8 | this cut |
| D | Hungarian | bors; fokhagymapor; kakukkfű; liba; libamell; libamell konfit; libamellek; libamellleves; libazsír; lúdgége tészta; só | `air_fryer` 5, 6; `confit` 6; `simmer` 4 | this cut |
| D | Polish | duszenie; gęś; gęś confit; gęś z grilla; kasza jęczmienna; odpocząć; parzona w rosole; peklowana pierś gęsi; piersi gęsi ze skórą; pierś gęsi; pierś gęsi duszona w cydrze; pierś z gęsi; pierś z gęsi z kością; pod przykryciem; podwójna pierś z gęsi; rękaw do pieczenia; solanka; temperatura wewnętrzna; tłuszcz gęsi; zupa krupnik na gęsinie | `braise` 5; `confit` 7; `grill` 7; `oven_bake` 4; `poach` 5; `simmer` 3; `whole_roast` 7, 8 | this cut |
| D | Russian | бульон; вяленая гусиная грудка; грудка гусиная; грудка гуся; гусиная грудка; гусиное сало; гусиный суп; гусь; гусятница; рукав для запекания; угли; фаршированная гусиная грудка; филе гусиной грудки; Гусиная грудка на углях | `boil` 2; `charcoal_grill` 7; `cure` 8; `oven_bake` 5; `pan_sear` 1; `simmer` 5 | this cut |
| D | Swedish | confiterat gåsbröst; gåsbröst; gåsbröst med skinn; gåsfett; innertemperatur; innertemperaturen; låt sjuda; rimmad gås; sjuda; stekpåse; Gås i sousvide | `confit` 5; `oven_bake` 6; `oven_roast` 5; `poach` 3; `sous_vide` 7 | this cut |

**Evidence and caveats.** The rows are generated from the `## Verified language names` bullets of the 23 leaves (compiled 2026-12-22): each name is a term printed in a counted record and the leaf list gives the record numbers cited in that bullet. Where a bullet prints one shared citation after several names (for example a trailing "records 1–3"), all those names carry that citation; where a pair of quoted English terms or a slash pair shares one citation, each term is listed on its own. The Group column gives the culinary group the language belongs to (as in the model cut). Where a bullet printed a name without any record citation, or printed a name only in a negative sentence or a note that it is not this cut, the row does not cite it. Loanwords listed in a leaf's "Loanwords printed in English text" bullet (for example `vindaloo`, `carne asada`) are not indexed; English dish names from a leaf's "English dish names" bullet are indexed under English. No name was invented. The cut's `name_sv` is `Gåsbröst` and `name_da` is `Gåsebryst`.

## Method sweep (2026-12-22)

All 24 sibling methods present in the recipe tree were surveyed, one Research agent per method. 23 have a leaf: `air_fryer` (6), `boil` (5), `braise` (7), `charcoal_grill` (7), `confit` (8), `cure` (8), `deep_fry` (5), `grill` (7), `oven_bake` (7), `oven_broil` (4), `oven_roast` (8), `pan_fry` (7), `pan_sear` (7), `poach` (5), `pressure_cooker` (6), `saute` (8), `simmer` (6), `slow_cooker` (7), `smoker` (8), `sous_vide` (8), `steam` (4), `stir_fry` (8), `whole_roast` (8). One is an honest negative with no leaf and is not in `methods:`:
- **`salt_bake`** — searches in 13 languages (EN, DE, FR, IT, ES, HU, RU, ZH, JA, DA, SV, NO, PL) on 2026-12-22 found fewer than 4 credible salt-crust, salt-dough or salt-bed baked goose-breast records. The only candidate (Anna Prokhorova, Delikateska.ru "Гусь с малиновым соусом": goose breast laid on a coarse-salt bed, not buried or wrapped, 180 °C 30 min then 160 °C 2 h) is one borderline record below the 4-record floor. Salt-crust pages found were for duck breast (Paula Wolfert, greatchefs.com, myparisiankitchen, leguerandais), chicken (Chinese 盐焗鸡 uses a whole chicken) or whole birds, which belong to sibling cuts. No leaf.

## What this pass changed (2026-12-22)

- Rebuilt the old-format `oven_roast` leaf: 3 HEAD records kept verbatim under the trust rule (one `**Tradition**` line added under each `**Inspired by**` line), the HEAD `## Styckesprofil` body kept byte-identical, 5 new records added (3 → 8 records on 8 distinct URLs; Groups A ×1, B ×5, D ×2). Its 1 numeric source is HEAD record 3; records 4, 6 and 8 are flagged.
- Rebuilt the old-format `pan_sear` leaf: 2 HEAD records kept verbatim under the trust rule (one `**Tradition**` line added under each `**Inspired by**` line), the HEAD `## Styckesprofil` body kept byte-identical, 5 new records added (2 → 7 records on 7 distinct URLs; Groups A ×1, B ×5, D ×1). Its 1 numeric source is HEAD record 1 (flagged, 80 °C).
- Added 21 new leaves fetched 2026-12-22: `air_fryer` (6), `boil` (5), `braise` (7), `charcoal_grill` (7), `confit` (8), `cure` (8), `deep_fry` (5), `grill` (7), `oven_bake` (7), `oven_broil` (4), `pan_fry` (7), `poach` (5), `pressure_cooker` (6), `saute` (8), `simmer` (6), `slow_cooker` (7), `smoker` (8), `sous_vide` (8), `steam` (4), `stir_fry` (8), `whole_roast` (8).
- Method survey complete: `methods:` 2 → 23 (sorted), `cooking_methods_researched` 0 → 23; `quality_assessed` → 2026-12-22; `culinary_groups: [A, B, C, D]` added; HEAD `name_sv`/`name_da`/`doneness:`/`usda_safe_*`/`recommended_doneness`/rest 10–15/carryover 5, the HEAD `## Cut profile` paragraphs and the HEAD `## Styckesprofil` are unchanged. The manifest version is not touched.
- One honest negative with no leaf: `salt_bake` (not in `methods:`).
- Parallel-write overlaps resolved: the Edible Delmarva grilled-breast page is counted in `charcoal_grill` only and the Svensk Jakt grilled-breast page in no leaf; the Mobile Kochkunst boiled page and the Svensk Jakt boiled cured-breast page are counted in `poach`, with `boil` logging both as yielded.
- The cut's evidence table, Research-files table and names index are generated by script from the leaves' evidence tables, count lines and `## Verified language names` bullets (script removed after generation).

## Open gaps

### Improvement priorities

1. **Numeric evidence is thin.** 7 numeric sources in the whole cut, none in a leaf with 3 or more: `charcoal_grill` 1, `grill` 5 and 7, `oven_roast` 3, `pan_sear` 1, `smoker` 8 and `whole_roast` 1. All 23 leaves keep `## Temperature evidence — the consensus gate is not met`, and 16 leaves have no numeric source at all. 31 records print one pull/core figure, 8 a bath figure (all `sous_vide`) and 108 print no figure.
2. **Flagged figures.** 13 records in 7 leaves print a meat or bath figure below 52 °C or above 77 °C: `air_fryer` 3; `charcoal_grill` 1; `oven_bake` 1, 6; `oven_roast` 4, 6, 8; `pan_sear` 1; `smoker` 3, 5, 7; `sous_vide` 2, 5. Below 52 °C: `charcoal_grill` 1 (120–125 °F pull), `oven_roast` 6 (125 °F / 51.7 °C) and 8 (125 °F / 50 °C), `smoker` 3 (125 °F low end) and `sous_vide` 2 (115 °F / 46.1 °C bath). Above 77 °C: `air_fryer` 3 (80 °C option), `oven_bake` 1 (75–80 °C) and 6 (about 80 °C), `oven_roast` 4 (85–90 °C), `pan_sear` 1 (80 °C pull and serving), `smoker` 5 (80 °C option) and 7 (180–190 °F), and `sous_vide` 5 (80 °C bath). Figures in 63–74 °C sit between the `medium` and `safe` bands and are not flagged.
3. **Group coverage.** A ×6, B ×119, C ×3, D ×26. Group A is absent from `air_fryer`, `boil`, `braise`, `charcoal_grill`, `confit`, `cure`, `deep_fry`, `grill`, `oven_bake`, `oven_broil`, `pressure_cooker`, `saute`, `simmer`, `slow_cooker`, `sous_vide`, `steam`, `whole_roast`; Group C is absent from `air_fryer`, `boil`, `braise`, `charcoal_grill`, `confit`, `cure`, `deep_fry`, `grill`, `oven_broil`, `oven_roast`, `pan_fry`, `pan_sear`, `poach`, `pressure_cooker`, `saute`, `simmer`, `slow_cooker`, `steam`, `stir_fry`, `whole_roast`; Group D is absent from `air_fryer`, `deep_fry`, `grill`, `oven_broil`, `pan_fry`, `pressure_cooker`, `saute`, `slow_cooker`, `smoker`, `steam`, `stir_fry`. Single-group leaves: `air_fryer` (B), `deep_fry` (B), `grill` (B), `oven_broil` (B), `pressure_cooker` (B), `saute` (B), `slow_cooker` (B), `steam` (B). Absences are unproven, not proven negative.
4. **Thin leaves.** `oven_broil` (4), `steam` (4), `boil` (5), `deep_fry` (5), `poach` (5), `air_fryer` (6), `pressure_cooker` (6), `simmer` (6) sit at or below 6 records, at or near the 4-record floor; `oven_broil` and `steam` met only the floor.
5. **Honest negative.** `salt_bake` has no leaf and is not in `methods:`. Retry leads: the Delikateska.ru salt-bed page is one borderline record; printed regional cookbooks (Gascony/Béarn for magret d'oie en croûte de sel; German or Hungarian festive-goose magazines) may hold further records if a future pass can read them.
6. **Boundary with sibling cuts and inside the cut.** The whole goose belongs to `whole_goose`, the goose leg to `goose_leg` and the goose thigh to `goose_thigh`; this cut counts only the goose breast (pectoral muscle, skin-on or skinless, boneless or bone-in; whole/half breast or breast crown). Thin internal boundaries, all declared in the leaves: `oven_roast` vs `oven_bake` (uncovered vs covered/lidded/bagged) vs `oven_broil` (broiler-only) vs `whole_roast` (declared crown or double breast on the bone); `pan_sear` vs `pan_fry` vs `saute` vs `stir_fry`; `grill` vs `charcoal_grill` vs `smoker`; `braise` vs `poach` vs `simmer` vs `boil` vs `steam`; `cure` vs `smoker` for cold-smoked cured breasts; `confit` vs `sous_vide`. Several leaves count brand or editorial pages without a named human byline (declared in each record) and some print seasonings without amounts, as the page does.
7. **Old records not re-opened.** The 5 HEAD records (`oven_roast` records 1–3 and `pan_sear` records 1–2) were kept verbatim under the trust rule and their pages were not fetched again; one `**Tradition**` line was added to each. These five records predate `**Temperature guidance**` and `**What the source adds**` and are kept without them. No HEAD record is un-URLed. Both HEAD `## Styckesprofil` bodies are byte-identical. No pre-existing URL overlap with another cut was carried from HEAD.
8. **Held leads.** Notable pages found but not counted: the Svensk Jakt grilled-breast page (held in no leaf after the `grill` / `charcoal_grill` parallel write); the Mobile Kochkunst boiled-breast page and the Svensk Jakt boiled cured-breast page (counted in `poach`, logged as yielded in `boil`); `aufgetischt.net` Austrian kettle-grill breast (75 °C core, held at the `charcoal_grill` cap); `thinairoutdoors` and `sweetloveandginger` American pan-sear pages (held at the `pan_sear` cap); the salt-bake leads; and the unread leads logged in each leaf's search log.
9. **Searches not completed.** Several leaves record held or unsearched queries as unproven rather than proven negatives (for example Group C gaps in most leaves and Group A gaps in most leaves); each leaf's examined-and-not-counted list names the rejected cards and URLs.

