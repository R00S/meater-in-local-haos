<!-- KCE:CUT
type: cut
slug: chicken_wing
name: Chicken Wing
name_sv: Kycklingvinge
name_da: Kyllingevinge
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
cooking_methods_researched: 23 # 2026-12-22: 23 counted methods have a leaf; whole_roast surveyed as an honest negative
quality_assessed: 2026-12-22
rest_time_min: 2
rest_time_max: 3
carryover_temp_c: 2
culinary_groups: [A, B, C, D]
-->
# Chicken Wing — Cut Overview

## Cut profile

Chicken wings consist of three sections: the drumette (the single-bone upper section, anatomically the humerus), the flat/wingette (the two-bone middle section, radius and ulna), and the tip (the distal cartilaginous section with no significant meat). In retail, wings are sold whole or already split into drumettes and flats ("party wings"); tips are typically discarded or used for stock. The meat is dark meat, with more myoglobin, more intramuscular fat and more connective tissue than white-meat breast, and the high skin-to-meat ratio is the defining structural feature: wings have more skin per gram of meat than any other chicken part, so the quality of the skin is the primary determinant of the eating experience.

Because dark-meat chicken is safe at 165 °F (74 °C) and the thin wing bones conduct heat quickly, carryover after removal is small; HEAD sets it at 2 °C with a rest of 2–3 min.

**What this cut holds.** Twenty-three method leaves and **200 records on 200 distinct URLs**, across four culinary groups (A ×80, B ×76, C ×16, D ×28). The old cut held 4 leaves — `air_fryer` (4 records), `grill` (2), `oven_roast` (2) and an empty `smoker` stub — with 3 methods, in the old leaf format. Every leaf is now in the current format, and every surveyed method with 4 or more records has a leaf; `whole_roast` is an honest negative (no leaf, not in `methods:`).

**Relationship to sibling cuts and overlaps.** The counted URLs of all 23 leaves are unique across the whole recipe tree (tree-wide grep in `www/recipes/`, 2026-12-22): no wing record URL is counted in another leaf or cut. The HEAD intra-cut duplicate `https://africanbites.com/grilled-chicken-wings/` (old `air_fryer` record 3 and old `grill` record 2) is resolved: the URL is counted in `grill` (record 2) only and `air_fryer` lists it under examined-and-not-used.

**Temperature target and numeric convention.** The cut has two bands, both taken unchanged from HEAD: `safe` (**74–77 °C, target 74 °C / 165 °F**) and `dark_meat_optimal` (**74–82 °C, target 77 °C / 170 °F**; the cut recommends it). A *numeric source* prints a pull or core figure **and** a separate served or rested figure; a single pull or core figure is counted as pull/core; a sous-vide bath is counted as a bath figure; a record with neither is counted as no figure. Every figure below 74 °C or above 82 °C is flagged in its leaf. No record in this cut prints a separate served or rested figure, so the cut has 0 numeric sources and no leaf reaches the 3-source gate: all 23 leaves keep `## Temperature evidence — the consensus gate is not met`.

**Probe placement**: insert the probe into the thickest part of the drumette or the flat, away from the bone and not touching it; the thin bones read false-high or false-low. Pull at 74 °C (165 °F) as the floor; 77 °C (170 °F) is the cut's `dark_meat_optimal` target, and figures above 82 °C (180 °F) are flagged.

## Styckesprofil

Kycklingvingen består av tre delar: den övre enkelbenade delen, mittendelen med två ben och den köttfattiga spetsen som oftast går till buljong. I svensk butik säljs vingar hela eller delade, färska eller frysta, och det som avgör resultatet är skinnet — vingen har mer skinn per gram kött än någon annan del av kycklingen, och skinnet ska renderas och bli krispigt utan att köttet torkar. Mörkt kött och hög värme hör ihop här: grill, air fryer och het ugn passar bättre än låg temperatur. Måltemperatur i appen är 74 °C som lägsta nivå, 77 °C om du vill ha dem riktigt möra. Sond i den köttigaste delen, borta från benet.

## Summary

The chicken wing is cooked in **23 distinct methods** across four culinary groups in **200 fetched recipes** (23 leaves: Air Fryer 9, Boil 5, Braise 13, Charcoal Grill 11, Confit 10, Cure 8, Deep Fry 8, Grill 8, Oven Bake 9, Oven Broil 8, Oven Roast 8, Pan Fry 10, Pan Sear 9, Poach 8, Pressure Cooker 9, Salt Bake 4, Sauté 9, Simmer 10, Slow Cooker 8, Smoker 10, Sous Vide 9, Steam 9, Stir Fry 8). Groups: A ×80, B ×76, C ×16, D ×28. Every record was fetched and read on 2026-12-22 apart from the 7 old records carried from HEAD (3 in `air_fryer`, 2 in `grill`, 2 in `oven_roast`), which are kept as written under the trust rule.

Wing dark meat is forgiving, and the sources agree on the **74 °C / 165 °F** safety floor: 80 records print a single internal figure, most at 165 °F / 74 °C, and 13 leaves carry flags for figures outside the 74–82 °C band (`air_fryer`, `charcoal_grill`, `confit`, `cure`, `deep_fry`, `grill`, `oven_broil`, `oven_roast`, `pan_fry`, `pan_sear`, `poach`, `smoker`, `sous_vide`). `sous_vide` prints 9 bath figures and no meat pull, and 111 records print no figure at all, using time, colour, touch or clear-juice cues instead. No record prints a pull figure with a separate served or rested figure, so the numeric count is 0 and no leaf opens a `## Temperature consensus`.

## Temperature evidence

| Leaf | Records | Groups | Numeric sources (pull + served) | Other single pull/core figures | Bath figures | No figure | Stated targets (derived from the leaf evidence rows) |
|---|---|---|---|---|---|---|---|
| Air Fryer | 9 | A2, B4, C1, D2 | 0 | 8 | 0 | 1 | 1: 165 °F / 74 °C at the thickest part; 2: 165 °F / 74 °C; 3: ≥165 °F / 74 °C; 4: 82 °C next to the bone — inside the band, at its 82 °C top; 5: 70 °C at the bone — flagged 4 °C below the 74 °C floor; page names 80 °C for tenderness; 6: 165 °F / 74 °C before serving; 7: 165 °F / 74 °C in the largest piece; 9: 165 °F / 74 °C in the thickest part, without touching the bone; no figure: records 8 |
| Boil | 5 | A1, B3, D1 | 0 | 3 | 0 | 2 | 2: 165 °F / 74 °C in the notes and FAQ; boil card: 10–15 min until cooked through; 3: 165 °F in the thickest part, meat pulls from the bone; 4: 165 °F after 30 min gentle simmer; no figure: records 1, 5 |
| Braise | 13 | A7, B2, C2, D2 | 0 | 4 | 0 | 9 | 2: 165 °F / 74 °C internal; 3: 165 °F / ~75 °C internal (165 °F is 74 °C; page rounds to ~75 °C); 4: 165 °F / 74 °C in the FAQ; card gives 20 min covered simmer; 5: 165 °F / 74 °C on a probe thermometer; no figure: records 1, 6, 7, 8, 9, 10, 11, 12, 13 |
| Charcoal Grill | 11 | A1, B7, C1, D2 | 0 | 8 | 0 | 3 | 1: 180–185 °F / 82–85 °C final (165 °F / 74 °C intermediate) — top flagged 3 °C above the 82 °C top; 2: 165 °F / 74 °C; 5: at least 165 °F / 74 °C in every tested piece; 6: 75 °C final (70 °C intermediate — flagged 4 °C below the 74 °C floor); 8: 185 °F / 85 °C — flagged 3 °C above the 82 °C top (165 °F floor named); 9: 195–200 °F / 91–93 °C — flagged 9–11 °C above the 82 °C top; 10: 165 °F / 74 °C safe floor; 175–185 °F / 79–85 °C preferred — top flagged 3 °C above the 82 °C top; 11: 165 °F / 74 °C; no figure: records 3, 4, 7 |
| Confit | 10 | A4, B5, D1 | 0 | 1 | 0 | 9 | 3: 200 °F / 93 °C at the end of the 275 °F oil stage — flagged 11 °C above the 82 °C top; 9: none printed for meat; oil 70–75 °C, 30 min — 70 °C flagged 4 °C below the 74 °C floor; no figure: records 1, 2, 4, 5, 6, 7, 8, 10 |
| Cure | 8 | A3, B5 | 0 | 4 | 0 | 4 | 2: at least 165 °F / 74 °C internal; 3: 165 °F / 74 °C internal; 4: 170–175 °F / 77–79 °C internal; 5: 150 °F / 66 °C intermediate pull (flagged 8 °C below the 74 °C floor; finished to 165 °F / 74 °C in the fryer or on the grill); no figure: records 1, 6, 7, 8 |
| Deep Fry | 8 | A3, B2, C1, D2 | 0 | 5 | 0 | 3 | 1: 165 °F / 74 °C — the card prints "165°F or 75°C", conversion slip flagged; 2: 165 °F / 74 °C on an instant-read thermometer; 3: 165 °F / 74 °C at the centre; 4: 165 °F / 74 °C (in the tips and notes); 5: 165 °F / 74 °C (in the notes and FAQ); no figure: records 6, 7, 8 |
| Grill | 8 | A2, B3, C1, D2 | 0 | 5 | 0 | 3 | 2: 165 °F printed as 75 °C — conversion slip flagged (165 °F is 74 °C); 3: 165 °F / 74 °C in the centre of a few wings; 4: 165 °F / 74 °C; 5: 75 °C / 167 °F core temperature after rest — the page's only figure; 6: ≥80 °C / 176 °F at the end; no figure: records 1, 7, 8 |
| Oven Bake | 9 | A1, B2, C2, D4 | 0 | 1 | 0 | 8 | 3: 165 °F / 74 °C; no figure: records 1, 2, 4, 5, 6, 7, 8, 9 |
| Oven Broil | 8 | A1, B6, C1 | 0 | 5 | 0 | 3 | 2: 165 °F / 74 °C; 3: 165 °F / 74 °C; 4: 165 °F / 74 °C; 5: 165 °F / 74 °C minimum; 6: 160 °F / 71 °C — flagged 3 °C below the 74 °C floor; no figure: records 1, 7, 8 |
| Oven Roast | 8 | A2, B2, C2, D2 | 0 | 3 | 0 | 5 | 2: 70–75 °C at the bone — 70 °C flagged 4 °C below the 74 °C floor; 3: 165 °F / 74 °C, thermometer; 7: at least 74 °C / 165 °F at the thickest part; no figure: records 1, 4, 5, 6, 8 |
| Pan Fry | 10 | A4, B3, C2, D1 | 0 | 5 | 0 | 5 | 1: 165 °F / 74 °C (internal); 2: 165 °F / 74 °C printed as "165°F/75°C" — conversion slip flagged; 3: 165 °F / 74 °C floor; 9: 165 °F / 74 °C printed as "165F/75C" — conversion slip flagged; 10: 72 °C / 162 °F — flagged 2 °C below the 74 °C floor; no figure: records 4, 5, 6, 7, 8 |
| Pan Sear | 9 | A1, B4, C1, D3 | 0 | 4 | 0 | 5 | 1: 165 °F / 74 °C in the centres near the bone; 2: 185–190 °F / 85–88 °C — flagged 3–6 °C above the 82 °C top of the band; 3: 180 °F / 82 °C with a meat thermometer — at the top of the 82 °C band; 4: 175 °F / 79 °C in the FAQ — inside the band, 2 °C above the 77 °C target; no figure: records 5, 6, 7, 8, 9 |
| Poach | 8 | A7, B1 | 0 | 2 | 0 | 6 | 1: 165 °F / 74 °C safety note in the card; 3: 165 °F / 74 °C at the thickest drumette; notes prefer 175–185 °F / 79–85 °C, top flagged 3 °C above the band; no figure: records 2, 4, 5, 6, 7, 8 |
| Pressure Cooker | 9 | A5, B4 | 0 | 1 | 0 | 8 | 1: 165 °F / 74 °C minimum by instant-read thermometer after pressure cooking; no figure: records 2, 3, 4, 5, 6, 7, 8, 9 |
| Salt Bake | 4 | A4 | 0 | 0 | 0 | 4 | no figure: records 1, 2, 3, 4 |
| Sauté | 9 | A4, B4, D1 | 0 | 1 | 0 | 8 | 8: 175 °F / 79 °C core temperature, away from the bone (FAQ); no figure: records 1, 2, 3, 4, 5, 6, 7, 9 |
| Simmer | 10 | A7, B1, C1, D1 | 0 | 3 | 0 | 7 | 5: 75 °C away from the bone — inside the band, 1 °C above 74 °C floor; 6: 165 °F / 74 °C at the thickest drumette; 8: about 175 °F / 80 °C for texture — inside the band, 2 °C below 82 °C top; no figure: records 1, 2, 3, 4, 7, 9, 10 |
| Slow Cooker | 8 | A3, B5 | 0 | 7 | 0 | 1 | 1: 165 °F / 74 °C; 2: 165 °F / 74 °C; 3: 165 °F / 74 °C; 4: 165 °F / 74 °C; 5: 165 °F / 74 °C; 6: 165 °F / 74 °C; 7: 165 °F / 74 °C in the FAQ; no figure: records 8 |
| Smoker | 10 | A2, B6, C1, D1 | 0 | 7 | 0 | 3 | 1: 175 °F / 79 °C internal; 2: 165 °F / 74 °C in the smoker, then 175 °F / 79 °C after the crisp; 3: 155 °F / 68 °C intermediate — flagged 6 °C below the 74 °C floor; 165–170 °F / 74–76 °C final; 4: 155 °F / 68 °C intermediate — flagged 6 °C below the floor; 165 °F / 74 °C final; page notes 195–205 °F preferred; 5: 195 °F / 90.6 °C — flagged about 9 °C above the 82 °C top (stated range 175–200 °F / 79–93 °C); 6: 85–90 °C — flagged 3–8 °C above the 82 °C top; 8: 170 °F / 77 °C internal — the cut's 77 °C target; 9: none printed; smoke at about 70 °C for 40 min — smoke temperature flagged 4 °C below the 74 °C floor; no figure: records 7, 10 |
| Sous Vide | 9 | B6, D3 | 0 | 0 | 9 | 0 | 1 bath: 160 °F / 71 °C, 2 h; tested 150, 160, 165, 167, 170 and 185 °F (66–85 °C) for 1–3 h — 150 °F flagged 8 °C below the floor, 185 °F flagged 3 °C above the top; 2 bath: 145 °F / 63 °C option flagged 11 °C below the floor; 160 °F / 71 °C flagged 3 °C below; card prints 165 °F / 74 °C inside the band; 2½–3 h; 3 bath: 140 °F / 60 °C flagged 14 °C below the floor; 156 °F / 69 °C flagged 5 °C below; 2 h; 4 bath: 70 °C, 2 h; table 65 °C flagged 9 °C below the floor, 75 °C inside the band; 5 bath: 71 °C, about 4 h — flagged 3 °C below the floor; 6 bath: 71 °C, 2 h — flagged 3 °C below the floor; 74 °C, 1 h inside the band; 66 °C, 1 h flagged 8 °C below; 64–68 °C, 2–3 h flagged below; 7 bath: 64 °C / 147.2 °F, 2 h — flagged 10 °C below the floor; 8 bath: 64 °C / 147.2 °F, 2 h — flagged 10 °C below the floor; 9 bath: 72 °C, 2 h — flagged 2 °C below the floor |
| Steam | 9 | A8, B1 | 0 | 1 | 0 | 8 | 1: 165 °F / 74 °C internally — the cut's `safe` target; no figure: records 2, 3, 4, 5, 6, 7, 8, 9 |
| Stir Fry | 8 | A8 | 0 | 2 | 0 | 6 | 4: 165 °F / 74 °C (FAQ note; the safe floor); 5: 165 °F / 74 °C internal in the fried wing (the safe floor); no figure: records 1, 2, 3, 6, 7, 8 |
| **Total** | **200** | **A80, B76, C16, D28** | **0** | **80** | **9** | **111** | 0 + 80 + 9 + 111 = 200 |

## Research files by cooking method

| Method | Leaf file | Status |
|---|---|---|
| Air Fryer | `chicken_wing-air_fryer.md` | 9 records (A2, B4, C1, D2), 0 numeric, 8 pull/core, 0 bath, 1 none — 4-record floor met; all four groups; rebuilt old leaf (3 old kept and labelled, 1 HEAD record dropped as an overlap held in `grill`, 6 added); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Boil | `chicken_wing-boil.md` | 5 records (A1, B3, D1), 0 numeric, 3 pull/core, 0 bath, 2 none — 4-record floor met; Group C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Braise | `chicken_wing-braise.md` | 13 records (A7, B2, C2, D2), 0 numeric, 4 pull/core, 0 bath, 9 none — 4-record floor met; all four groups; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Charcoal Grill | `chicken_wing-charcoal_grill.md` | 11 records (A1, B7, C1, D2), 0 numeric, 8 pull/core, 0 bath, 3 none — 4-record floor met; all four groups; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Confit | `chicken_wing-confit.md` | 10 records (A4, B5, D1), 0 numeric, 1 pull/core, 0 bath, 9 none — 4-record floor met; Group C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Cure | `chicken_wing-cure.md` | 8 records (A3, B5), 0 numeric, 4 pull/core, 0 bath, 4 none — 4-record floor met; Groups C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Deep Fry | `chicken_wing-deep_fry.md` | 8 records (A3, B2, C1, D2), 0 numeric, 5 pull/core, 0 bath, 3 none — 4-record floor met; all four groups; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Grill | `chicken_wing-grill.md` | 8 records (A2, B3, C1, D2), 0 numeric, 5 pull/core, 0 bath, 3 none — 4-record floor met; all four groups; rebuilt old leaf (2 old kept and labelled, 6 added; holds the HEAD overlap URL also once listed in `air_fryer`); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Oven Bake | `chicken_wing-oven_bake.md` | 9 records (A1, B2, C2, D4), 0 numeric, 1 pull/core, 0 bath, 8 none — 4-record floor met; all four groups; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Oven Broil | `chicken_wing-oven_broil.md` | 8 records (A1, B6, C1), 0 numeric, 5 pull/core, 0 bath, 3 none — 4-record floor met; Group D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Oven Roast | `chicken_wing-oven_roast.md` | 8 records (A2, B2, C2, D2), 0 numeric, 3 pull/core, 0 bath, 5 none — 4-record floor met; all four groups; rebuilt old leaf (2 old kept and labelled, 6 added); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Pan Fry | `chicken_wing-pan_fry.md` | 10 records (A4, B3, C2, D1), 0 numeric, 5 pull/core, 0 bath, 5 none — 4-record floor met; all four groups; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Pan Sear | `chicken_wing-pan_sear.md` | 9 records (A1, B4, C1, D3), 0 numeric, 4 pull/core, 0 bath, 5 none — 4-record floor met; all four groups; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Poach | `chicken_wing-poach.md` | 8 records (A7, B1), 0 numeric, 2 pull/core, 0 bath, 6 none — 4-record floor met; Groups C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Pressure Cooker | `chicken_wing-pressure_cooker.md` | 9 records (A5, B4), 0 numeric, 1 pull/core, 0 bath, 8 none — 4-record floor met; Groups C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Salt Bake | `chicken_wing-salt_bake.md` | 4 records (A4), 0 numeric, 0 pull/core, 0 bath, 4 none — 4-record floor met; Groups B, C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Sauté | `chicken_wing-saute.md` | 9 records (A4, B4, D1), 0 numeric, 1 pull/core, 0 bath, 8 none — 4-record floor met; Group C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Simmer | `chicken_wing-simmer.md` | 10 records (A7, B1, C1, D1), 0 numeric, 3 pull/core, 0 bath, 7 none — 4-record floor met; all four groups; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Slow Cooker | `chicken_wing-slow_cooker.md` | 8 records (A3, B5), 0 numeric, 7 pull/core, 0 bath, 1 none — 4-record floor met; Groups C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Smoker | `chicken_wing-smoker.md` | 10 records (A2, B6, C1, D1), 0 numeric, 7 pull/core, 0 bath, 3 none — 4-record floor met; all four groups; old stub leaf (0 records in HEAD) filled to 10 records; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Sous Vide | `chicken_wing-sous_vide.md` | 9 records (B6, D3), 0 numeric, 0 pull/core, 9 bath, 0 none — 4-record floor met; Groups A, C absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Steam | `chicken_wing-steam.md` | 9 records (A8, B1), 0 numeric, 1 pull/core, 0 bath, 8 none — 4-record floor met; Groups C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Stir Fry | `chicken_wing-stir_fry.md` | 8 records (A8), 0 numeric, 2 pull/core, 0 bath, 6 none — 4-record floor met; Groups B, C, D absent; new leaf (all records fetched 2026-12-22); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Reviewer sign-off | Signed off 2026-12-22, Reviewer round 3 — cut and 23 leaves conform, 0 blocking items (round 1: WITHHELD with 6 small mechanical items — Reviewer row cells, Confit/Smoker Stated-targets flagged text, names index plain-text names, `poach` stale `boil` overlap text, Open gaps `salt_bake` author count, builder script removed; round 2: WITHHELD with 3 small mechanical items — cut typo, Summary leaf-list wording, `poach` stale uncertainty sentence) | — |

## Names for this cut in other languages — reference index

| Group | Language / region | Name | Leaf and records | Status |
|-------|-------------------|------|------------------|--------|
| A | Chinese | 胡椒鸡翅, 鸡翅; 鸡翅, 鸡翅膀, 蜂蜜鸡翅; 雞翼, 香煎, 香茅; bai shui zhu ji chi, 白水煮鸡翅, yim sui gai yik, 鹽水雞翼, zui ji, 醉雞, 醉鸡, Hua Diao, 花雕醉雞, 雞翼, 鸡翅; 鸡翅, 雞翼; 雞翼, 鸡翅, 雞中翼, 鹽焗雞翼, 鹽焗雞粉, 盐焗鸡粉, 粗鹽, 粗盐, 五香粉, 沙薑粉, 沙姜粉, 海鹽, 海盐, 砂紙, 砂纸, 玉扣紙, 玉扣纸; 三杯雞, 雞, 鸡; 可乐鸡翅, 鸡翅中, 鸡翅根, 鸡翅尖, Ke Le Ji Chi; 鸡翅, 豆豉, 豆酱; 豉椒雞翅, 鸡翅中, 豆豉, 唐芹, 椒鹽雞翼 | `braise` 1; `oven_roast` 4, 5; `pan_fry` 5; `poach` 1, 2, 3, 7, 8; `pressure_cooker` 9; `salt_bake` 1, 2, 3, 4; `saute` 2; `simmer` 5, 6; `steam` 5; `stir_fry` 3, 6 | this cut |
| A | Filipino | adobo, banana ketchup | `braise` 7 | this cut |
| A | Japanese | 手羽先, 塩手羽先; 下茹で; 鶏手羽元, 手羽元, 鶏手羽先, 手羽先, コンフィ, 手羽; 鶏手羽先, 手羽先, 手羽元, 塩水, 塩水漬け, 塩漬け, 塩抜き, ソミュール液, 熱乾, 燻製; 手羽先の唐揚げ; 手羽元, グリルチキン, グリル機能; 手羽先, 旨塩焼き; 手羽元, 鶏手羽元, カレー粉, 小麦粉; 鶏手羽先, 手羽先, 鶏手羽元, 手羽中, 手羽元, 圧力鍋, 圧力なべ, 香味煮, 味噌煮込み, 旨煮; 手羽先, 手羽先の塩焼き, 手羽先の甘辛焼き, 片栗粉; 手羽先, 手羽元, 手羽先の煮込み, 手羽元の照り煮, 手羽先のほろほろ照り煮, 鶏手羽先の煮込み, 煮物, 照り煮; 手羽先, 手羽元, 鶏手羽元, 燻製, 熱燻, さくら, スモークチップ, ザラメ; 手羽先, 鶏手羽先, 手羽先の豆豉蒸し | `air_fryer` 8; `boil` 1; `confit` 7, 8, 9; `cure` 6, 7, 8; `deep_fry` 3; `oven_broil` 8; `pan_fry` 7; `pan_sear` 5; `pressure_cooker` 6, 7, 8; `saute` 3, 4; `simmer` 1, 2, 3, 4; `smoker` 9, 10; `steam` 7, 8 | this cut |
| A | Korean | Yangneyom Chicken, yangnyeom; 닭날개, 닭, 날개, 간장, 조림; gochujang | `deep_fry` 4; `simmer` 10; `slow_cooker` 6 | this cut |
| A | Taiwanese | 三杯雞, 雞, 鸡 | `saute` 2 | this cut |
| A | Thai | padt pedt gai, pad krapow, kecap manis | `stir_fry` 1, 2 | this cut |
| A | Vietnamese | Gà Kho Gừng, gà kho gừng | `braise` 5, 6 | this cut |
| B | English | chicken wings, wingettes and drumettes, wing pieces, wing flats; chicken wings, whole chicken wings, split wings, wingettes and drumettes; chicken wings, party wings, flats and drumettes, flats and drums; chicken wings, party wings, flats and drumettes, split chicken wings, charcoal grill, two-zone; chicken wings, chicken wing confit, twice cooked chicken wing confit, confit chicken wings, drumettes, wing flats; chicken wings, brine, brined, dry brine, dry-brined; chicken wings, flats and drumettes, wing flats; chicken wings, wingettes and drumettes, whole chicken wings, drumettes and flappers, wings and tips separated; chicken wings, wing pieces, drumettes, flats; chicken wings, split chicken wings, party wings, flats and drumettes; chicken wings, whole chicken wings, wingettes and drumettes; chicken wings, whole chicken wings, chicken wing flats, drumettes and wingettes, chicken middle wings; chicken wings, wingettes and drumettes, flats and/or drums, tavuk kanat; chicken wings, whole chicken wings, flats and drumettes, mid-wings, poached chicken wings, drunken chicken; chicken wings, chicken wing pieces, drumettes and wingettes; chicken mid-joint wings, coarse salt, five-spice powder, salt-baked chicken powder, sand ginger sauce, parchment paper; chicken wings, party wings, skillet; chicken wings, chicken mid-joint wings, smothered chicken wings, simmered chicken wings; chicken wings, wingettes and drumettes, flats and drumettes, wing pieces; chicken wings, flats and drumettes, split chicken wings; chicken wings, drumettes and flats, whole chicken wings; chicken wings, split chicken wings, whole chicken wings, mid-joint, mid wings; chicken wings, wingettes and drumettes, mid wings, chicken wingettes, stir-fry, wok | `air_fryer` 1, 2, 3, 6, 7, 9; `boil` 2, 3, 4, 5; `braise` 2, 3, 4, 7, 8, 9, 10, 11; `charcoal_grill` 1, 2, 3, 4, 5, 6, 8, 9, 10, 11; `confit` 1, 2, 3, 4, 5, 6; `cure` 1, 2, 3, 4, 5; `deep_fry` 1, 2, 3, 4, 5, 6, 7, 8; `grill` 1, 2, 3, 4, 7, 8; `oven_bake` 1, 2, 3, 4; `oven_broil` 1, 2, 3, 4, 5, 6, 7; `oven_roast` 1, 3, 4, 5; `pan_fry` 1, 2, 3, 4, 6, 9; `pan_sear` 1, 2, 3, 4, 6; `poach` 1, 3, 5, 6, 8; `pressure_cooker` 1, 2, 3, 4, 5, 9; `salt_bake` 2, 3, 4; `saute` 1, 2, 8; `simmer` 5, 6, 7, 8, 10; `slow_cooker` 1, 2, 3, 4, 5, 6, 7, 8; `smoker` 1, 2, 3, 4, 5, 8; `sous_vide` 1, 2, 3, 7, 8; `steam` 1, 2, 3, 4, 5, 6, 9; `stir_fry` 1, 2, 3, 4, 5, 6, 7, 8 | this cut |
| B | French | confit; ailes de poulet aux légumes, terrine de volaille | `confit` 1, 7, 8, 10; `saute` 7 | this cut |
| B | German | Hähnchenflügel, Chicken Wings, Kerntemperatur, Räucherholz; Hähnchenflügel, Chicken Wings, Wasserbad | `smoker` 6; `sous_vide` 4 | this cut |
| B | Italian | ali di pollo in padella, alette | `saute` 6 | this cut |
| B | Spanish | alitas de pollo al ajillo, alitas de pollo troceadas, hecho por dentro | `saute` 5 | this cut |
| C | Nigerian (suya dish) | yaji, suya pepper | `air_fryer` 9 | this cut |
| C | Turkish | tavuk kanat, izgara tavuk kanat, pul biber; tavuk kanat, fırın poşeti; tavuk kanat, tavuk kanatlar, baget; tavuk kanat, kanat kızartma, salça, pul biber, tereyağı | `charcoal_grill` 5; `oven_bake` 9; `oven_roast` 6, 7; `pan_fry` 8 | this cut |
| D | Danish | cut's `name_da` is `Kyllingevinge`; kyllingevinger, vandbad | `sous_vide` 6 | this cut |
| D | Polish | skrzydełka, Skrzydełka z patelni, duszone z cebulą; skrzydełka, marynowane i podwędzane skrzydełka BBQ | `braise` 13; `charcoal_grill` 6 | this cut |
| D | Russian | Куриные крылышки тушеные, хмели-сунели; куриные крылышки, угольный гриль; куриные крылышки, крылышки куриные, конфи; куриные крылья, куриные крылышки, во фритюре, крылышки; куриные крылышки, пеллетный гриль, непрямой средний жар; куриные крылышки, куриные крылья, крылышки куриные, крылья; куриные крылышки, куриные крылья, на сковороде; куриные крылышки, куриные крылья, сковорода, духовка, фольга; куриные крылышки, куриные крылья, лук репчатый; куриные крылышки, крылышки в соусе, крылья, тушим; куриные крылышки, куриные крылья, горячее копчение, коптильня, щепа ольхи | `braise` 12; `charcoal_grill` 7; `confit` 10; `deep_fry` 7, 8; `grill` 6; `oven_bake` 5, 6, 7, 8; `pan_fry` 10; `pan_sear` 7, 8; `saute` 9; `simmer` 9; `smoker` 7 | this cut |
| D | Swedish | cut's `name_sv` is `Kycklingvinge`; kycklingvingar, innertemperatur, vingar; kycklingvingar, kärnvärme, efter vilotid, lönnröksmak, lönnsirapsglasyr; kycklingvingar; kycklingvingar, ugnssäker form, stekpanna; kycklingvingar, sous vide | `air_fryer` 4, 5; `grill` 5; `oven_roast` 2, 8; `pan_sear` 9; `sous_vide` 5, 9 | this cut |

**Evidence and caveats.** The rows are generated from the `## Verified language names` bullets of the 23 leaves (compiled 2026-12-22): each name is a term printed in a counted record (the bullet list includes dish names, cut names and, where the leaf printed them in the same bullet, ingredient or technique terms such as *pul biber* or 豆豉), and the leaf list gives the record numbers where the bullet cites them. Where a leaf's bullet printed a name without a record number, or printed a name only in search terms, the row does not cite it. No name was invented; search-term-only names and negative bullets ("no printed name") are not listed. The cut's `name_sv` is `Kycklingvinge` and `name_da` is `Kyllingevinge`.

## Method sweep (2026-12-22)

All 24 sibling methods present in the recipe tree were surveyed, one Research agent per method. Twenty-three have a leaf: `air_fryer` (9), `boil` (5), `braise` (13), `charcoal_grill` (11), `confit` (10), `cure` (8), `deep_fry` (8), `grill` (8), `oven_bake` (9), `oven_broil` (8), `oven_roast` (8), `pan_fry` (10), `pan_sear` (9), `poach` (8), `pressure_cooker` (9), `salt_bake` (4), `saute` (9), `simmer` (10), `slow_cooker` (8), `smoker` (10), `sous_vide` (9), `steam` (9), `stir_fry` (8). One is an honest negative: **`whole_roast`** — see Open gaps.

## What this pass changed (2026-12-22)

- Rebuilt the 3 old-format leaves in the current format with their HEAD `## Styckesprofil` prose kept byte-identical and their 7 HEAD records kept: `air_fryer` 4 → 9 (one HEAD record dropped as an overlap held in `grill`), `grill` 2 → 8, `oven_roast` 2 → 8. Filled the empty `smoker` stub (0 → 10) with a fresh Swedish Styckesprofil.
- Added 19 new leaves fetched 2026-12-22: `boil` (5), `braise` (13), `charcoal_grill` (11), `confit` (10), `cure` (8), `deep_fry` (8), `oven_bake` (9), `oven_broil` (8), `pan_fry` (10), `pan_sear` (9), `poach` (8), `pressure_cooker` (9), `salt_bake` (4), `saute` (9), `simmer` (10), `slow_cooker` (8), `sous_vide` (9), `steam` (9), `stir_fry` (8).
- Method survey complete: `methods:` 3 → 23 (sorted), `cooking_methods_researched` set to 23; `quality_assessed` → 2026-12-22; `culinary_groups: [A, B, C, D]` added; HEAD `name_sv`/`name_da`/`doneness:`/`usda_safe_*`/`recommended_doneness`/rest/carryover unchanged.
- Resolved the HEAD intra-cut duplicate (`africanbites.com/grilled-chicken-wings/`, old `air_fryer` 3 and old `grill` 2): counted in `grill` only. At assembly, two new-pass duplicates were removed from the leaf that does not own the method: `boil` gave its 3 poached-wing URLs to `poach` (8 → 5 records, renumbered) and `saute` gave `vsegdavkusno.ru/recipes/kurinyie-kryilyishki-na-skovorode` to `pan_fry` (10 → 9 records, renumbered); all four leaves log it.
- Every leaf states its groups in `culinary_groups` and its numeric evidence in the evidence table; no leaf reaches the 3-numeric-source gate, so all 23 keep the gate-not-met heading.

## Open gaps

### Improvement priorities

1. **No numeric consensus anywhere.** Every leaf has 0 numeric sources; 80 records print one internal figure, 9 are `sous_vide` bath figures and 111 print no figure. No source prints a pull figure with a separate served or rested temperature.
2. **Flagged figures.** 13 leaves flag at least one figure outside the 74–82 °C band: `air_fryer` 1; `charcoal_grill` 5; `confit` 2; `cure` 1; `deep_fry` 1; `grill` 1; `oven_broil` 1; `oven_roast` 1; `pan_fry` 3; `pan_sear` 1; `poach` 1; `smoker` 5; `sous_vide` 9. The `sous_vide` baths sit mostly below the floor (60–70 °C) and are flagged there.
3. **Group coverage.** A ×80, B ×76, C ×16, D ×28. Group C is absent from `boil`, `confit`, `cure`, `poach`, `pressure_cooker`, `salt_bake`, `saute`, `slow_cooker`, `sous_vide`, `steam`, `stir_fry`; Group D is absent from `cure`, `oven_broil`, `poach`, `pressure_cooker`, `salt_bake`, `slow_cooker`, `steam`, `stir_fry`; Group A is absent from `sous_vide`. `salt_bake` (4 records, all Group A) and `stir_fry` (8, all Group A) are single-group leaves; `steam` is A8 B1, `poach` A7 B1, `braise` and `simmer` A7 each.
4. **Thin leaves.** Below 6 records: `boil` (5), `salt_bake` (4). `salt_bake` meets the 4-record floor with four Hong Kong/Hakka cards, three of them by the same author in one oven salt-bed shape; `boil` has 5 records after the duplicate removal.
5. **Honest negative — `whole_roast`.** No leaf, not in `methods:`. Whole wings baked whole are the same open oven roast as `oven_roast` (which already counts whole-wing cards), and the rotisserie/spit wing cards found are grill-basket cooks on split wings. No distinct whole-wing roast method with 4 qualifying records exists.
6. **Searches not completed.** Several researches were rate-limited or blocked on 2026-12-22 (Swedish, Danish, Polish, Turkish, Russian, Japanese and other queries in several leaves); each leaf logs its unsearched gaps as unproven rather than proven negatives. Per-leaf examined-and-not-used lists name the rejected cards and URLs.
7. **Old records not re-opened.** The 7 HEAD records in `air_fryer`, `grill` and `oven_roast` were kept as written under the trust rule; their pages were not fetched again this pass. One `grill` old record prints no figure in the leaf while the current page carries a 165 °F line; the old record is kept as written and the difference is logged in the leaf.
