<!-- KCE:CUT
type: cut
slug: bell_peppers
name: Bell Peppers
name_sv: Paprika
name_da: Peberfrugter
category: vegetables
meat: peppers
cut_type: Peppers
methods:
- air_fryer
- grill
- oven_bake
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
- name: charred
  target_c: 200
  target_f: 390
  min_c: 175
  min_f: 350
  max_c: 230
  max_f: 450
  usda_safe: true
cooking_methods_researched: 1 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-12-29
rest_time_min: 0
rest_time_max: 1
carryover_temp_c: 1
culinary_groups: [A, B, C, D]
-->
# Bell Peppers — Cut Overview

> ✅ **STATUS: CONFORMS TO RECIPE_COLLECTION_TOR.md** — updated 2026-12-29

## Cut profile

Bell peppers (*Capsicum annuum*) sautéed in strips or rings are one of the most globally versatile vegetable preparations, appearing in Chinese stir-fries, Indian sabzis, Spanish pisto, French ratatouille, Korean bokkeum, and beyond. The sweet, watery flesh softens quickly in a hot, oiled pan; at 180–200 °C contact temperature, the cut surfaces caramelise while the interior remains tender-crisp to soft depending on cooking time. The target internal temperature for a tender-but-intact sauté is 80–88 °C (176–190 °F): at 80–82 °C the strips are tender-crisp (still with a slight bite); at 85–88 °C they are fully softened but hold their shape. A MEATER probe inserted horizontally into the thickest part of a strip (or the wall of a halved pepper) reads representative flesh temperature; carryover is negligible due to the high water content.

## Styckesprofil

Paprika är i svensk handel den stora, milda och söta arten av spanskpeppar, såld röd, gul, orange och grön — den gröna är samma frukt som den röda men skördad tidigare, innan sockret hunnit bildas. Svenskodlad paprika finns från växthus i Skåne och Västergötland under sommaren, men merparten importeras från Holland och Spanien året runt. Frukten är mestadels vatten med en tunn, glansig hud som lossnar lätt när den bränns, och den innehåller mer C-vitamin än citrus. I svenskt kök går den i wok, i ratatouille, i ugnsrostade grönsaksfat och som grillad och skalad paprikasallad; paprikapulver är däremot mald torkad paprika av en annan typ och smakar helt annat. Kärnhuset och de vita hinnorna är beska och tas bort.

## Cooking methods

| Method | Leaf | What the tradition does with it |
|--------|------|--------------------------------|
| Air fryer | [air_fryer](./bell_peppers-air_fryer.md) | Strips, quarters or stuffed halves cooked 8–17 minutes at 180–204 °C; six American cards, no Group A/C/D record |
| Grill | [grill](./bell_peppers-grill.md) | Whole peppers blackened and peeled, then dressed or blended; Turkish/Arabic, Argentine, Israeli/Levantine, Italian, Japanese and Swedish cards |
| Oven bake | [oven_bake](./bell_peppers-oven_bake.md) | The pepper as a vessel: hollowed, stuffed with rice, meat, cheese or vegetables and baked; Turkish, Greek, Hong Kong Chinese, Italian, Swedish and Polish cards |
| Oven roast | [oven_roast](./bell_peppers-oven_roast.md) | Whole or halved peppers roasted on a tray, peeled or filled and flashed; Spanish, British/Mediterranean, Indian, Mexican, Moroccan and Swedish cards |
| Sauté | [saute](./bell_peppers-saute.md) | Strips, squares or rings cooked in a pan, plain or with onion, spices and other vegetables; American, Indian, Spanish, French and Danish cards |

The method sweep on 2026-12-29 added one new method leaf (`oven_bake`, stuffed baked peppers). Leads that did **not** become leaves: `braise`/`stew` (peperonata, pisto and Turkish *biber kavurma* are real leads, but no standalone 4–6-source collection was made in this pass), `raw`/`salad` (raw pepper salads exist but no collection was made), `roast in the embers`, `charcoal_grill`, `smoker`, `poach`, `steam`, `deep_fry` and `salt_bake` were not searched separately; `charcoal_grill` stays inside `grill` and `stir_fry` stays inside `saute`. No empty leaf was created.

## Temperature evidence

The cut holds **30 records across five leaves**: 19 HEAD records (6 air-fryer URL cards and 2 sauté URL cards fetched 2026-12-15, plus 11 cookbook citations in `grill`, `oven_roast` and `saute`) and 11 new records with a full URL, all fetched on 2026-12-29 (2 in `grill`, 2 in `oven_roast`, 1 in `saute`, 6 in the new `oven_bake`). Every printed thermal figure is recorded as printed, with both °F and °C where the source prints both. **Numeric pull-and-serving pairs: 11** — `grill` r1–r4 (90–95 °C), `oven_roast` r1–r4 (86–95 °C) and `saute` r3–r5 (82–92 °C), all HEAD cookbook records; the observed numeric pull range is **82–95 °C / 180–203 °F**. **Numeric pull figures: 11.** **Pull-only comparators: 0.** **Medium figures: 14** — `air_fryer` r1–r6 (six basket settings 180–204 °C / 350–400 °F), `oven_roast` r5–r6 (two oven settings 200–225 °C / 400 °F) and `oven_bake` r1–r6 (six oven settings 180–200 °C). **Records with no printed degree at all: 5** — `grill` r5–r6 and `saute` r1–r2 and r6 (the five fetched 2026-12-29 and 2026-12-15 cards with no temperature). **Flagged records: 14** — all medium settings recorded as medium settings, not probe readings. **Consensus leaves: 3** (`grill`, `oven_roast`, `saute`); `air_fryer` and `oven_bake` have zero numeric sources and no consensus table.

**Convention and ceiling.** The cut's HEAD `doneness` block is kept byte-identical: `crisp_tender` (target 85 °C / 185 °F, band 80–90 °C / 175–195 °F, `usda_safe: true`) and `charred` (target 200 °C / 390 °F, band 175–230 °C / 350–450 °F, `usda_safe: true`). The `crisp_tender` band is the flesh-pull range; `charred` names the blistered skin state achieved in the oven, grill or air fryer and is not used as a flesh pull. The 11 cookbook pulls (82–95 °C) sit at the top of `crisp_tender` and slightly above its 90 °C ceiling; the 14 medium settings (180–225 °C) sit inside the `charred` band and are oven or basket settings, flagged for visibility and not as probe breaches. No regulator sets an internal-temperature safety floor for bell peppers; they are eaten cooked for texture and sweetness, not for a pathogen target.

| Source | Leaf | Country / tradition | Figure (as printed) | Method |
|---|---|---|---|---|
| Aimee / Food Banjo (HEAD) | `air_fryer` r1 | US / American | no probe figure; basket 400 °F / 204 °C (medium) | 10–14 min |
| Betty Davies (HEAD) | `air_fryer` r2 | US / American | no probe figure; basket 400 °F / 200 °C (medium) | 15 min |
| Samantha Erb (HEAD) | `air_fryer` r3 | US / American | no probe figure; basket 400 °F / 204 °C (medium) | 8 min |
| Christine Pittman (HEAD) | `air_fryer` r4 | US / American | no probe figure; basket 360 °F / 182 °C (medium) | 17 min |
| Diana (HEAD) | `air_fryer` r5 | US-UK / Italian-inspired | no probe figure; basket 350 °F / 180 °C (medium) | 10–15 + 2–3 min |
| Molly Thompson (HEAD) | `air_fryer` r6 | US / American | beef 160 °F / 74 °C (filling, not pepper); basket 400 °F / 204 °C (medium) | 6 + 4 + 4 min |
| Claudia Roden (HEAD) | `grill` r1 | TR-AR / Turkish-Arabic | pull 90–95 °C / 194–203 °F | 15–20 min |
| Francis Mallmann (HEAD) | `grill` r2 | AR / Argentine | pull 90–95 °C / 194–203 °F | 20–25 min |
| Ottolenghi & Tamimi (HEAD) | `grill` r3 | IL / Israeli-Levantine | pull 90–93 °C / 194–199 °F | 15–18 min |
| Marcella Hazan (HEAD) | `grill` r4 | IT / Italian | pull 90–95 °C / 194–203 °F | 15–20 min |
| Yuko Musashi / NHK | `grill` r5 | JP / Japanese | no probe figure | 10 min high |
| Jessica Ortman / Köket.se | `grill` r6 | SE / Swedish | no probe figure | about 20 min garlic; grate until black |
| José Andrés (HEAD) | `oven_roast` r1 | ES / Spanish | pull 90–95 °C / 194–203 °F | 40–45 min |
| Yotam Ottolenghi (HEAD) | `oven_roast` r2 | UK-Med / British-Mediterranean | pull 88–92 °C / 190–198 °F | 25 + 10–12 min |
| Madhur Jaffrey (HEAD) | `oven_roast` r3 | IN / Indian | pull 86–90 °C / 187–194 °F | 20–25 + 5 min |
| Diana Kennedy (HEAD) | `oven_roast` r4 | MX / Mexican | pull 90–95 °C / 194–203 °F | 30–35 min |
| Cooking With Alia | `oven_roast` r5 | MA / Moroccan | no probe figure; oven 200 °C / 400 °F (medium) | 20 + 20 min |
| Petra Lindstrand / Allt om Mat | `oven_roast` r6 | SE / Swedish | no probe figure; oven 225 °C (medium) | 20 + 3 min |
| Alanna Kellogg (HEAD) | `saute` r1 | US / American | no probe figure | about 15 min |
| Taesha Butler (HEAD) | `saute` r2 | US / American | no probe figure | 10–15 min |
| Madhur Jaffrey (HEAD) | `saute` r3 | IN / Indian | pull 82–86 °C / 180–187 °F | 5–6 + 2–3 min |
| José Andrés (HEAD) | `saute` r4 | ES / Spanish | pull 85–88 °C / 185–190 °F | 10–12 + 5–6 + 8–10 min |
| Julia Child (HEAD) | `saute` r5 | FR / French | pull 88–92 °C / 190–198 °F | 5 + 10 + 20–30 min |
| Klarskov Gartneri | `saute` r6 | DK / Danish | no probe figure | cues only |
| Yemek.com | `oven_bake` r1 | TR / Turkish | no probe figure; oven 180 °C (medium) | 50 + 5 min |
| Argiro Barbarigou | `oven_bake` r2 | GR / Greek | no probe figure; oven 180 °C (medium) | 30 covered + 45 min |
| 林雲中 / 溫暖人間 | `oven_bake` r3 | HK-CN / Chinese | no probe figure; oven 180 °C (medium) | 25 min |
| GialloZafferano | `oven_bake` r4 | IT / Italian | no probe figure; oven 200 °C (medium) | about 40 min |
| Köket.se | `oven_bake` r5 | SE / Swedish | no probe figure; oven 200 °C (medium) | 20–30 min |
| Joanna Karyś / Fajne Gotowanie | `oven_bake` r6 | PL / Polish | no probe figure; oven 185 °C (medium) | 40–45 min |

No source fetched on 2026-12-29 prints a probe figure for bell pepper flesh. The one numeric core figure seen in the new searches was for a meat filling (160 °F / 74 °C in the air-fryer beef record, HEAD), not for the pepper, and none was recorded as a pepper pull.

## Names for this cut in other languages — reference index

| Group | Language / region | Name | What the source says it is | Status |
|-------|-------------------|------|----------------------------|--------|
| A | Japanese | パプリカ (papurika) | 武蔵裕子, NHK きょうの料理, "パプリカのマリネ" — "パプリカ（赤・黄）各1コ（300g）" (one red and one yellow bell pepper) | this cut |
| A | Chinese (Hong Kong) | 橙／紅／黃椒; 燈籠椒 not printed | 溫暖人間 (buddhistcompassion.org), 林雲中, "甜美聚「椒」" — "橙／紅／黃椒 2個（普通size）"; the English column prints "2 orange/red/yellow bell peppers" | this cut |
| A | Hindi (romanised) | shimla mirch | HEAD cookbook records: Madhur Jaffrey, "Shimla Mirch aur Aloo" (`saute` r3) and "Shimla Mirch Masala" (`oven_roast` r3) — Jaffrey uses the term for bell peppers in both | this cut |
| B | English | bell pepper; bell peppers | 溫暖人間 English text — "2 orange/red/yellow bell peppers"; GialloZafferano English page title "Vegetarian stuffed peppers"; Cooking With Alia — "4 medium bell peppers" | this cut |
| B | Greek | πιπεριές (piperies) | Argiro.gr, «Πιπεριές γεμιστές με ρύζι και κιμά» — "12 χρωματιστές μετρίου μεγέθους πιπεριές" (12 medium colourful peppers) | this cut |
| B | Italian | peperoni | GialloZafferano, «Peperoni ripieni vegetariani» — "Peperoni (circa 850 g) 4" | this cut |
| C | Turkish | dolmalık biber | Yemek.com, "Fırında Biber Dolması" — "500 gram dolmalık biber" (the small stuffing pepper) | this cut |
| C | Moroccan (Arabic) | سلطة الفلفل المشوي (roasted pepper salad) | Cooking With Alia — title "Roasted Pepper Salad / سلطة الفلفل المشوي"; ingredients "4 medium bell peppers" | this cut |
| D | Swedish | paprika | Köket.se, "Fyllda paprikor" — "8 paprikor"; Köket.se, "Grillad paprikaröra med vitlök och ramslök" — "2 röda paprikor" | this cut |
| D | Danish | peberfrugter | Klarskov Gartneri, "Stegte peberfrugter" — "800 g røde peberfrugter" | this cut |
| D | Polish | papryka | Fajne Gotowanie (Joanna Karyś), "Papryka faszerowana" — "Papryka czerwona - 960 g (4 większe sztuki)" | this cut |

The index records only what a fetched page or a HEAD record printed. Names for this cut in Korean, German, French, Russian or Persian were not looked up in a fetched source for this cut in this pass and are therefore absent rather than guessed.

## Research files by cooking method

- [Air Fryer](./bell_peppers-air_fryer.md)
- [Grill](./bell_peppers-grill.md)
- [Oven Bake](./bell_peppers-oven_bake.md)
- [Oven Roast](./bell_peppers-oven_roast.md)
- [Sauté](./bell_peppers-saute.md)

All five declared methods have a leaf file: `air_fryer` (6 records), `grill` (6), `oven_bake` (6, new), `oven_roast` (6) and `saute` (6). `methods:` equals the leaves exactly: `air_fryer`, `grill`, `oven_bake`, `oven_roast`, `saute`. `cooking_methods_researched` stays 1 after the method sweep.

## Open gaps

1. **Group D is closed in four leaves; the cut's previous Group D gap is gone.** `grill` (Swedish), `oven_roast` (Swedish), `oven_bake` (Swedish, Polish) and `saute` (Danish) now each hold a Group D record. All four groups are present in the cut `[A, B, C, D]`, and three leaves (`grill`, `oven_roast`, `oven_bake`) cover all four groups A–D.
2. **Groups still missing in individual leaves.** `air_fryer` has six HEAD Group B records only and is at the 6-record collection ceiling, so no Group A/C/D card could be added without breaching the ceiling (a Swedish card, `airfryer-receptbok.se`, was found and held for that reason). `saute` covers A, B and D and has no Group C record (Turkish *biber kavurma* cards returned were sweet pointed peppers or unquantified). `grill` has no record from the Americas outside Argentina; `oven_bake` and `oven_roast` have no record from the Americas or from Africa. Group placements after this pass: `air_fryer` `[B]` (B6); `grill` `[A, B, C, D]` (A1 B2 C2 D1); `oven_roast` `[A, B, C, D]` (A1 B3 C1 D1); `saute` `[A, B, D]` (A1 B4 D1); `oven_bake` `[A, B, C, D]` (A1 B2 C1 D2); total A4 B17 C4 D5 = 30 records.
3. **Numeric internal temperature.** No source fetched on 2026-12-29 prints a probe figure for bell pepper flesh. The numeric evidence is the 11 HEAD cookbook pull-and-serving records (82–95 °C), which now carry `## Temperature consensus` tables in `grill`, `oven_roast` and `saute`. `air_fryer` and `oven_bake` have zero numeric records and no consensus table. The only numeric core figure seen for the pepper family was for a beef filling (160 °F / 74 °C), not the pepper.
4. **Medium settings.** 14 oven or air-fryer settings (180–225 °C) sit inside the `charred` surface band (175–230 °C) and above the `crisp_tender` flesh band (80–90 °C); they are recorded and flagged as medium settings, not probe readings. No consensus claim crosses methods; each consensus table covers only its own leaf's numeric records.
5. **New leaf:** `oven_bake` was added with six records (Turkish, Greek, Hong Kong Chinese, Italian, Swedish, Polish; groups A, B, C, D) and no probe temperature. Its byline and source caveats: `r1` site-editor byline; `r3` seasoning without quantities; `r4` no personal byline and a sponsored label, header cook time longer than the step; `r5` editorial byline and the oven pre-softening is optional; `r6` lists thyme but the step names oregano.
6. **Byline and source caveats in the rebuilt leaves:** `grill` r5 is an NHK instructor card with no marinade-rest time; `grill` r6 is a TV4 *Sommarkrysset* recipe with a named chef and no printed date or pepper timing; `oven_roast` r5 has a first-name byline only and a long 40-minute whole-pepper roast; `oven_roast` r6 prints no publication date in the fetched metadata; `saute` r6 is a market-garden editorial page with no personal byline, no date, no times and no quantities for salt and pepper. The frozen HEAD cut `## Cut profile` describes the sauté method only (kept byte-identical as the user asked), so the leaves carry the method-specific profiles. `braise`/`stew` and `raw`/`salad` leads have no separate leaf. Panel UI not viewed.

> ✅ **CONFORMS TO RECIPE_COLLECTION_TOR.md** — Verified 2026-12-29. Five leaves and 30 records (19 HEAD + 11 new fetched on 2026-12-29); cut `culinary_groups: [A, B, C, D]`; HEAD frontmatter values, `## Cut profile` and `## Styckesprofil` kept byte-identical; 11 numeric, 14 medium (flagged), 5 no figure, 3 consensus leaves; new `oven_bake` leaf.
