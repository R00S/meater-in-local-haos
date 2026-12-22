<!-- KCE:CUT
type: cut
slug: whole_duck
name: Whole Duck
name_sv: Hel anka
name_da: Hel and
category: poultry
meat: duck
cut_type: Duck
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: leg_rendered
methods:
- air_fryer
- boil
- braise
- charcoal_grill
- cure
- deep_fry
- grill
- oven_bake
- oven_roast
- pan_sear
- poach
- pressure_cooker
- salt_bake
- simmer
- slow_cooker
- smoker
- sous_vide
- steam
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
- name: leg_rendered
  target_c: 82
  target_f: 180
  min_c: 79
  min_f: 175
  max_c: 88
  max_f: 190
  usda_safe: true
  recommended: true
cooking_methods_researched: 19 # 2026-12-22: 19 counted methods have a leaf; confit, oven_broil, pan_fry, saute and stir_fry surveyed as honest negatives
quality_assessed: 2026-12-22
rest_time_min: 10
rest_time_max: 20
carryover_temp_c: 5
culinary_groups: [A, B, C, D]
-->
# Whole Duck — Cut Overview

## Cut profile

A whole duck presents a significant cooking challenge: the breast meat is best at medium-rare (135–145 °F) while the legs and thighs need higher temperatures (165–175 °F) to break down their tougher connective tissue. This conflict is resolved either by accepting slightly overcooked breast in exchange for properly done legs, or by using a low-and-slow approach that slowly renders the abundant subcutaneous fat while keeping the breast moist. The USDA minimum for whole poultry is 165 °F measured in the thigh. Whole ducks weigh 4–6 lb (1.8–2.7 kg) on average and carry far more fat than chicken — that fat must be rendered out to achieve crackling skin.

Target internal temperature: **165 °F (74 °C) in the thigh** — USDA minimum for whole poultry. Breast will be well-done at this point; accept this or use the low-and-slow method which keeps breast juicier.

**What this cut holds.** 19 method leaves and **195 records** on **194 distinct URLs** (`oven_roast` record 2 is un-URLed HEAD synthesis), across four culinary groups (A ×74, B ×79, C ×14, D ×28). The old cut held 2 leaves in `methods:` — `oven_roast` (3 records) and `smoker` (1 record) — with `cooking_methods_researched: 1`. Every leaf is now in the current format. All 24 sibling methods present in the recipe tree were surveyed; 19 have a leaf and 5 are honest negatives with no leaf: `confit`, `oven_broil`, `pan_fry`, `saute` and `stir_fry` (not in `methods:`).

**Relationship to sibling cuts and overlaps.** The sibling duck cuts own duck breast (`duck_breast`) and duck leg (`duck_leg_confit`); this cut counts only the whole duck on the bone (whole, spatchcocked, butterflied, halved or stuffed whole duck). One counted URL is shared with another cut and is carried from HEAD: `bbcgoodfood.com/recipes/slow-roast-duck` (`oven_roast` record 1, kept verbatim under the trust rule) is also counted in `duck_breast-oven_roast.md` and `duck_breast-pan_sear.md` (HEAD records there); this pass did not create that overlap. No other counted URL in this cut is counted in another leaf or cut: a tree-wide grep in `www/recipes/` (2026-12-22) finds 27 URLs that appear only in examined-and-not-counted lists of other leaves, and none of those is counted there. Inside the cut there is no duplicate URL: 194 URLs over 195 records, the one un-URLed record being HEAD record 2 of `oven_roast` (general-knowledge synthesis, kept verbatim).

**Temperature targets and numeric convention.** The two HEAD doneness bands are unchanged: `safe` (**74–77 °C, target 74 °C / 165 °F**) and `leg_rendered` (**79–88 °C, target 82 °C / 180 °F**). Any printed meat or bath figure below 74 °C or above 88 °C is flagged; a figure between 77 and 79 °C sits between the bands and is not flagged. A **numeric source** prints a pull or core figure **and** a separate served or rested figure; a single internal figure is counted as **pull/core**; a water-bath figure as **bath**; none as **no figure**. Five records are numeric sources (`oven_roast` 7, `air_fryer` 4, and `smoker` 4, 5 and 6), 70 print one pull/core figure, 6 a bath figure (all in `sous_vide`) and 114 print no figure. Only `smoker` reaches the 3-source gate and opens `## Temperature consensus` over its three numeric sources; the other 18 leaves keep `## Temperature evidence — the consensus gate is not met`. 36 records in 12 leaves are flagged.

**Probe placement across the leaves.** The records name the thickest part of the breast clear of the bone, the thickest part of the thigh or leg, or both; where a record names no joint, its leaf says so. Read every figure against the two bands `safe` (74–77 °C) and `leg_rendered` (79–88 °C): most flagged figures are single pull figures below 74 °C (the standard 165 °F pull converted to 73.9 °C sits 0.1 °C under the floor, and medium-rare or sous-vide baths sit further below), while `sous_vide` record 3's 90 °C bath and `charcoal_grill` record 11's 80–90 °C top sit above 88 °C.

## Styckesprofil

En hel anka är fetare än någon annan stekfågel i vanlig handel, och större delen av fettet ligger under skinnet och måste renderas ut för att ytan ska bli krispig. Samtidigt vill bröstet ha lägre temperatur än låren, som är sega och bindvävsrika: antingen accepterar man ett välstekt bröst, eller så tar man fågeln långsamt och lågt och låter fettet rinna av efter hand. Pricka skinnet, salta och torka ytan före rostning, och häll av fettet ur formen med jämna mellanrum. Måltemperatur i appen är 74 °C i låret och 82 °C om du vill ha benen riktigt möra. I svensk handel säljs anka oftast fryst.

## Summary

Whole duck is cooked in **19 distinct methods** across four culinary groups in **195 records** (19 leaves: Air Fryer 12, Boil 6, Braise 14, Charcoal Grill 12, Cure 5, Deep Fry 10, Grill 10, Oven Bake 11, Oven Roast 13, Pan Sear 4, Poach 11, Pressure Cooker 12, Salt Bake 7, Simmer 10, Slow Cooker 12, Smoker 12, Sous Vide 8, Steam 12, Whole Roast 14). Groups: A ×74, B ×79, C ×14, D ×28. Every record was fetched and read on 2026-12-22 apart from the 4 old records carried from HEAD (`oven_roast` records 1–3 and `smoker` record 1), which are kept verbatim under the trust rule with one `**Tradition**` line added to each of the three `oven_roast` records; the 10 new `oven_roast` records (4–13), the 11 new `smoker` records (2–12) and all records in the other 17 leaves were fetched and read on 2026-12-22.

The whole duck is a fat-rendering bird with two doneness targets in one carcass: the breast wants less heat and the legs and thighs want more, so the 19 methods run from fast high-heat roasts, grills, air-fryer and deep-fry cooks to slow liquid, steam, smoker, pressure-cooker and slow-cooker cooks. The 195 records print 5 numeric sources (`oven_roast` 7, `air_fryer` 4, `smoker` 4, 5 and 6), 70 single pull/core figures, 6 bath figures and 114 records with no figure. Figures below 74 °C or above 88 °C are flagged in 12 leaves (36 records). Only `smoker` reaches the 3-source numeric gate and opens `## Temperature consensus`; the other 18 leaves keep `## Temperature evidence — the consensus gate is not met`. Five methods are honest negatives with no leaf: `confit`, `oven_broil`, `pan_fry`, `saute` and `stir_fry`.

## Temperature evidence

| Leaf | Records | Groups | Numeric sources (pull + served) | Other single pull/core figures | Bath figures | No figure | Flagged records |
|---|---|---|---|---|---|---|---|
| Air Fryer | 12 | A2, B7, D3 | 1 | 8 | 0 | 3 | 4, 5 |
| Boil | 6 | A1, B1, C2, D2 | 0 | 3 | 0 | 3 | 1 |
| Braise | 14 | A7, B4, C1, D2 | 0 | 2 | 0 | 12 | — |
| Charcoal Grill | 12 | A3, B7, D2 | 0 | 6 | 0 | 6 | 5, 7, 11 |
| Cure | 5 | A1, D4 | 0 | 1 | 0 | 4 | — |
| Deep Fry | 10 | A7, B3 | 0 | 2 | 0 | 8 | 9 |
| Grill | 10 | A3, B5, D2 | 0 | 4 | 0 | 6 | — |
| Oven Bake | 11 | A1, B4, C2, D4 | 0 | 5 | 0 | 6 | 2, 6 |
| Oven Roast | 13 | A2, B7, C2, D2 | 1 | 10 | 0 | 2 | 2, 7, 9 |
| Pan Sear | 4 | B4 | 0 | 0 | 0 | 4 | — |
| Poach | 11 | A10, C1 | 0 | 1 | 0 | 10 | 8 |
| Pressure Cooker | 12 | A7, B5 | 0 | 1 | 0 | 11 | — |
| Salt Bake | 7 | B6, C1 | 0 | 1 | 0 | 6 | 5 |
| Simmer | 10 | A6, B2, C1, D1 | 0 | 0 | 0 | 10 | — |
| Slow Cooker | 12 | A5, B6, D1 | 0 | 4 | 0 | 8 | 7, 8, 10 |
| Smoker | 12 | A3, B7, C1, D1 | 3 | 8 | 0 | 1 | 1, 3, 5, 6, 7, 8, 10, 12 |
| Sous Vide | 8 | A2, B4, D2 | 0 | 2 | 6 | 0 | 1, 2, 3, 4, 5, 6, 7, 8 |
| Steam | 12 | A10, B2 | 0 | 1 | 0 | 11 | — |
| Whole Roast | 14 | A4, B5, C3, D2 | 0 | 11 | 0 | 3 | 1, 6, 7 |

**Totals.** 195 records on 194 distinct URLs; 5 numeric sources, 70 single pull/core figures, 6 bath figures, 114 records with no figure (5 + 70 + 6 + 114 = 195; each record counted once). One leaf opens `## Temperature consensus`: `smoker`, over its three numeric sources (records 4, 5 and 6); the other 18 keep `## Temperature evidence — the consensus gate is not met`. 36 records in 12 leaves print a meat or bath figure below 74 °C or above 88 °C and are flagged: `air_fryer` 4, 5; `boil` 1; `charcoal_grill` 5, 7, 11; `deep_fry` 9; `oven_bake` 2, 6; `oven_roast` 2, 7, 9; `poach` 8; `salt_bake` 5; `slow_cooker` 7, 8, 10; `smoker` 1, 3, 5, 6, 7, 8, 10, 12; `sous_vide` 1, 2, 3, 4, 5, 6, 7, 8; `whole_roast` 1, 6, 7. **What the figures say.** The five numeric sources are all American; four finish in the cut's `safe` band for the breast: `smoker` record 4 pulls the breast at 165 °F / 74 °C and rests to 170 °F / 77 °C; record 5 pulls at 160 °F / 71 °C and carries over to 165 °F / 74 °C; record 6 pulls the breast at 160 °F / 71 °C and the thighs at 175–180 °F / 79–82 °C and rests to breast 165 °F / 74 °C and thighs 180–185 °F / 82–85 °C; `air_fryer` record 4 pulls at 160 °F / 71 °C and rests to about 165 °F / 74 °C. The fifth, `oven_roast` record 7, pulls at 145 °F / 63 °C and rests to about 150 °F / 65 °C, flagged below the floor. The single pull/core figures cluster at 74 °C / 165 °F (inside the safe floor, not flagged) and at 79–88 °C in thigh or leg readings (inside `leg_rendered`), with flagged outliers on both sides: sous-vide baths of 58–70 °C and a 90 °C bath, `charcoal_grill` record 11's 80–90 °C, `slow_cooker` records 7, 8 and 10 at 165 °F (73.9 °C, flagged by the rounding margin), and medium-rare, blue or early pulls in the 52–71 °C range (and `boil` record 1's 40 °C cooling cue). The figures are not averaged.

## Research files by cooking method

| Method | Leaf file | Status |
|---|---|---|
| Air Fryer | `whole_duck-air_fryer.md` | 12 records (A2, B7, D3), 1 numeric, 8 pull/core, 0 bath, 3 none, 2 flagged — 4-record floor met; Group C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Boil | `whole_duck-boil.md` | 6 records (A1, B1, C2, D2), 0 numeric, 3 pull/core, 0 bath, 3 none, 1 flagged — 4-record floor met; all four groups; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Braise | `whole_duck-braise.md` | 14 records (A7, B4, C1, D2), 0 numeric, 2 pull/core, 0 bath, 12 none, no flagged record — 4-record floor met; all four groups; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Charcoal Grill | `whole_duck-charcoal_grill.md` | 12 records (A3, B7, D2), 0 numeric, 6 pull/core, 0 bath, 6 none, 3 flagged — 4-record floor met; Group C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Cure | `whole_duck-cure.md` | 5 records (A1, D4), 0 numeric, 1 pull/core, 0 bath, 4 none, no flagged record — 4-record floor met; Groups B, C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Deep Fry | `whole_duck-deep_fry.md` | 10 records (A7, B3), 0 numeric, 2 pull/core, 0 bath, 8 none, 1 flagged — 4-record floor met; Groups C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Grill | `whole_duck-grill.md` | 10 records (A3, B5, D2), 0 numeric, 4 pull/core, 0 bath, 6 none, no flagged record — 4-record floor met; Group C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Oven Bake | `whole_duck-oven_bake.md` | 11 records (A1, B4, C2, D4), 0 numeric, 5 pull/core, 0 bath, 6 none, 2 flagged — 4-record floor met; all four groups; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Oven Roast | `whole_duck-oven_roast.md` | 13 records (A2, B7, C2, D2), 1 numeric, 10 pull/core, 0 bath, 2 none, 3 flagged — 4-record floor met; all four groups; rebuilt old leaf (3 old kept verbatim with one Tradition line each, 10 added; HEAD record 2 is un-URLed); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Pan Sear | `whole_duck-pan_sear.md` | 4 records (B4), 0 numeric, 0 pull/core, 0 bath, 4 none, no flagged record — 4-record floor met; Groups A, C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Poach | `whole_duck-poach.md` | 11 records (A10, C1), 0 numeric, 1 pull/core, 0 bath, 10 none, 1 flagged — 4-record floor met; Groups B, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Pressure Cooker | `whole_duck-pressure_cooker.md` | 12 records (A7, B5), 0 numeric, 1 pull/core, 0 bath, 11 none, no flagged record — 4-record floor met; Groups C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Salt Bake | `whole_duck-salt_bake.md` | 7 records (B6, C1), 0 numeric, 1 pull/core, 0 bath, 6 none, 1 flagged — 4-record floor met; Groups A, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Simmer | `whole_duck-simmer.md` | 10 records (A6, B2, C1, D1), 0 numeric, 0 pull/core, 0 bath, 10 none, no flagged record — 4-record floor met; all four groups; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Slow Cooker | `whole_duck-slow_cooker.md` | 12 records (A5, B6, D1), 0 numeric, 4 pull/core, 0 bath, 8 none, 3 flagged — 4-record floor met; Group C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Smoker | `whole_duck-smoker.md` | 12 records (A3, B7, C1, D1), 3 numeric, 8 pull/core, 0 bath, 1 none, 8 flagged — 4-record floor met; all four groups; rebuilt old leaf (1 old kept verbatim, 11 added); `## Temperature evidence` + `## Temperature consensus` opened over records 4, 5 and 6; consensus met (2026-12-22) |
| Sous Vide | `whole_duck-sous_vide.md` | 8 records (A2, B4, D2), 0 numeric, 2 pull/core, 6 bath, 0 none, 8 flagged — 4-record floor met; Group C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Steam | `whole_duck-steam.md` | 12 records (A10, B2), 0 numeric, 1 pull/core, 0 bath, 11 none, no flagged record — 4-record floor met; Groups C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Whole Roast | `whole_duck-whole_roast.md` | 14 records (A4, B5, C3, D2), 0 numeric, 11 pull/core, 0 bath, 3 none, 3 flagged — 4-record floor met; all four groups; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Confit | — (no leaf) | Honest negative: fewer than 4 credible records — one qualifying halved whole-duck fat-bath page (Grandpa Joe's Italian Kitchen, site-persona byline, unquantified); the named-author Swedish, French and German whole-bird pages all joint the bird into pieces (→ `duck_leg_confit`) (2026-12-22) |
| Oven Broil | — (no leaf) | Honest negative: fewer than 4 credible records — one credible fetched record (NYT 6833 Broiled Duck With Orange-Glazed Turnips); the other broiler pages use parts, an outdoor charcoal grill, unreadable cookbook cards, historical recipes without quantities, or a final crisp only (→ `oven_roast`) (2026-12-22) |
| Pan Fry | — (no leaf) | Honest negative: no credible records — credible pan-fried pages use cut-up duck, deep-fried whole ducks or a braise with a fry finish; the one whole-bird blog page (yumyumpapa) has no quantities and no named author (2026-12-22) |
| Saute | — (no leaf) | Honest negative: no credible records — whole-bird pan pages only brown the skin before roasting or braising, or cut the bird into pieces; no named-author whole-duck saute recipe found (2026-12-22) |
| Stir Fry | — (no leaf) | Honest negative: no credible records — Chinese 炒全鸭 / 生炒鸭 cards cut the bird into pieces and add water or beer; English, Thai, Korean and Vietnamese wok cards use breast, leg, minced or cooked meat (2026-12-22) |
| Reviewer sign-off | — | Signed off 2026-12-22, Reviewer round 3 — cut and 19 leaves conform, 0 items (round 1: WITHHELD with 3 items — names-index "and" splits and missing trailing-citation names, wrong leaf count in Open gaps #1, flag description in Open gaps #2; round 2: WITHHELD with 1 item — two prose-contaminated names entries; all fixed before round 3) |

## Names for this cut in other languages — reference index

| Group | Language / region | Name | Leaf and records | Status |
|-------|-------------------|------|------------------|--------|
| A | Chinese | 一鸭两吃; 中火; 乾抹; 五香粉; 五香花椒盐; 低溫慢煮; 佐料; 全雞模式; 全鴨; 全鸭; 八角; 农家番鸭露; 冬瓜鸭汤; 净嘉积鸭; 北京烤鸭; 南京盐水鸭; 南雄板鸭; 卤汁; 嘉积鸭; 土番鴨; 塗油; 大滚; 大火; 姜; 廣州燒鴨; 微沸; 扁尖; 扁尖老鸭汤; 扁豆; 板鸭; 桂花鸭; 梅子鴨; 植物油; 沙薑粉; 淮扬菜; 清卤; 清蒸盐水鸭; 潮州卤鸭; 火腿筒骨; 烏醋; 烤鴨; 琼菜; 甜面酱; 生抽; 生薑; 番鸭; 白切嘉积鸭; 盐; 盐水鸭; 磨豉醬; 祁门红茶; 米酒; 红烧炖鸭; 老鸭; 腊月; 芋艿; 芡实; 花椒; 蒜; 蘇梅醬; 蚝油; 蜜枣; 西洋参片; 西湖龙井; 醃泡汁; 金陵菜; 陈皮; 陳皮; 隔水蒸鸭; 青蔥; 香料鹽; 香蒜粉; 香酥鴨; 香酥鸭; 鴨; 鸭; 鹵水; 鹹水鴨; 鹽水鴨; 麦冬 | `air_fryer` 8; `boil` 1; `braise` 2, 3, 4; `cure` 1; `deep_fry` 1, 10; `oven_roast` 4, 5; `poach` 1, 2, 3, 4, 5, 6; `simmer` 4, 5; `smoker` 3; `sous_vide` 8; `steam` 5, 6, 8 | this cut |
| A | Chinese (Romanised) | hong shao dun ya; loh ack; lor ark; mantou; master stock; tau kwa; tau pok; tian mian jiang; tianmianjiang; xiang su ya; xiangsu ya; xiāngsūyā; Peking; Shanxi ya; Xiang Su Quan Ya | `braise` 1, 2, 3, 4, 5; `deep_fry` 1, 2, 4; `pressure_cooker` 8, 10; `slow_cooker` 2, 3 | this cut |
| A | Chinese (Traditional) | 塡餡烤鴨; 太白粉; 月桂葉; 烤鴨; 百里香; 雞湯 | `steam` 12 | this cut |
| A | Indonesian | Bebek Betutu | `steam` 7 | this cut |
| A | Korean | 녹두; 녹두죽; 오리백숙; 통오리; 한방오리백숙 | `simmer` 6 | this cut |
| A | Vietnamese | bún; bún măng vịt; gừng; hành tím; lá chanh; nước mắm; sả; vịt; vịt hấp; vịt hấp bia; vịt hấp gừng sả; vịt hấp muối hột; vịt luộc | `poach` 10; `simmer` 1, 2, 3; `steam` 4 | this cut |
| B | English | air fryer; air fryer oven; air grill; air-dry; air-fryer convection toaster oven; baked whole duck; board duck; boiled duck; boned and stuffed; braised; braised duck; breast; bǎn; canard aux olives; carryover; charcoal grill; cherry duck; crispy aromatic duck; crispy duck; crispy orange and maple whole fried duck; crispy roast duck; crispy skinned roast duck; crispy-skinned steamed duck; czarnina; deep-fried duck; deep-fried duck with plum sauce; dry brine; duck; duck a l'orange; duck baked in a crust of herbs and salt; duck blood; duck halves; duck in a bag; duck in oven bag; duck noodle soup; duck soup; eight treasure duck; fire cooked whole duck; five-spice; five-spice powder; game duck; gas grill; grill-roasted duck; grill-roasted duck on a gas grill; grilled butterflied duck; grilled duck; hoisin; hoisin duck; hoisin sauce; internal temperature; leg joint; loh ack; lor ark; master stock; naartjie; nánxióng bǎnyā; pan-seared teal with tart cherries; pulled duck; red duck curry; rest; roast duck; roast duck in a bag; rotisserie; rotisserie duck; safe cooking temperature; salt crust; salt dough; salt-crust duck; salt-crusted duck; saltwater duck; scald; scallion crepes; smoked duck; smoked whole duck; sous vide aromatic duck; sous vide duck; sous vide whole duck; soy sauce duck; spit; steamed and crisped duck; steamed duck; stuffed roast duck; tagine; tea-smoked duck; tender duck poached in spiced soya sauce; thigh; thigh joint; whole duck; whole roast duck; whole teal duck; Asian style roast duck; Beer Can Duck; Cantonese roast duck; Chinese salted duck; Chinese style; Duck A l'Orange; duck a l'Orange; gas-grill-roasted Chinese-style duck; Hoisin Barbecued Duck; Instant Pot duck; Instant Pot roast duck; Kuttanadan whole duck roast; Nanjing salted duck; Nanxiong cured duck; Peking duck; Peking style; Peking-Style Duck on the Grill; Sichuan peppercorns; Teochew braised duck; whole Peking duck | `air_fryer` 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12; `boil` 1, 2, 3, 4, 5, 6; `braise` 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14; `charcoal_grill` 1, 2, 3, 4, 5, 6, 7, 8; `cure` 1; `deep_fry` 1, 2, 3, 4, 5, 6, 7, 8, 9, 10; `grill` 1, 2, 3, 8, 9, 10; `oven_bake` 1, 2, 6, 10, 11; `oven_roast` 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13; `pan_sear` 1, 2, 3; `poach` 1, 2, 7, 8, 9; `pressure_cooker` 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12; `salt_bake` 1, 2, 3, 4, 5, 7; `simmer` 1, 2, 3, 7, 8, 9, 10; `slow_cooker` 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12; `smoker` 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12; `sous_vide` 1, 2, 3; `steam` 1, 2, 3, 6, 9, 10, 11; `whole_roast` 1, 2, 3, 4, 5, 6, 12 | this cut |
| B | French | blancs d'œufs; canard; canard aux olives; canard colvert; canard en croûte de sel; canard entier; canard entier cuit en croûte de sel; canard rôti aux figues et aux raisins blancs; canard rôti en cocotte; choux rouges; croûte de sel; cuisse; fond de canard; gros sel; olives noires; olives vertes; poitrine; vin blanc sec; à l'orange; canard du Lac Brome entier; canard en croûte de gros sel gris de Guérande; canard entier au Cookeo; Duck a l'Orange | `braise` 10; `grill` 7; `oven_bake` 4; `pan_sear` 4; `pressure_cooker` 5; `salt_bake` 6, 7; `slow_cooker` 6 | this cut |
| B | German | zugedeckt; Aluschale; Bauernente; Beifuß; Brust; Bräter; Ente gebraten; Ente im Römertopf und Bräter; Ente Sous Vide; Ente vom Grill; Ente vom Holzkohlegrill; Entenbraten; ganze Ente; Gasgrill; Gebratene Ente; Grillente and Ente vom Drehspieß; Holzkohle-Briketts; indirekte Hitze; Kerntemperatur; Keule; Keule and Brust; Knusprige Bauernente vom Gasgrill; Kugelgrill; Kugelgrill and Fettschale; Lebkuchenherzen and Tropfschale; Majoran | `charcoal_grill` 11, 12; `grill` 6; `oven_bake` 3; `oven_roast` 8; `sous_vide` 4, 5; `whole_roast` 8, 9 | this cut |
| B | Italian | saba | `salt_bake` 3 | this cut |
| B | Malay/Indonesian | sambal oelek | `pressure_cooker` 8 | this cut |
| B | Spanish | cáscara de naranja; pato a la naranja; pato entero; zumo de naranja | `oven_bake` 5 | this cut |
| C | Arabic | البط | `boil` 4 | this cut |
| C | English (South Africa) | braai; braaied; sosatie stick; spitbraai; Peking duck | `whole_roast` 10, 11 | this cut |
| C | Turkish | fırın poşeti; fırında portakallı ördek; portakal; ördek; ördek haşlama | `oven_bake` 7; `poach` 11 | this cut |
| D | Czech | bobkový list; celý černý pepř; hladká mouka; kachna; kachna dušená s kořením; kmín; masový vývar; nové koření; pečená kachna; pečicí sáček; vykuchaná kachna; zelí a knedlíky; Pečená kachna v sáčku | `braise` 14; `oven_bake` 10, 11 | this cut |
| D | Danish | and; andefond and andesovs; andesteg; hel and; hel andesteg sous vide; honning; hvidløg; juleand; kerne temperatur; kernetemperatur and stegetermometer; kogt and; peber; rødkål; røget paprika; stegtermometer; svesker; sød kartoffel; timian; tomat; Airfryer; And på rotisserie; Hel and i gasgrill; Langtidsstegt and i gasgrill | `air_fryer` 10; `boil` 5; `grill` 4, 5; `oven_roast` 12, 13; `slow_cooker` 12; `sous_vide` 6; `whole_roast` 13 | this cut |
| D | Polish | dzika kaczka; po staroczesku; podroby; szalotki | `boil` 6 | this cut |
| D | Russian | аэрогриль; вертел; вяленая дикая утка; вяленая утка; вяление; горчица; грудка; засолка; картофель; кетчуп; конфорка; коньяк; кориандр; кошерная соль; кряква; лавровый лист; мангал; можжевельник; оранжевый соус; паприка; перец; перец чёрный молотый; портвейн; приправа для птицы; розмарин; рукав; рукав для запекания; сахар; соевый соус; соль; утка; утка с яблоками в рукаве; утка целиком в рукаве в духовке; фольга; чеснок; щепа для копчения; Подкопченная утка на угольном гриле; Утка в аэрогриле целиком; Утка на гриле; Утка с апельсином на вертеле в гриле | `air_fryer` 12; `charcoal_grill` 9, 10; `cure` 2, 3, 4, 5; `oven_bake` 8, 9; `whole_roast` 14 | this cut |
| D | Swedish | innertemperaturen; rökt anka | `smoker` 12 | this cut |

**Evidence and caveats.** The rows are generated from the `## Verified language names` bullets of the 19 leaves (compiled 2026-12-22): each name is a term printed in a counted record and the leaf list gives the record numbers cited in that bullet. Where a bullet prints one shared citation after several names (for example a trailing "(records 1–13)"), all those names carry that citation; where a title contains "and" (for example "steamed and crisped duck") it is kept as one name. The Group column gives the culinary group the language belongs to (as in the model cut). Where a bullet printed a name without any record citation, or printed a name only in a negative sentence, the row does not cite it. No name was invented. The cut's `name_sv` is `Hel anka` and `name_da` is `Hel and`.

## Method sweep (2026-12-22)

All 24 sibling methods present in the recipe tree were surveyed, one Research agent per method. 19 have a leaf: `air_fryer` (12), `boil` (6), `braise` (14), `charcoal_grill` (12), `cure` (5), `deep_fry` (10), `grill` (10), `oven_bake` (11), `oven_roast` (13), `pan_sear` (4), `poach` (11), `pressure_cooker` (12), `salt_bake` (7), `simmer` (10), `slow_cooker` (12), `smoker` (12), `sous_vide` (8), `steam` (12), `whole_roast` (14). Five are honest negatives with no leaf and are not in `methods:`:
- **`confit`** — about 40 searches in 18 languages (EN, FR, DE, SV, DA, NO, ES, IT, PT, NL, RU, UK, PL, CS, ZH, VI, ID, AR) on 2026-12-22. Whole-bird confit in a fat bath is rare: the one qualifying page (Grandpa Joe's Italian Kitchen, halved duck in duck fat, 300 °F 2½ h, no internal figure) has a site-persona byline and unquantified fat; named-author pages that start from a whole duck (Taffel, La Ferme de Hournade, Brigitte, Küchengötter, Food Network, Maple Leaf Farms, NYT 5689, Hobby Farms) all joint it into legs and pieces first (→ `duck_leg_confit`). Fewer than 4 credible records; no leaf.
- **`oven_broil`** — searches in EN, ZH, DE, FR, RU, ES and JA/KO on 2026-12-22. One credible fetched record: NYT 6833 "Broiled Duck With Orange-Glazed Turnips" (halved duck, broiler main cook, no internal figure). Other leads were parts, an outdoor charcoal grill, cookbook cards behind a sign-in, historical recipes without quantities, or roasts with a short final broil (→ `oven_roast`). Fewer than 4 credible records; no leaf.
- **`pan_fry`** — about 45 searches in 13 languages on 2026-12-22. Credible pan-fried pages use cut-up duck (NYT "Pan-Fried Duckling", Pépin's Skillet Duck, The Thousand Recipe Chinese Cookbook), deep-fried whole ducks, or braises with a fry finish (Woks of Life "Wor Shu Duck", Ganzhou 虔州生煎鸭); the only whole-bird pan-fry page (yumyumpapa, 香酥鸭) has no quantities and no named author. No credible records; no leaf.
- **`saute`** — searches in EN, FR, IT, ES, DE and ZH on 2026-12-22. Whole-bird pan pages only brown before roasting or braising, or cut the bird into pieces; breast-only saute pages and the Crowdcow whole-duck guide ("Skip: Pan sear") do not qualify. No credible records; no leaf.
- **`stir_fry`** — about 35 searches in EN, ZH (Simplified and Traditional), VI, KO, TH, RU and ID/MS on 2026-12-22. Chinese 炒全鸭 / 生炒鸭 cards cut the duck into 3–4 cm pieces and add water or beer (anonymous aggregators or 适量 seasonings); English, Thai, Korean, Vietnamese and Russian wok cards use breast, leg, minced or cooked meat. No credible records; no leaf.

## What this pass changed (2026-12-22)

- Rebuilt the old-format `oven_roast` leaf: 3 HEAD records kept verbatim under the trust rule (one `**Tradition**` line added under each `**Inspired by**` line), the HEAD `## Styckesprofil` body kept byte-identical, 10 new records added (3 → 13 records on 12 distinct URLs; Groups A ×2, B ×7, C ×2, D ×2). HEAD record 2 is un-URLed general-knowledge synthesis, kept verbatim and excluded from the numeric gate.
- Rebuilt the old-format `smoker` leaf: HEAD record 1 (Winding Creek Ranch) kept verbatim, including its closing "only fetched source in this leaf" sentence, the HEAD `## Styckesprofil` body kept byte-identical, 11 new records added (1 → 12 records, all four groups; A ×3, B ×7, C ×1, D ×1). Its 3 numeric sources (records 4, 5 and 6) meet the gate, so it opens `## Temperature consensus`; every other leaf keeps the gate-not-met heading.
- Added 17 new leaves fetched 2026-12-22: `air_fryer` (12), `boil` (6), `braise` (14), `charcoal_grill` (12), `cure` (5), `deep_fry` (10), `grill` (10), `oven_bake` (11), `pan_sear` (4), `poach` (11), `pressure_cooker` (12), `salt_bake` (7), `simmer` (10), `slow_cooker` (12), `sous_vide` (8), `steam` (12), `whole_roast` (14).
- Method survey complete: `methods:` 2 → 19 (sorted), `cooking_methods_researched` 1 → 19; `quality_assessed` → 2026-12-22; `culinary_groups: [A, B, C, D]` added; HEAD `name_sv`/`name_da`/`doneness:`/`usda_safe_*`/`recommended_doneness`/rest 10–20/carryover 5, the HEAD `## Cut profile` paragraphs and the HEAD `## Styckesprofil` are unchanged. The manifest version is not touched.
- Five honest negatives with no leaf: `confit`, `oven_broil`, `pan_fry`, `saute`, `stir_fry` (not in `methods:`).
- The `poach` / `boil` parallel-write overlap on the Metsästäjälehti page (`metsastajalehti.fi/sv/jakt/kokt-andkott`) was resolved by keeping the page out of both leaves as a held lead; both leaves now say it is counted in no leaf of this cut.
- The cut's evidence table, Research-files table and names index are generated by script from the leaves' evidence tables, count lines and `## Verified language names` bullets (script removed after generation).

## Open gaps

### Improvement priorities

1. **Numeric evidence is thin.** 5 numeric sources in the whole cut: `smoker` 4, 5 and 6 (the only leaf over the 3-source gate), `air_fryer` 4 and `oven_roast` 7 (flagged: 145 °F pull, about 150 °F rested). 18 of the 19 leaves keep `## Temperature evidence — the consensus gate is not met`, and 16 of the 19 leaves have no numeric source. 70 records print one pull/core figure, 6 a bath figure (all `sous_vide`) and 114 print no figure.
2. **Flagged figures.** 36 records in 12 leaves print a meat or bath figure below 74 °C or above 88 °C: `air_fryer` 4, 5; `boil` 1; `charcoal_grill` 5, 7, 11; `deep_fry` 9; `oven_bake` 2, 6; `oven_roast` 2, 7, 9; `poach` 8; `salt_bake` 5; `slow_cooker` 7, 8, 10; `smoker` 1, 3, 5, 6, 7, 8, 10, 12; `sous_vide` 1, 2, 3, 4, 5, 6, 7, 8; `whole_roast` 1, 6, 7. Most are single pulls below the floor: standard 165 °F pulls (73.9 °C, 0.1 °C under the floor), medium-rare, blue or early pulls in the 52–71 °C range, and `boil` 1's 40 °C cooling cue; the bath figures flagged are `sous_vide`'s 58–70 °C baths and its one 90 °C bath, and `charcoal_grill` 11's 80–90 °C range has its top above 88 °C. Figures at 74–77 °C sit inside the safe band and are not flagged.
3. **Group coverage.** A ×74, B ×79, C ×14, D ×28. Group A is absent from `pan_sear`, `salt_bake`; Group B is absent from `cure`, `poach`; Group C is absent from `air_fryer`, `charcoal_grill`, `cure`, `deep_fry`, `grill`, `pan_sear`, `pressure_cooker`, `slow_cooker`, `sous_vide`, `steam`; Group D is absent from `deep_fry`, `pan_sear`, `poach`, `pressure_cooker`, `salt_bake`, `steam`. Single-group leaves: `pan_sear` (B). Absences are unproven, not proven negative.
4. **Thin leaves.** `pan_sear` (4 records, at the floor only, Group B only), `cure` (5), `boil` (6), `salt_bake` (7), `sous_vide` (8), `grill` (10), `deep_fry` (10), `simmer` (10) sit at or below 10; `pan_sear` met only the 4-record floor.
5. **Honest negatives.** `confit`, `oven_broil`, `pan_fry`, `saute` and `stir_fry` have no leaf and are not in `methods:`; the method sweep gives the counts and reasons. Retry leads: a fourth credible whole-bird confit page with a named human author and quantities (`confit`); a fourth credible broiler-only whole-duck page (`oven_broil`); the yumyumpapa 香酥鸭 page is the seed lead for `pan_fry` if three more named-author whole-bird skillet-fry pages with quantities appear; Woks of Life "Wor Shu Duck" is a `braise` lead not yet counted.
6. **Boundary with sibling cuts and inside the cut.** Duck breast belongs to `duck_breast`, duck leg to `duck_leg_confit`; spatchcocked, butterflied and halved whole ducks are allowed here as declared calls; rotisserie/spit whole birds go to `whole_roast` whatever the fuel, static gas/electric to `grill`, static charcoal/wood to `charcoal_grill`; Chinese tea-smoked whole duck (樟茶鸭) is counted in `smoker` as a declared dish-tradition call. Thin internal boundaries, all declared in the leaves: `oven_roast` vs `oven_bake` (uncovered vs covered), `charcoal_grill` vs `smoker` vs `whole_roast`, `braise` vs `poach` vs `simmer` vs `boil`, `steam` vs `deep_fry` for 香酥鸭, `confit` absent while `oven_roast` record 1 is a lidded slow roast carried from HEAD. Several leaves count brand or editorial pages without a named human byline (declared in each record) and some print seasonings without amounts, as the page does.
7. **Old records not re-opened.** The 4 HEAD records (`oven_roast` records 1–3 and `smoker` record 1) were kept verbatim under the trust rule and their pages were not fetched again; one `**Tradition**` line was added to each `oven_roast` record. The three `oven_roast` records predate `**What the source adds**` and are kept without it; HEAD `oven_roast` record 2 has no URL. Both HEAD `## Styckesprofil` bodies are byte-identical. One pre-existing overlap is carried from HEAD: `bbcgoodfood.com/recipes/slow-roast-duck` (`oven_roast` 1) is also counted in `duck_breast-oven_roast.md` and `duck_breast-pan_sear.md`.
8. **Held leads.** Notable pages found but not counted: the Metsästäjälehti Swedish wild-duck page `metsastajalehti.fi/sv/jakt/kokt-andkott` (Kati Pohja; starts in boiling water then gentle simmer about 1 h; held out of both `poach` and `boil` to avoid a parallel-write overlap — a ready 12th `poach` record in Group D for a later pass); NYT 6833 broiled duck (`oven_broil`); Grandpa Joe's whole-duck confit (`confit`); Woks of Life "Wor Shu Duck" (`braise`); the `salt_bake` leads (The Staff Canteen, IamCook, Povar.ru, 1000.menu); and the unread leads logged in each leaf's search log.
9. **Searches not completed.** Several leaves record held or unsearched queries as unproven rather than proven negatives (for example Group C gaps in most leaves and non-English queries in other leaves); each leaf's examined-and-not-counted list names the rejected cards and URLs.

