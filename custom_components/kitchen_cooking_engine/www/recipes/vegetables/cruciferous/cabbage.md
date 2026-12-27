<!-- KCE:CUT
type: cut
slug: cabbage
name: Cabbage
name_sv: Vitkål
name_da: Kål
category: vegetables
meat: cruciferous
cut_type: Cruciferous
methods:
- braise
- grill
- oven_roast
- saute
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
quality_assessed: 2026-12-27
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 1
culinary_groups: [A, B, C, D]
-->
# Cabbage — Cut Overview

## Cut profile

Cabbage (*Brassica oleracea* var. *capitata*) braised is one of the most globally distributed vegetable preparations: German Rotkohl, French *chou braisé*, Polish *kapusta duszona*, Indian dum-cooked cabbage, and Chinese red-braised cabbage all transform the pungent, crunchy raw leaves through long, moist cooking into a tender, sweet, and deeply flavourful result. The technique involves long gentle simmering in a small amount of liquid (wine, vinegar, stock, or a combination) with a lid on, allowing the cabbage to stew in its own juices. Pull temperature for a fully braised cabbage wedge or shred: 88–95 °C (190–203 °F) — at this point the cell walls have fully collapsed, the harsh glucosinolates have converted to gentler compounds, and the texture is yielding and silky. A MEATER probe is inserted through the outer layers of a wedge into the thickest part of the core, or into the densest part of the shred pile.

## Styckesprofil

Vitkål är det stora, runda huvudet av *Brassica oleracea* som svensk handel säljer året runt, med svensk skörd från sensommaren och hösten och import under våren. Huvudet är tätt packat av blad kring en kort stam, och det är stammen och de grova bladnerverna som avgör hur länge kålen behöver — strimlad mjuknar den snabbt, i klyftor tar den betydligt längre tid. I svenskt kök blir den kåldolmar, långkål till julskinkan, surkål och coleslaw, och den kokas eller bräseras med smör, ättika och sirap så att sötman balanserar kålens svavel. Skär bort stammen och de grövsta nerverna, och salta gärna strimlorna en stund före tillagning om du vill att de ska falla ihop snabbare.

## Temperature evidence

The cut holds 22 records across four leaves, on 22 distinct source citations: 8 records with a full `https://` URL (the 2 HEAD records that print one — `https://www.maangchi.com` in `grill` r1 and `https://hot-thai-kitchen.com` in `saute` r1 — plus 6 new URLs fetched 2026-12-27) and 14 HEAD cookbook citations kept as written (two of them mention a domain without a scheme: `seriouseats.com/easy-roasted-cabbage-wedges-recipe` in `oven_roast` r1 and `ottolenghi.co.uk` in `oven_roast` r3). Every printed thermal figure is recorded as printed, with both °F and °C where the source prints both. **Numeric sources (a pull figure and a numeric final serving figure): 16** — all HEAD: `braise` r1–r4, `grill` r1–r4, `oven_roast` r1–r4 and `saute` r1–r4. The 3-source consensus gate is met in all four leaves (`braise` 88–96 °C, `grill` 85–92 °C, `oven_roast` 84–92 °C, `saute` 78–86 °C), so all four carry `## Temperature consensus`. **Medium figures: 1** — `oven_roast` r5 (oven 400 °F / 200 °C, 20–25 min). **Records with no printed degree at all: 5** — `braise` r5, `braise` r6, `grill` r5, `saute` r5 and `saute` r6. **One figure per record:** each record is counted once even where the page prints both scales. **Flagged records: 2** (see below). **Consensus leaves: 4** (all four).

**Convention and ceiling.** The cut's HEAD `doneness` blocks are kept byte-identical: `crisp_tender` (target 85 °C / 185 °F, band 80–90 °C / 175–195 °F, `usda_safe: true`) and `tender` (target 95 °C / 203 °F, band 90–100 °C / 195–212 °F, `usda_safe: true`, `recommended: true`). The cut's highest declared ceiling is 100 °C; all 16 printed probe figures (78–96 °C) sit below it and none is above it. The highest probe figure, 96 °C (`braise` r1), is 4 °C below the 100 °C ceiling, so **one record is flagged as a proximity flag only** (`braise` r1). The probe figures span 78–96 °C: `saute` (78–86 °C) sits in the `crisp_tender` band (80–90 °C), starting 2 °C below its floor; `grill` (85–92 °C) and `oven_roast` (84–92 °C) sit in that band and cross its 90 °C top edge into `tender`; `braise` (88–96 °C) sits at and just under the 90 °C floor of the `tender` band and up to 96 °C. **One medium setting sits above the 100 °C declared ceiling:** `oven_roast` r5 prints a 400 °F / 200 °C oven setting, 100 °C above the cut's highest declared ceiling; it is an oven air setting, not a probe reading, and the cut declares no medium band, so it is flagged for visibility and not as a probe breach. The cut declares no medium band, so no other medium figure is compared to it. No regulator (USDA or Livsmedelsverket) sets an internal-temperature safety floor for cabbage; the `usda_safe` flag on the bands is the HEAD value. **Flagged records: 2** (`braise` r1, proximity only, 4 °C below the 100 °C ceiling; `oven_roast` r5, medium setting above the declared probe ceiling, not a probe reading).

| Source | Leaf | Country | Figure (as printed) | Method |
|---|---|---|---|---|
| Nigel Slater (HEAD) | `braise` r1 | GB/DE | 90–96 °C (194–205 °F) pull and served (numeric pair; flagged: proximity, 4 °C below the 100 °C ceiling) | braise, 1 hr 15 min – 1 hr 30 min |
| Julia Child (HEAD) | `braise` r2 | FR | 88–92 °C (190–198 °F) pull and served (numeric pair) | blanch 5 min, braise 165 °C, 1½–2 hr |
| Madhur Jaffrey (HEAD) | `braise` r3 | IN | 88–92 °C (190–198 °F) pull and served (numeric pair) | braise, 20–25 min |
| Fuchsia Dunlop (HEAD) | `braise` r4 | CN | 88–95 °C (190–203 °F) pull and served (numeric pair) | braise, 15–20 min |
| Ezgi Özsoy / TahtaKepçe | `braise` r5 | TR | no figure | braise, 15 + 20 min |
| Dorota Kamińska | `braise` r6 | PL | no figure | braise, 20 + 5 min |
| Maangchi (HEAD) | `grill` r1 | KR | 85–90 °C (185–194 °F) pull and served (numeric pair) | grill, 12–15 min |
| Francis Mallmann (HEAD) | `grill` r2 | AR | 88–92 °C (190–198 °F) pull and served (numeric pair) | plancha over embers, 15–20 min |
| Madhur Jaffrey (HEAD) | `grill` r3 | IN | 85–90 °C (185–194 °F) pull and served (numeric pair) | grill, 12–15 min |
| Deborah Madison (HEAD) | `grill` r4 | US | 85–90 °C (185–194 °F) pull and served (numeric pair) | grill, 12–14 min |
| Fredriks Fika / ELLE | `grill` r5 | SE | no figure | direct heat, then covered indirect heat until soft |
| J. Kenji López-Alt (HEAD) | `oven_roast` r1 | US | 85–88 °C (185–190 °F) pull and served (numeric pair) | oven 220 °C (425 °F), 25–30 min |
| Magnus Nilsson (HEAD) | `oven_roast` r2 | SE | 88–92 °C (190–198 °F) pull and served (numeric pair) | oven 200 °C (400 °F), 35–45 min |
| Yotam Ottolenghi (HEAD) | `oven_roast` r3 | Levantine–European (with doubt) | 86–90 °C (187–194 °F) pull and served (numeric pair) | oven 220 °C (425 °F), 45–55 min |
| Hugh Fearnley-Whittingstall (HEAD) | `oven_roast` r4 | GB | 84–88 °C (183–190 °F) pull and served (numeric pair) | oven 200 °C (400 °F), 30–35 min |
| Roxana Begum / The Delicious Crescent | `oven_roast` r5 | IN | no inner figure; oven 400 °F / 200 °C printed (flagged: 100 °C above the 100 °C declared probe ceiling; medium setting, not probe) | oven 200 °C, 20–25 min |
| Pailin Chongchitnant (HEAD) | `saute` r1 | TH | 78–82 °C (172–180 °F) pull and served (numeric pair) | stir-fry, 5–7 min |
| Fuchsia Dunlop (HEAD) | `saute` r2 | CN | 80–84 °C (176–183 °F) pull and served (numeric pair) | stir-fry, 6–8 min |
| Madhur Jaffrey (HEAD) | `saute` r3 | IN | 82–86 °C (180–187 °F) pull and served (numeric pair) | sauté, 10–12 min |
| Nigel Slater (HEAD) | `saute` r4 | GB/DE | 82–86 °C (180–187 °F) pull and served (numeric pair) | sauté, 8–10 min |
| Tayo Oredola / Low Carb Africa | `saute` r5 | NG | no figure | pan-fry and simmer, about 25 min |
| Svenska Diabetesförbundet | `saute` r6 | SE | no figure | butter-fry over low heat, a few minutes |

The printed probe figures span 78 °C to 96 °C (172 °F to 205 °F): `saute` 78–86 °C, `grill` 85–92 °C, `oven_roast` 84–92 °C and `braise` 88–96 °C. The cut's HEAD bands are unchanged (`crisp_tender`: target 85 °C / 185 °F, band 80–90 °C / 175–195 °F; `tender`: target 95 °C / 203 °F, band 90–100 °C / 195–212 °F, `recommended: true`). The leaves record the probe figures and the medium setting as printed and do not convert or average them. All four leaves meet the 3-source gate; the medium record and the no-figure records are excluded from the ranges.

## Names for this cut in other languages

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| A | Korean | yangbaechu / yangbaechu gui | Maangchi's HEAD record title "Yangbaechu Gui (Korean Grilled Cabbage — BBQ style)" (`grill` r1) | this cut |
| A | Thai | Pad Kalam Plee | Pailin Chongchitnant's HEAD record title "Pad Kalam Plee (Thai Stir-Fried Cabbage)" (`saute` r1); the Romanised name is the one the source prints | this cut |
| A | Chinese | 红烧白菜 (hóng shāo báitài) / 干煸白菜 (gān biān báitài) | Fuchsia Dunlop's HEAD record titles in `braise` r4 and `saute` r2 | this cut |
| A | Indian | bandh gobhi / patta gobi | HEAD record titles "Bandh Gobhi Dum" (`braise` r3) and "Bandh Gobhi aur Zeera" (`saute` r3); the HEAD cut profile names "patta gobi ki sabzi" | this cut |
| B | English | cabbage | Cut frontmatter `name: Cabbage`; the fetched leads and the HEAD titles all use "cabbage" | this cut |
| B | German | Rotkohl / Schmorkohl | HEAD `braise` r1: "his interpretation of *Rotkohl*, the German braised red cabbage classic"; HEAD `saute` r4 title "Schmorkohl / Sautéed Sweetheart Cabbage with Caraway and Cream" | this cut |
| B | French | chou braisé | HEAD `braise` r2 title "Chou Braisé" and cut-profile wording "*chou braisé*" | this cut |
| C | Turkish | kapuska / lahana / lahana kavurması | TahtaKepçe (Ezgi Özsoy): "Lahana ile Yapılan Seveni Çok: Kapuska Tarifi" — the dish is *kapuska*, made from *lahana* (cabbage), `braise` r5 (fetched 2026-12-27); Yemek.com "Lahana Kavurması" (fetched and held): *lahana kavurması* | this cut |
| D | Swedish | vitkål / grillad vitkål / smörstekt vitkål | Cut frontmatter `name_sv: Vitkål`; Fredriks Fika (ELLE): "Grillad vitkål" (`grill` r5); Svenska Diabetesförbundet: "Smörstekt vitkål" (`saute` r6) | this cut |
| D | Polish | biała kapusta / kapusta zasmażana | Dorota Kamińska: "Kapusta zasmażana" — the ingredient list prints "1 główka białej kapusty" and the dish is *kapusta zasmażana* (`braise` r6) | this cut |
| D | Danish | kål | Cut frontmatter `name_da: Kål` (no Danish page was fetched this pass) | this cut |

All eleven rows rest on the cut's own frontmatter and records or on pages fetched on 2026-12-27 (Yemek.com *Lahana Kavurması* and the Danish air-fryer cards are fetched pages recorded in the leaves' search logs and held, not stored as records). No other language name is claimed: Russian, Arabic, Japanese and Swahili names were not looked up in a fetched source for this cut, so no name is recorded from them.

## Prominent recipes

### Kapuska (Ezgi Özsoy, TahtaKepçe, Turkish)
**Source**: tahtakepce.com; https://tahtakepce.com/kapuska (published 26 August 2021; fetched 2026-12-27) · **Serves** 6
One kilogram of shredded white cabbage is fried briefly with onion, tomato paste, butter and oil, then cooked covered over low heat in its own juices for 15 minutes before 3 cups of boiling water, rice, salt, black pepper and red pepper flakes go in and it cooks covered 20 minutes more. Stored as `braise` r5.

### Grillad vitkål (Fredriks Fika, ELLE, Swedish)
**Source**: fredriksfika.elle.se; https://fredriksfika.elle.se/fredriks-middagstips/grillad-vitkal (published 11 July 2022; fetched 2026-12-27) · **Serves** 4
A head of white cabbage is cut into four pieces without removing the stem, brushed with olive oil and seasoned with salt, black pepper and thyme, then grilled over direct heat until coloured and with the lid closed over indirect heat until soft. Stored as `grill` r5.

### Indian Cabbage Recipe (Oven Roasted) (Roxana Begum, The Delicious Crescent, Indian)
**Source**: thedeliciouscrescent.com; https://thedeliciouscrescent.com/indian-cabbage-recipe (published 26 May 2023; updated 23 April 2026; fetched 2026-12-27) · **Serves** 6
Four cups of shredded cabbage and one cup of shredded carrot are tossed with oil, ginger, green chilli, cumin, turmeric and curry leaves, spread on a lined baking sheet and roasted at 400 °F (200 °C) for 20–25 minutes, stirring halfway, then finished with fresh coconut, cilantro and lemon. Stored as `oven_roast` r5, and it is the cut's one medium-figure record above the declared probe ceiling.

### African Fried Cabbage Recipe (Tayo Oredola, Low Carb Africa, Nigerian)
**Source**: lowcarbafrica.com; https://lowcarbafrica.com/african-cabbage-rice (published 31 January 2023; updated 5 August 2026; fetched 2026-12-27) · **Serves** 4
Half a head of chopped green cabbage is stirred into a palm-oil, onion, tomato–bell pepper–habanero base with crayfish, shrimp, smoked catfish, carrots and scallions and simmered about 10 minutes more until it shrinks. Stored as `saute` r5.

## Research files by cooking method

| Method | Leaf | Records | Traditions | Groups | Numeric sources | Status |
|---|---|---|---|---|---|---|
| Braise | [Braise](./cabbage-braise.md) | 6 | GB/DE, FR, IN, CN, TR, PL | A, B, C, D | 4 numeric pairs; 2 no figure | complete; consensus opened (88–96 °C) |
| Grill | [Grill](./cabbage-grill.md) | 5 | KR, AR (outside A–D), IN, US, SE | A, B, D | 4 numeric pairs; 1 no figure | complete; consensus opened (85–92 °C); no Group C |
| Oven Roast | [Oven Roast](./cabbage-oven_roast.md) | 5 | US, SE, Levantine–European (with doubt), GB, IN | A, B, C, D | 4 numeric pairs; 1 medium (flagged) | complete; consensus opened (84–92 °C) |
| Sauté | [Sauté](./cabbage-saute.md) | 6 | TH, CN, IN, GB/DE, NG, SE | A, B, C, D | 4 numeric pairs; 2 no figure | complete; consensus opened (78–86 °C) |

All four declared methods have a leaf file and every leaf meets the 4–6-source collection gate. `methods:` equals the leaves exactly: `braise`, `grill`, `oven_roast`, `saute`. The method sweep on 2026-12-27 also examined methods that did **not** become leaves:

- `air_fryer` — not registered as a leaf this pass. Air-fryer cabbage cards were fetched and seen (The Big Man's World, Arman Liew; Running to the Kitchen, Gina Matsoukas; Sustainable Cooks, Sarah Cook; One Hungry Bunny, Katie Pfeffer; Dishing Delish; Temecula Blogs; Berly's Kitchen — American/Group B; Sandhya's Kitchen, curry-spiced cabbage steaks — British-Indian; and the Danish cards `madopskrifter-til-airfryer.dk` and `opskrifter-for-alle.dk`, both bylined to an editorial desk or site name, not a named author). No qualifying in-language Group A, C or D air-fryer card with a named author and full quantities was found, so the leads were logged and no single-tradition leaf was created.
- `steam`, `boil`, `deep_fry`, `pressure_cooker`, `slow_cooker`, `smoker`, `simmer`, `stew`, `poach`, `sous_vide`, `oven_broil`, `stir_fry` — not searched as separate methods this pass; no plain-cabbage card for them was fetched. A Nigerian *Instant Pot Cabbage* (Deborah Olayiwola, Afrifoodnetwork) was seen as a pressure-cooker lead and not fetched; pressure-cooker cabbage is a steam-type cook. `charcoal_grill` is covered inside `grill` (the Argentine plancha/ember card and the HEAD charcoal/grill records). Stuffed cabbage (*kåldolmar*, *gołąbki*, *sarma*, *cabbage rolls*) is a different preparation of the leaves and not a method leaf for this cut.

No empty leaf was created and no method without a qualifying 4–6-source leaf was added to `methods:`.

## Open gaps

### State of the cut — 2026-12-27 (first full pass)

Four leaves, four methods (`methods:` equals the leaves exactly). This pass rebuilt the four old leaves in the current format while keeping their HEAD cookbook records verbatim (one added `**Tradition**` line each) and their `## Cut profile` and `## Styckesprofil` byte-identical, added `culinary_groups` to the cut and all leaves, added `Tree position` tables to all four leaves, removed the stray trailing `---` in `oven_roast`, added `culinary_groups: [A, B, C, D]` to the cut, `quality_assessed` → 2026-12-27, and the temperature evidence table, language index, Prominent recipes, Research files table, method sweep and cross-cut declaration:

1. `braise` went from four records to six: Ezgi Özsoy / TahtaKepçe (Turkish, **Group C**) and Dorota Kamińska (Polish, **Group D**). Records 1–4 kept verbatim. **`## Temperature consensus` opened** on the four numeric HEAD records (range 88–96 °C). One record is flagged for proximity (`r1`, 4 °C below the 100 °C ceiling).
2. `grill` went from four records to five: Fredriks Fika / ELLE (Swedish, **Group D**). Records 1–4 kept verbatim; the HEAD Argentine record `r2` is declared outside Culinary Groups A–D. **`## Temperature consensus` opened** on the four numeric HEAD records (range 85–92 °C).
3. `oven_roast` went from four records to five: Roxana Begum / The Delicious Crescent (Indian, **Group A**). Records 1–4 kept verbatim (one `**Tradition**` line added to each; the HEAD Ottolenghi record `r3` keeps group C with the doubt recorded); the stray duplicate `---` separator at the end removed. **`## Temperature consensus` opened** on the four numeric HEAD records (range 84–92 °C). One record is flagged (`r5`, medium oven setting above the declared probe ceiling).
4. `saute` went from four records to six: Tayo Oredola / Low Carb Africa (Nigerian, **Group C**) and Svenska Diabetesförbundet (Swedish, **Group D**). Records 1–4 kept verbatim. **`## Temperature consensus` opened** on the four numeric HEAD records (range 78–86 °C).

Still open, as search results rather than assertions:

1. **Group gaps in individual leaves**: `grill` has **no Group C record** (A ×2, B ×1, D ×1 plus one record outside A–D); Turkish charcoal/ember-grilled cabbage cards were searched in Turkish (`mangalda lahana`, `közlenmiş lahana`, `közde lahana`) and no card with a named author and full quantities was fetched. `grill` also holds one record (r2, Argentine) declared outside A–D because the four group definitions do not name South America, as in other leaves in this tree. `oven_roast`'s Group C record is the HEAD Ottolenghi one, recorded with doubt. The other leaves cover all four groups A–D with no record declared outside A–D. On the cut as a whole: A ×8, B ×6, C ×3, D ×4 = 21 plus 1 outside A–D = 22 records.
2. **Numeric gaps**: all four leaves have a consensus table (3+ numeric sources each). All 16 numeric sources are HEAD records; **no record fetched on 2026-12-27 prints an internal temperature or probe step** — the six new cards print oven settings or no degree and judge doneness by tenderness, colour or char. `oven_roast` r5 prints a 400 °F / 200 °C oven setting (medium figure, flagged); the other five new records print no degree at all.
3. **Band-edge proximity flags**: two records are flagged — `braise` r1 (pull 90–96 °C, 4 °C below the cut's 100 °C ceiling; proximity only, no breach) and `oven_roast` r5 (400 °F / 200 °C oven setting, 100 °C above the declared probe ceiling; medium setting, not a probe reading). No probe figure in any leaf is above the ceiling or within 5 °C of it except `braise` r1. The `saute` range starts 2 °C below the `crisp_tender` 80 °C floor.
4. **Head-band and frozen-prose mismatch**: the cut's HEAD `## Cut profile` describes braised cabbage only (Germany, France, Poland, India, China) and its pull target 88–95 °C, while the cut now carries four leaves; the frozen `## Styckesprofil` speaks of Swedish cabbage in general. Both are kept byte-identical this pass as the rules require; rewriting the cut profile for the four-method cut needs an explicit decision outside this pass. The bands are the HEAD probe-temperature bands; `oven_roast`'s 200 °C oven setting is a medium figure that the bands cannot express.
5. **Boundary notes in new records**: `grill` r5 (Swedish) is a two-zone grill (direct colour, then covered indirect heat); `oven_roast` r5 (Indian) is the oven-roasted form of a South Indian *poriyal*, shredded rather than wedged, and its page also gives a stove-top route (stored in `oven_roast` on the dry-oven boundary); `braise` r5 (Turkish *kapuska*) cooks 15 minutes in the cabbage's own juices before the boiling water and rice go in; `braise` r6 (Polish *kapusta zasmażana*) braises covered in a little water and then finishes with a butter-flour roux; `saute` r5 (Nigerian) is a pan-fry of cabbage folded into a tomato-pepper base and simmered about 10 minutes, and it carries shrimp and smoked catfish as part of the dish; `saute` r6 (Swedish *smörstekt vitkål*) is a low-heat butter fry with no browning; `braise` r1 (HEAD) uses red cabbage, `braise` r4 (HEAD) napa cabbage (both kept verbatim under the trust rule); `grill` r5 and `oven_roast` r5 print no prep time or no probe step (as all new cards do); `saute` r6 prints "last updated 14 April 2025" with no publication date shown.
6. **Method leads not opened**: `air_fryer` (American and British-Indian cards fetched, Danish cards bylined to editorial desks, no qualifying Group A/C/D named-author card); `pressure_cooker` (Afrifoodnetwork Nigerian Instant Pot cabbage seen as a lead, not fetched); `steam`, `boil`, `deep_fry`, `slow_cooker`, `smoker`, `simmer`, `stew`, `poach`, `sous_vide`, `oven_broil`, `stir_fry` not searched separately; `charcoal_grill` covered inside `grill`. Held pages: Swedish grill cards (koket.se Jessica Frej, Johan Hedberg, Mattias Larsson; ica.se; foodfolder.se Terese Cedergren; liveslowrunfar.com; shop.broilking.se), Turkish braise cards (yemek.com ×3; nefisyemektarifleri; efsaneyemektarifleri; lezzet.com.tr; diolivo.com.tr), Polish braise and saute cards (kwestiasmaku, kuchnia-przepisy, polskiefoodies, polishfeast, polishyourkitchen, akademiasmaku, bedziejedzone, przepisy.pl, karmelowy.pl, emame-k.com, mypolishcuisine.com), Turkish saute cards (yemek.com *Lahana Kavurması*, kevserinmutfağı, turkishstylecooking.com), Russian fried-cabbage cards (lifehacker.ru, iamcook.ru, 1000.menu), Swedish oven and saute cards (ekoladan.se, koktips.se), Turkish oven cards (yemek.com *Fırında Lahana*, afiyetle.com, berkayturkkan.com), Indian oven leads (signatureconcoctions.com, inspiredcuisine.ca), American oven and grill cards (America's Test Kitchen, NYT, feelgoodfoodie, freshforkmarket), and the air-fryer cards listed in the method sweep. Rejected pages: anonymous aggregators, editorial/site bylines without a named author, brand recipe cards, AI-style aggregator pages, and cards without ingredient quantities.

### Cross-cut URL overlap

All 8 full URLs cited across the four leaves were checked tree-wide in `recipes/`:

- `braise`: tahtakepce.com/kapuska; dorotakaminska.pl/kapusta-zasmazana
- `grill`: maangchi.com (HEAD, inside r1's book citation); fredriksfika.elle.se/fredriks-middagstips/grillad-vitkal
- `oven_roast`: thedeliciouscrescent.com/indian-cabbage-recipe
- `saute`: hot-thai-kitchen.com (HEAD, inside r1's book citation); lowcarbafrica.com/african-cabbage-rice; diabetes.se/recept/smorstekt-vitkal

The 6 new 2026-12-27 URLs and the bare HEAD URL `https://www.maangchi.com` are shared with no other cut file. One pre-existing bare-domain HEAD citation is shared: `https://hot-thai-kitchen.com` (bare domain in the HEAD `saute` r1 record) also stands as a bare domain in HEAD records in `vegetables/green_vegetables/green_beans-saute.md` (r45) and `vegetables/tomatoes/roasted_tomatoes-air_fryer.md` (r38); it is kept verbatim under the trust rule and declared here. No URL repeats inside this cut (0 intra-cut duplicates). Domains that also appear on other cuts with different URLs: fredriksfika.elle.se (`pork/ribs/tjocka_revben-oven_roast.md`, listed there as a lead), thedeliciouscrescent.com (`chicken/chicken_burger-oven_broil.md`, `fish/other_sea_fish/swordfish-braise.md`), lowcarbafrica.com (several chicken, lamb and duck leaves), diabetes.se (`game/venison/venison_loin-pan_sear.md`), maangchi.com and hot-thai-kitchen.com (other Korean and Thai cards). None of those other pages is the same URL.
