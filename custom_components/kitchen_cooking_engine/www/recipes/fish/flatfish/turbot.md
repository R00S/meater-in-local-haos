<!-- KCE:CUT
type: cut
slug: turbot
name: Turbot
name_sv: Piggvar
name_da: Pighvar
category: fish
meat: flatfish
cut_type: Flatfish
culinary_groups: []
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- pan_sear
- oven_bake
- grill
- sous_vide
- steam
doneness:
- name: medium_rare
  target_c: 49
  target_f: 120
  min_c: 46
  min_f: 115
  max_c: 52
  max_f: 126
  usda_safe: false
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
cooking_methods_researched: 0 # Surveyed 2026-12-18: five methods have leaves (pan_sear, oven_bake, grill, sous_vide, steam). Poach has French leads but no leaf yet; air fryer, smoker, oven broil, braise and deep fry were not searched to a conclusion, so the field stays 0.
quality_assessed: 2026-05-31
rest_time_min: 0
rest_time_max: 3
carryover_temp_c: 2
-->
# Turbot — Cut Overview

## Cut profile

Turbot (*Scophthalmus maximus*, Swedish: piggvar, German: Steinbutt, French: turbot, Dutch: tarbot, Norwegian: piggvar) is a large, diamond-shaped flatfish of the family Scophthalmidae and one of the most prized and expensive food fish in Europe. It is found in the North Sea, Baltic Sea, and North Atlantic and is both wild-caught and farmed (mainly in Spain, France, and Norway). The flesh is brilliant white, very firm, lean (1–2 g fat per 100 g), and richly flavoured — considered by many chefs to be the finest European flatfish. Turbot is sold whole (2–8 kg) or as thick portioned fillets; the thick, gelatinous skin and bones are rich in collagen and add flavour when the fish is cooked on the bone. Pan-searing thick turbot fillets or steaks in butter until golden is the classic restaurant preparation (*turbot meunière*). Oven-roasting whole or portioned on the bone in butter is traditional in French and British fine dining. Grilling over charcoal is popular in Spain (*rodaballo a la parrilla*) and over coals in Turkey and Norway. Sous vide lets the cook set the core temperature across a 40–60 °C range, with 55 °C the common point, and whole-fish steaming at 80 °C in a combi oven is a modern Swedish restaurant method. Probe placement: insert from the thickest edge of the fillet or steak into the centre, avoiding the central bone on whole fish.

## Styckesprofil

Piggvar (*Scophthalmus maximus*) är en stor, diamantformad plattfisk och en av Europas dyraste och mest uppskattade matfiskar, med odling i Spanien, Portugal och Frankrike. Köttet är kritvitt, mycket fast, magert (1–2 g fett per 100 g) och rikt på smak, med tjocka muskelknippen som håller ihop vid tillagning. Den klassiska beredningen är hel, ugnsbakad eller grillad på benet, eller som tjocka filéer i panna med smör — köttet tål hög värme utan att falla sönder. Piggvaren kan också ångas hel i ugn med ångfunktion, och i Turkiet tillagas kalkan som täckt buğulama i ugn eller gryta. Piggvaren är klar när köttet släpper från benet och är ogenomskinligt ända in. Sonden sätts i den tjockaste delen ovanför ryggraden.

## Research files by cooking method

| Method | Leaf file | Records | Numeric | Groups | Status |
|---|---|---|---|---|---|
| Pan sear | [turbot-pan_sear.md](./turbot-pan_sear.md) | 5 | 1 | A, B, D | ⚠️ 5 records, gate met; numeric below gate; Group C absent |
| Oven bake | [turbot-oven_bake.md](./turbot-oven_bake.md) | 7 | 2 | A, B, C, D | ⚠️ 7 records, gate met; numeric below gate |
| Grill | [turbot-grill.md](./turbot-grill.md) | 6 | 1 | A, B, C, D | ⚠️ 6 records, gate met; numeric below gate |
| Sous vide | [turbot-sous_vide.md](./turbot-sous_vide.md) | 4 | 4 | B | ⚠️ 4 records, gate met; Groups A, C, D absent |
| Steam | [turbot-steam.md](./turbot-steam.md) | 4 | 1 | A, B, C, D | ⚠️ 4 records (new leaf), gate met; numeric below gate |
| **Total** | **5 leaves** | **26** | **9** | **A, B, C, D** | 5 of 5 declared leaves present |

Counts read from the five leaf files after the 2026-12-18 pass: **26 records**, **9 numeric sources** (pan_sear 1, oven_bake 2, grill 1, sous_vide 4, steam 1) and **17 non-numeric comparators**. The pass added the new steam leaf (4 fetched records), added 1 record to pan_sear, 3 to oven_bake, 1 to grill and 2 to sous_vide; it corrected the unsourced pull and serving temperatures in the earlier pan_sear and oven_bake records by replacing them with `not stated by source` and each page's own cue; added `culinary_groups`, tradition lines, collection status, limits, search logs and markers to every leaf; changed `white_fish/` paths to `flatfish/`; and removed the stale `CONFORMS TO TOR` markers. Earlier records were accepted as written except those inferred temperature steps.

## Temperature consensus

The numeric records cluster around the cut's `medium` and `medium_rare` bands, not its `well_done` target:

- **Sous vide** gives the widest range: Amazing Food Made Easy spans 40–60 °C (with 55.5 °C at "very flaky and/or firm" and 60 °C at "chewy"), Anova and Great British Chefs cook at 55 °C (30 and 12 minutes), and Cuisine basse température gives a 55–58 °C bath with a 48–59 °C core target. The bath is the final serving temperature in this method.
- **Pan sear** has one stated figure: Thomas Sixt gives 52–54 °C core for a whole pan-fried turbot, with 47–50 °C glassy and 58 °C and above dry; the French, British, Japanese and Danish pan-sear records state no internal temperature.
- **Oven bake** has two stated figures: Gallina Blanca gives at least 60 °C at the centre after 180 °C for 20–25 minutes, and homemade.ch gives an ideal 55–60 °C core at 160 °C for 25 minutes per 1.5 kg.
- **Grill** has one stated figure: Big Green Egg gives 55 °C in the thickest part; the Basque, French, Swedish, Indian and Turkish records state none.
- **Steam** has one stated figure: Johan Jureskog sets the thermometer to 50 °C in the thickest point along the backbone at 80 °C full steam; the Chinese, French and Turkish records state none.

There is a clear **doneness conflict** between the sourced practice and the cut's own `well_done` recommendation of 63 °C (USDA 145 °F): pan sear, sous vide, grill and steam all give 50–55 °C as the done point. The lower club is consistent with the cut's `medium_rare` (49 °C) and `medium` (54 °C) levels; the only higher figures are the Spanish oven minimum (60 °C) and the Swiss oven band (55–60 °C). The disagreement is recorded, not averaged. Several leaves remain below the three-numeric-source analysis gate, so no per-leaf range is claimed as a consensus.

## Summary

Turbot is cooked here five ways: pan sear, oven bake, grill, sous vide and steam. The five leaves hold **26 records** across all four culinary groups. The 2026-12-18 pass added the new steam leaf (Chinese xiachufang, French Régal, Turkish Hürriyet buğulama and Swedish Köket.se), added Turkish, Spanish, Swiss, German and British recipes to the other leaves, and corrected the inferred pull and serving temperatures in the earlier pan_sear and oven_bake records to `not stated by source` with each page's own cue. The numeric evidence is 9 of 26 records and points at 50–60 °C, below the cut's 63 °C well_done target; the grill and sous-vide leaves record 52–55 °C as their working figures. `cooking_methods_researched` stays 0 because the method sweep is open.

## Collection status

| Item | Value |
|---|---|
| Records | 26 across five leaves (pan_sear 5, oven_bake 7, grill 6, sous_vide 4, steam 4) |
| Method leaves | 5 files, all registered in `methods:` |
| Culinary groups | A, B, C, D across the leaves; cut own recipes `[]` |
| Numeric sources | 9 (pan_sear 1, oven_bake 2, grill 1, sous_vide 4, steam 1) |
| Non-numeric comparators | 17 (pan_sear 4, oven_bake 5, grill 5, steam 3) |
| Reviewer sign-off | signed off 2026-12-18 (0 items) |

`cooking_methods_researched` is **0**: steam was added this pass from four fetched recipes. Poach has French leads (for example poached turbot with hollandaise) but no leaf was built; air fryer, smoker, oven broil, braise and deep fry were not searched to a conclusion.

### Names for this cut in other languages — reference index

Every name below comes from a page fetched for this cut on 2026-12-18 or from an existing record in this tree.

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| B | English | turbot | frontmatter name; British and American recipes (Great British Chefs, Big Green Egg, Serious Eats) | this cut |
| D | Swedish | piggvar, piggvarsfilé | fetched Swedish recipes (Köket.se *Ångad hel piggvar*, *Ugnsbakad piggvar*; Sjöfolket; Tasteline) | this cut |
| D | Danish | pighvar | fetched Danish recipes (Madens Verden *Dampet pighvar*, *Pighvar med beurre blanc*) | this cut |
| D | Norwegian | piggvar | fetched Gladkokken grilled turbot recipe (*Grillet Piggvar*) | this cut |
| B | German | Steinbutt | fetched German and Swiss recipes (Thomas Sixt, homemade.ch, Pias Deli); Thomas Sixt also gives French *Turbot* and Spanish *Rodaballo* | this cut |
| B | French | turbot | fetched French recipes (Régal *Turbot à la vapeur de pamplemousse*; Cuisine basse température *Turbot cuisson sous vide*) | this cut |
| B | Spanish | rodaballo | fetched Spanish recipe (Gallina Blanca *Rodaballo al horno*) | this cut |
| B | Italian | rombo chiodato | existing GialloZafferano oven record in this tree | this cut |
| C | Turkish | kalkan, kalkan balığı | fetched Turkish recipes (Lezzet *Fırında Sebzeli Kalkan Balığı*, Hürriyet Lezizz *Sebzeli kalkan buğulama*, Leziz Yemeklerim *Kalkan Balığı Izgara*) | this cut |
| A | Chinese | 多宝鱼 (duōbǎoyú) | fetched xiachufang *清蒸多宝鱼* (steamed turbot) recipe | this cut |

Two cautions belong with the table. The fetched Chinese recipe titles the fish 清蒸多宝鱼 and the page prints no species line, so the index records the name as used by that source without asserting a species. The Japanese ヒラメ (hirame) in two older records is a flounder used as a regional flatfish equivalent, not this species, so no Japanese name is asserted for turbot.

## Method survey

`cooking_methods_researched: 0` records that the survey is still open. The 2026-12-18 pass searched the declared methods and added a new **steam** leaf from four fetched recipes (Chinese, French, Turkish, Swedish). **Poach** was confirmed as a method with French leads in the search but was not built into a leaf this pass. **Air fryer**, **smoker**, **oven broil**, **braise** and **deep fry** were not searched to a conclusion in this pass and no lead is claimed for them.

## Open gaps

1. **`pan_sear` is missing Group C and has one numeric source of five.** Thomas Sixt (German, Group B) states 52–54 °C; the other four state no internal temperature. Turkish *kalkan tavada* pages found were flour-dredged shallow-fried fish (pan-fry), not seared; a Group C seared-turbot record is still owed.
2. **`oven_bake` has two numeric records of seven, below the three-source analysis gate.** Gallina Blanca (Spain) gives at least 60 °C, homemade.ch (Switzerland) gives 55–60 °C; the other five state no internal temperature. Group C is present via Lezzet (Turkey); the Danish 220 °C record remains the hottest oven in the leaf against 160–200 °C elsewhere.
3. **`grill` has one numeric source of six.** Big Green Egg states 55 °C; the Basque, French, Swedish, Indian and Turkish records give no internal figure. The 55 °C figure stands 8 °C below the cut's 63 °C target and is part of the wider doneness conflict.
4. **`sous_vide` is Group B only.** Four numeric records, all bath settings from 40–60 °C, with 55 °C used by three of four; Groups A, C and D are absent after searches in Japanese, Chinese, Turkish, Swedish, Danish and Norwegian.
5. **`steam` is a new leaf with 4 records, Groups A, B, C and D, and one numeric source (50 °C).** The numeric gate is open. The Turkish buğulama is cooked covered in the oven at 175 °C; the leaf records it as the Turkish steam-braise method the source names.
6. **`poach` is a confirmed method with French leads but has no leaf yet.** French poached-turbot recipes were found in this pass (for example poached turbot with hollandaise); one new leaf (`steam`) was built this pass and `poach` was left for a later pass. Register and write it together with a second tradition next.
7. **Doneness conflict.** Numeric sources in grill (55 °C), steam (50 °C), pan sear (52–54 °C) and sous vide (55 °C common; range 40–60 °C) sit at 50–55 °C against the cut's `well_done` target of 63 °C. The cut's `medium_rare` (49 °C) and `medium` (54 °C) levels match more of the sourced practice than `well_done` does.

## Data state and gaps

<!-- ledger-state: leaves=5 sources=26 silent=0 silent_leaves=0 methods=pan_sear,oven_bake,grill,sous_vide,steam -->

State on 2026-12-18: five leaves, 26 records, 9 numeric sources, 17 non-numeric comparators, all four culinary groups represented across the leaves (the cut itself has no own recipes, so `culinary_groups: []`).

| gap | status | evidence | effort | yield |
|---|---|---|---|---|
| `pan_sear_group_c_absent` | searched-negative | five records, Groups A, B, D only; Turkish pan recipes are flour-fried | M | one Group C seared-turbot record |
| `oven_bake_numeric_below_gate` | open | 2 numeric of 7 (60 °C, 55–60 °C) | M | one more numeric oven record |
| `grill_numeric_below_gate` | open | 1 numeric of 6 (55 °C) | M | one more numeric grill record |
| `sous_vide_groups_acd_absent` | searched-negative | four records, all Group B | M | a Group A, C or D sous-vide record |
| `steam_numeric_below_gate` | open | 1 numeric of 4 (50 °C) | S | one more numeric steam record |
| `poach_leaf_owed` | open | French poached-turbot recipes found; no leaf built | M | a poach leaf with two or more traditions |
| `doneness_conflict` | open | sourced 50–55 °C against the cut's 63 °C well_done target | M | a cut doneness note |
