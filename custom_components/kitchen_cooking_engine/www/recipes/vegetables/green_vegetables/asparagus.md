<!-- KCE:CUT
type: cut
slug: asparagus
name: Asparagus
name_sv: Sparris
name_da: Asparges
category: vegetables
meat: green_vegetables
cut_type: Green Vegetables
methods:
- air_fryer
- boil
- grill
- oven_roast
- saute
- steam
doneness:
- name: crisp_tender
  target_c: 85
  target_f: 185
  min_c: 80
  min_f: 175
  max_c: 90
  max_f: 195
  usda_safe: true
- name: tender
  target_c: 95
  target_f: 203
  min_c: 90
  min_f: 195
  max_c: 100
  max_f: 212
  usda_safe: true
  recommended: true
cooking_methods_researched: 1 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-12-28
rest_time_min: 0
rest_time_max: 1
carryover_temp_c: 1
culinary_groups: [A, B, C, D]
-->
# Asparagus — Cut Overview

## Cut profile

Asparagus (*Asparagus officinalis*) sautéed in a hot pan is the fastest preparation: 4–6 minutes over medium-high to high heat, producing tender-crisp spears with a lightly browned stem and vivid green colour. The pan must be large enough to hold all spears in a single layer, and the oil or butter must be hot before the asparagus goes in — otherwise the spears will steam rather than sauté. Pull temperature: 78–83 °C (172–181 °F) for tender-crisp asparagus, still with some bite. MEATER probe inserted along the long axis of the thickest spear.

## Styckesprofil

Sparris är en vårgrönsak som i Sverige är som bäst i maj och juni, och som säljs både grön och vit — den vita är samma skott men odlad under jord, mörare och mildare i smak. Stjälken är fast och träig vid basen och mör men knaprig i toppen, och den bryts enklast där den naturligt ger efter, ungefär en tredjedel upp. Grön sparris behöver bara några minuter i panna, ugn eller på grill — den ska vara genomvarm men fortfarande ha tuggmotstånd, och blir mjuk och tråkig om den får gå för långt. I svenskt kök serveras den med smör och parmesan, i ugnsplåt med citron eller som tillbehör till påskens fisk; den vita sparriseen kokas och serveras med smörsås eller hollandaise.

## Temperature evidence

The cut holds 31 records across six leaves on 31 distinct citations: 16 HEAD cookbook citations kept as written and 15 new records with a full `https://` URL, all fetched on 2026-12-28. Every printed thermal figure is recorded as printed, with both °F and °C where the source prints both. **Numeric sources (a pull figure and a numeric final serving figure): 16** — all HEAD: `grill` r1–r4, `oven_roast` r1–r4, `saute` r1–r4 and `steam` r1–r4. **Pull-only comparator: 0.** The 3-source consensus gate is met in four leaves (`grill` 82–88 °C, `oven_roast` 82–86 °C, `saute` 78–83 °C, `steam` 78–84 °C), so all four carry `## Temperature consensus`; `boil` (0 numeric) and `air_fryer` (0 numeric) do not. **Medium figures: 6** — `oven_roast` r5 (oven 200 °C) and r6 (oven 220 °C), and `air_fryer` r1–r4 (air-fryer 200, 400 °F with no °C printed, 204 and 205 °C). **Records with no printed degree at all: 9** — `grill` r5–r6, `saute` r5, `steam` r5 and `boil` r1–r5. **One figure per record:** each record is counted once even where the page prints both scales; `steam` r1 prints two pull bands in one record and is counted once. **Flagged records: 6** (see below). **Consensus leaves: 4** (four of six).

**Convention and ceiling.** The cut's HEAD `doneness` blocks are kept byte-identical: `crisp_tender` (target 85 °C / 185 °F, band 80–90 °C / 175–195 °F, `usda_safe: true`) and `tender` (target 95 °C / 203 °F, band 90–100 °C / 195–212 °F, `usda_safe: true`, `recommended: true`). The cut's highest declared ceiling is 100 °C (the `tender` band). The 16 printed probe figures (78–88 °C) sit below it: the highest, 88 °C (`grill` r1 and r2), is 12 °C below the 100 °C ceiling, so **no probe record is flagged as a proximity flag**. The figure span 78–88 °C lies across the two bands: `oven_roast` (82–86 °C) and `grill` (82–88 °C) sit inside `crisp_tender` (80–90 °C) and 2–8 °C under the `tender` floor; `saute` (78–83 °C) and `steam` (78–84 °C) start 2 °C under the `crisp_tender` floor and sit 7–12 °C under the `tender` band. **Medium settings sit above the 100 °C declared ceiling:** `oven_roast` r5 (200 °C) and r6 (220 °C) and `air_fryer` r1–r4 (200, 400 °F, 204 and 205 °C) are oven or air-fryer settings, not probe readings; the cut declares no medium band, so all six are flagged for visibility and not as probe breaches. No regulator (USDA or Livsmedelsverket) sets an internal-temperature safety floor for asparagus; the `usda_safe` flag on the bands is the HEAD value. **Flagged records: 6** (`oven_roast` r5, r6; `air_fryer` r1–r4; medium settings above the declared 100 °C probe ceiling, not probe readings).

| Source | Leaf | Country / tradition | Figure (as printed) | Method |
|---|---|---|---|---|
| Harumi Kurihara (HEAD) | `grill` r1 | JP / Japanese | 84–88 °C (183–190 °F) pull and served (numeric pair) | grill, 6–8 min |
| José Andrés (HEAD) | `grill` r2 | ES / Spanish | 84–88 °C (183–190 °F) pull and served (numeric pair) | grill, 6–8 min |
| Yotam Ottolenghi (HEAD) | `grill` r3 | Levantine–European (with doubt) | 82–86 °C (180–187 °F) pull and served (numeric pair) | grill, 6–8 min |
| Deborah Madison (HEAD) | `grill` r4 | US / American | 82–86 °C (180–187 °F) pull and served (numeric pair) | grill, 6–8 min |
| Sofra | `grill` r5 | TR / Turkish | no figure | oiled grill, about 4 min |
| Petra Lindstrand | `grill` r6 | SE / Swedish | no figure | grill or grill pan on high heat, about 2 min |
| Marcella Hazan (HEAD) | `oven_roast` r1 | IT / Italian | 82–86 °C (180–187 °F) pull and served (numeric pair) | oven 220 °C, 13–16 min |
| Madhur Jaffrey (HEAD) | `oven_roast` r2 | IN / Indian | 82–86 °C (180–187 °F) pull and served (numeric pair) | oven 220 °C, 15–18 min |
| Yotam Ottolenghi (HEAD) | `oven_roast` r3 | Levantine–European (with doubt) | 82–86 °C (180–187 °F) pull and served (numeric pair) | oven 220 °C, 15–18 min |
| José Andrés (HEAD) | `oven_roast` r4 | ES / Spanish | 82–86 °C (180–187 °F) pull and served (numeric pair) | oven 210 °C, 15–18 min |
| Nil Erdoğan | `oven_roast` r5 | TR / Turkish | no core figure; oven 200 °C printed (flagged: medium setting above the declared 100 °C ceiling, not probe) | oven 200 °C, 15–20 min |
| Sara Lindberg | `oven_roast` r6 | SE / Swedish | no core figure; oven 220 °C printed (flagged: medium setting above ceiling, not probe) | oven 220 °C, 12–15 min |
| Fuchsia Dunlop (HEAD) | `saute` r1 | CN / Chinese (Sichuan) | 80–83 °C (176–181 °F) pull and served (numeric pair) | wok stir-fry, 4–5 min |
| Julia Child (HEAD) | `saute` r2 | FR / French | 78–82 °C (172–180 °F) pull and served (numeric pair) | saute in butter, 5–7 min |
| Madhur Jaffrey (HEAD) | `saute` r3 | IN / Indian | 78–82 °C (172–180 °F) pull and served (numeric pair) | saute, 4–5 min |
| Harumi Kurihara (HEAD) | `saute` r4 | JP / Japanese | 80–83 °C (176–181 °F) pull and served (numeric pair) | butter saute, 4–5 min |
| Jonas Karlsson | `saute` r5 | SE / Swedish | no figure | hot pan, about 1 min per side |
| Julia Child, Bertholle & Beck (HEAD) | `steam` r1 | FR / French | 78–82 °C (172–180 °F) pull for tender-crisp and 82–85 °C (180–185 °F) for fully tender; served 78–82 °C (one record, two printed bands) | steam, 6–10 min |
| Fuchsia Dunlop (HEAD) | `steam` r2 | CN / Chinese | 78–82 °C (172–180 °F) pull and served (numeric pair) | steam, 5–7 min |
| Shizuo Tsuji (HEAD) | `steam` r3 | JP / Japanese | 78–82 °C (172–180 °F) pull and served (numeric pair) | steam, 5–7 min |
| Marcella Hazan (HEAD) | `steam` r4 | IT / Italian | 80–84 °C (176–183 °F) pull and served (numeric pair) | steam, 6–8 min |
| Jacob Holmström | `steam` r5 | SE / Swedish | no asparagus figure (the page's 150 °C is for browning the butter) | steam or glaze in a wide pan |
| Xueci Cheng | `boil` r1 | CN / Chinese | no figure | blanch 1½ min, ice bath |
| Gisella Salvati | `boil` r2 | IT / Italian | no figure | boil about 10 min |
| Funda / KochDichTürkisch | `boil` r3 | TR / Turkish | no figure | boil 10–15 min (or steam 20–30 min) |
| Pontus Frithiof | `boil` r4 | SE / Swedish | no figure | boil about 5 min |
| Jonas Dahlbom | `boil` r5 | SE / Swedish | no figure | blanch until slightly soft, ice bath |
| Lisa Bryan | `air_fryer` r1 | US / American | no core figure; air-fryer 390 °F / 200 °C printed (flagged: medium setting above the declared 100 °C ceiling, not probe) | air-fryer, 4–8 min |
| Natalya Drozhzhin | `air_fryer` r2 | US / American | no core figure; air-fryer 400 °F printed, no °C (flagged: medium setting above ceiling, not probe) | air-fryer, about 7 min |
| Maya Krampf | `air_fryer` r3 | US / American | no core figure; air-fryer 400 °F / 204 °C printed (flagged: medium setting above ceiling, not probe) | air-fryer, 3–10 min |
| Elizabeth Mervosh | `air_fryer` r4 | US / American | no core figure; air-fryer 400 °F / 205 °C printed (flagged: medium setting above ceiling, not probe) | air-fryer, 5–10 min |

The printed probe figures span 78 °C to 88 °C (172 °F to 190 °F): `saute` 78–83 °C, `steam` 78–84 °C (r1 with an 82–85 °C fully tender option), `oven_roast` 82–86 °C and `grill` 82–88 °C. The cut's HEAD bands are unchanged (`crisp_tender`: target 85 °C / 185 °F, band 80–90 °C / 175–195 °F; `tender`: target 95 °C / 203 °F, band 90–100 °C / 195–212 °F, `recommended: true`). The leaves record the probe figures and the medium settings as printed and do not convert or average them. Four leaves meet the 3-source gate; the medium records and the no-figure records are excluded from the ranges, and `boil` and `air_fryer` have no numeric source.

## Names for this cut in other languages

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| A | Chinese | 白灼芦笋 (báizhuó lúsǔn) | New `boil` r1 title "Blanched Asparagus Salad丨白灼芦笋" (Xueci Cheng / The Bittman Project) — blanched asparagus | this cut |
| A | Japanese | asupara / asuparagasu | HEAD `saute` r4 title "Asupara Bataa Itame (Japanese Butter-Sautéed Asparagus)" — asparagus | this cut |
| B | English | asparagus | Cut frontmatter `name: Asparagus`; all English record titles | this cut |
| B | French | asperges | HEAD `saute` r2 "Asperges Sautées au Beurre" and `steam` r1 "Asperges à la Vapeur, Sauce Hollandaise" | this cut |
| B | Italian | asparagi | HEAD `oven_roast` r1 "Asparagi al Forno" and `steam` r4 "Asparagi Conditi con Parmigiano"; new `boil` r2 "Asparagi lessi" | this cut |
| B | Spanish | espárragos | HEAD `grill` r2 "Espárragos a la Parrilla con Romesco" and `oven_roast` r4 "Espárragos Blancos al Horno" | this cut |
| C | Turkish | kuşkonmaz | New `grill` r5 "Izgara Kuşkonmaz", `oven_roast` r5 "Fırında Kuşkonmaz" and `boil` r3 "Sarımsaklı kuşkonmaz" (the page explains *kuşkonmaz* literally as "the bird does not sit on it") | this cut |
| D | Swedish | sparris | Cut frontmatter `name_sv: Sparris`; new `grill` r6 "Grillad grön sparris…", `oven_roast` r6 "Ugnsrostad grön sparris med parmesan", `saute` r5 "Stekt grön sparris", `steam` r5 "Ångad grön sparris…", `boil` r4 "Kokt sparris med hollandaisesås" and r5 "Kokt grön sparris med smörsås" | this cut |
| D | Danish | asparges | Cut frontmatter `name_da: Asparges` | this cut |

All ten rows rest on the cut's own frontmatter and records; no other language name is claimed, because Arabic, Hindi, Polish, Russian and Greek names were not looked up in a fetched source for this cut.

## Prominent recipes

### Blanched Asparagus Salad 丨 白灼芦笋 (Xueci Cheng, Chinese)
**Source**: bittmanproject.com; https://bittmanproject.com/recipe/blanched-asparagus-salad (published 29 May 2025; fetched 2026-12-28) · **Serves** 2
Thick green asparagus is blanched 1½ minutes, shocked in an ice bath, sliced lengthwise into ribbons and dressed with a hot oil poured over dried chilli and Sichuan peppercorns, light soy sauce, black vinegar, sugar and sesame oil. Stored as `boil` r1.

### Fırında Kuşkonmaz (inspired by Nil Erdoğan, Turkish)
**Source**: gastereamag.com; https://gastereamag.com/mevsiminde-kuskonmaz-tarifleri (published 21 May 2021; fetched 2026-12-28) · **Serves** not stated
A bunch of asparagus is tossed with olive oil, salt, pepper and optional garlic and roasted at 200 °C for 15–20 minutes, served with a strained-yoghurt and citrus sauce or a clarified-butter and lemon sauce. Stored as `oven_roast` r5.

### Ugnsrostad grön sparris med parmesan (Sara Lindberg, Swedish)
**Source**: koktips.se; https://koktips.se/ugnsrostad-gron-sparris-med-parmesan (published 27 June 2026, updated 27 November 2026; fetched 2026-12-28) · **Serves** 4
Green asparagus lies on baking paper, is tossed with olive oil, lemon juice, garlic powder, salt and pepper, topped with finely grated parmesan and roasted at 220 °C for 12–15 minutes. Stored as `oven_roast` r6.

### Sarımsaklı kuşkonmaz (Funda, KochDichTürkisch, Turkish)
**Source**: shop.kochdichturkisch.de; https://shop.kochdichturkisch.de/2023/04/tuerkischer-spargel-knoblauch-oel (page dated 28 February 2024; fetched 2026-12-28) · **Serves** 2
White asparagus is boiled 10–15 minutes (or steamed 20–30 minutes), cut in pieces and tossed 2–3 minutes in olive oil with sliced garlic, served with toasted pine nuts and pul biber as a warm meze. Stored as `boil` r3.

## Research files by cooking method

| Method | Leaf | Records | Traditions | Groups | Numeric sources | Status |
|---|---|---|---|---|---|---|
| Air Fryer | [Air Fryer](./asparagus-air_fryer.md) | 4 | US ×4 | B | 0 numeric; 4 medium (all flagged) | complete; no consensus; new leaf this pass; Groups A, C, D absent (honest negative) |
| Boil | [Boil](./asparagus-boil.md) | 5 | CN, IT, TR, SE ×2 | A, B, C, D | 0 numeric; 0 medium; 5 no figure | complete; no consensus; new leaf this pass |
| Grill | [Grill](./asparagus-grill.md) | 6 | JP, ES, Levantine–European (with doubt), US, TR, SE | A, B, C, D | 4 numeric pairs; 2 no figure | complete; consensus opened (82–88 °C) |
| Oven Roast | [Oven Roast](./asparagus-oven_roast.md) | 6 | IT, IN, Levantine–European (with doubt), ES, TR, SE | A, B, C, D | 4 numeric pairs; 2 medium (flagged) | complete; consensus opened (82–86 °C) |
| Sauté | [Sauté](./asparagus-saute.md) | 5 | CN, FR, IN, JP, SE | A, B, D | 4 numeric pairs; 1 no figure | complete; consensus opened (78–83 °C); no Group C |
| Steam | [Steam](./asparagus-steam.md) | 5 | FR, CN, JP, IT, SE | A, B, D | 4 numeric pairs; 1 no figure | complete; consensus opened (78–84 °C); no Group C |

All six declared methods have a leaf file and every leaf meets the 4–6-source collection floor (`grill` and `oven_roast` hold six, `boil` and `saute` and `steam` hold five, `air_fryer` holds four). `methods:` equals the leaves exactly: `air_fryer`, `boil`, `grill`, `oven_roast`, `saute`, `steam`. The method sweep on 2026-12-28 added two new method leaves and examined others that did **not** become leaves:

- `boil` — **registered and given a leaf this pass** (`asparagus-boil.md`, five records, Groups A–D). Qualifying named-author cards exist for boiled and blanched asparagus across traditions: Chinese blanched asparagus (bittmanproject.com), Italian *asparagi lessi* (burrofuso.com), Turkish *sarımsaklı kuşkonmaz* (shop.kochdichturkisch.de) and Swedish boiled asparagus with hollandaise (koket.se, two cards).
- `air_fryer` — **registered and given a leaf this pass** (`asparagus-air_fryer.md`, four records, Group B only). Four named-author American cards print full quantities and steps with an air-fryer setting; no named non-American card was found.
- `stir_fry` — not registered as a separate leaf. The Chinese wok stir-fry record (HEAD `saute` r1, Fuchsia Dunlop) is kept in `saute`; the Chinese cards found in this pass (e.g. tasteasianfood.com, curatedkitchenware.com) are wok sauté or scallion-oil dishes and no 4–6-source stir-fry-only set with named authors was built.
- `blanch` — not registered separately; blanching is the core of the new `boil` leaf (r1 Chinese 1½-minute blanch, r5 Swedish blanch-and-shock).
- `deep_fry` — examined and not registered: no qualifying set of deep-fried asparagus cards was built this pass (tempura and fried asparagus leads exist but were not fetched to a 4–6-source floor; logged in Open gaps).
- `pan_fry` — examined and not registered: Swedish and English pan-fried asparagus cards found in the search are either quick high-heat pan sautés (kept in `saute`, e.g. `saute` r5) or high-heat grill-pan cards (kept in `grill`, e.g. `grill` r6); no separate shallow-fry leaf was built.
- `braise`, `stew`, `simmer`, `microwave`, `pressure_cooker`, `slow_cooker`, `smoker`, `poach`, `sous_vide`, `oven_broil`, `charcoal_grill`, `confit`, `salt_bake` — not registered and not searched separately this pass; `charcoal_grill` is covered inside `grill` (the Turkish oiled grill and Swedish grill-pan cards). Dishes such as soups (Turkish *kuşkonmaz çorbası*), omelettes, tarts and salads without a blanched-asparagus base are dishes, not method leaves.

No empty leaf was created and no method without a qualifying 4–6-source leaf was added to `methods:`.

## Open gaps

### State of the cut — 2026-12-28 (first full pass)

Six leaves, six methods (`methods:` equals the leaves exactly). This pass rebuilt the four old leaves in the current format while keeping their HEAD cookbook records verbatim (one added `**Tradition**` line each) and their `## Cut profile` and `## Styckesprofil` byte-identical, added `culinary_groups` to the cut and all leaves, added `Tree position` tables at the top of all six leaves and corrected the stale `docs/recipe_research/` path, created the new `boil` and `air_fryer` leaves, added `culinary_groups: [A, B, C, D]` to the cut, `quality_assessed` → 2026-12-28, and the temperature evidence table, language index, Prominent recipes, Research files table, method sweep and cross-cut declaration:

1. `grill` went from four records to six: Sofra (Turkish, **Group C**) and Petra Lindstrand / Allt om Mat (Swedish, **Group D**). Records 1–4 kept verbatim (each with one `**Tradition**` line added). **`## Temperature consensus` opened** on the four numeric HEAD records (pull range 82–88 °C).
2. `oven_roast` went from four records to six: Nil Erdoğan / Gasterea (Turkish, **Group C**) and Sara Lindberg / Koktips (Swedish, **Group D**). Records 1–4 kept verbatim (one `**Tradition**` line added to each). **`## Temperature consensus` opened** on the four numeric HEAD records (range 82–86 °C). Two records are flagged (`r5`, `r6`, medium oven settings above the declared 100 °C ceiling).
3. `saute` went from four records to five: Jonas Karlsson / Martin & Servera (Swedish, **Group D**). Records 1–4 kept verbatim (one `**Tradition**` line added to each). **`## Temperature consensus` opened** on the four numeric HEAD records (range 78–83 °C).
4. `steam` went from four records to five: Jacob Holmström / Köket.se (Swedish, **Group D**). Records 1–4 kept verbatim (one `**Tradition**` line added to each). **`## Temperature consensus` opened** on the four numeric HEAD records (range 78–84 °C).
5. `boil` is a **new leaf** with five fetched records, all dated 2026-12-28: Xueci Cheng / The Bittman Project (Chinese, **Group A**), Gisella Salvati / Burrofuso (Italian, **Group B**), Funda / KochDichTürkisch (Turkish, **Group C**), Pontus Frithiof / Köket.se and Jonas Dahlbom / Köket.se (Swedish, **Group D** ×2). No record prints a degree.
6. `air_fryer` is a **new leaf** with four fetched records, all dated 2026-12-28 and all American (**Group B**): Lisa Bryan / Downshiftology, Natalya Drozhzhin / Momsdish, Maya Krampf / Wholesome Yum and Elizabeth Mervosh / Serious Eats. Each prints an air-fryer setting (flagged medium figures) and no internal temperature.

Still open, as search results rather than assertions:

1. **Group gaps in individual leaves**: `saute` and `steam` have **no Group C record**; `air_fryer` has **Group B only** (no A, C or D). Turkish sauté cards found were a first-name-only blog (held) and a German-language Turkish card whose asparagus is boiled first (stored in `boil`); no Turkish steamed-asparagus card with a named author was found. `oven_roast` and `grill` cover all four groups A–D; `boil` covers all four groups A–D. On the cut as a whole: A ×8, B ×12, C ×5, D ×6 = 31 records.
2. **Numeric gaps**: four leaves have a consensus table (3+ numeric sources each); `boil` has none (0 numeric sources) and `air_fryer` has none (0 numeric sources). All 16 numeric pairs are HEAD records; **no record fetched on 2026-12-28 prints an internal temperature or probe step** — the 15 new cards print oven or air-fryer settings, or no degree, and judge doneness by colour, a knife or fork, brown crisp tips or a short cooking time.
3. **Band-edge and ceiling notes**: the cut's HEAD `doneness` blocks are kept byte-identical. The 16 probe figures run 78–88 °C: the highest, 88 °C (`grill` r1 and r2), is 12 °C below the 100 °C `tender` ceiling, and the lowest, 78 °C (`saute` r2, r3; `steam` r1 lower band, r2, r3), is 2 °C below the 80 °C `crisp_tender` floor, so no probe record is flagged. The 6 medium figures (oven 200 and 220 °C; air-fryer 200, 400 °F, 204 and 205 °C) sit above the declared 100 °C probe ceiling; they are medium settings, not probe readings, and the cut declares no medium band, so all six are flagged. **Flagged records: 6.** No regulator (USDA or Livsmedelsverket) sets an internal-temperature safety floor for asparagus.
4. **Frozen-prose mismatch**: the cut's HEAD `## Cut profile` describes only sautéing in a hot pan and the frozen `## Styckesprofil` speaks of asparagus generally (grilled, in the oven, in the pan, boiled white asparagus with butter sauce); the cut now carries six leaves including air-frying, boiling, grilling, oven-roasting, sautéing and steaming. Both are kept byte-identical this pass as the rules require; rewriting the cut profile for the six-method cut needs an explicit decision outside this pass. The HEAD `saute` leaf profile was already rewritten from the cut's wording before this pass and is kept byte-identical to HEAD as the rule requires.
5. **Boundary notes in new records**: `grill` r5 (Turkish, Sofra magazine archive) is a simple oiled-grate card signed to the magazine archive, not a personal author byline, and prints about 4 minutes, turning once, without a temperature; `grill` r6 (Swedish, Allt om Mat) allows a grill pan or frying pan as well as the grill and is stored under `grill` for that high-heat route. `oven_roast` r5 (Turkish, Gasterea) gives the roast as a prose paragraph rather than numbered steps (the record's steps follow its order), gives the oil and seasoning without amounts, and is an article containing two recipes (a galette and the roast); `oven_roast` r6 (Swedish, Koktips) was published on 27 June 2026 and updated 27 November 2026. `saute` r5 (Swedish, Martin & Servera) has no publication date and no cooking times beyond about 1 minute per side, and is a quick smoking-hot pan fry. `steam` r5 (Swedish, Köket.se) prints no cooking time or prep time for the asparagus (only the 30-minute card total) and its 150 °C is for browning the butter, not the asparagus. `boil` r1 (Chinese, The Bittman Project) prints no prep time and serves the spears cold; `boil` r2 (Italian, Burrofuso) gives salt, oil and lemon without amounts; `boil` r3 (Turkish, KochDichTürkisch) is bylined with a first name only ("Funda") on the KochDichTürkisch site run by Orkide and Orhan Tançgil, and gives steaming (20–30 min) as an alternative while its primary route is boiling; `boil` r4 and r5 (Swedish, Köket.se) print no publication date, and r4 uses white asparagus while r5 uses green. `air_fryer` r1–r4 are all American, and `air_fryer` r2 prints only °F (400 °F, no °C); r4 notes its headnote was written by Leah Colins while the recipe was developed by Elizabeth Mervosh.
6. **Method leads not opened**: `deep_fry` (tempura and fried asparagus leads exist but no 4–6-source leaf was built); `stir_fry` (Chinese wok asparagus sits in `saute`); `pan_fry` (quick high-heat pan frying sits in `saute` and grill-pan frying in `grill`); `braise`/`stew` (dishes, not built this pass); `microwave`, `pressure_cooker`, `slow_cooker`, `smoker`, `poach`, `sous_vide`, `oven_broil`, `confit`, `salt_bake` not searched separately; `charcoal_grill` covered inside `grill`; soups, omelettes and salads that do not cook the asparagus as a standalone method are dishes, not method leaves. Held and rejected pages are listed in each leaf's search log (e.g. Turkish editorial cards without a named author, Swedish shop and brand cards, user-submitted Chinese recipe cards, collective or brand bylines such as Food Network Kitchen and America's Test Kitchen, and a possibly AI-style aggregator card).

### Cross-cut URL overlap

All 15 full URLs cited across the six leaves were checked tree-wide in `recipes/`:

- `grill`: alltommat.expressen.se/recept/grillad-gron-sparris-lagrad-getost-och-mandelspan; sofra.com.tr/tarif/izgara-kuskonmaz
- `oven_roast`: gastereamag.com/mevsiminde-kuskonmaz-tarifleri; koktips.se/ugnsrostad-gron-sparris-med-parmesan
- `saute`: martinservera.se/inspiration/recept/stekt-gron-sparris
- `steam`: koket.se/angad-gron-sparris-med-vilda-orter-och-grillat-smor
- `boil`: bittmanproject.com/recipe/blanched-asparagus-salad; burrofuso.com/ricetta/asparagi-lessi; shop.kochdichturkisch.de/2023/04/tuerkischer-spargel-knoblauch-oel; koket.se/pontus_frithiof/forratter/gronsaker__potatis_och_andra_rotfrukter/kokt_sparris_med_hollandaisesas; koket.se/kokt-gron-sparris-med-smorsas
- `air_fryer`: downshiftology.com/recipes/air-fryer-asparagus/; momsdish.com/air-fryer-asparagus-so-easy; wholesomeyum.com/air-fryer-asparagus/; seriouseats.com/air-fryer-asparagus-recipe-8611746

No URL is shared with another cut file (**0 cross-cut URL overlaps**) and none repeats inside this cut (**0 intra-cut duplicates**). The 16 HEAD records carry cookbook citations only and no URL. Domains that also appear on other cuts with different URLs: koket.se, martinservera.se, alltommat.expressen.se, seriouseats.com, wholesomeyum.com, downshiftology.com. None of those other pages is the same URL. Domains unique to this cut in the tree include sofra.com.tr, gastereamag.com, koktips.se, bittmanproject.com, burrofuso.com, shop.kochdichturkisch.de, momsdish.com.
