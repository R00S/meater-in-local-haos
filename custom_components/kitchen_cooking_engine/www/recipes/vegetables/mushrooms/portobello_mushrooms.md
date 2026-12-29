<!-- KCE:CUT
type: cut
slug: portobello_mushrooms
name: Portobello Mushrooms
name_sv: Portobellosvamp
name_da: Portobellosvampe
category: vegetables
meat: mushrooms
cut_type: Mushrooms
methods:
- air_fryer
- grill
- oven_bake
- oven_roast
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
- name: caramelized
  target_c: 160
  target_f: 320
  min_c: 150
  min_f: 300
  max_c: 175
  max_f: 350
  usda_safe: true
cooking_methods_researched: 1 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-12-29
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 2
culinary_groups: [A, B, C, D]
-->
# Portobello Mushrooms — Cut Overview

## Cut profile

Portobello mushrooms (*Agaricus bisporus* — the same species as button mushrooms, grown to maturity) in the air fryer cook in 12–16 minutes at 190–200 °C. Their large caps (8–15 cm diameter) and dense flesh benefit from the air fryer's rapid convection, which dehydrates the exposed surfaces and concentrates flavour faster than an oven. Portobello caps are typically cooked gill-side-up (to retain their juices) or gill-side-down (to achieve a drier, crisper result). A MEATER probe is inserted through the cap skin (the convex top side) into the thickest central point of the flesh, with the tip just above the gills. Pull temperature: 82–88 °C (180–190 °F) for a juicy, fully cooked result.

## Styckesprofil

Portobellosvampen är den mogna formen av samma art som champinjonen — *Agaricus bisporus* — och säljs i svensk butik som stora, öppna hattar med mörkt, fast kött och bruna lameller under. Den skiljer sig från champinjonen genom storleken och den kraftigare, mer köttiga smaken, och den används ofta som ett vegetariskt alternativ till kött eftersom hattens kött är så pass fast. Grilla, rosta eller stek hattarna hela, gärna med olja, vitlök och örter — de tål hög värme och drar åt sig smak, och lamellerna ska skrapas ur om man vill ha en renare hatt att fylla. I svenskt kök blir de burgare, fyllda med ost och örter, eller skivade i grytor och på smörgås.

## Cooking methods

| Method | Leaf | What the tradition does with it |
|--------|------|--------------------------------|
| Sauté | [saute](./portobello_mushrooms-saute.md) | Thick slabs seared in a hot pan, then finished with wine, spice or acid — Chinese, Indian, French, American, Ethiopian and Polish cards |
| Grill | [grill](./portobello_mushrooms-grill.md) | Whole caps charred on oiled grates and basted or glazed, then dressed — Korean, Japanese, Mediterranean, American, Swedish and Russian cards |
| Oven roast | [oven_roast](./portobello_mushrooms-oven_roast.md) | Single-layer caps on a tray at 180–200 °C, gill-side-up to hold the glaze or juice; some are topped after roasting — Chinese, Indian, Italian, American, Turkish and Danish cards |
| Oven bake | [oven_bake](./portobello_mushrooms-oven_bake.md) | The cap as a container: stem pulled, hollow stuffed, baked until the filling is hot and the top browns — Chinese, British/Italian, American, Swedish and Polish cards |
| Air fryer | [air_fryer](./portobello_mushrooms-air_fryer.md) | The same dry convection in a basket, 6–15 minutes at 180–204 °C, flipped once or left gill-side-up — six American cards |

## Safety

No source in this cut prints a probe figure for the mushroom flesh, and none needs to: a portobello cap is roughly nine tenths water, so while it is wet its centre cannot rise much above the boiling point of water and it is done when the water has left and the flesh has browned. The 12 HEAD cookbook records in `grill`, `oven_roast` and `saute` print pull points of 80–90 °C (176–194 °F) as book-citation values — they are the cookbook authors' tender-point figures, not regulator safety floors. The frontmatter `doneness` bands (`tender` 90–100 °C, `caramelized` 150–175 °C) are the app's own convention; the cookbook pulls sit at or below the floor of `tender`, and `caramelized` is a surface/oven-band value, never used as a flesh pull. No regulator (USDA or Livsmedelsverket) sets an internal-temperature safety floor for *Agaricus bisporus*. Cultivated portobello is grown on pasteurised compost and is not a foraged mushroom, so the safety question is spoilage and grit, not toxins. Stuffed caps containing raw chicken (the CSPI card) follow the maker's stated cue "until the chicken is cooked through"; the source prints no numeric core figure.

## Temperature evidence

The cut holds **29 records across five leaves**: 18 HEAD records (6 air-fryer URL cards fetched 2026-12-15 and 12 cookbook citations in `grill`, `oven_roast` and `saute`) and 11 new records with a full URL, all fetched on 2026-12-29. Every printed thermal figure is recorded as printed, with both °F and °C where the source prints both. **Numeric pull-and-serving pairs: 12** — the four HEAD cookbook records in each of `grill` (84–90 °C), `oven_roast` (84–90 °C) and `saute` (80–86 °C). **Numeric pull figures: 12.** **Pull-only comparators: 0.** **Medium figures: 17** — one oven/basket setting per record, counted once even where the page prints both scales: `air_fryer` r1–r6 (six settings 180–204 °C / 360–400 °F), `oven_roast` r1–r6 (six settings 180–200 °C / 350–400 °F) and `oven_bake` r1–r5 (five settings 180–200 °C / 350–425 °F). **Records with no printed degree at all: 4** — `grill` r5–r6 and `saute` r5–r6 (the four fetched 2026-12-29 cards). Of the 17 records that print a medium setting, 13 print no probe figure (`air_fryer` r1–r6, `oven_roast` r5–r6, `oven_bake` r1–r5) and 4 also print a numeric cookbook pull (`oven_roast` r1–r4); the 8 further numeric records (`grill` r1–r4, `saute` r1–r4) print no medium figure. **Flagged records: 17** (all medium settings above the 175 °C declared ceiling). **Consensus leaves: 3** (`grill`, `oven_roast`, `saute`); `air_fryer` and `oven_bake` have zero numeric sources and no consensus table.

**Convention and ceiling.** The cut's HEAD `doneness` block is kept byte-identical: `tender` (target 95 °C / 203 °F, band 90–100 °C / 195–212 °F, `usda_safe: true`, recommended) and `caramelized` (target 160 °C / 320 °F, band 150–175 °C / 300–350 °F, `usda_safe: true`). The cut's highest declared ceiling is 175 °C. **No probe figure is above it**; the 12 cookbook pulls (80–90 °C) sit at or below the `tender` band's 90 °C floor, which is a minimum rather than a safety limit. **Medium settings sit above the 175 °C declared ceiling:** the 17 oven and air-fryer settings listed above (180–204 °C) are cooking-medium settings, not probe readings; the cut declares no medium band, so all 17 are flagged for visibility and not as probe breaches. No regulator sets an internal-temperature floor for portobello.

| Source | Leaf | Country / tradition | Figure (as printed) | Method |
|---|---|---|---|---|
| Joy Shull (HEAD) | `air_fryer` r1 | US / American | no core figure; basket 400 °F / 204 °C (flagged) | 5 + 4–7 min |
| Harry & Johan (HEAD) | `air_fryer` r2 | US / American | no core figure; basket 400 °F / 200 °C (flagged) | 5 + 4–7 min |
| Samantha Rowland (HEAD) | `air_fryer` r3 | US / American | no core figure; basket 390 °F / 199 °C (flagged) | 10 min |
| Lisa Wychopen (HEAD) | `air_fryer` r4 | US / American | no core figure; basket 380 °F / 193 °C (flagged) | 6–10 min |
| Rachna Parmar (HEAD) | `air_fryer` r5 | US / American | no core figure; basket 360 °F / 180 °C (flagged) | about 6 min |
| Annie / Upstate Ramblings (HEAD) | `air_fryer` r6 | US / American | no core figure; basket 370 °F / 188 °C (flagged) | 15 min |
| Maangchi (HEAD) | `grill` r1 | KR / Korean | pull 86–90 °C / 187–194 °F | cap-down 5–6 + gill-down 4–5 min |
| Shizuo Tsuji (HEAD) | `grill` r2 | JP / Japanese | pull 84–88 °C / 183–190 °F | 5–6 + 3 + 2–3 min |
| Yotam Ottolenghi (HEAD) | `grill` r3 | UK / British-Mediterranean | pull 86–90 °C / 187–194 °F | 5–6 + 4–5 min |
| Deborah Madison (HEAD) | `grill` r4 | US / American | pull 86–90 °C / 187–194 °F | 5–6 + 4–5 min |
| Henrik Mattsson | `grill` r5 | SE / Swedish | no figure | colour + 10 min low |
| Алексей Онегин | `grill` r6 | RU / Russian | no figure | twice on each side |
| Fuchsia Dunlop (HEAD) | `oven_roast` r1 | CN / Chinese | pull 86–90 °C / 187–194 °F; oven 200 °C (flagged) | 22–25 min |
| Madhur Jaffrey (HEAD) | `oven_roast` r2 | IN / Indian | pull 84–88 °C / 183–190 °F; oven 200 °C (flagged) | 22–25 min |
| Marcella Hazan (HEAD) | `oven_roast` r3 | IT / Italian | pull 84–88 °C / 183–190 °F; oven 200 °C (flagged) | 18–20 min |
| Deborah Madison (HEAD) | `oven_roast` r4 | US / American | pull 86–90 °C / 187–194 °F; oven 200 °C (flagged) | 15 + 7–10 min |
| Lezzet Dergisi | `oven_roast` r5 | TR / Turkish | no core figure; oven 180 °C (flagged) | 10 min |
| Linn Grubbström | `oven_roast` r6 | DK / Danish | no core figure; oven 200 °C (flagged) | about 15 min |
| Fuchsia Dunlop (HEAD) | `saute` r1 | CN / Chinese | pull 82–86 °C / 180–187 °F | 2–3 + 2 + 1 min |
| Madhur Jaffrey (HEAD) | `saute` r2 | IN / Indian | pull 82–86 °C / 180–187 °F | 6–7 min |
| Julia Child (HEAD) | `saute` r3 | FR / French | pull 80–84 °C / 176–183 °F | 3–4 min per side |
| Deborah Madison (HEAD) | `saute` r4 | US / American | pull 82–86 °C / 180–187 °F | 3–4 min per side |
| Abiye Bisrat | `saute` r5 | ET / Ethiopian | no figure | blanch 2–4 + steep 2–3 min |
| Galantyna.pl | `saute` r6 | PL / Polish | no figure | 8–10 + 8 min |
| Oriental Cuisine | `oven_bake` r1 | MY-CN / Chinese | no core figure; oven 180 °C (flagged) | 10 + 8–10 min |
| Aldo Zilli / BBC Food | `oven_bake` r2 | UK / British-Italian | no core figure; oven 180 °C (flagged) | 8–10 + 5–6 min |
| Kate Sherwood / CSPI | `oven_bake` r3 | US / American | no core figure; oven 425 °F (flagged) | 18–20 + 15–20 min |
| Peter Hartzell | `oven_bake` r4 | SE / Swedish | no core figure; oven 200 °C (flagged) | about 25 min |
| Łatwe Przepisy | `oven_bake` r5 | PL / Polish | no core figure; oven 180 °C (flagged) | 20 min |

No new source fetched on 2026-12-29 prints a probe figure for the mushroom. The only numeric core figures seen in the search were for meat fillings (165 °F for sausage or chicken in US stuffed-mushroom articles; 75 °C for an optional ground-meat version in the Polish FAQ), not for portobello flesh, and none was recorded as a mushroom pull.

## Names for this cut in other languages

| Group | Language / region | Name | What the source says it is | Status |
|-------|-------------------|------|----------------------------|--------|
| A | Chinese (Malaysia) | 波特菇; 波特贝勒菇 (bōtè gū; bōtè bèilè gū) | Oriental Cuisine, 酿烤波特菇 — "4-6 个 波特蘑菇"; the intro glosses "波特贝勒菇是一种大型的双胞蘑菇" (a large *Agaricus bisporus* mushroom) | this cut |
| B | English | portobello mushroom; portabella mushroom | BBC Food and CSPI — "4 large portobello mushrooms"; Joy Shull writes "portobello mushroom caps" | this cut |
| C | Turkish | portobello mantarı; kestane mantarı (portobello) | Lezzet, Patlıcan İle Doldurulmuş Portobello Mantarı — "24 portobello mantarı (orta boy)"; Mutfak Sırları — "2 adet iri kestane mantarı (portobello)" and "portobello mantarı, aslında kestane mantarının en büyük formu diyebiliriz" | this cut |
| D | Swedish | portabellosvamp; portabello | Receptfavoriter — "500 gram portabello" and "Portabello är trädgårdschampinjoner eller kastanjechampinjon som fått växa sig stora"; Kool Kitchen — "4 stora portabellosvampar" | this cut |
| D | Danish | portobellosvamp | SPIS BEDRE, Bagt portobello — "portobellosvampe 8" | this cut |
| D | Russian | портобелло | Кулинарные заметки Алексея Онегина (arborio.ru) — "2 крупных портобелло" | this cut |
| D | Polish | pieczarka portobello; portobello | Galantyna — "2 pieczarki portobello"; Łatwe Przepisy — "4 duże pieczarki portobello (ok. 400 g)" | this cut |

The index records only what a fetched page printed. Names for this cut in Japanese, Korean, German, Italian, French, Arabic or Persian **were not** looked up in a fetched source for this cut and are therefore absent rather than guessed.

## Behaviour across treatments

| What the cook does | What the portobello cap does |
|---|---|
| Hot pan, thick slab, one layer | Water leaves as steam, the faces brown deeply and the centre stays juicy |
| Blade of the grill, cap down first | Contact bars char the skin while the gill cup catches the marinade and juices |
| Single layer on a tray, gill-side-up | The whole cap dries evenly; glaze pooled in the gills reduces to a sticky coating |
| Stuffed and baked in a hot oven | Filling keeps the cap wet; the hollow collects juice, and the top browns while the rim softens |
| Air fryer basket, moving hot air | Faster surface drying than an oven, with the same flip-once pattern and browning cue |
| Blanched then folded into spiced onions and wine | The slices stay plump; the wine finish coats them without further browning |

## Prominent recipes

### Patlıcan İle Doldurulmuş Portobello Mantarı (Lezzet Dergisi, Turkey)
**Source**: lezzet.com.tr; https://www.lezzet.com.tr/yemek-tarifleri/et-yemekleri/balik-yemekleri/patlican-ile-doldurulmus-portobello-mantari (published 2016-10-12; updated 2025-10-07; fetched 2026-12-29) · **Serves** 4
Portobello caps are roasted 10 minutes at 180 °C, then layered with sautéed aubergine, ricotta and shrimp between three caps per plate and served with tomato and pesto sauce. Stored as `oven_roast` r5.

### Bagt portobello med frisk persillesalat (Linn Grubbström, SPIS BEDRE, Denmark)
**Source**: spisbedre.dk; https://spisbedre.dk/opskrifter/bagt-portobello-med-frisk-persillesalat (published 2021-05-03; fetched 2026-12-29) · **Serves** 4 (8 caps)
Bare caps are brushed with oil and baked about 15 minutes at 200 °C, then topped with a chopped parsley, mint, cucumber, pomegranate and dried-apricot salad. Stored as `oven_roast` r6.

### Ethiopian Inguday Tibs (Abiye Bisrat, Enat Ethiopian Restaurant / Time For Change Kitchen)
**Source**: timeforchangekitchen.com; https://www.timeforchangekitchen.com/ethiopian-inguday-tibs-spicy-sauteed-mushrooms (published 2017-12-13; fetched 2026-12-29) · **Serves** 4 cups
Portobello slices are blanched 2–4 minutes, then folded into caramelised onions with mitmita, jalapeño and pinot noir and finished with korerima. Stored as `saute` r5.

### Grillad portabello (Henrik Mattsson, Receptfavoriter, Sweden)
**Source**: receptfavoriter.se; https://receptfavoriter.se/recept/grillad-portabello (published 2020-08-21; updated 2023-06-15; fetched 2026-12-29) · **Serves** 4
Caps are marinated in ketjap manis, garlic, thyme, vinegar and oil, grilled a few minutes per side, then finished 10 minutes over lower heat with basting. Stored as `grill` r5.

### 酿烤波特菇 Stuffed Portobellos Mushrooms (Oriental Cuisine, Malaysia)
**Source**: orientalcuisine.my; https://www.orientalcuisine.my/recipe/%E9%85%BF%E7%83%A4%E6%B3%A2%E7%89%B9%E8%8F%87stuffed-portobellos-mushrooms (published 2023-12-17; fetched 2026-12-29) · **Serves** not stated (4–6 caps)
Caps are pre-baked 10 minutes at 180 °C, packed with a hazelnut, olive, feta, lemon-thyme and coriander stuffing, and baked 8–10 minutes more. Stored as `oven_bake` r1.

## Research files by cooking method

- [Air Fryer](./portobello_mushrooms-air_fryer.md)
- [Grill](./portobello_mushrooms-grill.md)
- [Oven Bake](./portobello_mushrooms-oven_bake.md)
- [Oven Roast](./portobello_mushrooms-oven_roast.md)
- [Sauté](./portobello_mushrooms-saute.md)

All five declared methods have a leaf file: `air_fryer` (6 records), `grill` (6), `oven_roast` (6), `saute` (6) and the new `oven_bake` (5). `methods:` equals the leaves exactly: `air_fryer`, `grill`, `oven_bake`, `oven_roast`, `saute`. The method sweep on 2026-12-29 added one new method leaf (`oven_bake`, stuffed baked caps) and examined the leads that did **not** become leaves: `deep_fry` (Russian breaded portobello "steaks" and Polish breaded mushrooms are a real lead, but no 4–6-source collection was made in this pass), `oven_broil` (a New York Times broiled portobello card and a Turkish broil card are leads without a leaf), `braise`/`stew` (Ethiopian and Turkish stewed mushroom leads not collected), `smoker`, `poach`, `steam`, `raw`/`carpaccio` and `salt_bake` were not searched separately; `charcoal_grill` stays inside `grill`. No empty leaf was created.

## Open gaps

1. **Group C is closed in two leaves and still missing in three.** `oven_roast` now has a Turkish record (Lezzet, Group C) and `saute` an Ethiopian record (Inguday Tibs, Group C), so both cover all four groups A–D; `grill` covers A, B and D and has no Group C. `air_fryer` (all six HEAD cards American), `grill` and `oven_bake` still have no Group C record. The Turkish and Arabic/Moroccan grill searches returned no qualifying grilled portobello card; the Turkish/Arabic stuffed-bake searches returned *kestane mantarı* cards or cards without quantities. `air_fryer` was already at the 6-record ceiling with six HEAD cards that may not be removed, so no Group A/C/D card could be added without breaching the ceiling.
2. **Groups after this pass:** cut `[A, B, C, D]`; `air_fryer` `[B]`; `grill` `[A, B, D]`; `oven_roast` `[A, B, C, D]`; `saute` `[A, B, C, D]`; `oven_bake` `[A, B, D]`. Total placements: A7 B14 C2 D6 = 29 records.
3. **Numeric internal temperature:** the cut does have 12 numeric cookbook pull-and-serving records from HEAD (`grill` r1–r4 84–90 °C, `oven_roast` r1–r4 84–90 °C, `saute` r1–r4 80–86 °C), and those three leaves now carry `## Temperature consensus` tables with the fetched cards as non-numeric comparators. `air_fryer` and `oven_bake` have zero numeric records. No source fetched on 2026-12-29 prints a probe figure for portobello flesh; the only numeric core figures seen were for meat fillings (165 °F for sausage/chicken, 75 °C for an optional meat version), and none was recorded as a mushroom figure. No probe figure is above the 175 °C ceiling.
4. **Medium settings:** 17 oven/air-fryer settings are above the 175 °C ceiling and are flagged (`air_fryer` r1–r6, `oven_roast` r1–r6, `oven_bake` r1–r5). No consensus claim is made across methods; each consensus table covers only its leaf's numeric records.
5. **New leaf:** `oven_bake` was added with five records (Chinese/Malaysian, British/Italian, American, Swedish, Polish; groups A, B, D). It has no Group C record and no probe temperature. Its byline caveats: `r1` and `r5` are editorial/site bylines; `r3` gives a numeric figure only for an optional meat filling in its FAQ.
6. **Other byline/date caveats:** `oven_roast` r5 (Lezzet) has no personal byline; `oven_roast` r2 prints 200 °C and 400 °F in one step; `saute` r5 is a chef's recipe published by a blog (blanch-and-wine-steep method boundary recorded); `saute` r6 is a mixed steak-and-portobello dish with no personal byline; `grill` r6 gives salt and pepper without quantities. The frozen HEAD cut `## Cut profile` describes the air-fryer method only (kept byte-identical as the user asked), so the leaves carry the method-specific profiles. Panel UI not viewed.

> ✅ **CONFORMS TO RECIPE_COLLECTION_TOR.md** — Verified 2026-12-29. Five leaves and 29 records (18 HEAD + 11 new fetched on 2026-12-29); cut `culinary_groups: [A, B, C, D]`; HEAD frontmatter values, `## Cut profile` and `## Styckesprofil` kept byte-identical; 12 numeric, 17 medium (all flagged), 4 no figure, 3 consensus leaves; new `oven_bake` leaf.
