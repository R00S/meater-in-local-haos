<!-- KCE:CUT
type: cut
slug: cauliflower
name: Cauliflower
name_sv: Blomkål
name_da: Blomkål
category: vegetables
meat: cruciferous
cut_type: Cruciferous
methods:
- air_fryer
- oven_roast
- saute
- steam
- whole_roast
doneness:
- name: tender
  target_c: 95
  target_f: 203
  min_c: 90
  min_f: 195
  max_c: 100
  max_f: 212
  usda_safe: true
  recommended: true
- name: caramelized
  target_c: 160
  target_f: 320
  min_c: 150
  min_f: 300
  max_c: 175
  max_f: 350
  usda_safe: true
cooking_methods_researched: 1 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-12-27
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 1
culinary_groups: [A, B, C, D]
-->
# Cauliflower — Cut Overview

## Cut profile

Cauliflower (*Brassica oleracea* var. *botrytis*) is a tightly clustered head of immature flower buds (curd) attached to a thick fibrous stem. The curd is roughly 92 % water, with delicate cell walls and a very small amount of free sugar — when sautéed in a hot, fat-coated pan, the surface dehydrates quickly and the residual sugars caramelise into a brown, nutty crust while the interior softens but retains some structural integrity. Sauteing differs from roasting in that contact-area browning is concentrated on whichever face touches the pan: success depends on cutting florets with a flat side and not crowding the pan. Carryover is small but real because the dense curd traps heat in its centre after removal — pulling 1–2 °C below the target preserves a touch of bite.

## Styckesprofil

Blomkål är samma art som vitkålen men odlad för sina täta, vita blomknoppar på en köttig stam; i svensk butik säljs den som helt huvud med blast, ibland delad i buketter och allt oftare i färgerna lila och grön. Huvudet är fast och knaprigt rått och mjuknar snabbt när det kokas eller ångas — buketterna är färdiga när en kniv går igenom stjälken utan motstånd, medan de fortfarande har lite tuggmotstånd kvar. I svenskt kök blir den kokt med smör och ströbröd, gratäng med ost och grädde, eller ugnsrostad i klyftor där kanterna får färg och smaken blir nötig och söt. Koka den i rikligt saltat vatten eller salta i ugnen — blomkål behöver mer salt än man tror.

## Temperature evidence

The cut holds 30 records across five leaves, on 30 distinct source citations: 14 records with a full `https://` URL (the 6 HEAD records in `air_fryer` fetched 2026-12-15 plus 8 new URLs fetched 2026-12-27) and 16 HEAD cookbook citations kept as written (one of them mentions a domain without a scheme: `ottolenghi.co.uk/recipes` in `saute` r1). Every printed thermal figure is recorded as printed, with both °F and °C where the source prints both. **Numeric sources (a pull figure and a numeric final serving figure): 16** — all HEAD: `oven_roast` r1–r4, `saute` r1–r4, `steam` r1–r4 and `whole_roast` r1–r4. `air_fryer` has no numeric source. The 3-source consensus gate is met in four leaves (`oven_roast` 82–88 °C, `saute` 78–85 °C, `steam` 82–85 °C, `whole_roast` 86–92 °C), so all four carry `## Temperature consensus`; `air_fryer` does not. **Medium figures: 11** — `air_fryer` r1–r8 (air-fryer settings: 190, 204, 188, 204, 190, 204, 180 and 180 °C), `oven_roast` r5 (oven 220 °C) and `whole_roast` r5–r6 (oven 180 °C / 350 °F and 220 °C / 200 °C fan). **Records with no printed degree at all: 3** — `saute` r5, `saute` r6 and `steam` r5. **One figure per record:** each record is counted once even where the page prints both scales. **Flagged records: 11** (see below). **Consensus leaves: 4** (four of five).

**Convention and ceiling.** The cut's HEAD `doneness` blocks are kept byte-identical: `tender` (target 95 °C / 203 °F, band 90–100 °C / 195–212 °F, `usda_safe: true`, `recommended: true`) and `caramelized` (target 160 °C / 320 °F, band 150–175 °C / 300–350 °F, `usda_safe: true`). The cut's highest declared ceiling is 175 °C; all 16 printed probe figures (78–92 °C) sit below it and none is within 5 °C of it. The highest probe figure, 92 °C (`whole_roast` r1 and r4), is 8 °C below the 100 °C `tender` ceiling, so **no record is flagged as a proximity flag**. The probe figures span 78–92 °C: `saute` (78–85 °C) sits 5–12 °C under the 90 °C floor of the `tender` band; `steam` (82–85 °C) and `oven_roast` (82–88 °C) sit just under that floor; `whole_roast` (86–92 °C) sits at and just under the floor to 92 °C. **Medium settings sit above the 175 °C declared ceiling:** the 6 HEAD `air_fryer` records print air-fryer settings of 188–204 °C, and the 5 new medium records print 180–220 °C; all 11 are air settings, not probe readings, and the cut declares no medium band, so they are flagged for visibility and not as probe breaches. No regulator (USDA or Livsmedelsverket) sets an internal-temperature safety floor for cauliflower; the `usda_safe` flag on the bands is the HEAD value. **Flagged records: 11** (`air_fryer` r1–r8, `oven_roast` r5, `whole_roast` r5, r6; medium settings above the declared 175 °C probe ceiling, not probe readings).

| Source | Leaf | Country | Figure (as printed) | Method |
|---|---|---|---|---|
| Sarah Bond (HEAD) | `air_fryer` r1 | US | no core figure; air-fryer 375 °F / 190 °C printed (flagged: medium setting above the declared 175 °C ceiling, not probe) | air-fryer, 10–15 min |
| Kathryn Doherty (HEAD) | `air_fryer` r2 | US | no core figure; air-fryer 400 °F / 204 °C printed (flagged: medium setting above ceiling, not probe) | air-fryer, 12–15 min |
| Jeanine Donofrio (HEAD) | `air_fryer` r3 | US | no core figure; air-fryer 370 °F / 188 °C printed (flagged: medium setting above ceiling, not probe) | air-fryer, 9–12 min |
| Patty Catalano (HEAD) | `air_fryer` r4 | US | no core figure; air-fryer 400 °F / 204 °C printed (flagged: medium setting above ceiling, not probe) | air-fryer, 15–20 min |
| Sandra Flegg (HEAD) | `air_fryer` r5 | CA | no core figure; air-fryer 375 °F / 190 °C printed (flagged: medium setting above ceiling, not probe) | air-fryer, 15 min |
| Joy Shull (HEAD) | `air_fryer` r6 | US | no core figure; air-fryer 400 °F / 204 °C printed (flagged: medium setting above ceiling, not probe) | air-fryer, 7–8 + 5–7 min |
| Beate Grandahl | `air_fryer` r7 | DK | no core figure; air-fryer 180 °C printed (flagged: medium setting above ceiling, not probe) | air-fryer, 12–15 min |
| Bhavana Patil | `air_fryer` r8 | IN | no core figure; air-fryer 360 °F / 180 °C printed (flagged: medium setting above ceiling, not probe) | air-fryer, 14–18 min |
| Claudia Roden (HEAD) | `oven_roast` r1 | MA | 84–88 °C (183–190 °F) pull and served (numeric pair) | oven 220 °C (425 °F), 25–30 min |
| Madhur Jaffrey (HEAD) | `oven_roast` r2 | IN | 82–86 °C (180–187 °F) pull and served (numeric pair) | oven 220 °C, 25–30 min |
| Yotam Ottolenghi (HEAD) | `oven_roast` r3 | Levantine–European (with doubt) | 84–88 °C (183–190 °F) pull and served (numeric pair) | oven 220 °C, 22–25 + 3–4 min |
| Marcella Hazan (HEAD) | `oven_roast` r4 | IT | 82–86 °C (180–187 °F) pull and served (numeric pair) | oven 200 °C, 20–25 min |
| Sara Lindberg | `oven_roast` r5 | SE | no inner figure; oven 220 °C printed (flagged: medium setting 45 °C above the 175 °C declared ceiling, not probe) | oven 220 °C, 25–30 + 5 min |
| Ottolenghi & Tamimi (HEAD) | `saute` r1 | Levantine | 82–85 °C (180–185 °F) pull and served (numeric pair) | sauté, 10–12 min |
| Marcella Hazan (HEAD) | `saute` r2 | IT | 78–82 °C (172–180 °F) pull and served (numeric pair) | blanch 5 min, sauté 6–8 min |
| Madhur Jaffrey (HEAD) | `saute` r3 | IN | 80–85 °C (176–185 °F) pull and served (numeric pair) | sauté, 12–15 min |
| Julia Child (HEAD) | `saute` r4 | FR | 80–82 °C (176–180 °F) pull and served (numeric pair) | blanch 5 min, sauté 7–9 min |
| Szy | `saute` r5 | PL | no figure | pan-fry, covered, about 5 + 10 min |
| Ingela Persson | `saute` r6 | SE | no figure | pan-fry, about 5 min, then rice |
| Fuchsia Dunlop (HEAD) | `steam` r1 | CN | 82–85 °C (180–185 °F) pull and served (numeric pair) | steam, 8–10 min |
| Madhur Jaffrey (HEAD) | `steam` r2 | IN | 82–85 °C (180–185 °F) pull and served (numeric pair) | steam, 8–10 min |
| Julia Child (HEAD) | `steam` r3 | FR | 82–85 °C (180–185 °F) pull and served (numeric pair) | steam, 8–10 min |
| Claudia Roden (HEAD) | `steam` r4 | MA | 82–85 °C (180–185 °F) pull and served (numeric pair) | steam, 8–10 min |
| Anne Nørgaard Kristensen | `steam` r5 | DK | no figure | steam, covered, 3–5 min |
| Ottolenghi & Tamimi (HEAD) | `whole_roast` r1 | Levantine | 88–92 °C (190–198 °F) pull and served (numeric pair) | oven 200 °C (390 °F), 35–45 min |
| Najmieh Batmanglij (HEAD) | `whole_roast` r2 | IR | 86–90 °C (187–194 °F) pull and served (numeric pair) | oven 190 °C (375 °F), 30–35 min |
| Madhur Jaffrey (HEAD) | `whole_roast` r3 | IN | 86–90 °C (187–194 °F) pull and served (numeric pair) | oven 200 °C, 30–35 min |
| Magnus Nilsson (HEAD) | `whole_roast` r4 | SE | 88–92 °C (190–198 °F) pull and served (numeric pair) | oven 200 °C, 50–60 min |
| Jamie Oliver | `whole_roast` r5 | GB | no inner figure; oven 180 °C / 350 °F printed (flagged: medium setting 5 °C above the 175 °C declared ceiling, not probe) | oven 180 °C, 1 hr 20 min covered + 10 min uncovered |
| Samuel Goldsmith / BBC Good Food | `whole_roast` r6 | GB | no inner figure; oven 220 °C / 200 °C fan printed (flagged: medium setting 45 °C above the 175 °C declared ceiling, not probe) | oven 220 °C / 200 °C fan, 20 + 20–30 min |

The printed probe figures span 78 °C to 92 °C (172 °F to 194 °F): `saute` 78–85 °C, `oven_roast` 82–88 °C, `steam` 82–85 °C and `whole_roast` 86–92 °C. The cut's HEAD bands are unchanged (`tender`: target 95 °C / 203 °F, band 90–100 °C / 195–212 °F, `recommended: true`; `caramelized`: target 160 °C / 320 °F, band 150–175 °C / 300–350 °F). The leaves record the probe figures and the medium settings as printed and do not convert or average them. Four leaves meet the 3-source gate; the medium records and the no-figure records are excluded from the ranges, and `air_fryer` has no numeric source.

## Names for this cut in other languages

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| A | Indian | gobi / phulgobi / tandoori gobi | HEAD record titles "Gobi Roast with Turmeric and Coriander" (`oven_roast` r2), "Phulgobi ki Bhaji" (`saute` r3), "Masala Steamed Gobi" (`steam` r2), "Whole Dum Gobi" (`whole_roast` r3); Bhavana Patil's record title "Tandoori Gobi / Cauliflower Tikka" (`air_fryer` r8) | this cut |
| A | Chinese | 蒸花椰菜 (zhēng huā cài) | HEAD `steam` r1 record title "Zhēng Huā Cài (蒸花椰菜 — Chinese Steamed Cauliflower with Sesame Sauce)" | this cut |
| B | English | cauliflower | Cut frontmatter `name: Cauliflower`; all English-language record titles use "cauliflower" | this cut |
| B | French | chou-fleur | HEAD record titles "Chou-fleur Rôti à la Chermoula" (`oven_roast` r1), "Chou-Fleur Étuvé au Beurre" (`saute` r4), "Chou-fleur Vapeur au Beurre Noisette" (`steam` r3) | this cut |
| B | Italian | cavolfiore | HEAD record titles "Cavolfiore al Forno" (`oven_roast` r4) and "Cavolfiore Saltato all'Aglio" (`saute` r2) | this cut |
| D | Swedish | blomkål / ugnsrostad blomkål / currystekt blomkål | Cut frontmatter `name_sv: Blomkål`; Sara Lindberg "Ugnsrostad blomkål" (`oven_roast` r5); Ingela Persson "Currystekt blomkål med ris & cashewnötter" (`saute` r6); HEAD `whole_roast` r4 title "Ugnsrostad Hel Blomkål" | this cut |
| D | Danish | blomkål | Cut frontmatter `name_da: Blomkål`; Beate Grandahl "Blomkål i airfryer" (`air_fryer` r7); Anne Nørgaard Kristensen "Dampet Blomkål med Fetacreme" (`steam` r5) | this cut |
| D | Polish | kalafior | Szy "Kalafior z patelni" (`saute` r5) | this cut |

All eight rows rest on the cut's own frontmatter and records. No other language name is claimed: Turkish, Arabic, Japanese and Russian names were not looked up in a fetched source for this cut, so no name is recorded from them.

## Prominent recipes

### Whole roasted cauliflower (Jamie Oliver, British)
**Source**: jamieoliver.com; https://www.jamieoliver.com/recipes/vegetables/whole-roasted-cauliflower (published 25 January 2016; fetched 2026-12-27) · **Serves** 4
A whole cauliflower is rubbed with a thyme and smoked-paprika paste and roasted covered in a casserole at 180 °C with dry sherry, lemon juice and a cross cut into its base for about 1 hour 20 minutes, the lid off for the last 20 minutes, then finished with tinned plum tomatoes for 10 minutes and scattered with toasted flaked almonds and parsley. Stored as `whole_roast` r5.

### Air Fryer Tandoori Gobi / Cauliflower Tikka (Bhavana Patil, Indian)
**Source**: indianveggiedelight.com; https://www.indianveggiedelight.com/air-fryer-tandoori-gobi (published 7 August 2021; modified 13 February 2026; fetched 2026-12-27) · **Serves** 4
Cauliflower florets are marinated 30–60 minutes in hung curd with besan, ginger-garlic paste, turmeric, Kashmiri chilli, cumin, chaat masala, garam masala, kasuri methi, lemon juice and oil, then air-fried at 360 °F (180 °C) for 14–18 minutes, shaking the basket halfway, and served with lemon, onion and green chutney. Stored as `air_fryer` r8.

### Blomkål i airfryer (Beate Grandahl, Danish)
**Source**: hurtigmums.dk; https://www.hurtigmums.dk/blomkaal-i-airfryer (published 19 October 2024; fetched 2026-12-27) · **Serves** 4
A cauliflower head is cut into 1–1½ cm slices, brushed on both sides with an oil, mustard, smoked and sweet paprika, onion and garlic powder marinade, placed on baking paper with grated mozzarella on top and air-fried at 180 °C for about 12–15 minutes, until the cheese is golden. Stored as `air_fryer` r7.

### Ugnsrostad blomkål (Sara Lindberg, Swedish)
**Source**: koktips.se; https://koktips.se/ugnsrostad-blomkal-veganskt-gott-lattlagat (published 25 April 2025; updated 27 November 2026; fetched 2026-12-27) · **Serves** 4
Cauliflower florets are tossed with olive oil, paprika, chilli flakes and black pepper, roasted at 220 °C for 25–30 minutes (turning halfway), then topped with grated cheddar and parmesan and roasted 5 minutes more, until golden with a few dark edges. Stored as `oven_roast` r5.

## Research files by cooking method

| Method | Leaf | Records | Traditions | Groups | Numeric sources | Status |
|---|---|---|---|---|---|---|
| Air Fryer | [Air Fryer](./cauliflower-air_fryer.md) | 8 | US ×5, CA, DK, IN | A, B, D | 0 numeric; 8 medium (all flagged) | complete; no consensus; no Group C |
| Oven Roast | [Oven Roast](./cauliflower-oven_roast.md) | 5 | MA, IN, Levantine–European (with doubt), IT, SE | A, B, C, D | 4 numeric pairs; 1 medium (flagged) | complete; consensus opened (82–88 °C) |
| Sauté | [Sauté](./cauliflower-saute.md) | 6 | Levantine, IT, IN, FR, PL, SE | A, B, C, D | 4 numeric pairs; 2 no figure | complete; consensus opened (78–85 °C) |
| Steam | [Steam](./cauliflower-steam.md) | 5 | CN, IN, FR, MA, DK | A, B, C, D | 4 numeric pairs; 1 no figure | complete; consensus opened (82–85 °C) |
| Whole Roast | [Whole Roast](./cauliflower-whole_roast.md) | 6 | Levantine, IR (Persian), IN, SE, GB ×2 | A, B, C, D | 4 numeric pairs; 2 medium (flagged) | complete; consensus opened (86–92 °C) |

All five declared methods have a leaf file and every leaf meets the 4–6-source collection floor (the air-fryer leaf holds eight). `methods:` equals the leaves exactly: `air_fryer`, `oven_roast`, `saute`, `steam`, `whole_roast`. The method sweep on 2026-12-27 also examined methods that did **not** become leaves:

- `boil` — not registered as a leaf this pass. The HEAD cut profile itself describes boiling in salted water, and the Danish and Swedish steam searches also turned up boiled cards: bornholmiglimt.com *Dampet blomkål med tahincreme* (Christina) boils a whole head about 10 minutes; nogetiovnen.dk *Stuvet blomkål med mælk el. fløde* (Gitte Hansen) damp-cooks the florets and then makes a white sauce; receptfavoriter.se *Kokt blomkål* has no named author. No qualifying 4–6-source boil leaf with named authors was built, so the method was not registered; the leads are logged.
- `deep_fry` — not registered as a leaf. Breaded deep-fried cauliflower cards were seen (fajnegotowanie.pl *Smażony kalafior*, Patrycja Kaminiecka; beszamel.pl photo-credit card; smaker.pl site card; farmersandchefs.se *Cauliflower Wings* brand mix card; przepisy.pl brand card); none was a full named-author from-scratch card to build a leaf from, and the pan-fried Polish and Swedish cards were stored in `saute`.
- `grill`, `microwave`, `pressure_cooker`, `slow_cooker`, `smoker`, `simmer`, `stew`, `poach`, `sous_vide`, `stir_fry`, `oven_broil` — not searched separately this pass; no plain-cauliflower card for them was fetched. `charcoal_grill` is not listed separately; the Indian *tandoori gobi* card (`air_fryer` r8) states the dish can also be grilled, and its air-fryer route is stored as the card's main method. Cauliflower cheese / gratin (arla.se, madentusiasten.dk, skanemejerier.se, metromode.se, espressomedia.se) is a dish (a cheese sauce and gratin finish), not a method leaf for this cut.

No empty leaf was created and no method without a qualifying 4–6-source leaf was added to `methods:`.

## Open gaps

### State of the cut — 2026-12-27 (first full pass)

Five leaves, five methods (`methods:` equals the leaves exactly). This pass rebuilt the five old leaves in the current format while keeping their HEAD cookbook records verbatim (one added `**Tradition**` line each) and their `## Cut profile` and `## Styckesprofil` byte-identical, added `culinary_groups` to the cut and all leaves, added `Tree position` tables to all five leaves and corrected the stale `docs/recipe_research/` path in three of them, removed the stray trailing `---` in `saute`, added `culinary_groups: [A, B, C, D]` to the cut, `quality_assessed` → 2026-12-27, and the temperature evidence table, language index, Prominent recipes, Research files table, method sweep and cross-cut declaration:

1. `air_fryer` went from six records to eight: Beate Grandahl / Hurtigmums (Danish, **Group D**) and Bhavana Patil / Indian Veggie Delight (Indian, **Group A**). Records 1–6 kept verbatim (each with one `**Tradition**` line added). No consensus table: no record prints a probe figure.
2. `oven_roast` went from four records to five: Sara Lindberg / Koktips (Swedish, **Group D**). Records 1–4 kept verbatim (one `**Tradition**` line added to each; the HEAD Ottolenghi record r3 keeps group C with the doubt recorded). **`## Temperature consensus` opened** on the four numeric HEAD records (range 82–88 °C). One record is flagged (`r5`, medium oven setting above the declared 175 °C ceiling).
3. `saute` went from four records to six: Szy / facetikuchnia.com.pl (Polish, **Group D**) and Ingela Persson / Ekolådan (Swedish, **Group D**). Records 1–4 kept verbatim (one `**Tradition**` line added to each). **`## Temperature consensus` opened** on the four numeric HEAD records (range 78–85 °C).
4. `steam` went from four records to five: Anne Nørgaard Kristensen / Madkampen (Danish, **Group D**). Records 1–4 kept verbatim (one `**Tradition**` line added to each). **`## Temperature consensus` opened** on the four numeric HEAD records (range 82–85 °C).
5. `whole_roast` went from four records to six: Jamie Oliver (British, **Group B**) and Samuel Goldsmith / BBC Good Food (British, **Group B**). Records 1–4 kept verbatim (one `**Tradition**` line added to each). **`## Temperature consensus` opened** on the four numeric HEAD records (range 86–92 °C). Two records are flagged (`r5`, `r6`, medium oven settings above the declared 175 °C ceiling).

Still open, as search results rather than assertions:

1. **Group gaps in individual leaves**: `air_fryer` has **no Group C record** (A ×1, B ×6, D ×1); Turkish air-fryer cauliflower cards searched in Turkish (*air fryer karnabahar tarifi*) were anonymous or editorial and none was fetched. `oven_roast`, `saute`, `steam` and `whole_roast` cover all four groups A–D with no record declared outside A–D. On the cut as a whole: A ×6, B ×12, C ×6, D ×6 = 30 records.
2. **Numeric gaps**: four leaves have a consensus table (3+ numeric sources each); `air_fryer` has none (0 numeric sources). All 16 numeric sources are HEAD records; **no record fetched on 2026-12-27 prints an internal temperature or probe step** — the eight new cards print oven or air-fryer settings or no degree and judge doneness by tenderness, colour, crispness or a skewer. `air_fryer` r1–r8, `oven_roast` r5 and `whole_roast` r5–r6 carry medium figures; the other three new records print no degree at all.
3. **Band-edge and ceiling flags**: 11 records are flagged — all 11 medium figures (`air_fryer` r1–r8, `oven_roast` r5, `whole_roast` r5, r6) print air or oven settings of 180–220 °C, above the cut's highest declared ceiling of 175 °C; they are medium settings, not probe readings. No probe figure in any leaf is above the ceiling or within 5 °C of it: the highest probe figure is 92 °C (`whole_roast` r1 and r4), 8 °C below the 100 °C `tender` ceiling, and the lowest is 78 °C (`saute` r2), 12 °C below the `tender` 90 °C floor. The `caramelized` band (150–175 °C) is a surface-browning band; the cut declares no medium band, so the air and oven settings are compared with the declared probe ceiling only and flagged for visibility.
4. **Head-band and frozen-prose mismatch**: the cut's HEAD `## Cut profile` describes sautéing cauliflower florets only and its pull target 80–85 °C, while the cut now carries five leaves; the frozen `## Styckesprofil` speaks of Swedish cauliflower in general (boiled, steamed, gratinated, oven-roasted). Both are kept byte-identical this pass as the rules require; rewriting the cut profile for the five-method cut needs an explicit decision outside this pass. The bands are the HEAD probe-temperature bands; the air-fryer and oven settings are medium figures that the bands cannot express.
5. **Boundary notes in new records**: `air_fryer` r7 (Danish) uses 1–1½ cm slices of the whole head, not florets, on baking paper, at 180 °C, with mozzarella; its recipe card prints 10 minutes of cooking time while the step prints 12–15 minutes. `air_fryer` r8 (Indian *tandoori gobi*) marinates the florets 30–60 minutes in yogurt and besan; the page also gives an oven route (190 °C, 15–20 minutes) and says pan and grill routes exist; its card prints 10 minutes while the step prints 14–18 minutes. `oven_roast` r5 (Swedish) is a floret roast finished with cheddar and parmesan, and the page calls the dish vegan in its headline while the ingredients include cheese. `saute` r5 (Polish) fries and braises the raw florets covered in a deep pan (a sauté-with-lid boundary) and adds the oil by eye; `saute` r6 (Swedish) turns the pan-fried florets into a curry fried-rice dish with cold cooked rice (the rice is part of the dish). `steam` r5 (Danish) steams thick slices in a covered pan (*damp*) for 3–5 minutes and serves them with an uncooked feta-yogurt cream. `whole_roast` r5 (British) roasts the whole head covered in a casserole with sherry, lemon and tomatoes at 180 °C; `whole_roast` r6 (British) blanches the whole head 3 minutes and steams it dry 5–10 minutes before roasting at 220 °C with a herb-paprika oil. HEAD records: `saute` r2 and r4 blanch the florets first; `steam` r3 makes the brown butter separately; `steam` r2 pours a spiced oil over after steaming; `oven_roast` r1's *chermoula* and `steam` r4's *smen* are recorded as written. Dates: the madkampen.dk, ekoladan.se and fajnegotowanie.pl pages show no publication date in their page text (the search index gave 2015-10-18 for madkampen.dk; the record states the fetch date and the search-index date is noted); the BBC Good Food page shows no date but states the recipe is from Good Food magazine, Vegetarian Christmas 2022; the koktips.se page shows published 25 April 2025, updated 27 November 2026; the indianveggiedelight.com page shows published 7 August 2021, modified 13 February 2026.
6. **Method leads not opened**: `boil` (bornholmiglimt.com whole-head boil, nogetiovnen.dk stewed card, receptfavoriter.se anonymous card — held); `deep_fry` (fajnegotowanie.pl breaded card, beszamel.pl photo-credit card, smaker.pl site card, farmersandchefs.se brand card, przepisy.pl brand card — held); `grill`, `microwave`, `pressure_cooker`, `slow_cooker`, `smoker`, `simmer`, `stew`, `poach`, `sous_vide`, `stir_fry`, `oven_broil` not searched separately; cauliflower cheese / gratin is a dish, not a method leaf. Held pages: Swedish oven cards (alltommat.expressen.se Thomas Sjögren — a whole-head `whole_roast` card held; dietdoctor.com/se Anne Aobadia; vinochmatguiden.se Helena Ekman; receptfavoriter.se anonymous; kokaihop.se member cards; katarinasspis.se blog post), Swedish steam cards (madentusiasten.dk no author; metromode.se editorial; receptfavoriter.se anonymous), Danish steam cards (skagenfood.dk Christina Ovesen and Peter Nøhr Christensen; danskgartneri.dk Lone Kjær; bornholmiglimt.com Christina; nogetiovnen.dk Gitte Hansen; fettogforstand.no site byline), Danish air-fryer cards (swedeats.se no author; airfryer-receptbok.se site brand; arla.dk brand card; leclubairfryer.com Turkish anonymous), Polish saute and oven cards (receptfavoriter.se anonymous; smaker.pl member cards; fajnegotowanie.pl breaded deep-fry; beszamel.pl; przepisy.pl brand; winiary.pl brand; przysmażane/other site cards), Turkish air-fryer and saute cards (leclubairfryer.com anonymous; no named-author *karnabahar kavurması* card fetched), Indian air-fryer leads (Sandhya's Kitchen British-Indian card; Piping Pot Curry aloo gobi; Food Network gobi manchurian; My Food Story first-name-only byline), the whole-roast leads (greatbritishchefs.com Aimee Ryan; delish.com Taylor Ann Spencer; themodernproper.com; thekitchn.com; spendingpennies.com anonymous; NYT Mark Bittman; M&S Tom Kerridge brand card; ingmar.app first-name-only byline; Erken archive) and the cauliflower-cheese gratin cards. Rejected pages: anonymous aggregators, editorial/site bylines without a named author, brand recipe cards, member-username cards, photo-credit cards, and cards without full quantities.

### Cross-cut URL overlap

All 14 full URLs cited across the five leaves were checked tree-wide in `recipes/`:

- `air_fryer`: liveeatlearn.com/air-fryer-cauliflower (HEAD); familyfoodonthetable.com/air-fryer-cauliflower (HEAD); loveandlemons.com/air-fryer-cauliflower (HEAD); thekitchn.com/air-fryer-buffalo-cauliflower-recipe-23257505 (HEAD); shesnotcookin.com/air-fryer-buffalo-cauliflower (HEAD); buildyourbite.com/air-fryer-buffalo-cauliflower (HEAD); hurtigmums.dk/blomkaal-i-airfryer; indianveggiedelight.com/air-fryer-tandoori-gobi
- `oven_roast`: koktips.se/ugnsrostad-blomkal-veganskt-gott-lattlagat
- `saute`: facetikuchnia.com.pl/kalafior-z-patelni; ekoladan.se/recept/currystekt-blomkal-med-ris-cashewnotter
- `steam`: madkampen.dk/c-salater/blandede-salater/dampet-blomkaal-med-fetacreme
- `whole_roast`: jamieoliver.com/recipes/vegetables/whole-roasted-cauliflower; bbcgoodfood.com/recipes/whole-roasted-cauliflower

No URL is shared with another cut file (0 cross-cut URL overlaps) and no URL repeats inside this cut (0 intra-cut duplicates). Domains that also appear on other cuts with different URLs: hurtigmums.dk (lamb roasts, `vegetables/alliums/roasted_garlic-oven_roast.md`), koktips.se (`beef/ground/ground_beef-oven_bake.md`; a held lead in `cabbage.md`), ekoladan.se (`lamb/roasts/lamb_shoulder-boil.md`, `vegetables/mushrooms/button_mushrooms-oven_roast.md`; held leads in `cabbage.md`), jamieoliver.com and bbcgoodfood.com (many meat leaves), familyfoodonthetable.com (`pork/roasts/pork_loin_roast-slow_cooker.md`), loveandlemons.com (`broccoli-air_fryer.md`, `eggplant-air_fryer.md`, `corn_on_cob-air_fryer.md`), thekitchn.com (several lamb and chicken leaves), shesnotcookin.com (`chicken_thigh_bone_in-slow_cooker.md`), buildyourbite.com (`portobello_mushrooms-air_fryer.md`). None of those other pages is the same URL.
