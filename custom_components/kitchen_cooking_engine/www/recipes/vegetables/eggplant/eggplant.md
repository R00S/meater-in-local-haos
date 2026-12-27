<!-- KCE:CUT
type: cut
slug: eggplant
name: Eggplant / Aubergine
name_sv: Aubergine
name_da: Aubergine
category: vegetables
meat: eggplant
cut_type: Eggplant
methods:
- air_fryer
- deep_fry
- grill
- oven_roast
- pan_fry
- saute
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
carryover_temp_c: 2
culinary_groups: [A, B, C, D]
-->
# Eggplant / Aubergine — Cut Overview

## Cut profile

Eggplant (*Solanum melongena*; UK aubergine) achieves its most dramatic transformation on a live flame or a very hot grill. The outer skin chars to a brittle black shell, the interior softens and collapses, and the flesh takes on a deep, irreplaceable smokiness from the volatiles released as the skin carbonises. Whole-grilled eggplant is the foundational technique for baba ganoush, baingan bharta, and countless other mashed or puréed dips across South Asian, Middle Eastern, East Asian, and Mediterranean traditions. Halved and grilled (dengaku-style), the cut face browns via Maillard reactions while the flesh steams from the inside. A MEATER probe inserted through the side into the thickest part of the flesh monitors the transition from dense and opaque (~60 °C) to fully collapsed and silky (~90–95 °C for whole; 82–88 °C for halved). Carryover is minimal once the flesh is at this level of softness.

## Styckesprofil

Aubergine är den mörkt violetta frukten av spanskpepparsläktingen *Solanum melongena* och säljs i svensk butik året runt, mest importerad från Holland och Spanien men också svenskodlad i växthus under sommaren. Fruktköttet är uppbyggt av luftfyllda celler kring en kärna med frön, och rå suger det åt sig fett aggressivt — därför saltar och pressar man den ofta en stund före stekning, så att vatten dras ut och cellerna faller ihop. Vid tillagning kollapsar cellväggarna och texturen blir silkig, nästan krämig. I svenskt kök går den i moussaka, ratatouille, ugnsrostade grönsaksfat och i baba ganoush, och den är godast när den får rejält med färg. Skalet är ätbart men blir bittert om det bränns hårt.

## Temperature evidence

The cut holds 37 records across six leaves, on 24 unique full `https://` URLs: 25 URL mentions on 24 unique URLs (the HEAD URL `indianhealthyrecipes.com/baingan-bharta/` is cited in both `grill` r1 and `oven_roast` r2); 12 records carry a cookbook citation line and no URL, and `saute` r3 adds a cookbook citation beside its URL — 13 cookbook citation lines on 10 distinct books in total (Ottolenghi's *Plenty* is cited three times; Hazan's *Essentials of Classic Italian Cooking* twice; one HEAD line in `pan_fry` r4 also mentions `telegraph.co.uk/food-and-drink` without a scheme). Every printed thermal figure is recorded as printed, with both °F and °C where the source prints both. **Numeric sources (a pull figure and a numeric final serving figure): 15** — all HEAD: `grill` r1, r3 and r4, `oven_roast` r1–r4, `pan_fry` r1–r4 and `saute` r1–r4. **Pull-only comparator: 1** — `grill` r2 prints a pull figure of 90–95 °C and is served at room temperature. `air_fryer` and `deep_fry` have no numeric source. The 3-source consensus gate is met in four leaves (`grill` 82–96 °C pull, `oven_roast` 85–92 °C, `pan_fry` 78–85 °C, `saute` 78–86 °C), so all four carry `## Temperature consensus`; `air_fryer` and `deep_fry` do not. **Medium figures: 12** — `air_fryer` r1–r8 (air-fryer settings: 188, 204, 190, 180, 191, 200, 190 and 185 °C, r8 with an optional 200 °C), `oven_roast` r5 (oven 220 °C / 200 °C fan) and `deep_fry` r3, r4 and r6 (frying oil 180 °C). **Records with no printed degree at all: 9** — `grill` r5–r6, `pan_fry` r5–r6, `saute` r5–r6 and `deep_fry` r1, r2, r5. **One figure per record:** each record is counted once even where the page prints both scales. **Flagged records: 0** (see below). **Consensus leaves: 4** (four of six).

**Convention and ceiling.** The cut's HEAD `doneness` blocks are kept byte-identical: `tender` (target 95 °C / 203 °F, band 90–100 °C / 195–212 °F, `usda_safe: true`, `recommended: true`) and `charred` (target 200 °C / 390 °F, band 175–230 °C / 350–450 °F, `usda_safe: true`). The cut's highest declared ceiling is 230 °C (the `charred` band). All 16 printed probe figures (78–96 °C) sit inside or below the `tender` band and none is above the 100 °C ceiling; the highest probe figure, 96 °C (`grill` r4), is 4 °C below the ceiling, and the lowest, 78 °C (`pan_fry` r1 and r4; `saute` r3), is 12 °C below the band's 90 °C floor, so **no record is flagged as a proximity flag**. The probe figures span 78–96 °C: `pan_fry` (78–85 °C), `saute` (78–86 °C), `oven_roast` (85–92 °C) and `grill` (82–96 °C; whole aubergines 90–96 °C, halved dengaku 82–86 °C) sit 0–12 °C under or across the 90 °C floor of the `tender` band. **Medium settings sit inside the 175–230 °C `charred` band:** the 8 `air_fryer` air settings (180–204 °C), the `oven_roast` r5 oven setting (220 °C / 200 °C fan) and the 3 `deep_fry` oil settings (180 °C) are all below the 230 °C ceiling and are medium (air or oil) settings, not probe readings; none is above the declared ceiling, so none is flagged. The `charred` band is a surface-browning band and the cut declares no medium band. No regulator (USDA or Livsmedelsverket) sets an internal-temperature safety floor for eggplant; the `usda_safe` flag on the bands is the HEAD value. **Flagged records: 0.**

| Source | Leaf | Country / tradition | Figure (as printed) | Method |
|---|---|---|---|---|
| Jeanine Donofrio & Phoebe Moore (HEAD) | `air_fryer` r1 | US / Italian-American | no core figure; air-fryer 370 °F / 188 °C printed (medium setting inside the 175–230 °C `charred` band, not probe) | air-fryer, 17–20 min |
| Aysegul Sanford (HEAD) | `air_fryer` r2 | US/Türkiye / Mediterranean | no core figure; air-fryer 400 °F / 204 °C printed (medium setting, not probe) | air-fryer, about 12 min |
| Dannii Martin (HEAD) | `air_fryer` r3 | GB / British | no core figure; air-fryer 190 °C / 375 °F printed (medium setting, not probe) | air-fryer, 15 min |
| Annabelle Randles (HEAD) | `air_fryer` r4 | GB / Spanish | no core figure; air-fryer 180 °C / 350 °F printed (medium setting, not probe) | air-fryer, 15–20 min |
| Erin Clarke (HEAD) | `air_fryer` r5 | US / American | no core figure; air-fryer 375 °F / 191 °C printed (medium setting, not probe) | air-fryer, 12–15 min |
| Jules Mercer (HEAD) | `air_fryer` r6 | GB / Italian | no core figure; air-fryer 200 °C printed (medium setting, not probe) | air-fryer, 10 + 12–15 min |
| Shilpa Kerur | `air_fryer` r7 | IN / Indian (Bengali) | no core figure; air-fryer 375 °F / 190 °C printed (medium setting, not probe) | air-fryer, 10–12 min |
| Gitte Hansen | `air_fryer` r8 | DK / Danish | no core figure; air-fryer 185 °C (optional 200 °C) printed (medium setting, not probe) | air-fryer, 8 + 8 min |
| Swasthi Shreekanth (HEAD) | `grill` r1 | IN / Indian | 90–95 °C (194–203 °F) pull; 75–80 °C (167–176 °F) served (numeric pair) | direct flame / grill, 20–25 min |
| Yotam Ottolenghi (HEAD) | `grill` r2 | Levantine–European (with doubt) | 90–95 °C (194–203 °F) pull; served at room temperature (pull figure only) | open flame / charcoal, 30–35 min |
| Harumi Kurihara (HEAD) | `grill` r3 | JP / Japanese | 82–86 °C (180–187 °F) pull and served (numeric pair) | grill, 8–10 min |
| Francis Mallmann (HEAD) | `grill` r4 | AR / Argentine (outside A–D) | 92–96 °C (198–205 °F) pull; 65–70 °C (149–158 °F) served (numeric pair) | wood embers, 40–50 min |
| Ozlem Warren | `grill` r5 | TR / Turkish | no figure (burner 15–20 min; the page's 200 °C is for the tomatoes) | burner char, 15–20 min |
| Gitte Hansen | `grill` r6 | DK / Danish | no figure | gas grill / grill pan, 2–4 min per side |
| 小麦芽15 / Xiachufang (HEAD) | `oven_roast` r1 | CN / Chinese | 88–92 °C (190–198 °F) pull and served (numeric pair) | oven 200 °C (390 °F), 20 + 5 min |
| Swasthi Shreekanth (HEAD) | `oven_roast` r2 | IN / Indian | 88–92 °C (190–198 °F) pull; 75–80 °C (167–176 °F) served (numeric pair) | broil 240 °C (460 °F), 16–20 min |
| Claudia Roden (HEAD) | `oven_roast` r3 | TR / Turkish | 86–90 °C (187–194 °F) pull and served (numeric pair) | oven 200 °C (400 °F), 25–27 min |
| Marcella Hazan (HEAD) | `oven_roast` r4 | IT / Italian | 85–88 °C (185–190 °F) pull and served (numeric pair) | oven 220 °C (425 °F), 20–25 min |
| Joel Åhlin et al. | `oven_roast` r5 | SE / Swedish | no core figure; oven 220 °C / 200 °C fan printed (medium setting, not probe) | oven 220 °C, 12 + about 5 min |
| Marcella Hazan (HEAD) | `pan_fry` r1 | IT / Italian | 78–82 °C (172–180 °F) pull and served (numeric pair) | shallow-fry in olive oil, 12–15 min |
| Yotam Ottolenghi (HEAD) | `pan_fry` r2 | Levantine–European (with doubt) | 80–84 °C (176–183 °F) pull and served (numeric pair) | pan-fry wedges, 10–12 min |
| Madhur Jaffrey (HEAD) | `pan_fry` r3 | IN / Indian (Bengali) | 80–85 °C (176–185 °F) pull and served (numeric pair) | mustard-oil shallow-fry, 10–12 min |
| Diana Henry (HEAD) | `pan_fry` r4 | ES / Spanish (Andalusian) | 78–82 °C (172–180 °F) pull and served (numeric pair) | pan-fry floured rounds, 8–10 min |
| April Ozbilgin | `pan_fry` r5 | TR / Turkish | no figure | shallow-fry in ½–¾ cup olive oil, 4 min per side |
| Kristina Eriksson | `pan_fry` r6 | SE / Swedish | no figure | breaded, pan-fried slowly in olive oil |
| Fuchsia Dunlop (HEAD) | `saute` r1 | CN / Chinese (Sichuan) | 80–85 °C (176–185 °F) pull and served (numeric pair) | wok stir-fry, 10–12 min |
| Madhur Jaffrey (HEAD) | `saute` r2 | IN / Indian | 82–86 °C (180–187 °F) pull and served (numeric pair) | sauté cubes, 12–15 min |
| Diana Henry (HEAD) | `saute` r3 | ES / Spanish (Andalusian) | 78–82 °C (172–180 °F) pull and served (numeric pair) | pan-fry floured rounds, 8–12 min |
| Yotam Ottolenghi (HEAD) | `saute` r4 | Levantine–European (with doubt) | 80–84 °C (176–183 °F) pull and served (numeric pair) | pan-fry wedges, 10–12 min |
| Amina Al-Saigh | `saute` r5 | MA / Moroccan | no figure | sauté covered in olive oil, 20 + 10 min |
| Ingela Persson | `saute` r6 | SE / Swedish | no figure | fry cubes in a hot pan |
| Dassana Amit | `deep_fry` r1 | IN / Indian (Bengali) | no figure (medium-hot oil, no degree) | deep-fry in mustard oil, 3–4 slices per batch |
| Anjana Chaturvedi | `deep_fry` r2 | IN / Indian (Bengali) | no figure (medium heat, no degree) | deep-fry in batches |
| Sonia Peronaci | `deep_fry` r3 | IT / Italian | no core figure; frying oil 180 °C printed (medium setting, not probe) | deep-fry, 6 min |
| Stefan Boer | `deep_fry` r4 | IT / Italian | no core figure; frying oil 180 °C / 350 °F printed (medium setting, not probe) | deep-fry, 4–5 min |
| Uriel Benzrihem / Jewish Food Society | `deep_fry` r5 | MA / Moroccan | no figure (1 inch oil, sizzling, no degree) | fry in 1 inch of oil, 3–5 min per side |
| Sebastian Schauermann | `deep_fry` r6 | SE / Swedish | no core figure; frying oil 180 °C printed (medium setting, not probe) | deep-fry panko slices |

The printed probe figures span 78 °C to 96 °C (172 °F to 205 °F): `pan_fry` 78–85 °C, `saute` 78–86 °C, `oven_roast` 85–92 °C and `grill` 82–96 °C (whole aubergines 90–96 °C; halved dengaku 82–86 °C). The cut's HEAD bands are unchanged (`tender`: target 95 °C / 203 °F, band 90–100 °C / 195–212 °F, `recommended: true`; `charred`: target 200 °C / 390 °F, band 175–230 °C / 350–450 °F). The leaves record the probe figures and the medium settings as printed and do not convert or average them. Four leaves meet the 3-source gate; the medium records and the no-figure records are excluded from the ranges, and `air_fryer` and `deep_fry` have no numeric source.

## Names for this cut in other languages

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| A | Indian / Bengali | baingan / brinjal / begun / beguni / begun bhaja | HEAD record titles "Baingan Bharta" (`grill` r1, `oven_roast` r2), "Begun Bhaja" (`pan_fry` r3), "Masaledar Baingan" (`saute` r2); new cards "Beguni" (`deep_fry` r1, r2) and "Begun Bhaja" (`air_fryer` r7) | this cut |
| A | Chinese | 茄子 (qiézi) / yú xiāng qiézi (魚香茄子) | HEAD `oven_roast` r1 title "好吃到连皮都不剩的烤茄子" and `saute` r1 title "Yú Xiāng Qiézi (魚香茄子 — Chinese Fish-Fragrant Eggplant)" | this cut |
| A | Japanese | nasu | HEAD `grill` r3 title "Nasu no Dengaku" and ingredient "Japanese eggplants (nasu)" | this cut |
| B | English | eggplant / aubergine | Cut frontmatter `name: Eggplant / Aubergine`; all English-language record titles use "eggplant" or "aubergine" | this cut |
| B | Italian | melanzane | HEAD `oven_roast` r4 "Melanzane al Forno con Aglio e Prezzemolo", `pan_fry` r1 "Melanzane Saltate"; new `deep_fry` r3 "Melanzane fritte" and r4 "Melanzane Fritte in Pastella" | this cut |
| B | Spanish | berenjenas | HEAD record title "Berenjenas con Miel" (`saute` r3) and the Andalusian *berenjenas con miel* reference in `pan_fry` r4 | this cut |
| C | Turkish | patlıcan | HEAD `oven_roast` r3 "Patlıcan Kizartması"; new `pan_fry` r5 "Yoğurtlu Patlıcan Kızartması" | this cut |
| C | Moroccan | zaalouk | New `saute` r5 title "30-Min Zaalouk (Moroccan Eggplant Salad)" — the source describes zaalouk as a Moroccan cooked salad or dip of aubergine and tomato | this cut |
| D | Swedish | aubergine | Cut frontmatter `name_sv: Aubergine`; new cards `oven_roast` r5 "Ugnsrostad aubergine", `pan_fry` r6 "Panerad aubergine", `saute` r6 "Stekt aubergine", `deep_fry` r6 "Friterad aubergine" | this cut |
| D | Danish | aubergine | Cut frontmatter `name_da: Aubergine`; new cards `air_fryer` r8 "Aubergine i airfryer" and `grill` r6 "Grillet aubergine" | this cut |

All ten rows rest on the cut's own frontmatter and records. No other language name is claimed: Arabic, Hindi, Polish, Russian and Greek names were not looked up in a fetched source for this cut, so no name is recorded from them.

## Prominent recipes

### Baba ghanoush or Abagannuc — burnt aubergine salad (Ozlem Warren, Turkish)
**Source**: ozlemsturkishtable.com; https://ozlemsturkishtable.com/2014/07/baba-ghanoush-or-abagannuc-burnt-eggplant-salad-with-lemon-olive-oil/ (published 14 July 2014; fetched 2026-12-27) · **Serves** 4
Whole aubergines and a pointy red pepper are roasted directly over the burner for 15–20 minutes, turned with tongs until the skin is burnt and the flesh soft, then cooled in a colander, peeled and mashed with garlic, lemon juice and olive oil, with an optional drizzle of pomegranate molasses. Stored as `grill` r5.

### Beguni — Bengali style eggplant fritters (Dassana Amit, Indian)
**Source**: vegrecipesofindia.com; https://www.vegrecipesofindia.com/beguni (updated 10 February 2026; fetched 2026-12-27) · **Serves** 3
Long aubergine slices about 2–3 mm thick are dipped in a medium-flowing batter of gram flour, rice flour, nigella seeds, turmeric, chilli and cumin, then deep-fried in medium-hot mustard oil, 3–4 slices at a time, until golden with crisp edges and soft centres. Stored as `deep_fry` r1.

### 30-Min Zaalouk — Moroccan eggplant salad (Amina Al-Saigh, Moroccan)
**Source**: hungrypaprikas.com; https://www.hungrypaprikas.com/zaalouk (published 29 July 2024; fetched 2026-12-27) · **Serves** 6
Aubergine cubes are sautéed covered in olive oil over medium heat for 20 minutes until completely softened, mashed roughly, then cooked about 10 minutes more with grated tomato, tomato paste, garlic, paprika and cumin, and finished with lemon juice, parsley and cilantro. Stored as `saute` r5.

### Panerad aubergine med franska örter (Kristina Eriksson, Swedish)
**Source**: recept.se; https://www.recept.se/recept/panerad-aubergine-med-franska-orter (published 12 June 2025 per the search index; fetched 2026-12-27) · **Serves** 6 buffet portions
Thin lengthwise aubergine slices are salted 5 minutes, patted dry, turned in flour, egg and panko with herbes de Provence, then pan-fried slowly in fairly generous olive oil until they colour and soften. Stored as `pan_fry` r6.

## Research files by cooking method

| Method | Leaf | Records | Traditions | Groups | Numeric sources | Status |
|---|---|---|---|---|---|---|
| Air Fryer | [Air Fryer](./eggplant-air_fryer.md) | 8 | Italian-American, Mediterranean, British, Spanish, American, Italian, Indian, Danish | A, B, D | 0 numeric; 8 medium | complete; no consensus; no Group C |
| Deep Fry | [Deep Fry](./eggplant-deep_fry.md) | 6 | IN/Bengali ×2, IT ×2, MA, SE | A, B, C, D | 0 numeric; 3 medium (oil); 3 no figure | complete; no consensus; new leaf this pass |
| Grill | [Grill](./eggplant-grill.md) | 6 | IN ×2, Levantine–European (with doubt), AR (outside A–D), TR, DK | A, C, D (+1 outside) | 3 numeric pairs + 1 pull-only; 2 no figure | complete; consensus opened (82–96 °C) |
| Oven Roast | [Oven Roast](./eggplant-oven_roast.md) | 5 | CN, IN, TR, IT, SE | A, B, C, D | 4 numeric pairs; 1 medium | complete; consensus opened (85–92 °C) |
| Pan Fry | [Pan Fry](./eggplant-pan_fry.md) | 6 | IT, Levantine–European (with doubt), IN/Bengali, ES, TR, SE | A, B, C, D | 4 numeric pairs; 2 no figure | complete; consensus opened (78–85 °C) |
| Sauté | [Sauté](./eggplant-saute.md) | 6 | CN, IN, ES, Levantine–European (with doubt), MA, SE | A, B, C, D | 4 numeric pairs; 2 no figure | complete; consensus opened (78–86 °C) |

All six declared methods have a leaf file and every leaf meets the 4–6-source collection floor (`air_fryer`, `grill`, `pan_fry`, `saute` and `deep_fry` hold six or more). `methods:` equals the leaves exactly: `air_fryer`, `deep_fry`, `grill`, `oven_roast`, `pan_fry`, `saute`. The method sweep on 2026-12-27 added one new method leaf and examined others that did **not** become leaves:

- `deep_fry` — **registered and given a leaf this pass** (`eggplant-deep_fry.md`, six records, Groups A–D). Qualifying named-author cards exist for deep-fried aubergine across traditions: Bengali *beguni* (vegrecipesofindia.com, maayeka.com), Italian *melanzane fritte* (soniaperonaci.it, stefangourmet.com), a Moroccan family recipe (jewishfoodsociety.org) and a Swedish panko version (koket.se). The cut profile had described only grilling, and no HEAD leaf covered a full oil bath.
- `stir_fry` — not registered as a separate leaf. The Chinese fish-fragrant aubergine card (HEAD `saute` r1, Fuchsia Dunlop) is a wok stir-fry and is kept in `saute`; no 4–6-source stir-fry-only set with named authors was built this pass.
- `boil` — not registered as a leaf. The Turkish *patlıcan balığı* card (Sibel Yalçın) boils whole aubergines 25–30 minutes before shallow-frying, but it is a single lead and no 4–6-source boil leaf was built; logged in Open gaps.
- `braise`, `stew`, `simmer`, `steam`, `microwave`, `pressure_cooker`, `slow_cooker`, `smoker`, `poach`, `sous_vide`, `oven_broil`, `charcoal_grill`, `confit`, `salt_bake` — not registered and not searched separately this pass; `charcoal_grill` is covered inside `grill` (Mallmann's wood embers, Ottolenghi's charcoal grill, Ozlem Warren's burner, Harumi Kurihara's charcoal grill). Dishes such as *imam bayıldı*, *musakka*, *melanzane alla parmigiana* and *baba ghanoush* are dishes, not method leaves.

No empty leaf was created and no method without a qualifying 4–6-source leaf was added to `methods:`.

## Open gaps

### State of the cut — 2026-12-27 (first full pass)

Six leaves, six methods (`methods:` equals the leaves exactly). This pass rebuilt the five old leaves in the current format while keeping their HEAD cookbook records verbatim (one added `**Tradition**` line each) and their `## Cut profile` and `## Styckesprofil` byte-identical, added `culinary_groups` to the cut and all leaves, added `Tree position` tables to all six leaves and corrected the stale `docs/recipe_research/` path in three of them, created the new `deep_fry` leaf, added `culinary_groups: [A, B, C, D]` to the cut, `quality_assessed` → 2026-12-27, and the temperature evidence table, language index, Prominent recipes, Research files table, method sweep and cross-cut declaration:

1. `air_fryer` went from six records to eight: Shilpa Kerur / Easy Indian Cookbook (Indian, **Group A**) and Gitte Hansen / Nogetiovnen (Danish, **Group D**). Records 1–6 kept verbatim (each with one `**Tradition**` line added). No consensus table: no record prints a probe figure.
2. `deep_fry` is a **new leaf** with six fetched records, all dated 2026-12-27: Dassana Amit (Indian/Bengali, **Group A**), Anjana Chaturvedi (Indian/Bengali, **Group A**), Sonia Peronaci (Italian, **Group B**), Stefan Boer (Italian, **Group B**), Uriel Benzrihem / Jewish Food Society (Moroccan, **Group C**) and Sebastian Schauermann (Swedish, **Group D**). Oil figures: 180 °C on r3, r4 and r6 only; r1, r2 and r5 print no degree.
3. `grill` went from four records to six: Ozlem Warren / Ozlem's Turkish Table (Turkish, **Group C**) and Gitte Hansen / Nogetiovnen (Danish, **Group D**). Records 1–4 kept verbatim (one `**Tradition**` line added to each; r2 Ottolenghi keeps the doubt recorded and is counted Group C; r4 Mallmann stays declared outside A–D). **`## Temperature consensus` opened** on the three numeric HEAD records (pull range 82–96 °C); a fourth HEAD record (r2) is a pull-only comparator.
4. `oven_roast` went from four records to five: Joel Åhlin, Harald Wachtmeister & Jason Diakité / Koket.se (Swedish, **Group D**). Records 1–4 kept verbatim (one `**Tradition**` line added to each). **`## Temperature consensus` opened** on the four numeric HEAD records (range 85–92 °C). One record carries a medium figure (`r5`, 220 °C oven setting inside the `charred` band, not flagged).
5. `pan_fry` went from four records to six: April Ozbilgin / In the Kitchen with April (Turkish, **Group C**) and Kristina Eriksson / Recept.se (Swedish, **Group D**). Records 1–4 kept verbatim (one `**Tradition**` line added to each). **`## Temperature consensus` opened** on the four numeric HEAD records (range 78–85 °C).
6. `saute` went from four records to six: Amina Al-Saigh / Hungry Paprikas (Moroccan, **Group C**) and Ingela Persson / Ekolådan (Swedish, **Group D**). Records 1–4 kept verbatim (one `**Tradition**` line added to each). **`## Temperature consensus` opened** on the four numeric HEAD records (range 78–86 °C).

Still open, as search results rather than assertions:

1. **Group gaps in individual leaves**: `air_fryer` has **no Group C record** (A ×1, B ×6, D ×1); Turkish air-fryer aubergine cards searched in Turkish were editorial, brand or byline-mismatched and none was fetched. `grill` has **no named Group B record** (A ×2, C ×2, D ×1, plus 1 declared outside A–D; r2 Ottolenghi is Levantine–European with doubt, counted C). `oven_roast`, `pan_fry`, `saute` and `deep_fry` cover all four groups A–D with no record declared outside A–D. On the cut as a whole: A ×10, B ×12, C ×8, D ×6 = 36 records in A–D, plus 1 record declared outside A–D (`grill` r4, Argentine) = 37 records.
2. **Numeric gaps**: four leaves have a consensus table (3+ numeric sources each); `air_fryer` has none (0 numeric sources) and `deep_fry` has none (0 numeric sources). All 15 numeric pairs and the 1 pull-only comparator are HEAD records; **no record fetched on 2026-12-27 prints an internal temperature or probe step** — the 15 new cards print oven, air-fryer or frying-oil settings, or no degree, and judge doneness by charcoal-black skin, softness, colour, crispness or a knife test. `air_fryer` r1–r8, `oven_roast` r5 and `deep_fry` r3, r4, r6 carry medium figures; the other nine new records print no degree at all.
3. **Band-edge and ceiling notes**: the cut's HEAD `doneness` blocks are kept byte-identical. The 16 probe figures run 78–96 °C: the highest, 96 °C (`grill` r4), is 4 °C below the 100 °C `tender` ceiling, and the lowest, 78 °C (`pan_fry` r1, r4; `saute` r3), is 12 °C below the 90 °C floor, so no probe record is flagged. The 12 medium figures (air-fryer 180–204 °C, oven 220 °C / 200 °C fan, frying oil 180 °C) sit inside the declared `charred` band (175–230 °C) and below its 230 °C ceiling; they are medium settings, not probe readings, and the cut declares no medium band, so none is flagged. **Flagged records: 0.** No regulator (USDA or Livsmedelsverket) sets an internal-temperature safety floor for eggplant.
4. **Frozen-prose mismatch**: the cut's HEAD `## Cut profile` describes whole and halved aubergine on a live flame or very hot grill only, while the cut now carries six leaves including air-frying, deep-frying, oven-roasting, pan-frying and sautéing; the frozen `## Styckesprofil` speaks of Swedish aubergine in general (gratin, ratatouille, oven-roasted vegetables, baba ganoush). Both are kept byte-identical this pass as the rules require; rewriting the cut profile for the six-method cut needs an explicit decision outside this pass.
5. **Boundary notes in new records**: `air_fryer` r7 (Indian) uses turmeric, salt and oil only, no breading, and the page shows a November 2025 "Published" byline while its comments date from November 2021 (both noted); `air_fryer` r8 (Danish) bakes ½–1 cm slices on foil at 185 °C for 8 + 8 minutes with an optional 2 minutes at 200 °C. `deep_fry` r1 and r2 are both Bengali *beguni* cards (mustard oil and medium heat; the first prints no degree, the second adds poppy seeds, soda and black salt); `deep_fry` r3 (Italian) uses a 00-and-rice-flour veil only, no egg; `deep_fry` r4 (Italian, blog by Stefan Boer from the Netherlands) uses a vodka-and-cake-flour batter and includes a tomato dipping sauce; `deep_fry` r5 (Moroccan family recipe) fries in 1 inch of oil — nearer deep-frying than the 5–8 mm shallow oil of `pan_fry`; `deep_fry` r6 (Swedish) is a panko-crusted party finger food served with tomato, mozzarella and basil. `grill` r5 (Turkish) roasts whole aubergines and a pepper directly over the burner and mashes them for a mezze; the 200 °C the page prints is for the tomatoes, not the aubergine, and is not counted as an aubergine figure; `grill` r6 (Danish) is oil-brushed ½–1 cm slices grilled 2–4 minutes a side, also given as a grill-pan or oven option. `oven_roast` r5 (Swedish) uses three ingredients only and the source's step list skips number 4. `pan_fry` r5 (Turkish) shallow-fries ½-inch rounds in ½–¾ cup olive oil and serves them with garlic yogurt; `pan_fry` r6 (Swedish) is a breaded buffet side pan-fried slowly in generous olive oil. `saute` r5 (Moroccan) sautés cubes covered in olive oil and mashes them for zaalouk (the page notes traditional boiling as an alternative); `saute` r6 (Swedish) fries cubes for a warm salad with raw cauliflower, onion and raisins. **HEAD duplicate sources across leaves:** `grill` r1 and `oven_roast` r2 both cite indianhealthyrecipes.com/baingan-bharta/; `pan_fry` r2 and `saute` r4 both use Ottolenghi's *Plenty* buttermilk wedges; `pan_fry` r4 and `saute` r3 both use Diana Henry's Andalusian *berenjenas con miel* (different books cited). All HEAD records are kept verbatim in both leaves; the overlap is declared, not deleted. Dates: the koket.se, ekoladan.se, nogetiovnen.dk (grillet aubergine: published 4 May 2022) and recept.se pages show no publication date in their page text except where stated (nogetiovnen.dk airfryer shows published 29 May 2024; recept.se date 12 June 2025 is from the search index); the maayeka.com page is dated 8 October 2019, vegrecipesofindia.com is updated 10 February 2026, soniaperonaci.it is published 3 September 2024, stefangourmet.com 4 January 2022, jewishfoodsociety.org 14 January 2022 (last update 14 August 2025), hungrypaprikas.com 29 July 2024, ozlemsturkishtable.com 14 July 2014, easyindiancookbook.com comments November 2021 with a 23 November 2025 byline.
6. **Method leads not opened**: `boil` (Sibel Yalçın *Patlıcan Balığı* — boil 25–30 minutes then shallow-fry, logged as a single lead); `stir_fry` (Chinese fish-fragrant aubergine sits in `saute`); `braise`/`stew` (imam bayıldı, musakka — dishes, not built this pass); `steam`, `microwave`, `pressure_cooker`, `slow_cooker`, `smoker`, `poach`, `sous_vide`, `oven_broil`, `confit`, `salt_bake` not searched separately; `charcoal_grill` covered inside `grill`; parmigiana and baba ghanoush are dishes, not method leaves. Held and rejected pages are listed in each leaf's search log (e.g. Turkish air-fryer and pan-fry cards bylined to editorial desks or unverifiable authors; Swedish oven and pan-fry cards bylined to editorial desks or single first names; Turkish *közleme* cards with no burner detail or oven-only routes; Epicurious, Great British Chefs and other collective or brand bylines).

### Cross-cut URL overlap

All 24 unique full URLs cited across the six leaves were checked tree-wide in `recipes/`:

- `air_fryer`: loveandlemons.com/air-fryer-eggplant (HEAD); foolproofliving.com/air-fryer-eggplant/ (HEAD); hungryhealthyhappy.com/air-fryer-aubergine/ (HEAD); theflexitarian.co.uk/recipe-items/air-fryer-aubergines-with-romesco-dip/ (HEAD); wellplated.com/air-fryer-eggplant/ (HEAD); bbc.co.uk/food/recipes/air_fryer_aubergine_96744 (HEAD); easyindiancookbook.com/air-fryer-eggplant; nogetiovnen.dk/aubergine-i-airfryer
- `grill`: indianhealthyrecipes.com/baingan-bharta/ (HEAD; also cited by `oven_roast` r2); ozlemsturkishtable.com/2014/07/baba-ghanoush-or-abagannuc-burnt-eggplant-salad-with-lemon-olive-oil/; nogetiovnen.dk/grillet-aubergine-nem-opskrift-paa-tilbehoer
- `oven_roast`: m.xiachufang.com/recipe/104415647/ (HEAD); koket.se/ugnsrostad-aubergine
- `pan_fry`: inthekitchenwithapril.com/2013/01/fried-eggplant-with-garlic-yogurt-or-yogurtlu-patlican-kizartmasi.html; recept.se/recept/panerad-aubergine-med-franska-orter
- `saute`: telegraph.co.uk/food-and-drink (HEAD, column URL); hungrypaprikas.com/zaalouk; ekoladan.se/recept/stekt-aubergine-med-riven-blomkal-russin
- `deep_fry`: vegrecipesofindia.com/beguni; maayeka.com/2019/10/beguni-recipe-brinjal-fritter.html; soniaperonaci.it/melanzane-fritte; stefangourmet.com/2022/01/04/fried-eggplant-melanzane-fritte-in-pastella; jewishfoodsociety.org/recipes/fried-eggplant-with-garlic-and-cumin; koket.se/friterad-aubergine-med-tomat-och-mozzarella

No URL is shared with another cut file (**0 cross-cut URL overlaps**). One URL repeats inside this cut (**1 intra-cut duplicate**: indianhealthyrecipes.com/baingan-bharta/ in `grill` r1 and `oven_roast` r2, both HEAD; the Ottolenghi *Plenty* book and Diana Henry's Andalusian recipe also recur across `pan_fry` and `saute` as HEAD cookbook records, declared above). Domains that also appear on other cuts with different URLs: bbc.co.uk, ekoladan.se, foolproofliving.com, hungryhealthyhappy.com, hungrypaprikas.com, indianhealthyrecipes.com, inthekitchenwithapril.com, jewishfoodsociety.org, koket.se, loveandlemons.com, m.xiachufang.com, nogetiovnen.dk, ozlemsturkishtable.com, recept.se, soniaperonaci.it, stefangourmet.com, wellplated.com. None of those other pages is the same URL. Four domains are unique to this cut in the tree: easyindiancookbook.com, theflexitarian.co.uk, vegrecipesofindia.com, maayeka.com.
