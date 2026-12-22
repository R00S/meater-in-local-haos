<!-- KCE:CUT
type: cut
slug: goose_leg
name: Goose Leg
name_sv: Gåsklubba
name_da: Gåseunderlår
category: poultry
meat: goose
cut_type: Goose
culinary_groups: [A, B, C, D]
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: dark_meat_optimal
methods:
- air_fryer
- boil
- braise
- confit
- grill
- oven_bake
- oven_roast
- pan_fry
- poach
- pressure_cooker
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
cooking_methods_researched: 15 # 2026-12-22: 15 counted methods have a leaf; charcoal_grill, cure, deep_fry, oven_broil, pan_sear, salt_bake, saute, stir_fry and whole_roast surveyed as honest negatives
quality_assessed: 2026-12-22
rest_time_min: 10
rest_time_max: 15
carryover_temp_c: 4
-->
# Goose Leg — Cut Overview

## Cut profile

Goose legs are large, tough, highly flavoured cuts rich in connective tissue and intramuscular fat. Braising — browning the legs in fat, then cooking them submerged or partially submerged in aromatic liquid at low heat for 2–3 hours — is the optimal method for transforming this tough cut into fork-tender, fall-off-the-bone meat. The collagen-rich connective tissue converts to gelatin above 160 °F, but the most tender, succulent results come at 176–185 °F (80–85 °C) after extended braising. USDA minimum for poultry is 165 °F. Unlike duck confit, braising adds moisture; the braising liquid becomes a rich, gelatin-laden sauce.

Published leaf band: **176–185 °F (80–85 °C)** — well above the USDA minimum; extended time at this temperature melts collagen and produces best texture. Minimum safe: 165 °F (74 °C). The app frontmatter targets remain 74 °C minimum and 77 °C to release from the bone.

Method survey is open (`cooking_methods_researched: 0`): braise and oven_roast are leafed; confit, sous-vide, direct-grill and whole-bird roast have not been swept.

**What this cut holds.** 15 method leaves and **94 records** on **94 distinct URLs**, across four culinary groups (A ×8, B ×65, C ×1, D ×20). The old cut held 2 leaves in `methods:` — `braise` (6 records) and `oven_roast` (4 records) — with `cooking_methods_researched: 0`. Every leaf is now in the current format. All 24 sibling methods present in the recipe tree were surveyed; 15 have a leaf and 9 are honest negatives with no leaf: `charcoal_grill`, `cure`, `deep_fry`, `oven_broil`, `pan_sear`, `salt_bake`, `saute`, `stir_fry` and `whole_roast` (not in `methods:`).

**Relationship to sibling cuts and overlaps.** The sibling goose cuts own the goose breast (`goose_breast`), the goose thigh alone (`goose_thigh`) and the whole goose (`whole_goose`); this cut counts the goose leg — thigh and drumstick together as a whole leg, leg quarter, drumstick or leg pieces on the bone — and excludes thigh-only recipes, breast, wings and whole birds. Two counted URLs are shared with another cut and are carried from HEAD, not created by this pass: `die-frau-am-grill.de/gaensekeulen-rezept` (`braise` record 4, kept verbatim under the trust rule) is also counted in `goose_thigh-braise.md` (HEAD record), and `polishyourkitchen.com/polish-roasted-goose-legs-gesie-nogi` (`oven_roast` record 1, kept verbatim) is also counted in `goose_thigh-oven_roast.md` (HEAD record). No other counted URL in this cut is counted in another leaf or cut: a tree-wide grep in `www/recipes/` (2026-12-22) finds 2 URLs that appear only in examined-and-not-counted lists of other leaves, and none of those is counted there. Inside the cut there is no duplicate URL: 94 URLs over 94 records.

**Temperature targets and numeric convention.** The two HEAD doneness bands are unchanged: `safe` (**74–77 °C, target 74 °C / 165 °F**) and `dark_meat_optimal` (**74–82 °C, target 77 °C / 170 °F**). Any printed meat or bath figure below 74 °C or above 82 °C is flagged; a figure in 74–82 °C sits inside the bands and is not flagged. A **numeric source** prints a pull or core figure **and** a separate served or rested figure; a single internal figure is counted as **pull/core**; a water-bath figure as **bath**; none as **no figure**. Two records are numeric sources (`braise` 5 and `oven_roast` 3), 14 print one pull/core figure, 7 a bath figure (all in `sous_vide`) and 71 print no figure. No leaf reaches the 3-source gate; all 15 leaves keep `## Temperature evidence — the consensus gate is not met`. 16 records in 7 leaves are flagged.

**Probe placement across the leaves.** The records name the thickest part of the thigh or leg, away from the bone; where a record names no spot, its leaf says so. Read every figure against the two bands `safe` (74–77 °C) and `dark_meat_optimal` (74–82 °C): most flagged figures sit above 82 °C (the 80–85 °C tenderness band printed in `braise` 5, `oven_roast` 3, 4 and 5, `grill` 1–3 and `oven_bake` 3, and the 85–90 °C air-fryer figures in `air_fryer` 1–3), while the flagged figures below 74 °C are `braise` 4's 70 °C end-of-braise stage, `slow_cooker` 2's 165 °F / 73.9 °C pull and `sous_vide` 1's 73.9 °C bath, 6's 70 °C table option and 7's 70 °C first stage.

## Styckesprofil

Gåsklubban — hela benet med lår och underben — är ett stort, segt och mycket smakrikt snitt med tjock bindväv och rejält med fett, och det blir aldrig mört av snabb tillagning. Bräsering är den klassiska metoden: brynt i fett, sedan några timmar i aromatisk vätska på låg värme, där bindväven bryts ner och vätskan blir en gelérik sås. Skinnet kan krispas separat mot slutet. Måltemperatur i appen är 74 °C som lägsta nivå, 77 °C om du vill att köttet ska släppa benet. Mät i den köttigaste delen, inte mot benet.

## Summary

Goose leg is cooked in **15 distinct methods** across four culinary groups in **94 records** (15 leaves: Air Fryer 6, Boil 4, Braise 8, Confit 8, Grill 5, Oven Bake 6, Oven Roast 8, Pan Fry 4, Poach 6, Pressure Cooker 5, Simmer 8, Slow Cooker 8, Smoker 5, Sous Vide 7, Steam 6). Groups: A ×8, B ×65, C ×1, D ×20. Every record was fetched and read on 2026-12-22 apart from the 10 old records carried from HEAD (`braise` records 1–6 and `oven_roast` records 1–4), which are kept verbatim under the trust rule with one `**Tradition**` line added to each; the 2 new `braise` records (7–8), the 4 new `oven_roast` records (5–8) and all 78 records in the other 13 leaves were fetched and read on 2026-12-22.

The goose leg is a hard-working, collagen-rich cut under a thick fat cap: it is never tender from a quick cook, so the records braise, confit, poach, steam, simmer or slow-cook it until the meat yields, and roast, grill, smoke, air-fry or pressure-cook it with a long rest; the 15 leaves span both families. The 94 records print 2 numeric sources (`braise` 5 and `oven_roast` 3), 14 single pull/core figures, 7 bath figures (all `sous_vide`) and 71 records with no figure. Figures below 74 °C or above 82 °C are flagged in 7 leaves (16 records). No leaf reaches the 3-source numeric gate; all 15 keep `## Temperature evidence — the consensus gate is not met`. Nine methods are honest negatives with no leaf: `charcoal_grill`, `cure`, `deep_fry`, `oven_broil`, `pan_sear`, `salt_bake`, `saute`, `stir_fry` and `whole_roast`.

## Temperature evidence

| Leaf | Records | Groups | Numeric sources (pull + served) | Other single pull/core figures | Bath figures | No figure | Flagged records |
|---|---|---|---|---|---|---|---|
| Air Fryer | 6 | B5, D1 | 0 | 4 | 0 | 2 | 1, 2, 3 |
| Boil | 4 | B1, D3 | 0 | 0 | 0 | 4 | — |
| Braise | 8 | A1, B6, D1 | 1 | 1 | 0 | 6 | 4, 5 |
| Confit | 8 | B6, D2 | 0 | 0 | 0 | 8 | — |
| Grill | 5 | B5 | 0 | 3 | 0 | 2 | 1, 2, 3 |
| Oven Bake | 6 | B4, D2 | 0 | 1 | 0 | 5 | 3 |
| Oven Roast | 8 | A2, B4, D2 | 1 | 3 | 0 | 4 | 3, 4, 5 |
| Pan Fry | 4 | A1, D3 | 0 | 0 | 0 | 4 | — |
| Poach | 6 | B5, D1 | 0 | 0 | 0 | 6 | — |
| Pressure Cooker | 5 | B4, D1 | 0 | 0 | 0 | 5 | — |
| Simmer | 8 | B5, C1, D2 | 0 | 0 | 0 | 8 | — |
| Slow Cooker | 8 | B8 | 0 | 1 | 0 | 7 | 2 |
| Smoker | 5 | A1, B3, D1 | 0 | 1 | 0 | 4 | — |
| Sous Vide | 7 | B6, D1 | 0 | 0 | 7 | 0 | 1, 6, 7 |
| Steam | 6 | A3, B3 | 0 | 0 | 0 | 6 | — |

**Totals.** 94 records on 94 distinct URLs; 2 numeric sources, 14 single pull/core figures, 7 bath figures, 71 records with no figure (2 + 14 + 7 + 71 = 94; each record counted once). No leaf opens `## Temperature consensus`: the most numeric sources in any leaf is one (`braise` and `oven_roast`), so all 15 keep `## Temperature evidence — the consensus gate is not met`. 16 records in 7 leaves print a meat or bath figure below 74 °C or above 82 °C and are flagged: `air_fryer` 1, 2, 3; `braise` 4, 5; `grill` 1, 2, 3; `oven_bake` 3; `oven_roast` 3, 4, 5; `slow_cooker` 2; `sous_vide` 1, 6, 7. **What the figures say.** The two numeric sources both give **80–85 °C / 176–185 °F** as both the pull and the serving figure: `braise` record 5 (Grillfürst Magazin, a braise grilled for the finish) and `oven_roast` record 3 (HEAD record 3, Xiachufang, with a 5-minute rest), so both are flagged at the 85 °C top, 3 °C above the 82 °C band top. The single pull/core figures cluster at 75–80 °C in the `safe` and `dark_meat_optimal` bands (for example `smoker` 4's at least 75 °C and `oven_roast` 6's at least 74 °C, neither flagged) and at the 80–85 °C tenderness band (`braise` 4's ~80 °C after crisping, `oven_roast` 4 and 5, `grill` 1–3 and `oven_bake` 3, all flagged at the 85 °C top). Flagged outliers below the floor are `braise` 4's 70 °C end-of-braise stage, `slow_cooker` 2's 165 °F / 73.9 °C pull (0.1 °C under the floor) and `sous_vide` 1's 73.9 °C bath, 6's 70 °C table option and 7's 70 °C first stage; `sous_vide` 5's 80 °C bath sits inside the bands and is not flagged. The figures are not averaged.

## Research files by cooking method

| Method | Leaf file | Status |
|---|---|---|
| Air Fryer | `goose_leg-air_fryer.md` | 6 records (B5, D1), 0 numeric, 4 pull/core, 0 bath, 2 none, 3 flagged — 4-record floor met; Groups A, C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Boil | `goose_leg-boil.md` | 4 records (B1, D3), 0 numeric, 0 pull/core, 0 bath, 4 none, no flagged record — 4-record floor met; Groups A, C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Braise | `goose_leg-braise.md` | 8 records (A1, B6, D1), 1 numeric, 1 pull/core, 0 bath, 6 none, 2 flagged — 4-record floor met; Group C absent; rebuilt old leaf (6 old kept verbatim with one Tradition line each, 2 added; HEAD record 4 URL also counted in `goose_thigh-braise.md`, carried from HEAD); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Confit | `goose_leg-confit.md` | 8 records (B6, D2), 0 numeric, 0 pull/core, 0 bath, 8 none, no flagged record — 4-record floor met; Groups A, C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Grill | `goose_leg-grill.md` | 5 records (B5), 0 numeric, 3 pull/core, 0 bath, 2 none, 3 flagged — 4-record floor met; Groups A, C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Oven Bake | `goose_leg-oven_bake.md` | 6 records (B4, D2), 0 numeric, 1 pull/core, 0 bath, 5 none, 1 flagged — 4-record floor met; Groups A, C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Oven Roast | `goose_leg-oven_roast.md` | 8 records (A2, B4, D2), 1 numeric, 3 pull/core, 0 bath, 4 none, 3 flagged — 4-record floor met; Group C absent; rebuilt old leaf (4 old kept verbatim with one Tradition line each, 4 added; HEAD record 1 URL also counted in `goose_thigh-oven_roast.md`, carried from HEAD); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Pan Fry | `goose_leg-pan_fry.md` | 4 records (A1, D3), 0 numeric, 0 pull/core, 0 bath, 4 none, no flagged record — 4-record floor met; Groups B, C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Poach | `goose_leg-poach.md` | 6 records (B5, D1), 0 numeric, 0 pull/core, 0 bath, 6 none, no flagged record — 4-record floor met; Groups A, C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Pressure Cooker | `goose_leg-pressure_cooker.md` | 5 records (B4, D1), 0 numeric, 0 pull/core, 0 bath, 5 none, no flagged record — 4-record floor met; Groups A, C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Simmer | `goose_leg-simmer.md` | 8 records (B5, C1, D2), 0 numeric, 0 pull/core, 0 bath, 8 none, no flagged record — 4-record floor met; Group A absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Slow Cooker | `goose_leg-slow_cooker.md` | 8 records (B8), 0 numeric, 1 pull/core, 0 bath, 7 none, 1 flagged — 4-record floor met; Groups A, C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Smoker | `goose_leg-smoker.md` | 5 records (A1, B3, D1), 0 numeric, 1 pull/core, 0 bath, 4 none, no flagged record — 4-record floor met; Group C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Sous Vide | `goose_leg-sous_vide.md` | 7 records (B6, D1), 0 numeric, 0 pull/core, 7 bath, 0 none, 3 flagged — 4-record floor met; Groups A, C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Steam | `goose_leg-steam.md` | 6 records (A3, B3), 0 numeric, 0 pull/core, 0 bath, 6 none, no flagged record — 4-record floor met; Groups C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Charcoal Grill | — (no leaf) | Honest negative: fewer than 4 credible records — 3 candidates only (Kitchen Bastards kettle, Grillfürst Kugelgrill guide, Hank Shaw charcoal finish after a braise); no fourth credible charcoal kettle goose-leg recipe found in any language (2026-12-22) |
| Cure | — (no leaf) | Honest negative: fewer than 4 credible records — 3 raw cured goose-leg pages only (Hank Shaw prosciutto d'oca, The Wandering Eater 臘鹅腿, Labna goose-leg prosciutto); other hits were cure-then-braise, confit, breast prosciutto or whole-goose cures (2026-12-22) |
| Deep Fry | — (no leaf) | Honest negative: fewer than 4 credible records — full goose-leg frying pages were shallow pan fries, duck, grouse, whole goose or confit-first croquettes; no qualifying submerged-oil goose-leg recipe found (2026-12-22) |
| Oven Broil | — (no leaf) | Honest negative: no credible records — every goose-leg page uses the broiler only as a short final crisp after a roast, braise or grill; the only broiler-main text is a Victorian leftover dish without quantities (2026-12-22) |
| Pan Sear | — (no leaf) | Honest negative: 1 credible record only (Carrefour Kitchen 香煎鵝腿, iCook 81218); everything else was a sear before braise or roast, or duck/other cuts (2026-12-22) |
| Salt Bake | — (no leaf) | Honest negative: 1 credible record only (Karol Okrasa, Odcinek 107, salt-baked goose legs with kale and mushrooms); other hits were salt-baked duck, chicken, lamb, whole goose or salt cures (2026-12-22) |
| Saute | — (no leaf) | Honest negative: 1 credible record only (Jörg Ilzhöfer, SWR4, Express-Gänsefleisch mit Nudeln); everything else was braise, skillet-fry, confit, roast or breast (2026-12-22) |
| Stir Fry | — (no leaf) | Honest negative: no credible records — the only "Goose Leg Stir-Fry" page smokes the legs then crock-pots them; Chinese 炒 searches returned duck legs, covered braises or goose breast (2026-12-22) |
| Whole Roast | — (no leaf) | Honest negative: no credible records — every spit, rotisserie or upright goose-leg hit cooks a whole goose (`whole_goose`) or another bird; no full whole-leg rotisserie recipe with quantities found (2026-12-22) |
| Reviewer sign-off | — | Signed off 2026-12-22, Reviewer round 1 — cut, plan and 15 leaves conform, 0 items (no round withheld) |

## Names for this cut in other languages — reference index

| Group | Language / region | Name | Leaf and records | Status |
|-------|-------------------|------|------------------|--------|
| A | Chinese | 三提三放; 南姜; 南平; 卤水; 岚谷熏鹅; 潮汕卤鹅; 熏鹅; 虾眼水; 鹅腿 | `braise` 7; `smoker` 1 | this cut |
| A | Chinese (Simplified) | 烤鹅腿 | `oven_roast` 3 | this cut |
| A | Chinese (Traditional) | 【厚生廚房】清蒸鵝腿; 一品鵝腿鍋; 八角; 去骨鵝腿; 帶骨鵝腿; 洋蔥; 清蒸鵝腿; 百里香; 砂糖; 米酒; 羅勒葉; 義大利香料; 肉桂粉; 胡椒; 花椒粒; 蒜苗; 蒜頭; 蒸烤鵝腿; 蒸盤; 蒸籠; 蜂蜜; 蜜汁烤鵝腿; 醬油; 電鍋; 香煎鵝腿; 香菇精; 鵝油; 鵝皮; 鵝腿; 鵝腿片; 鵝血; 鵝高湯; 鹽; 黑胡椒粉 | `oven_roast` 8; `pan_fry` 4; `steam` 4, 5, 6 | this cut |
| B | Dutch | fond; ganzenbout; ganzenbouten; jeneverbessen; knapperige; laurierblaadje; maïzena | `boil` 2 | this cut |
| B | English | barbecue; boil; braised sauerkraut; broth; confit; confit goose legs; crane leg confit; crispy; crock-pot; crockpot; duck fat; duck or goose legs; fall off the bone; fall-off-the-bone tender; gas grill; goose; goose broth; goose fat; goose haunch; goose leg confit; goose leg quarters; goose legs; goose legs and thighs; goose legs in the air fryer; goose legs or thighs; goose legs, thigh attached; high pressure; low and slow; natural release; okonomiyaki; pressure cooker; pulled barbecue; pulled goose legs; purée; red braised goose legs; roast goose leg; roasted goose legs; roasting tube; slow cooker; smoked goose; smoked goose drumsticks; smoked goose leg ham; smoked goose legs; sous-vide; specklebelly goose legs; Asian goose soup; Canada goose; Canada goose confit; Canada goose leg quarters; Chick Pea and Goose Soup; Chinese braised goose legs; French Goose Stew; Goose legs in the Air Fryer; Instant Pot; Lebanese Goose and Potato Yekhne; pulled BBQ; Pulled Goose; skinless legs and thighs from 2 Canada geese; The Best Snow Goose Soup | `air_fryer` 1, 5, 6; `boil` 1, 2, 3, 4; `braise` 2, 3, 6, 8; `confit` 1, 2, 3, 4; `grill` 1, 3; `oven_bake` 4; `oven_roast` 1, 2, 6; `pressure_cooker` 1, 2, 3, 4; `simmer` 1, 2, 3, 5, 6, 7; `slow_cooker` 1, 2, 3, 4, 5, 6, 7, 8; `smoker` 1, 2, 3, 4; `sous_vide` 1, 2, 3, 6 | this cut |
| B | French | cocotte; cuisses d'oie; cuisses d'oie confites; oie confite | `confit` 7 | this cut |
| B | German | aufkochen; durch; durchgebraten; köcheln; rosa; ruhen lassen; sanft köcheln; Airfryer; Anbraten; Beifuß; Blaukraut; Bratschlauch; Bräter; Brühe; Butterschmalz; Butterzarte Gänsekeulen im Backofen; Confit vom Gansl; Crock-Pot; Crock-Pot Slowcooker; Dampfdruck-Multikocher; Dampfgarer; Dampfgarfunktion; Druckauslassventil; Fettpfanne; Fond; Ganslkeulen; Ganslsuppe; Gargrad; Gartemperatur; Gaskugel; Geflügel Jus; Geflügelfond; Gegrillte Gänsekeule asiatisch; Gänse-Pho; Gänsebrühe; Gänsefond; Gänsekeule; Gänsekeule aus der Heißluftfritteuse; Gänsekeule aus Ungarn aus der Gaskugel; Gänsekeule grillen; Gänsekeule im Römertopf; Gänsekeule Low and Slow; Gänsekeulen; Gänsekeulen aus dem Bratschlauch; Gänsekeulen aus der Heißluftfritteuse; Gänsekeulen im Backofen; Gänsekeulen im Römertopf; Gänsekeulen mit Maronen-Rosenkohl aus dem Airfryer; Gänsekeulen mit Rotkohl und Macairekartoffeln; Gänsekeulen – So werden sie perfekt; Gänsekeulen-Confit; Gänseschmalz; Heißluftfritteuse; Holler; indirekte Hitze; Intervall-Dampf; Karkasse; Kartoffeln; Kerntemperatur; Macaire-Kartoffeln; Majoran; Maroni; Martinsgans; Möhren; Oberhitze; Rotkohl; Rotkraut; Römertopf; Salzwasser; Schmoren; Schmorsud; Schmortopf; Schweineschmalz; Sellerie; Slow Cooker; Smoker; Sous-vide-Stab; Speisestärke; Sternanis; Sud; Suppengemüse; Suppengrün; Vakuumbeutel; Vakuumsack; Wacholderbeeren; Wartezeit; Wasserbad; Würzsud; Zwiebeln | `air_fryer` 1, 2, 3, 4, 5, 6; `braise` 4, 5; `confit` 5, 6; `grill` 1, 2, 3, 4, 5; `oven_bake` 1, 2, 3, 4; `oven_roast` 2, 4, 5, 7; `poach` 1, 2, 3, 4, 6; `pressure_cooker` 4; `simmer` 4; `slow_cooker` 5, 6; `smoker` 5; `sous_vide` 5, 6, 7; `steam` 1, 2, 3 | this cut |
| D | Czech | bobkový list; husí stehna; ocet; sladkokyselo; vývar | `poach` 5 | this cut |
| D | Danish | gåselår | `air_fryer` 1 | this cut |
| D | Hungarian | leveszöldség; libacomb; tejföl; vőlegényleves; zsemle | `simmer` 8 | this cut |
| D | Polish | brytfanna; bułka tarta; ciasto naleśnikowe; czosnek; cząber; duszone nogi gęsi; generator dymu; gotować; gęsi smalec; gęsie nogi; gęsie uda; gęsie udka; gęsie udo; kapusta kiszona; kasztany; kwaśnica podhalańska; kąpiel wodna; majeranek; naczynie żaroodporne z pokrywą; nogi gęsi; piec; puree; rosół; smażone; sok jabłkowy; sosie własnym; szybkowar; udka gęsie; udka z gęsi; wywar; wywar z gęsiny; wędzarnia; wędzenie; wędzone udka gęsi; wędzone udka gęsi z buraczkami; włoszczyzna; ziarenka smaku; zrębki bukowe; cyrkulator Sous Vide; Gęsie Nogi | `boil` 3, 4; `braise` 1; `oven_bake` 5, 6; `oven_roast` 1; `pan_fry` 3; `pressure_cooker` 5; `simmer` 7; `smoker` 4; `sous_vide` 4 | this cut |
| D | Russian | бульон; варить; гусиного или утиного жира; гусиные лапки; гусиные ножки; гусиные ножки с бёдрами; духовка; жареный гусь; конфи; лавровый лист; мёд; пряные травы; тушить | `boil` 1; `confit` 8; `pan_fry` 1, 2 | this cut |

**Evidence and caveats.** The rows are generated from the `## Verified language names` bullets of the 15 leaves (compiled 2026-12-22): each name is a term printed in a counted record and the leaf list gives the record numbers cited in that bullet. Where a bullet prints one shared citation after several names (for example a trailing "records 1–3"), all those names carry that citation; where a pair of quoted English terms or a slash pair shares one citation, each term is listed on its own. The Group column gives the culinary group the language belongs to (as in the model cut). Where a bullet printed a name without any record citation, or printed a name only in a negative sentence or a note that it is not this cut, the row does not cite it. Loanwords listed in a leaf's "Loanwords printed in English text" bullet are not indexed; English dish names from a leaf's "English dish names" bullet are indexed under English. No name was invented. The cut's `name_sv` is `Gåsklubba` and `name_da` is `Gåseunderlår`.

## Method sweep (2026-12-22)

All 24 sibling methods present in the recipe tree were surveyed, one Research agent per method. 15 have a leaf: `air_fryer` (6), `boil` (4), `braise` (8), `confit` (8), `grill` (5), `oven_bake` (6), `oven_roast` (8), `pan_fry` (4), `poach` (6), `pressure_cooker` (5), `simmer` (8), `slow_cooker` (8), `smoker` (5), `sous_vide` (7), `steam` (6). Nine are honest negatives with no leaf and are not in `methods:`:
- **`charcoal_grill`** — searches in EN, DE, SV/DA/NO, PL/CS/RU, ZH and TR/ES on 2026-12-22 found only 3 credible charcoal/wood-fire goose-leg records: Kitchen Bastards (Austria, charcoal kettle, 88–92 °C core), Grillfürst Magazin "Gänsekeule grillen" (Germany, Kugelgrill guide with a recipe, 80–85 °C), and Hank Shaw "Teriyaki Duck Legs" (US, braise then charcoal char, no core figure). Below the 4-record floor; no leaf.
- **`cure`** — searches in 13 languages on 2026-12-22 found only 3 credible raw cured goose-leg pages: Hank Shaw's prosciutto d'oca (B), The Wandering Eater's 臘鹅腿 (A) and the Labna/Anna Campos kosher goose-leg prosciutto (B). Other hits were cure-then-braise, confit, breast prosciutto or whole-goose cures. Below the 4-record floor; no leaf.
- **`deep_fry`** — searches in 15 languages on 2026-12-22 found no qualifying submerged-oil goose-leg recipe beyond borderline confit-then-fry croquettes and a pan-fry page titled "deep oil". No leaf.
- **`oven_broil`** — searches in EN, DE, ZH, RU, TR, FR, PL, ES and SV on 2026-12-22 found every goose-leg page using the broiler only as a short final crisp (→ `oven_roast` or `braise`); the only broiler-main text is a Victorian leftover dish without quantities. No leaf.
- **`pan_sear`** — searches in 16 languages on 2026-12-22 found 1 credible record only (Carrefour Kitchen 香煎鵝腿, iCook 81218); everything else was a sear before braise or roast, or another cut. Below the 4-record floor; no leaf.
- **`salt_bake`** — searches in 17 languages on 2026-12-22 found 1 credible record only (Karol Okrasa, Odcinek 107, salt-baked goose legs with kale and mushrooms); other hits were salt-baked duck, chicken, lamb, whole goose or salt cures. Below the 4-record floor; no leaf.
- **`saute`** — searches in 9 language groups on 2026-12-22 found 1 credible recipe only (Jörg Ilzhöfer, SWR4, Express-Gänsefleisch mit Nudeln); everything else was braise, skillet-fry, confit, roast or breast. Below the 4-record floor; no leaf.
- **`stir_fry`** — searches in EN, ZH, VI, KO, JA, RU, DE and others on 2026-12-22 found no credible wok stir-fried goose-leg recipe; the only page titled "Goose Leg Stir-Fry" smokes the legs then crock-pots them. No leaf.
- **`whole_roast`** — searches in EN, DE, SV/DA/NO, PL/CS/RU, ZH and TR/ES on 2026-12-22 found no credible spit, rotisserie or upright whole goose-leg recipe: every such hit cooks a whole goose (`whole_goose`) or another bird. No leaf.

## What this pass changed (2026-12-22)

- Rebuilt the old-format `braise` leaf: 6 HEAD records kept verbatim under the trust rule (one `**Tradition**` line added under each `**Inspired by**` line), the HEAD `## Styckesprofil` body kept byte-identical, 2 new records added (6 → 8 records on 8 distinct URLs; Groups A ×1, B ×6, D ×1). Its 1 numeric source is record 5; records 4 and 5 are flagged.
- Rebuilt the old-format `oven_roast` leaf: 4 HEAD records kept verbatim under the trust rule (one `**Tradition**` line added under each `**Inspired by**` line), the HEAD `## Styckesprofil` body kept byte-identical, 4 new records added (4 → 8 records on 8 distinct URLs; Groups A ×2, B ×4, D ×2). Its 1 numeric source is record 3; records 3, 4 and 5 are flagged.
- Added 13 new leaves fetched 2026-12-22: `air_fryer` (6), `boil` (4), `confit` (8), `grill` (5), `oven_bake` (6), `pan_fry` (4), `poach` (6), `pressure_cooker` (5), `simmer` (8), `slow_cooker` (8), `smoker` (5), `sous_vide` (7), `steam` (6).
- Method survey complete: `methods:` 2 → 15 (sorted), `cooking_methods_researched` 0 → 15; `quality_assessed` → 2026-12-22; `culinary_groups:` [] → [A, B, C, D]; HEAD `name_sv`/`name_da`/`doneness:`/`usda_safe_*`/`recommended_doneness`/rest 10–15/carryover 4, the HEAD `## Cut profile` paragraphs and the HEAD `## Styckesprofil` are unchanged. The manifest version is not touched.
- Nine honest negatives with no leaf: `charcoal_grill`, `cure`, `deep_fry`, `oven_broil`, `pan_sear`, `salt_bake`, `saute`, `stir_fry`, `whole_roast` (not in `methods:`).
- Parallel-write overlaps resolved: the Gotovim-Doma Russian honey-glazed leg page is counted in `boil` (record 1), with `poach` and `pan_fry` logging it as yielded; the MeatEater Barbecue Goose Legs page is held in no leaf after the `pressure_cooker` / `slow_cooker` parallel write (both log it as yielded and as a held lead); the newly added records carry no cross-leaf duplicate URL.
- The cut's evidence table, Research-files table and names index are generated by script from the leaves' evidence tables, count lines and `## Verified language names` bullets (script removed after generation).

## Open gaps

### Improvement priorities

1. **Numeric evidence is thin.** 2 numeric sources in the whole cut (`braise` 5 and `oven_roast` 3), one in each of two leaves; all 15 leaves keep `## Temperature evidence — the consensus gate is not met`, and 13 leaves have no numeric source at all. 14 records print one pull/core figure, 7 a bath figure (all `sous_vide`) and 71 print no figure.
2. **Flagged figures.** 16 records in 7 leaves print a meat or bath figure below 74 °C or above 82 °C: `air_fryer` 1, 2, 3; `braise` 4, 5; `grill` 1, 2, 3; `oven_bake` 3; `oven_roast` 3, 4, 5; `slow_cooker` 2; `sous_vide` 1, 6, 7. Above 82 °C: the 80–85 °C tenderness band (`braise` 5, `oven_roast` 3, 4 and 5, `grill` 1–3, `oven_bake` 3, flagged at the 85 °C top) and `air_fryer` 1–3 (85–90 °C or about 90 °C). Below 74 °C: `braise` 4 (70 °C end-of-braise stage), `slow_cooker` 2 (165 °F / 73.9 °C pull, 0.1 °C under the floor) and `sous_vide` 1 (73.9 °C bath), 6 (70 °C table option) and 7 (70 °C first stage).
3. **Group coverage.** A ×8, B ×65, C ×1, D ×20. Group A is absent from `air_fryer`, `boil`, `confit`, `grill`, `oven_bake`, `poach`, `pressure_cooker`, `simmer`, `slow_cooker`, `sous_vide`; Group B is absent from `pan_fry`; Group C is absent from `air_fryer`, `boil`, `braise`, `confit`, `grill`, `oven_bake`, `oven_roast`, `pan_fry`, `poach`, `pressure_cooker`, `slow_cooker`, `smoker`, `sous_vide`, `steam`; Group D is absent from `grill`, `slow_cooker`, `steam`. Single-group leaves: `grill` (B), `slow_cooker` (B). Absences are unproven, not proven negative.
4. **Thin leaves.** `boil` (4), `pan_fry` (4), `grill` (5), `pressure_cooker` (5), `smoker` (5) sit at the 4-record floor; `boil` and `pan_fry` met only the floor.
5. **Honest negatives.** `charcoal_grill`, `cure`, `deep_fry`, `oven_broil`, `pan_sear`, `salt_bake`, `saute`, `stir_fry` and `whole_roast` have no leaf and are not in `methods:`; the method sweep gives the reasons. Retry leads: a fourth charcoal-kettle goose-leg recipe (`charcoal_grill`); a fourth raw cured goose leg (`cure`); the Karol Okrasa salt-baked leg (Odcinek 107) for `salt_bake`; the Carrefour iCook 81218 leg for `pan_sear`; the SWR4 Express-Gänsefleisch page for `saute`.
6. **Boundary with sibling cuts and inside the cut.** The goose breast belongs to `goose_breast`, the thigh alone to `goose_thigh` and the whole goose to `whole_goose`; this cut counts the whole leg, leg quarter, drumstick and leg pieces on the bone. Two pre-existing HEAD overlaps are carried from HEAD: `die-frau-am-grill.de/gaensekeulen-rezept` (`braise` 4) is also counted in `goose_thigh-braise.md`, and `polishyourkitchen.com/polish-roasted-goose-legs-gesie-nogi` (`oven_roast` 1) in `goose_thigh-oven_roast.md`. Thin internal boundaries, all declared in the leaves: `braise` vs `poach` vs `boil` vs `simmer` vs `steam` (boil-then-finish cooks stay in `boil`, poach-then-roast in `poach`); `pan_fry` vs `pan_sear`; `oven_roast` vs `oven_bake`; `smoker` vs `grill`; `confit` vs `sous_vide`; `pressure_cooker` vs `slow_cooker`. Several leaves count brand or editorial pages without a named human byline (declared in each record) and some print seasonings without amounts, as the page does.
7. **Old records not re-opened.** The 10 HEAD records (`braise` records 1–6 and `oven_roast` records 1–4) were kept verbatim under the trust rule and their pages were not fetched again; one `**Tradition**` line was added to each. These ten records predate `**Temperature guidance**` and `**What the source adds**` and are kept without them. No HEAD record is un-URLed. Both HEAD `## Styckesprofil` bodies are byte-identical. The HEAD cut profile paragraph that calls the method survey open is kept verbatim under the trust rule; the sweep is now complete as the paragraphs and tables above state.
8. **Held leads.** Notable pages found but not counted: `themeateater.com/cook/recipes/barbecue-goose-legs-recipe` (Danielle Prewett, MeatEater; crock-pot main cook with a pressure-cooker footnote — held in no leaf after the parallel write); `gotovim-doma.ru/recipe/6436-medovyye-gusinyye-nozhki` (counted in `boil` 1); `gastronom.ru` "гусиные ножки с луковым песто" and `andrestover.com` long-roasted goose leg (held at the `oven_roast` cap); `aufgetischt.net` and other charcoal leads; the salt-bake, pan-sear, saute and cure retry leads above; and the unread leads logged in each leaf's search log.
9. **Searches not completed.** Several leaves record held or unsearched queries as unproven rather than proven negatives (for example Group C gaps in most leaves and Group A gaps in most leaves; a few late query rounds were rate-limited); each leaf's examined-and-not-counted list names the rejected cards and URLs.

