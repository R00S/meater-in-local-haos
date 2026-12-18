<!-- KCE:CUT
type: cut
slug: swordfish
name: Swordfish Steak
name_sv: Svärdfisk
name_da: Sværdfiskebøf
category: fish
meat: other_sea_fish
cut_type: Other Sea Fish
culinary_groups: []
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- charcoal_grill
- grill
- pan_sear
- oven_bake
- braise
- sous_vide
doneness:
- name: medium
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
- name: well_done
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 66
  max_f: 150
  usda_safe: true
  recommended: true
cooking_methods_researched: 0 # Surveyed 2026-12-18: six methods have leaves (charcoal_grill, grill, pan_sear, oven_bake, braise, sous_vide). Poach, steam, pan_fry, smoker, air_fryer and oven_broil were searched or noted without a qualifying full leaf, so the field stays 0.
quality_assessed: 2026-12-12
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 2
-->
# Swordfish Steak — Cut Overview

## Cut profile

Swordfish (*Xiphias gladius*, Italian: pesce spada, Turkish: kılıç balığı, Swedish: svärdfisk, Spanish: pez espada) is a large, apex-predator, open-ocean fish found across tropical and temperate seas. Its flesh is uniquely dense, compact, and non-flaking — unlike the laminar flake structure of most fish, swordfish flesh is organised in coarse, meaty segments similar in texture to tuna or veal, which means it holds together under direct high heat instead of breaking apart. The flesh is white-to-pale-pink when raw, turning creamy-white and opaque when cooked. Fat content is moderate and distributed throughout, making it more forgiving than lean white fish.

Retail swordfish comes as cross-cut steaks (2–3 cm thick) containing the characteristic central grey-brown blood line, which is edible but stronger in flavour; it can be cut away if preferred. Internal temperature targets: pull at 52–57 °C for medium-rare (slightly translucent centre, preferred by Italian/Mediterranean cooks); 57–60 °C for medium. USDA minimum: 63 °C (145 °F).

Per-method application of the temperature evidence (each leaf carries its own consensus):

- **Pan sear** (7 records): European and American cluster 52–60 °C, American band to 63 °C — four numeric, three time-judged (Spanish, Turkish, Japanese).
- **Grill** (5 records): 54–63 °C observed; thermometer-guided pull 54 °C, time-guided sources cook "through", Swedish fillet record gives no temperature.
- **Charcoal grill** (4 records): measured cluster 54–58 °C (SnS 54–57 °C, Sixt 55–58 °C), retail voice 63 °C.
- **Oven bake** (4 records): only measured band 60–63 °C (Greek *plaki*); others timed 15–25 min, "cooked through".
- **Braise** (4 records): only measured value 60 °C (Chinese red braise); moist-heat endpoints are texture-based.
- **Sous vide** (5 records): bath cluster 54.4–55.5 °C, outliers 49 °C and 59 °C — full observed span 49–59 °C.

## Styckesprofil

Svärdfisk (*Xiphias gladius*) är en stor rovfisk från tropiska och tempererade hav, i Sverige vanligast som frysta biffar. Köttet är unikt tätt och kompakt, delat i grova köttiga segment som liknar tonfisk eller kalvkött snarare än vit fisk — det flagar inte och är ett av få fiskstycken som kan behandlas som en köttstek. Skär alltid tvärs mot fibern och grilla eller stek den på hög värme; den tål direkt grillvärme utan att falla isär och har högre temperaturtolerans än vanlig vitfisk. Är biffen för tunn blir den torr, så välj tjocka skivor och ta dem av värmen medan mitten fortfarande är glansig. Sonden sticks horisontellt in i den tjockaste delen.

## Research files by cooking method

| Method | Leaf file | Records | Numeric | Groups | Status |
|---|---|---|---|---|---|
| Pan sear | [swordfish-pan_sear.md](./swordfish-pan_sear.md) | 7 | 4 | A, B, C | ⚠️ 7 records, gate met; Group D absent; duplicate British tradition recorded |
| Grill | [swordfish-grill.md](./swordfish-grill.md) | 5 | 1 | A, B, C, D | ⚠️ 5 records, gate met; numeric below gate |
| Charcoal grill | [swordfish-charcoal_grill.md](./swordfish-charcoal_grill.md) | 4 | 3 | B, C | ⚠️ 4 records, gates met; Groups A and D absent |
| Oven bake | [swordfish-oven_bake.md](./swordfish-oven_bake.md) | 4 | 1 | A, B, D | ⚠️ 4 records, gate met; Group C absent; numeric below gate |
| Braise | [swordfish-braise.md](./swordfish-braise.md) | 4 | 1 | A, B, C | ⚠️ 4 records, gate met; Group D absent; numeric below gate |
| Sous vide | [swordfish-sous_vide.md](./swordfish-sous_vide.md) | 5 | 5 | B | ⚠️ 5 records, gate met; Group B only |
| **Total** | **6 leaves** | **29** | **15** | **A, B, C, D** | 6 of 6 declared leaves present |

Counts read from the six leaf files after the 2026-12-18 pass: **29 records**, **15 numeric sources** (pan_sear 4, grill 1, charcoal_grill 3, oven_bake 1, braise 1, sous_vide 5) and **14 non-numeric comparators**. The pass added 3 fetched records (Reşat Balık Şefleri Turkish and Orange Page / 小林まさみ Japanese to `pan_sear`; Köket.se / Leila Lindholm Swedish to `grill`), added `culinary_groups` and Tradition lines to every leaf, fixed the Swedish spelling *svärdfisk*, corrected the old `white_fish/` path in `pan_sear`, added Collection status, search logs, `## Limits` and PARTIAL markers, and removed the old conformance markers.

## Temperature consensus

The numeric records cluster at 49–63 °C with most sources just above the cut's `medium` band:

- **Pan sear** has four figures: BBC Good Food 52–57 °C and 57–60 °C, Giallozafferano 55–58 °C, Epicurious 54–63 °C band; the Spanish, Turkish and Japanese records state no internal temperature.
- **Sous vide** has five: 49 °C and 54.4–55.5 °C bath settings and the German 59 °C, the widest span in the cut.
- **Charcoal grill** has three: SnS 54–57 °C, Thomas Sixt 55–58 °C, North Coast 63 °C.
- **Oven bake** has one: Greek *plaki* 60–63 °C.
- **Braise** has one: Anova red braise 60 °C.
- **Grill** has one: Girl With The Iron Cast 54 °C pull with bands to 63 °C.

The cut's `well_done` target of 63 °C is stated by the retail and safety-aligned sources, while the professional cluster sits at 54–58 °C in the `medium` band. The disagreement is recorded, not averaged; each leaf states its own numeric gate and consensus.

## Summary

Swordfish is cooked here six ways: pan sear, grill, charcoal grill, oven bake, braise and sous vide. The six leaves hold **29 records** across all four culinary groups. The 2026-12-18 pass added 3 fetched records (Turkish and Japanese pan-sear records, and a Swedish grilled-fillet record), added `culinary_groups` and Tradition lines to every leaf, fixed the old path and Swedish spelling, and added the missing collection status, search logs, limits and markers. Still no production leaf for stewed white-fish recipes in Russian was found, so Group D stays confined to the grill and oven-bake leaves. `cooking_methods_researched` stays 0 because the method survey is open.

## Collection status

| Item | Value |
|---|---|
| Records | 29 across six leaves (pan_sear 7, grill 5, charcoal_grill 4, oven_bake 4, braise 4, sous_vide 5) |
| Method leaves | 6 files, all registered in `methods:` |
| Culinary groups | A, B, C, D across the leaves; cut own recipes `[]` |
| Numeric sources | 15 (pan_sear 4, grill 1, charcoal_grill 3, oven_bake 1, braise 1, sous_vide 5) |
| Non-numeric comparators | 14 (pan_sear 3, grill 4, charcoal_grill 1, oven_bake 3, braise 3) |
| Reviewer sign-off | signed off 2026-12-18 (0 items) |

`cooking_methods_researched` is **0**: the 2026-12-18 pass added records but did not complete a method sweep. `poach` was noted as a possible lead; `steam`, `pan_fry`, `smoker`, `air_fryer` and `oven_broil` have no leaf and no qualifying full recipe in the leaves.

### Names for this cut in other languages — reference index

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| B | English | swordfish, swordfish steak | frontmatter name and recipes in the leaves (Saveur, Girl With The Iron Cast) | this cut |
| D | Swedish | svärdfisk | fetched Köket.se recipe *Grillad svärdfisk med Passion Island salsa* | this cut |
| D | Danish | sværdfisk, sværdfiskebøf | frontmatter `name_da` only; no fetched Danish page yet | this cut |
| B | German | Schwertfisch, Schwertfischfilet | fetched Thomas Sixt *Schwertfischfilet grillen* and Weber *Schwertfisch-Offensive* | this cut |
| B | Italian | pesce spada | fetched Giallozafferano *Pesce Spada in Padella con Capperi e Olive* | this cut |
| B | Spanish | emperador, pez espada | fetched Spain on a Fork *Emperador a la Plancha*; the cut profile uses *pez espada* | this cut |
| C | Turkish | kılıç balığı, kılıç | fetched Reşat Balık Şefleri, Yummy Istanbul and Yemek Sözlük recipes | this cut |
| A | Japanese | めかじき (mekajiki), カジキ | fetched Orange Page *カジキのソテー*; other Japanese pages use めかじき | this cut |
| D | Russian | рыба-меч, меч-рыба | fetched Povar.ru *Меч-рыба в духовке*; Tokyo Recipes Russian title uses рыба-меч | this cut |

## Method survey

`cooking_methods_researched: 0` records that the survey is still open. The 2026-12-18 pass retained the six leafed methods and added no new method. **Poach**, **steam**, **pan_fry**, **smoker**, **air_fryer** and **oven_broil** were considered but not registered because no leaf-qualifying source set was built this pass (no full recipe found in the searches that would justify a leaf).

## Open gaps

1. **`pan_sear` still fails the distinct-tradition gate.** Two of the seven records are British (BBC Good Food ×2); the leaf also lacks Group D. The new Turkish and Japanese records widen it to groups A, B and C.
2. **`grill` has one numeric source of five.** The new Swedish record is Group D but states no time or temperature. The leaf needs one numeric Group A or C record.
3. **`charcoal_grill` lacks Groups A and D.** Searches in Turkish, Japanese, Russian and Swedish found no qualifying new record; Groups B and C only.
4. **`oven_bake` lacks Group C and has one numeric source of four.** The Greek *plaki* source is a flagged method lead (it names halibut or cod).
5. **`braise` lacks Group D and has one numeric source of four.** Russian searches returned only generic white-fish stews; record 2 has no URL line in the earlier record (verification limit).
6. **`sous_vide` is Group B only, with four American records and one German.** No non-US/Canadian or Group A/C/D recipe was accepted this pass.
7. **No `poach`, `steam`, `pan_fry`, `smoker`, `air_fryer` or `oven_broil` leaf.** The method sweep is still open and `cooking_methods_researched` stays 0.
8. **Doneness conflict.** Numeric sources range 49–63 °C; the professional cluster sits at 54–58 °C while retail and safety sources state 63 °C.

## Data state and gaps

<!-- ledger-state: leaves=6 sources=29 silent=0 silent_leaves=0 methods=charcoal_grill,grill,pan_sear,oven_bake,braise,sous_vide -->

State on 2026-12-18: six leaves, 29 records, 15 numeric sources, 14 non-numeric comparators, all four culinary groups represented across the leaves (the cut itself has no own recipes, so `culinary_groups: []`).

| gap | status | evidence | effort | yield |
|---|---|---|---|---|
| `pan_sear_duplicate_tradition` | open | two British records (BBC Good Food ×2) | M | one new Group D pan-sear record |
| `grill_numeric_below_gate` | open | 1 numeric of 5; Swedish record gives no temperature | M | one numeric Group A or C grill record |
| `charcoal_grill_groups_ad_absent` | searched-negative | 4 records, Groups B and C only | M | one Group A or D charcoal record |
| `oven_bake_group_c_absent` | open | 4 records, Groups A, B, D; Greek lead names halibut/cod | M | one Group C oven-bake record |
| `braise_group_d_absent` | searched-negative | Russian searches found only other fish | M | one Group D braise record |
| `sous_vide_group_b_only` | searched-negative | 4 American, 1 German | M | a non-US sous-vide record |
| `method_survey_open` | open | `cooking_methods_researched: 0` | M | complete a method sweep |
| `doneness_conflict` | open | sourced 49–63 °C against 63 °C well-done target | M | a cut doneness note |
