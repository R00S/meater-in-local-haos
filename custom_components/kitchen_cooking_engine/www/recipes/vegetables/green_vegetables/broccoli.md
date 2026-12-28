<!-- KCE:CUT
type: cut
slug: broccoli
name: Broccoli
name_sv: Broccoli
name_da: Broccoli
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
# Broccoli — Cut Overview

## Cut profile

Broccoli (*Brassica oleracea* var. *italica*) sautéed in a hot pan — or stir-fried in a wok — produces golden-blistered florets with a caramelised stem and bright-green colour. The pan must be very hot; broccoli must be completely dry; it should not be crowded. Cooking time: 6–8 minutes. Pull temperature: 78–83 °C (172–181 °F) for tender-crisp, golden broccoli. MEATER probe through the stem of the largest floret.

## Styckesprofil

Broccoli är en kålväxt odlad för sina gröna blomknoppar på en köttig stjälk, och den säljs i svensk butik som helt huvud med stjälk, i buketter och fryst — importerad större delen av året, med svensk och europeisk säsong under sommaren. Huvudet är fast och knaprigt och stjälken mörare och sötare än man tror; skala den grova ytan på stjälken och skär den i skivor, så går den att använda hela vägen upp. Broccolin mår bäst av snabb värme: ångad eller stekt i het panna med olja och vitlök behåller den färg och tuggmotstånd, medan lång kokning gör den grågrön och mjuk. I svenskt kök serveras den till fisk och kyckling, i gratäng med ost och i wok, och stjälkarna blir goda i soppa.

## Temperature evidence

The cut holds 36 records across six leaves on 36 distinct citations: 11 HEAD cookbook citations kept as written, 8 HEAD records with a full `https://` URL and 17 new records with a full `https://` URL, all fetched on 2026-12-28. Every printed thermal figure is recorded as printed, with both °F and °C where the source prints both. **Numeric sources (a pull figure and a numeric final serving figure): 10** — `oven_roast` r1, r2, r5 (3), `saute` r1–r4 (4), and `steam` r2–r4 (3). **Pull-only comparator: 1** — `steam` r1 (pull 78–82 °C, but its final serving line is "room temperature to slightly warm"; kept as written and counted separately). **Medium figures: 11** — `air_fryer` r1–r8 (air-fryer settings 170–205 °C) and `oven_roast` r3, r4 (oven 425 °F / 218 °C) and r6 (oven 225 °C). **Records with no printed degree at all: 14** — `saute` r5–r6, `steam` r5–r6, `boil` r1–r5 and `grill` r1–r5. **One figure per record:** each record is counted once even where the page prints both scales or several settings; `air_fryer` r4 and r6 print two settings and are counted once. **Flagged records: 11** (see below). **Consensus leaves: 3** (`oven_roast`, `saute`, `steam`; `air_fryer`, `boil` and `grill` do not meet the 3-source gate).

**Convention and ceiling.** The cut's HEAD `doneness` blocks are kept byte-identical: `crisp_tender` (target 85 °C / 185 °F, band 80–90 °C / 175–195 °F, `usda_safe: true`) and `tender` (target 95 °C / 203 °F, band 90–100 °C / 195–212 °F, `usda_safe: true`, `recommended: true`). The cut's highest declared ceiling is 100 °C (the `tender` band). The 11 printed probe figures (78–85 °C) sit below it: the highest, 85 °C (`oven_roast` r2 and r5), is 15 °C below the 100 °C ceiling, so **no probe record is flagged as a proximity flag**. The lowest, 78 °C (`saute` r2, r4; `steam` r1–r4), is 2 °C below the 80 °C `crisp_tender` floor. The figure span 78–85 °C lies across the lower part of the two bands: `oven_roast` (80–85 °C) and `saute` (78–83 °C) sit inside or just under `crisp_tender` (80–90 °C), and `steam` (78–82 °C) sits at its lower edge; all are 5–12 °C under the `tender` floor. **Medium settings sit above the 100 °C declared ceiling:** the eight air-fryer settings (`air_fryer` r1–r8, 170–205 °C) and the three oven settings (`oven_roast` r3, r4 at 425 °F / 218 °C and r6 at 225 °C) are oven or air-fryer settings, not probe readings; the cut declares no medium band, so all 11 are flagged for visibility and not as probe breaches. No regulator (USDA or Livsmedelsverket) sets an internal-temperature safety floor for broccoli; the `usda_safe` flag on the bands is the HEAD value. **Flagged records: 11** (`air_fryer` r1–r8; `oven_roast` r3, r4, r6; medium settings above the declared 100 °C probe ceiling, not probe readings).

| Source | Leaf | Country / tradition | Figure (as printed) | Method |
|---|---|---|---|---|
| Lisa Bryan (HEAD) | `air_fryer` r1 | US / American | no core figure; air-fryer 390 °F / 200 °C printed (flagged: medium setting above the declared 100 °C ceiling, not probe) | air-fryer, 7–9 min |
| Jeanine Donofrio & Phoebe Moore (HEAD) | `air_fryer` r2 | US / American | no core figure; air-fryer 350 °F / 177 °C (flagged) | air-fryer, 8–10 min |
| Jess Rice (HEAD) | `air_fryer` r3 | US / American | no core figure; air-fryer 400 °F / 204 °C (flagged) | air-fryer, 6–8 min |
| Lindsay Ostrom (HEAD) | `air_fryer` r4 | US / American | no core figure; air-fryer 350 °F / 177 °C then 375 °F / 191 °C (flagged) | air-fryer, 5 + 2 min |
| Maria Doss (HEAD) | `air_fryer` r5 | US / American | no core figure; air-fryer 390 °F / 199 °C (flagged) | air-fryer, 5–8 min |
| Marianne Williams (HEAD) | `air_fryer` r6 | US / American | no core figure; air-fryer 400 °F / 205 °C then 340 °F / 170 °C (flagged) | air-fryer, 5 + 3 min |
| Shilpa Kerur | `air_fryer` r7 | IN / Indian | no core figure; air-fryer 360 °F / 180 °C (flagged) | air-fryer, 11–12 min |
| Karolina Sparring | `air_fryer` r8 | SE / Swedish | no core figure; air-fryer 180 °C (flagged) | air-fryer, 8–10 min |
| Marcella Hazan (HEAD) | `oven_roast` r1 | IT / Italian | 80–84 °C (176–183 °F) pull and served (numeric pair) | oven 220 °C, 20–22 min |
| Yotam Ottolenghi (HEAD) | `oven_roast` r2 | Levantine–European (with doubt) | 82–85 °C (180–185 °F) pull and served (numeric pair) | oven 220 °C, 20–22 min |
| Adam Gallagher (HEAD) | `oven_roast` r3 | US / American | no core figure; oven 425 °F / 218 °C printed (flagged: medium setting above ceiling, not probe) | oven 425 °F / 218 °C, 20–25 min |
| Kathryne Taylor (HEAD) | `oven_roast` r4 | US / American | no core figure; oven 425 °F / 218 °C printed (flagged) | oven 425 °F / 218 °C, 18–22 min |
| Claudia Roden (HEAD) | `oven_roast` r5 | Middle Eastern–North African (Egyptian-born author) | 82–85 °C (180–185 °F) pull and served (numeric pair) | oven 220 °C, 20–22 min |
| Tom Sjöstedt | `oven_roast` r6 | SE / Swedish | no core figure; oven 225 °C printed (flagged) | oven 225 °C, about 20 min |
| Fuchsia Dunlop (HEAD) | `saute` r1 | CN / Chinese (Sichuan) | 80–83 °C (176–181 °F) pull and served (numeric pair) | wok stir-fry, 4–5 min |
| Pailin Chongchitnant (HEAD) | `saute` r2 | TH / Thai | 78–82 °C (172–180 °F) pull and served (numeric pair) | wok stir-fry, 4–5 min |
| Madhur Jaffrey (HEAD) | `saute` r3 | IN / Indian | 80–83 °C (176–181 °F) pull and served (numeric pair) | sauté, 7–8 min |
| Marcella Hazan (HEAD) | `saute` r4 | IT / Italian | 78–82 °C (172–180 °F) pull and served (numeric pair) | sauté after 3 min blanch, 4–5 min |
| Migros TV | `saute` r5 | TR / Turkish | no figure | optional blanch 2–3 min, sauté 5–6 min |
| ICA | `saute` r6 | SE / Swedish | no figure | fry in oil, 4–5 min |
| Harumi Kurihara (HEAD) | `steam` r1 | JP / Japanese | 78–82 °C (172–180 °F) pull; final serving "room temperature to slightly warm" (pull-only comparator) | steam, 7–8 min |
| Fuchsia Dunlop (HEAD) | `steam` r2 | CN / Chinese | 78–82 °C (172–180 °F) pull and served (numeric pair) | steam, 7–8 min |
| Julia Child (HEAD) | `steam` r3 | FR / French | 78–82 °C (172–180 °F) pull and served (numeric pair) | steam, 6–8 min |
| Madhur Jaffrey (HEAD) | `steam` r4 | IN / Indian | 78–82 °C (172–180 °F) pull and served (numeric pair) | steam, 7–8 min |
| Pınar m. | `steam` r5 | TR / Turkish | no figure | steam about 10 min |
| Thomas Sjögren | `steam` r6 | SE / Swedish | no broccoli figure (the page's 150 °C is for roasting the almonds) | steam about 15 min |
| Daddy Lau | `boil` r1 | CN / Chinese (Cantonese) | no figure | boil 4 min covered |
| Jamie Oliver | `boil` r2 | UK / British | no figure | boil 3–4 min |
| Sara Grissino | `boil` r3 | IT / Italian | no figure | boil about 9 min |
| Selin Hıdır | `boil` r4 | TR / Turkish | no figure | boil 6–7 min |
| Henrik Mattsson | `boil` r5 | SE / Swedish | no figure | boil 2 min covered |
| Danielle Esposti | `grill` r1 | US / American | no figure | covered grill, 4 + 4–5 min |
| Chintan Pandya | `grill` r2 | IN / Indian | no figure | grill medium-low, 8–10 min |
| Sara Grissino | `grill` r3 | IT / Italian | no figure | griddle pan, about 10 min |
| Ed Balls | `grill` r4 | UK / British | no figure | blanch 1–2 min, griddle 1–2 min per side |
| ICA | `grill` r5 | SE / Swedish | no figure | direct colour, then indirect 8–10 min |

The printed probe figures span 78 °C to 85 °C (172 °F to 185 °F): `saute` 78–83 °C, `steam` 78–82 °C (r2–r4 numeric pairs; r1 pull-only), and `oven_roast` 80–85 °C. The cut's HEAD bands are unchanged (`crisp_tender`: target 85 °C / 185 °F, band 80–90 °C / 175–195 °F; `tender`: target 95 °C / 203 °F, band 90–100 °C / 195–212 °F, `recommended: true`). The leaves record the probe figures and the medium settings as printed and do not convert or average them. Three leaves meet the 3-source gate; the medium records and the no-figure records are excluded from the ranges, and `air_fryer`, `boil` and `grill` have no numeric source.

## Names for this cut in other languages

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| A | Chinese | 西兰花 / 西蘭花 (xīlánhuā) | HEAD `saute` r1 title "Qīng Chǎo Xīlánhuā (清炒西兰花 — Chinese Stir-Fried Broccoli)"; new `boil` r1 title "Boiled Broccoli 白灼西蘭花" (Daddy Lau) | this cut |
| B | English | broccoli | Cut frontmatter `name: Broccoli`; all English record titles | this cut |
| B | French | brocoli | HEAD `steam` r3 title "Brocoli Vapeur au Beurre" | this cut |
| B | Italian | broccoli | HEAD `oven_roast` r1 "Broccoli al Forno con Aglio" and `saute` r4 "Broccoli Saltato con Burro e Limone"; new `boil` r3 "Broccoli lessi" and `grill` r3 "Broccoli grigliati" | this cut |
| C | Turkish | brokoli | New `saute` r5 "Brokoli Sote", `boil` r4 "Haşlama Brokoli" and `steam` r5 "Buharda Brokoli" | this cut |
| D | Swedish | broccoli | Cut frontmatter `name_sv: Broccoli`; new `air_fryer` r8 "Broccoli i airfryer", `oven_roast` r6 "Rostad broccoli…", `saute` r6 "Råstekt broccoli…", `steam` r6 "Ångad broccoli…", `boil` r5 "Kokt broccoli" and `grill` r5 "Grillad broccoli" | this cut |
| D | Danish | broccoli | Cut frontmatter `name_da: Broccoli` | this cut |

All seven rows rest on the cut's own frontmatter and records; no other language name is claimed, because Arabic, Hindi, Japanese, Polish, Russian and Greek names were not looked up in a fetched source for this cut.

## Prominent recipes

### Boiled Broccoli 白灼西蘭花 (Daddy Lau, Chinese)
**Source**: madewithlau.com; https://www.madewithlau.com/recipes/boiled-broccoli (published September 2026; updated December 2026; fetched 2026-12-28) · **Serves** 4
Broccoli is blanched 4 minutes covered in a wok of salted water with corn oil, then dressed with a thickened "black sauce" of oyster sauce, light soy, garlic and cornstarch. Stored as `boil` r1.

### Grilled Malai Broccoli (Chintan Pandya, Indian)
**Source**: bonappetit.com; https://www.bonappetit.com/recipe/grilled-malai-broccoli (published 6 July 2022; fetched 2026-12-28) · **Serves** 4
Broccoli florets are coated in a cream cheese, Amul cheese, green chile and ginger marinade, threaded on skewers and grilled 8–10 minutes until tender and charred, topped with pickled red onion. Stored as `grill` r2.

### Ångad broccoli med äggkräm, snabbsyltad lök och rostad mandel (Thomas Sjögren, Swedish)
**Source**: koket.se; https://www.koket.se/angad-broccoli-med-aggkram-snabbsyltad-lok-och-rostad-mandel (no publication date shown; fetched 2026-12-28) · **Serves** 4
Broccoli is steamed in a colander about 15 minutes and plated with an egg-and-cheese cream, quick-pickled red onion, roasted almonds and cress. Stored as `steam` r6.

### Rostad broccoli med rödlök, mandlar och bearnaise (Tom Sjöstedt, Swedish)
**Source**: koket.se; https://www.koket.se/rostad-broccoli-med-rodlok-mandlar-och-bearnaise (no publication date shown; fetched 2026-12-28) · **Serves** 4
Broccoli wedges and halved red onions are roasted at 225 °C for about 20 minutes and served with a from-scratch béarnaise and chopped roasted almonds. Stored as `oven_roast` r6.

### Air Fryer Broccoli (Cheesy Malai Broccoli) (Shilpa Kerur, Indian)
**Source**: easyindiancookbook.com; https://easyindiancookbook.com/air-fryer-broccoli (published 14 October 2023; fetched 2026-12-28) · **Serves** 4
Blanched florets are coated in a yogurt, cream, mozzarella and spice *malai* marinade and air-fried 11–12 minutes at 360 °F (180 °C). Stored as `air_fryer` r7.

## Research files by cooking method

| Method | Leaf | Records | Traditions | Groups | Numeric sources | Status |
|---|---|---|---|---|---|---|
| Air Fryer | [Air Fryer](./broccoli-air_fryer.md) | 8 | US ×6, IN, SE | A, B, D | 0 numeric; 8 medium (all flagged) | complete; no consensus; Groups A, B, D (no Group C, honest negative); 8 records (2 new over the 4–6 target because the 6 HEAD records stay) |
| Boil | [Boil](./broccoli-boil.md) | 5 | CN, UK, IT, TR, SE | A, B, C, D | 0 numeric; 0 medium; 5 no figure | complete; no consensus; new leaf this pass |
| Grill | [Grill](./broccoli-grill.md) | 5 | US, IN, IT, UK, SE | A, B, D | 0 numeric; 0 medium; 5 no figure | complete; no consensus; new leaf this pass; no Group C |
| Oven Roast | [Oven Roast](./broccoli-oven_roast.md) | 6 | IT, Levantine–European (with doubt), US ×2, Middle East–North Africa, SE | B, C, D | 3 numeric pairs; 3 medium (flagged) | complete; consensus opened (80–85 °C); no Group A |
| Sauté | [Sauté](./broccoli-saute.md) | 6 | CN, TH, IN, IT, TR, SE | A, B, C, D | 4 numeric pairs; 2 no figure | complete; consensus opened (78–83 °C) |
| Steam | [Steam](./broccoli-steam.md) | 6 | JP, CN, FR, IN, TR, SE | A, B, C, D | 3 numeric pairs + 1 pull-only; 2 no figure | complete; consensus opened (78–82 °C); r1 is pull-only |

All six declared methods have a leaf file and every leaf meets the 4–6-source collection floor (`air_fryer` holds eight, `oven_roast`, `saute` and `steam` hold six, `boil` and `grill` hold five). `methods:` equals the leaves exactly: `air_fryer`, `boil`, `grill`, `oven_roast`, `saute`, `steam`. The method sweep on 2026-12-28 added two new method leaves and examined others that did **not** become leaves:

- `boil` — **registered and given a leaf this pass** (`broccoli-boil.md`, five records, Groups A–D). Qualifying named-author cards exist for boiled and blanched broccoli across traditions: Chinese blanched broccoli with black sauce (Daddy Lau), British boiled broccoli with butter (Jamie Oliver), Italian *broccoli lessi* (Sara Grissino), Turkish *haşlama brokoli* (Selin Hıdır / Lezzet) and Swedish *kokt broccoli* (Henrik Mattsson).
- `grill` — **registered and given a leaf this pass** (`broccoli-grill.md`, five records, Groups A, B, D). Qualifying cards exist for American grilled broccoli (Danielle Esposti), Indian grilled malai broccoli (Chintan Pandya / Bon Appétit), Italian *broccoli grigliati* (Sara Grissino), British chargrilled broccoli salad (Ed Balls / BBC Food) and Swedish *grillad broccoli* (ICA). No Group C grill card was found.
- `stir_fry` — not registered as a separate leaf. The Chinese wok stir-fry record (HEAD `saute` r1, Fuchsia Dunlop) and the Thai and Chinese stir-fry records sit in `saute`; no separate 4–6-source stir-fry-only set with named authors was built.
- `blanch` — not registered separately; blanching is the core of the `boil` leaf (r1, r2, r3, r4) and a pre-step in `saute` r4 and `grill` r4.
- `deep_fry` — examined and not registered: a Swedish card (*Friterad broccoli med tryffelaioli*, ICA) and tempura leads exist, but no 4–6-source deep-fry-only set was built this pass; logged in Open gaps.
- `pan_fry` — examined and not registered: raw broccoli fried in a pan is kept in `saute` (e.g. `saute` r6), and griddle-pan broccoli in `grill` (e.g. `grill` r3); no separate shallow-fry leaf was built.
- `microwave` — examined and not registered: the Swedish *Kokt broccoli* card (Receptfavoriter) and a Japanese technique page mention microwaving as an alternative, but no 4–6-source microwave-only set with full fields was built.
- `pressure_cooker` — examined and not registered: the Italian *broccoli lessi* card gives a 3-minute pressure-cooker time as an alternative, but the primary route is boiling and no 4–6-source pressure-cooker leaf was built.
- `charcoal_grill` — covered inside `grill` (e.g. `grill` r1's charcoal indirect option).
- `braise`, `stew`, `simmer`, `slow_cooker`, `smoker`, `poach`, `sous_vide`, `oven_broil`, `confit`, `salt_bake` — not registered and not searched separately this pass. Dishes such as soups, gratins, casseroles, quiches, pasta and salads are dishes, not method leaves.

No empty leaf was created and no method without a qualifying 4–6-source leaf was added to `methods:`.

## Open gaps

### State of the cut — 2026-12-28 (first full pass)

Six leaves, six methods (`methods:` equals the leaves exactly). This pass rebuilt the four old leaves in the current format while keeping their HEAD records verbatim (one added `**Tradition**` line each) and their `## Cut profile` and `## Styckesprofil` byte-identical, added `culinary_groups` to the cut and all leaves, added `Tree position` tables at the top of all six leaves and corrected the stale `docs/recipe_research/` path, created the new `boil` and `grill` leaves, added `culinary_groups: [A, B, C, D]` to the cut, `quality_assessed` → 2026-12-28, and the temperature evidence table, language index, Prominent recipes, Research files table, method sweep and cross-cut declaration:

1. `air_fryer` went from six records to eight: Shilpa Kerur / Easy Indian Cookbook (Indian, **Group A**) and Karolina Sparring / Arla Mat (Swedish, **Group D**). Records 1–6 kept verbatim (each with one `**Tradition**` line added). No record prints an internal temperature; all eight print air-fryer settings flagged as medium. The leaf has no Group C record.
2. `oven_roast` went from five records to six: Tom Sjöstedt / Köket.se (Swedish, **Group D**). Records 1–5 kept verbatim (each with one `**Tradition**` line added; the duplicate `### 4.` numbering on the Roden record corrected to `### 5.` and a duplicated rule removed). **`## Temperature consensus` opened** on the three numeric HEAD records (pull range 80–85 °C); r3, r4 and r6 are medium oven settings (flagged). The leaf has no Group A record.
3. `saute` went from four records to six: Migros TV (Turkish, **Group C**) and ICA (Swedish, **Group D**). Records 1–4 kept verbatim (one `**Tradition**` line added to each). **`## Temperature consensus` opened** on the four numeric HEAD records (range 78–83 °C).
4. `steam` went from four records to six: Pınar m. / Nefis Yemek Tarifleri (Turkish, **Group C**) and Thomas Sjögren / Köket.se (Swedish, **Group D**). Records 1–4 kept verbatim (one `**Tradition**` line added to each). **`## Temperature consensus` opened** on the three numeric HEAD records r2–r4 (range 78–82 °C); r1 prints a numeric pull (78–82 °C) but no numeric final serving temperature, so it is a pull-only comparator.
5. `boil` is a **new leaf** with five fetched records, all dated 2026-12-28: Daddy Lau / Made With Lau (Chinese, **Group A**), Jamie Oliver (British, **Group B**), Sara Grissino / ORTAGGI che passione (Italian, **Group B**), Selin Hıdır / Lezzet (Turkish, **Group C**) and Henrik Mattsson / Receptfavoriter (Swedish, **Group D**). No record prints a degree.
6. `grill` is a **new leaf** with five fetched records, all dated 2026-12-28: Danielle Esposti / Our Salty Kitchen (American, **Group B**), Chintan Pandya / Bon Appétit (Indian, **Group A**), Sara Grissino / ORTAGGI che passione (Italian, **Group B**), Ed Balls / BBC Food (British, **Group B**) and ICA (Swedish, **Group D**). No record prints a degree. The leaf has no Group C record.

Still open, as search results rather than assertions:

1. **Group gaps in individual leaves**: `air_fryer` has **no Group C record** (A1, B6, D1); `grill` has **no Group C record** (A1, B3, D1); `oven_roast` has **no Group A record** (B3, C2, D1). `saute`, `steam` and `boil` cover all four groups A–D. On the cut as a whole: A ×9, B ×16, C ×5, D ×6 = 36 records.
2. **Numeric gaps**: three leaves have a consensus table (3+ numeric sources each): `oven_roast` (3 numeric), `saute` (4 numeric) and `steam` (3 numeric + r1 pull-only). `air_fryer` has none (0 numeric; 8 medium settings), and `boil` and `grill` have none (0 numeric; 5 no figure each). **No record fetched on 2026-12-28 prints an internal temperature or probe step** — the 17 new cards print oven or air-fryer settings, or no degree, and judge doneness by colour, a knife or fork, a short cooking time or a charred surface. All numeric probes are HEAD cookbook records.
3. **Medium-setting flags**: the cut declares no medium band. The 11 medium settings (air-fryer 170–205 °C in `air_fryer` r1–r8; oven 218 °C in `oven_roast` r3 and r4; oven 225 °C in `oven_roast` r6) are above the declared 100 °C probe ceiling and are all flagged for visibility, not as probe breaches. The 11 probe figures run 78–85 °C; the highest, 85 °C, is 15 °C below the ceiling, and the lowest, 78 °C, is 2 °C below the `crisp_tender` floor, so no probe record is flagged. **Flagged records: 11.** No regulator (USDA or Livsmedelsverket) sets an internal-temperature safety floor for broccoli.
4. **Frozen-prose mismatch**: the cut's HEAD `## Cut profile` describes only sautéing in a hot pan and the frozen `## Styckesprofil` speaks of broccoli generally; the cut now carries six leaves including air-frying, boiling, grilling, oven-roasting, sautéing and steaming. Both are kept byte-identical this pass as the rules require; rewriting the cut profile for the six-method cut needs an explicit decision outside this pass.
5. **Boundary and byline caveats in new records**: `air_fryer` r7 (Indian, Easy Indian Cookbook) recommends an optional 1-minute blanch and ice bath before the air fryer and is stored under `air_fryer` because the air fryer is the cooking method; r8 (Swedish, Arla Mat) uses 500 g broccoli plus a cheese and pumpkin-seed topping and prints no serving count. `oven_roast` r6 (Swedish, Köket.se) is Tom Sjöstedt's roast broccoli served with a from-scratch béarnaise that makes about eight portions; the olive oil and salt for the broccoli are unquantified. `saute` r5 (Turkish, Migros TV) is an editorial TV-kitchen card with no personal author byline; it offers an optional 2–3-minute parboil before the 5–6-minute sauté; r6 (Swedish, ICA) is an editorial ICA card that fries raw broccoli. `steam` r5 (Turkish, Nefis Yemek Tarifleri) is a user-submitted card bylined with the handle "Pınar m."; the olive oil, salt and red pepper are unquantified and the card header says 5 minutes while its steps say about 10; r6 (Swedish, Köket.se) gives no crumb temperature for the broccoli and its 150 °C is the oven setting for the almonds. `boil` r1 (Chinese, Made With Lau) is an English-language Cantonese chef card and prints "Published Sep 2026, Updated Dec 2026"; r2 (British, Jamie Oliver) gives the butter as "a small knob" without a weight; r3 (Italian, Sara Grissino) gives oil, salt and chilli "as needed" and is a blog card, not a staff recipe; r4 (Turkish, Lezzet) was updated 26 November 2026; r5 (Swedish, Receptfavoriter) published 2015-03-14 and updated 2020-10-08. `grill` r1 (American, Our Salty Kitchen) published 2021-05-29; r2 (Indian, Bon Appétit) gives the vegetable oil for brushing without a quantity; r3 (Italian, Sara Grissino) gives oil, garlic and herbs "as needed"; r4 (British, BBC Food) is a mixed broccoli-and-asparagus salad from a television series and the page is undated (search index lists 17 February 2021); r5 (Swedish, ICA) is an editorial ICA card.
6. **Method leads not opened**: `deep_fry` (ICA's *Friterad broccoli med tryffelaioli* and tempura leads exist but no 4–6-source leaf was built); `microwave` and `pressure_cooker` (alternative times noted inside the boil cards, no separate leaf); `pan_fry` and `stir_fry` (kept in `saute` and `grill`); `charcoal_grill` (covered inside `grill`); `braise`/`stew`/`simmer`, `slow_cooker`, `smoker`, `poach`, `sous_vide`, `oven_broil`, `confit`, `salt_bake` not searched separately; soups, gratins, casseroles and salads that do not cook the broccoli as a standalone method are dishes, not method leaves. Held and rejected pages are listed in each leaf's search log.

### Cross-cut URL overlap

All 25 full URLs cited across the six leaves were checked tree-wide in `recipes/`:

- `air_fryer`: downshiftology.com/recipes/air-fryer-broccoli/; loveandlemons.com/air-fryer-broccoli/; budgetbytes.com/air-fryer-broccoli/; pinchofyum.com/air-fryer-broccoli; kitchenathoskins.com/air-fryer-broccoli/; seriouseats.com/easy-air-fryer-broccoli-recipe-8643935; easyindiancookbook.com/air-fryer-broccoli; arla.se/recept/broccoli-i-airfryer
- `oven_roast`: inspiredtaste.net/37994/roasted-broccoli/; cookieandkate.com/perfect-roasted-broccoli-recipe/; koket.se/rostad-broccoli-med-rodlok-mandlar-och-bearnaise
- `saute`: migrostv.migros.com.tr/brokoli-sevmeyen-kalmayacak-nefis-brokoli-sote-tarifi; ica.se/recept/rastekt-broccoli-med-brynt-smor-och-vitlok-726690
- `steam`: nefisyemektarifleri.com/buharda-brokoli/; koket.se/angad-broccoli-med-aggkram-snabbsyltad-lok-och-rostad-mandel
- `boil`: madewithlau.com/recipes/boiled-broccoli; jamieoliver.com/recipes/vegetables/brilliant-broccoli; blog.giallozafferano.it/ortaggichepassionebysara/ricetta-broccoli-lessi; lezzet.com.tr/yemek-tarifleri/sebze-yemekleri/diger-sebze-yemekleri/haslama-brokoli; receptfavoriter.se/recept/kokt-broccoli.html
- `grill`: oursaltykitchen.com/grilled-broccoli; bonappetit.com/recipe/grilled-malai-broccoli; blog.giallozafferano.it/ortaggichepassionebysara/ricetta-broccoli-grigliati; bbc.co.uk/food/recipes/chargrilled_broccoli_91158; ica.se/recept/grillad-broccoli-728953

No URL is shared with another cut file (**0 cross-cut URL overlaps**) and none repeats inside this cut (**0 intra-cut duplicates**). The 11 HEAD cookbook records carry book citations only and no URL. Domains that also appear on other cuts with different URLs: blog.giallozafferano.it, downshiftology.com, easyindiancookbook.com, migrostv.migros.com.tr, oursaltykitchen.com, receptfavoriter.se, www.arla.se, www.bbc.co.uk, www.bonappetit.com, www.budgetbytes.com, www.ica.se, www.inspiredtaste.net, www.jamieoliver.com, www.koket.se, www.lezzet.com.tr, www.loveandlemons.com, www.madewithlau.com, www.nefisyemektarifleri.com, www.seriouseats.com. None of those other pages is the same URL. Domains unique to this cut in the tree: cookieandkate.com, pinchofyum.com, www.kitchenathoskins.com.
