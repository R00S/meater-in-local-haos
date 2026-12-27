<!-- KCE:CUT
type: cut
slug: corn_on_cob
name: Corn on the Cob
name_sv: Majskolv
name_da: Majskolbe
category: vegetables
meat: corn
cut_type: Corn
methods:
- air_fryer
- boil
- grill
- oven_roast
- steam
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
- name: charred
  target_c: 200
  target_f: 390
  min_c: 175
  min_f: 350
  max_c: 230
  max_f: 450
  usda_safe: true
cooking_methods_researched: 1 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-12-27
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 1
culinary_groups: [A, B, C, D]
-->
# Corn on the Cob — Cut Overview

## Cut profile

Corn on the cob (*Zea mays*) is cooked by five methods in this cut: boil, steam, grill, oven roast and air fryer. Boiling and steaming cook the ears evenly from all sides; grilling and roasting concentrate the sugars and brown the outer kernels; the air fryer does the same quickly with moving hot air. The best method depends on how the corn will be served and how fresh it is, because the sugars in the kernels turn to starch over time. The cut's tender target is 90–100 °C at the cob; the sources in the leaves rarely publish a core temperature and mostly judge by tender kernels.

## Styckesprofil

Majskolv är i svensk handel nästan alltid sötmajs, importerad större delen av året men med europeisk och svensk säsong från juli till september, då den säljs med blasten kvar och är som sötast. Kärnorna består till 70–75 % av vatten och innehåller socker som börjar omvandlas till stärkelse så snart kolven är skördad — därför smakar en nyplockad kolv sötare än en som legat några dagar, och därför kortas koktiden för färsk majs. Den vanligaste svenska serveringen är enkel: kokt eller grillad kolv med smör och salt, gärna till grillat på sommaren. Blasten kan vara kvar som skydd vid grillning och ugnsrostning, men ska tas bort vid kokning.

## Temperature evidence

The cut holds 31 records across five leaves, on 31 distinct source citations: 17 records with a full `https://` URL (the 6 HEAD air-fryer URLs and 2 HEAD URLs in `boil` r3 and `oven_roast` r3, all fetched 2026-12-15, plus 9 new URLs fetched 2026-12-27) and 14 HEAD cookbook citations kept as written. Every printed thermal figure is recorded as printed, with both °F and °C where the source prints both. **Numeric sources (a pull figure and a numeric final serving figure): 15** — all HEAD: `boil` r1–r4, `grill` r1–r4, `oven_roast` r1, r2 and r4, and `steam` r1–r4. The 3-source consensus gate is met in four leaves (`boil` 88–94 °C, `grill` 82–90 °C, `oven_roast` 88–95 °C, `steam` 80–88 °C), so those four carry `## Temperature consensus`. **Medium figures: 11** — `oven_roast` r3 (425 °F / 218 °C), r5 (250 °C) and r6 (180 °C), and all 8 `air_fryer` records (390 °F / 199 °C; 400 °F / 204 °C ×3; 370 °F / 188 °C ×2; 380 °F / 200 °C; 200 grader, Celsius implied). **Records with no printed degree at all: 5** — `boil` r5, `boil` r6, `grill` r5, `grill` r6 and `steam` r5 (`oven_roast` r5 is a medium record, not a no-figure record). **No `air_fryer` record prints an internal temperature**: the leaf has 0 numeric sources and opens no consensus. **One figure per record:** each record is counted once even where the page prints both scales (the `air_fryer` cards print °F with °C in brackets, and r8 prints "200 grader" only). **Flagged records: 1** (see below). **Consensus leaves: 4** (`boil`, `grill`, `oven_roast`, `steam`); `air_fryer` records that the numeric gate is not met and opens no consensus.

**Convention and ceiling.** The cut's HEAD `doneness` blocks are kept byte-identical: `tender` (target 95 °C / 203 °F, band 90–100 °C / 195–212 °F, `usda_safe: true`, `recommended: true`) and `charred` (target 200 °C / 390 °F, band 175–230 °C / 350–450 °F, `usda_safe: true`). The cut's highest declared ceiling is 230 °C; corn is mostly water, so a probe reading stops below 100 °C: the 15 printed probe figures (80–95 °C) all sit far below 175 °C, so no probe figure is within 5 °C of the 230 °C declared ceiling (the highest probe figure, 95 °C, is 135 °C below it). The probe figures span 80–95 °C: `steam` (80–88 °C) sits entirely below the 90 °C `tender` floor, `grill` (82–90 °C) and `boil` (88–94 °C) straddle that floor, and `oven_roast` (88–95 °C) also straddles it. No regulator (USDA or Livsmedelsverket) sets an internal-temperature safety floor for corn; the `usda_safe` flag on the bands is the HEAD value. Medium settings are recorded as printed: the `air_fryer` settings (188–204 °C) and the oven settings 218 °C (`oven_roast` r3) and 180 °C (`oven_roast` r6) sit inside the 175–230 °C `charred` band and are not flagged. **One medium setting sits above the 230 °C ceiling:** `oven_roast` r5 prints a 250 °C oven setting, 20 °C above the cut's highest declared ceiling; it is an oven air setting, not a probe reading, and it is the one flagged record. No record's probe reading is near a safe ceiling.

| Source | Leaf | Country | Figure (as printed) | Method |
|---|---|---|---|---|
| Diana Kennedy (HEAD) | `boil` r1 | MX | 88–92 °C (190–198 °F) pull and served (numeric pair) | boil, 8–12 min |
| Harumi Kurihara (HEAD) | `boil` r2 | JP | 88–90 °C (190–194 °F) pull and served (numeric pair) | boil, 5–8 min |
| Pailin Chongchitnant (HEAD) | `boil` r3 | TH | 90–94 °C (194–201 °F) pull and served (numeric pair) | simmer, 12–15 min |
| Madhur Jaffrey (HEAD) | `boil` r4 | IN | 90–94 °C (194–201 °F) pull and served (numeric pair) | boil, 8–12 min |
| Holger Rørby Madsen / Madensverden.dk | `boil` r5 | DK | no figure | boil about 7 min (5–12 min variants) |
| Chichi Uguru / My Diaspora Kitchen | `boil` r6 | NG | no figure | boil 4–5 min (1–2 min more in husk) |
| Diana Kennedy (HEAD) | `grill` r1 | MX | 85–90 °C (185–194 °F) pull and served (numeric pair) | charcoal grill, 15–20 min |
| Harumi Kurihara (HEAD) | `grill` r2 | JP | 84–88 °C (183–190 °F) pull and served (numeric pair) | grill, 15–18 min |
| Madhur Jaffrey (HEAD) | `grill` r3 | IN | 82–88 °C (180–190 °F) pull and served (numeric pair) | charcoal grill, 15–18 min |
| Maangchi (HEAD) | `grill` r4 | KR | 84–88 °C (183–190 °F) pull and served (numeric pair) | grill, 15–18 min |
| Mia Gahne / Göteborgs-Posten | `grill` r5 | SE | no figure | grill 15–20 min (optional 5 min pre-boil) |
| Orkide Tançgil / KochDichTürkisch | `grill` r6 | TR | no figure | parboil 20 min, charcoal grill 15–20 min |
| Diana Kennedy (HEAD) | `oven_roast` r1 | MX | 90–95 °C (194–203 °F) pull and served (numeric pair) | oven 200 °C (400 °F), 30–35 min |
| José Andrés (HEAD) | `oven_roast` r2 | ES | 88–92 °C (190–198 °F) pull and served (numeric pair) | oven 220 °C (425 °F), 25–30 min |
| Lidey Heuck / NYT (HEAD) | `oven_roast` r3 | US | no inner figure; oven 425 °F / 218 °C printed | oven 425 °F, 30 min, foil-wrapped |
| Magnus Nilsson (HEAD) | `oven_roast` r4 | SE | 88–92 °C (190–198 °F) pull and served (numeric pair) | oven 200 °C (390 °F), 25–30 min |
| Harini / Cook Click N Devour | `oven_roast` r5 | IN | no inner figure; oven 250 °C printed (flagged: 20 °C above the 230 °C ceiling) | oven 250 °C, 18–22 min |
| Halil Şef / MigrosTV | `oven_roast` r6 | TR | no inner figure; oven 180 °C printed (Celsius implied) | boil first, oven 180 °C, 25–30 min |
| Deborah Madison (HEAD) | `steam` r1 | US | 82–85 °C (180–185 °F) pull and served (numeric pair) | steam, 6–8 min |
| Diana Kennedy (HEAD) | `steam` r2 | MX | 85–88 °C (185–190 °F) pull and served (numeric pair) | steam in husk, 10–14 min |
| Sarit Packer & Itamar Srulovich (HEAD) | `steam` r3 | Levantine-spiced (with doubt) | 82–85 °C (180–185 °F) pull and served (numeric pair) | steam, 7–9 min |
| Tetsuya Wakuda (HEAD) | `steam` r4 | JP | 80–84 °C (176–183 °F) pull and served (numeric pair) | steam, 6–8 min |
| Camilla / NordMad | `steam` r5 | DK | no figure | steam 6–10 min |
| Erin Clarke / Well Plated (HEAD) | `air_fryer` r1 | US | no inner figure; air fryer 390 °F / 199 °C printed | air fry 12–15 min |
| Holly Nilsson / Spend With Pennies (HEAD) | `air_fryer` r2 | US | no inner figure; air fryer 400 °F / 204 °C printed | air fry 10–12 min |
| Jeanine Donofrio & Phoebe Moore / Love and Lemons (HEAD) | `air_fryer` r3 | US | no inner figure; air fryer 400 °F / 204 °C printed | air fry 8–10 min |
| Kelli Foster / The Kitchn (HEAD) | `air_fryer` r4 | US | no inner figure; air fryer 400 °F / 204 °C printed | air fry 6–8 min |
| Danielle Esposti / Our Salty Kitchen (HEAD) | `air_fryer` r5 | US | no inner figure; air fryer 370 °F / 188 °C printed | air fry 12 min (or 8 min) |
| Todd / Air Fryer World (HEAD) | `air_fryer` r6 | US | no inner figure; air fryer 370 °F / 188 °C printed | air fry 12–16 min |
| Meeta Arora / Piping Pot Curry | `air_fryer` r7 | IN | no inner figure; air fryer 380 °F / 200 °C printed | air fry 13–15 min |
| Gitte Hansen / Nogetiovnen.dk | `air_fryer` r8 | DK | no inner figure; air fryer 200 grader printed (Celsius implied) | air fry 5 + 4–5 min |

The printed probe figures span 80 °C to 95 °C (176 °F to 203 °F): `steam` 80–88 °C, `grill` 82–90 °C, `boil` 88–94 °C and `oven_roast` 88–95 °C. The cut's HEAD bands are unchanged (`tender`: target 95 °C / 203 °F, band 90–100 °C / 195–212 °F, `recommended: true`; `charred`: target 200 °C / 390 °F, band 175–230 °C / 350–450 °F). The leaves record the probe figures and the medium settings as printed and do not convert or average them. Only `boil`, `grill`, `oven_roast` (exactly 3 numeric sources) and `steam` meet the 3-source gate; `air_fryer` has 0 numeric sources and opens no consensus.

## Names for this cut in other languages

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| A | Japanese | 茹でとうもろこし (yudetomorokoshi) / 焼きとうもろこし (yakimorokoshi) | Harumi Kurihara's dish titles in the HEAD records: boiled corn with salt butter (`boil` r2) and soy-glazed grilled corn (`grill` r2) | this cut |
| A | Korean | 구운 옥수수 (guun oksusu) | Maangchi's HEAD record title: Korean grilled corn with a gochujang butter baste (`grill` r4) | this cut |
| A | Thai | Khao Phot Tom | Pailin Chongchitnant's HEAD record title: Thai boiled corn, street food (`boil` r3); the source also names waxy Thai corn บ้านฉาย | this cut |
| A | Indian (Hindi) | Bhutta / Simla Makkai | Madhur Jaffrey's HEAD record titles: Indian spiced grilled corn (`grill` r3) and Indian boiled corn with masala (`boil` r4) | this cut |
| B | English | corn on the cob | Cut frontmatter `name: Corn on the Cob`; the fetched air-fryer cards and the NYT card all use "corn on the cob" | this cut |
| B | Spanish / Mexican | elote / maíz asado | Diana Kennedy's HEAD record titles "Elote Asado con Chile y Crema" (`grill` r1) and "Elotes de Mazorca" (`boil` r1); José Andrés's HEAD record "Maíz Asado con Mantequilla Compuesta" (`oven_roast` r2) | this cut |
| C | Turkish | mangalda mısır / köz mısır / fırında mısır | KochDichTürkisch (Orkide Tançgil): "Mangalda mısır – Gegrillte Maiskolben", Turkish charcoal-grilled corn cobs (`grill` r6); Lezzet (Başak Öngel), fetched and held: "Airfryer'da Köz Mısır", ember-charred corn in the air fryer; MigrosTV (Halil Şef): "Fırında Mısır", corn in the oven (`oven_roast` r6) | this cut |
| C | Nigerian (Yoruba) | agbado | Afrifoodnetwork (Laila Yetunde), fetched and held: grilled corn on the cob is "sold from braziers and roadside grills in Nigeria as agbado"; My Diaspora Kitchen (Chichi Uguru): boiled corn on the cob with salt in the water for Nigerian corn (`boil` r6) | this cut |
| D | Swedish | majskolv / grillad majs | Cut frontmatter `name_sv: Majskolv`; Göteborgs-Posten (Mia Gahne): "Grillad majs med hett koriandersmör", grilled corn cobs (`grill` r5) | this cut |
| D | Danish | majskolbe / kogte majs / dampede majs / majs i airfryer | Cut frontmatter `name_da: Majskolbe`; Madensverden.dk (Holger Rørby Madsen): "Kogte majs – kogetid på majskolber" (`boil` r5); NordMad (Camilla): "Dampede majs med dildsmør" (`steam` r5); Nogetiovnen.dk (Gitte Hansen): "Majs i airfryer – saftige sprøde majskolber" (`air_fryer` r8) | this cut |

All ten rows rest on the cut's own frontmatter and records or on pages fetched on 2026-12-27 (Lezzet and Afrifoodnetwork are fetched pages recorded in the leaves' search logs and held, not stored as records). No other language name is claimed: Chinese, Arabic and Swahili names were not looked up in a fetched source, so no name is recorded from them.

## Prominent recipes

### Kogte majs – kogetid på majskolber (Holger Rørby Madsen, Madensverden.dk, Danish)
**Source**: madensverden.dk; https://madensverden.dk/kogte-majs (published 18 August 2020; updated 17 September 2024; fetched 2026-12-27) · **Serves** 4
Four fresh cobs are boiled whole or in pieces in salted water for about seven minutes counted from the moment the water re-boils, with 10–12 minutes for completely soft kernels and about five minutes for very fresh small cobs, then served warm with butter and flaked salt. Stored as `boil` r5.

### Mangalda mısır – Gegrillte Maiskolben (Orkide Tançgil, KochDichTürkisch, Turkish)
**Source**: shop.kochdichturkisch.de; https://shop.kochdichturkisch.de/2023/06/gegrillte-maiskolben-mangal-misir (published 6 June 2023; updated 20 December 2024; fetched 2026-12-27) · **Serves** 4
Four cobs are parboiled about 20 minutes in lightly salted water, dried, then grilled over charcoal for 15–20 minutes at the cooler edge zones of the grill and eaten with herb butter or coarse salt. The page also gives a husk-on charcoal variation with its own pressure cue. Stored as `grill` r6.

### Indian Roasted Corn On Cob (Harini, Cook Click N Devour, Indian)
**Source**: cookclickndevour.com; https://www.cookclickndevour.com/indian-roasted-corn-on-the-cob-recipe-bhutta-recipe (published 23 August 2018; updated 9 June 2019; fetched 2026-12-27) · **Serves** 3
Three cobs are charred on a baking sheet in a 250 °C oven for 18–22 minutes, then rubbed while hot with a lemon half dipped in salt, red chilli powder and garam masala. The page also gives the street-style wire-rack flame route. Stored as `oven_roast` r5, and it is the cut's one flagged record (a 250 °C oven setting above the declared 230 °C ceiling).

### Boiled Corn on the Cob (Chichi Uguru, My Diaspora Kitchen, Nigerian)
**Source**: mydiasporakitchen.com; https://www.mydiasporakitchen.com/how-to-boil-corn-on-the-cob-step-by-step (published 6 July 2020; updated 2 May 2026; fetched 2026-12-27) · **Serves** 2
Two ears are shucked (or left in the husk), halved, boiled 4–5 minutes in 4 cups of water with a little salt (1–2 minutes more in the husk) and served with butter; the source recommends salt in the water because Nigerian corn has tougher kernels. Stored as `boil` r6.

## Research files by cooking method

| Method | Leaf | Records | Traditions | Groups | Numeric sources | Status |
|---|---|---|---|---|---|---|
| Air Fryer | [Air Fryer](./corn_on_cob-air_fryer.md) | 8 | US ×6, IN, DK | A, B, D | 0 numeric; 8 medium | complete; gate not met (no consensus) |
| Boil | [Boil](./corn_on_cob-boil.md) | 6 | MX, JP, TH, IN, DK, NG | A, B, C, D | 4 numeric pairs; 2 no figure | complete; consensus opened (88–94 °C) |
| Grill | [Grill](./corn_on_cob-grill.md) | 6 | MX, JP, IN, KR, SE, TR | A, B, C, D | 4 numeric pairs; 2 no figure | complete; consensus opened (82–90 °C) |
| Oven Roast | [Oven Roast](./corn_on_cob-oven_roast.md) | 6 | MX, ES, US, SE, IN, TR | A, B, C, D | 3 numeric pairs; 3 medium (1 flagged) | complete; consensus opened (88–95 °C) |
| Steam | [Steam](./corn_on_cob-steam.md) | 5 | US, MX, Levantine-spiced (with doubt), JP, DK | A, B, C, D | 4 numeric pairs; 1 no figure | complete; consensus opened (80–88 °C) |

All five declared methods have a leaf file and every leaf meets the 4–6-source collection gate (the air-fryer leaf holds eight records because two were added to cover Groups A and D). `methods:` equals the leaves exactly: `air_fryer`, `boil`, `grill`, `oven_roast`, `steam`. The method sweep on 2026-12-27 also examined methods that did **not** become leaves:

- `microwave` — not registered as a leaf this pass. Several fetched cards cook corn on the cob in the microwave wrapped in its husk (America's Test Kitchen *Microwaved Corn on the Cob*, Pam Anderson; gocook.dk *Majskolber i mikroovn*; nogetiovnen.dk *Majskolber i mikroovn*, Gitte Hansen; cookpad.com/jp microwave steam cards), but no `microwave` method slug exists in this tree's method list, and creating one is a separate decision; logged as a lead, not a leaf.
- `smoker`, `braise`, `saute`, `deep_fry`, `pressure_cooker`, `slow_cooker`, `stew`, `simmer`, `poach`, `sous_vide`, `oven_broil`, `stir_fry` — not searched as separate methods this pass; no corn-on-the-cob card for them was fetched. A pressure-cooker corn card (Piping Pot Curry *Instant Pot Corn on the Cob*) was seen among the Piping Pot Curry links but not fetched; pressure-cooker corn is a steam-type cook. `charcoal_grill` is covered inside `grill` (the Turkish charcoal card and the HEAD charcoal/grill records); corn ribs are a cut preparation, not corn on the cob.

No empty leaf was created and no method without a qualifying 4–6-source leaf was added to `methods:`.

## Open gaps

### State of the cut — 2026-12-27 (first full pass)

Five leaves, five methods (`methods:` equals the leaves exactly). This pass rebuilt the four old leaves in the current format while keeping their HEAD cookbook records verbatim (one added `**Tradition**` line each) and their `## Cut profile` and `## Styckesprofil` byte-identical, added `culinary_groups` to the cut and all leaves, added `Tree position` tables to `steam` and `air_fryer`, added `culinary_groups: [A, B, C, D]` to the cut, `quality_assessed` → 2026-12-27, and the temperature evidence table, language index, Prominent recipes, Research files table, method sweep and cross-cut declaration:

1. `boil` went from four records to six: Holger Rørby Madsen / Madensverden.dk (Danish, **Group D**) and Chichi Uguru / My Diaspora Kitchen (Nigerian, **Group C**). Records 1–4 kept verbatim. **`## Temperature consensus` opened** on the four numeric HEAD records (range 88–94 °C).
2. `grill` went from four records to six: Mia Gahne / Göteborgs-Posten (Swedish, **Group D**) and Orkide Tançgil / KochDichTürkisch (Turkish, **Group C**). Records 1–4 kept verbatim. **`## Temperature consensus` opened** (range 82–90 °C).
3. `oven_roast` went from four records to six: Harini / Cook Click N Devour (Indian, **Group A**) and Halil Şef / MigrosTV (Turkish, **Group C**). Records 1–4 kept verbatim (one `**Tradition**` line added to the fetched NYT record r3); the stray duplicate `---` separator before r4 removed. **`## Temperature consensus` opened** on the three numeric HEAD records (range 88–95 °C). One record is flagged (r5, 250 °C oven setting above the 230 °C ceiling).
4. `steam` went from four records to five: Camilla / NordMad (Danish, **Group D**). Records 1–4 kept verbatim. **`## Temperature consensus` opened** on the four numeric HEAD records (range 80–88 °C).
5. `air_fryer` went from six records to eight: Meeta Arora / Piping Pot Curry (Indian, **Group A**) and Gitte Hansen / Nogetiovnen.dk (Danish, **Group D**). Records 1–6 kept verbatim. **No `## Temperature consensus`** (0 numeric sources).

Still open, as search results rather than assertions:

1. **Group gaps in individual leaves**: `air_fryer` has **no Group C record** (A ×1, B ×6, D ×1). Turkish air-fryer corn cards were found and fetched (Lezzet *Airfryer'da Köz Mısır*, Başak Öngel, 200 °C 20 min — oil and spices unquantified; nefisyemektarifleri *Airfryer Soslu Mısır* — page prints no author byline) but neither met the quantity/author rules. The other four leaves cover all four groups A–D with no record declared outside A–D. On the cut as a whole: A ×9, B ×13, C ×4, D ×5 = 31 records.
2. **Numeric gaps**: 4 of 5 leaves have a consensus. `air_fryer` has no probe figure at all; no card fetched on 2026-12-27 (any of the nine new records) prints an internal temperature, a probe insertion step or a numerical serving temperature — the new cards print appliance settings or no degree and judge doneness by tenderness, colour or char. All 15 printed probe figures come from HEAD records (80–95 °C).
3. **Band-edge proximity flag**: one record is flagged — `oven_roast` r5 prints a 250 °C oven setting, 20 °C above the frozen 230 °C `charred` ceiling; it is a medium setting, not a probe reading, and no probe figure in the cut is near a safe ceiling. Medium settings inside the 175–230 °C band (`air_fryer` 188–204 °C; `oven_roast` r3 218 °C and r6 180 °C) are named as printed medium settings and not flagged, following the convention in the sibling leaves.
4. **Head-band and frozen-prose mismatch**: the `charred` band (175–230 °C) is a medium band, not a probe figure, because corn is mostly water and a probe reading stops below 100 °C; the printed probe figures (80–95 °C) sit below or across the 90 °C floor of the frozen `tender` band (90–100 °C), with `steam` (80–88 °C) entirely below it. The bands are kept byte-identical this pass and the relationship is stated in the evidence; changing them needs an explicit decision outside this pass. The frozen `## Cut profile` and `## Styckesprofil` speak of the five methods in general terms and are unchanged from HEAD.
5. **Boundary notes in new records**: `grill` r6 (Turkish) parboils the cobs about 20 minutes before the charcoal finish — stored in `grill` on the parboil-then-grill boundary; `oven_roast` r6 (Turkish, MigrosTV) boils the cobs until soft and then roasts them at 180 °C — stored in `oven_roast` on the parboil-then-roast boundary; `oven_roast` r5 (Indian) gives the oven route in the body of the page while its recipe card describes the stove-top wire-rack route; `boil` r6 (Nigerian) allows husk-on boiling with 1–2 minutes more; `air_fryer` r8 (Danish) air-fries in two stages (5 + 4–5 min at 200 °C) and prints "200 grader" without naming Celsius or Fahrenheit (Celsius implied by the Danish wording and quoted as such); `steam` r5 (NordMad) prints the author's first name "Camilla" only; `oven_roast` r6 (MigrosTV) shows no publication date on the page while its metadata gives 2025-03-31, and its last step names parsley while the ingredient list prints spring onion (both quoted); `grill` r5 (GP) prints no prep time; `boil` r5 (Madensverden) and `air_fryer` r8 (Nogetiovnen) print no probe step (as all new cards do).
6. **Method leads not opened**: `microwave` (several fetched microwave-in-husk cards, but no such method slug in the tree's method list); `pressure_cooker` (Piping Pot Curry Instant Pot corn seen as a link, not fetched); `smoker`, `braise`, `saute`, `deep_fry`, `slow_cooker`, `stew`, `simmer`, `poach`, `sous_vide`, `oven_broil`, `stir_fry` not searched separately; `charcoal_grill` covered inside `grill`. Held pages: Swedish boil cards (koket.se Per Morberg, receptfavoriter.se, gunillablixt.se), Danish boil cards (hurtigmums.dk, drkoch.dk), Swedish grill cards (koket.se Mattias Larsson, iform.se, land.se, recipify.com, smakaarvidnordquist.se), Turkish grill leads (greatcurryrecipes.net Dan Toombs, yemek.com *Közde Peynirli Mısır*, nefisyemektarifleri *Közlenmiş Taze Mısır*), African grill cards (afrifoodnetwork.com, toasties.ng, kokiafrique.com, recettesafricaines.com, gieesk.com, globaltableadventure.com, cookpad.com Julie Enefola), Japanese cookpad steam and oven cards, many American oven and air-fryer cards, Turkish oven leads (yemek.com *Fırında Soslu Mısır*, lezzetler.com, nefisyemektarifleri), and Turkish air-fryer cards (lezzet.com.tr, nefisyemektarifleri). Rejected pages: anonymous aggregators, editorial/site bylines without a named author, AI-style aggregator pages, and cards without ingredient quantities.

### Cross-cut URL overlap

All 17 full URLs cited across the five leaves were checked tree-wide in `recipes/`:

- `boil`: hot-thai-kitchen.com/thai-boiled-corn/ (HEAD, inside r3's book citation); madensverden.dk/kogte-majs; mydiasporakitchen.com/how-to-boil-corn-on-the-cob-step-by-step
- `grill`: gp.se/livsstil/mat/recept/grillad-majs-med-hett-koriandersmor.be077227-d7b5-4738-b086-81bd0a64c776; shop.kochdichturkisch.de/2023/06/gegrillte-maiskolben-mangal-misir
- `oven_roast`: cooking.nytimes.com/recipes/1025483-oven-roasted-corn-on-the-cob (HEAD); cookclickndevour.com/indian-roasted-corn-on-the-cob-recipe-bhutta-recipe; migrostv.migros.com.tr/halil-sef-ile-tarifler-firinda-misir
- `steam`: nordmad.dk/recipes/dampede-majs-med-dildsmoer
- `air_fryer`: wellplated.com/air-fryer-corn-on-the-cob/; spendwithpennies.com/air-fryer-corn-on-the-cob/; loveandlemons.com/air-fryer-corn-on-the-cob/; thekitchn.com/air-fryer-corn-on-the-cob-recipe-23345745; oursaltykitchen.com/air-fryer-corn-on-the-cob/; airfryerworld.com/air-fryer-corn-on-the-cob/ (all HEAD); pipingpotcurry.com/air-fryer-corn-on-the-cob; nogetiovnen.dk/majs-i-airfryer-saftige-sproede-majskolber

No full URL is shared with another cut file, and no URL repeats inside this cut (0 intra-cut duplicates). Domains that also appear on other cuts with different URLs: madensverden.dk (lamb recipes such as `lamb_chops.md`), nogetiovnen.dk (`alliums/roasted_onion-oven_roast.md`, `chicken/chicken_burger-air_fryer.md`, `mushrooms/button_mushrooms-simmer.md`, pork and game leaves), mydiasporakitchen.com (`chicken/chicken_thigh_bone_in-simmer.md`), gp.se (`game/moose/moose_steak-pan_sear.md`), nordmad.dk (several `-slow_cooker.md` leaves), migrostv.migros.com.tr (named in `goose/whole_goose-oven_roast.md` notes), pipingpotcurry.com (several `-pressure_cooker.md` chicken leaves), and hot-thai-kitchen.com (other Thai cards). None of those pages is the same URL.
