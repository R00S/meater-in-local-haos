<!-- KCE:CUT
type: cut
slug: meatloaf
name: Meatloaf
name_sv: Köttfärslimpa
name_da: Farsbrød
category: beef
meat: cow
cut_type: Ground
usda_safe_c: 71
usda_safe_f: 160
recommended_doneness: done
methods:
- air_fryer
- oven_roast
- slow_cooker
- smoker
- steam
doneness:
- name: done
  target_c: 71
  target_f: 160
  min_c: 71
  min_f: 160
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 10
rest_time_max: 15
carryover_temp_c: 5
culinary_groups: [A, B, C, D]
-->
# Meatloaf — Cut Overview

## Cut profile

Meatloaf is a free-formed loaf of seasoned, bound ground meat (typically beef alone or a beef-pork-veal blend) baked in a moderate oven until cooked through. Structurally it is a colloid of ground muscle held by a panade (bread or breadcrumbs soaked in milk or stock) and bound with egg; the panade is critical because it absorbs and re-releases moisture during the bake, preventing the dry, dense loaf that pure meat-plus-egg produces. Oven temperatures of 175–190 °C give enough time for the centre to reach safe temperature without over-rendering the surface. Carryover is significant — 5–8 °C in a typical 1 kg loaf — because the loaf shape stores heat well; a 5–10 minute rest is mandatory both for carryover and for the proteins to re-absorb expressed liquid.

## Styckesprofil

Köttfärslimpa är en klassiker i svensk husmanskost, serverad med brunsås, kokt potatis, gröna ärtor och lingonsylt. Limpan binds av ströbröd som svällts i mjölk och ett ägg — motsvarigheten till den panade som används internationellt — och bindningen är avgörande: den håller kvar vätska under gräddningen och ger en saftig limpa i stället för en torr och kompakt. Färsen har ingen kollagenstruktur att bryta ner, så målet är att få igenom värmen till 70 °C enligt Livsmedelsverket utan att ytan torkar ut; en medelvarm ugn i 45–60 minuter är den vanliga svenska modellen. Eftervärmningen är betydande, 5–8 °C i en limpa på omkring ett kilo, och limpan behöver vila 5–10 minuter innan den skärs så att köttsaften hinner sugas tillbaka.


## Swedish safety temperature — Livsmedelsverket

Livsmedelsverket: "För att vara genomstekt ska köttfärs ha nått 70 graders
innertemperatur" — the colour of the meat is not a safe guide
([köttfärs](https://www.livsmedelsverket.se/matvanor-halsa--miljo/matsvinn/svinnkoll/kottfars)).
The frontmatter keeps USDA's 71 °C because the temperature model is built on it;
the Swedish `## Styckesprofil` states the Swedish 70 °C, as a Swedish cook will
follow Livsmedelsverket rather than USDA.

## Research files by cooking method

| Leaf | Records | Numeric | Non-numeric | Culinary groups | Final serving range (numeric sources only) | Status |
|------|---------|---------|-------------|-----------------|--------------------------------------------|--------|
| [Air Fryer](./meatloaf-air_fryer.md) | 7 | 7 | 0 | A, B | 71–74 °C (160–165 °F) | Research applied 2026-12-17; Group A added (Pitre kheema meatloaf); Group C and D open; Conforms to ToR (2026-12-17) |
| [Oven Roast](./meatloaf-oven_roast.md) | 7 | 6 | 1 | A, B, C, D | 71–77 °C (160–170 °F) | Research applied 2026-12-17; Group A (Filipino embutido) and Group C (Turkish dalyan köfte, non-numeric) added; 2027-01-02 added ICA Swedish numeric record (Group D); records 1–4 are book citations not re-verified; Conforms to ToR (2027-01-02) |
| [Slow Cooker](./meatloaf-slow_cooker.md) | 6 | 5 | 1 | A, B | 68–77 °C (155–170 °F) | Research applied 2026-12-17; Group A added (Lulu Cooks and Tells embutido, non-numeric, personal blog); 155 °F pulls stated, not averaged; Group C and D open; Conforms to ToR (2026-12-17) |
| [Smoker](./meatloaf-smoker.md) | 5 | 5 | 0 | B | 71–74 °C (160–165 °F) | Research applied 2026-12-17; Group A/C searched in English, Turkish, Indonesian, Afrikaans and Persian and not found; 2027-01-02 in-language searches also negative; Groups A, C and D open; Conforms to ToR (2027-01-02) |
| [Steam](./meatloaf-steam.md) | 5 | 4 | 1 | A | 71 °C (160 °F) | Research applied 2027-01-02; Group A only (Filipino, Chinese, Vietnamese, Indonesian); Groups B, C and D open; Conforms to ToR (2027-01-02) |
| **Total** | **30** | **27** | **3** | **A, B, C, D** | — | 5 of 5 declared leaves present |

Counts read from the five leaves as they stand after the 2027-01-02 pass: **30 records**, **27 numeric sources**, **3 non-numeric comparators**, **4 culinary groups** (A, B, C, D) and **5 leaf files**. Record-level source URLs: **26** (air fryer 7, oven roast 3, slow cooker 6, smoker 5, steam 5); the four earlier oven-roast records are book citations without URLs, and their edition details stay in the leaf. Every method declared in `methods:` has a leaf; the steam lead is now closed with a leaf — see `## Open gaps`.

## Temperature consensus

The four leaves do not share one range, and no figure is averaged here. Each leaf's range rests on its own numeric sources only:

| Leaf | Numeric sources | Final serving range | Why the method sits where it does |
|------|-----------------|---------------------|-----------------------------------|
| Air Fryer | 7 of 7 | 71–74 °C (160–165 °F) | A fan-driven basket cooks a flat or pan loaf quickly; six American pages serve at 160–165 °F and the Indian kheema loaf stops at 160 °F / 71 °C, with no measured carryover. |
| Oven Roast | 6 of 7 | 71–77 °C (160–170 °F) | Dry oven air sets a free or pan loaf in 25–80 min; the four book records pull 68–72 °C and serve 71–77 °C, the Filipino water-bath embutido pulls at 71 °C, the ICA Swedish loaves pull at 72 °C, and the Turkish dalyan köfte states no internal temperature. |
| Slow Cooker | 5 of 6 | 68–77 °C (155–170 °F) | A sealed wet pot holds the loaf for hours; five American records span 155–170 °F (the 155 °F pulls are flagged, not averaged), and the Filipino embutido record states no internal temperature. |
| Smoker | 5 of 5 | 71–74 °C (160–165 °F) | Low indirect smoke at 105–135 °C gives the loaf hours of smoke exposure; five American barbecue pages pull 160–165 °F, and no Group A or C smoker record was found. |
| Steam | 4 of 5 | 71 °C (160 °F) | A foil roll or shallow dish in moist heat sets the loaf gently; the Filipino, Chinese and Vietnamese pages all pull at 160 °F / 71 °C, and the Indonesian rolade states no internal temperature. |

Across the 27 numeric sources the observed range is **68–77 °C (155–170 °F)**. The low end is the 155 °F (68 °C) pull in the slow-cooker leaf (Gavin 155–160 °F and America's Test Kitchen 155 °F, finished under a broiler), below the USDA 71 °C floor; the other records sit at 71–77 °C (160–170 °F). The cut's frontmatter keeps `done` at 71 °C / 160 °F (USDA) and the Swedish `## Styckesprofil` states Livsmedelsverket's 70 °C for mince; the leaf evidence does not contradict that floor except in those flagged slow-cooker pulls.

## Summary

Meatloaf is cooked five ways in this tree — air fryer, oven roast, slow cooker, smoker and steam — and the five leaves hold 30 source records from all four culinary groups, 27 of them numeric. Oven roast is the deepest in traditions (American, Swedish, British, Filipino and Turkish) and the only leaf with Group C; air fryer and slow cooker each hold one Group A record, the smoker leaf remains American barbecue only after fresh in-language searches, and the new steam leaf holds five Group A records from four traditions (Filipino, Chinese, Vietnamese and Indonesian). The 2026-12-17 pass added four fetched records; the 2027-01-02 pass closed the steam lead with five fetched steam records and added one fetched ICA Swedish numeric oven record, verified the cut's names in other languages, and left the smoking gap, the remaining method leads and the three non-numeric records recorded rather than filled. `cooking_methods_researched` stays 0 because the method sweep still has open leads.

## Collection status

| Field | Value |
|-------|-------|
| Records | 30 (air_fryer 7, oven_roast 7, slow_cooker 6, smoker 5, steam 5) |
| Method leaves | 5 (`air_fryer`, `oven_roast`, `slow_cooker`, `smoker`, `steam`) |
| Culinary groups | A, B, C, D across the leaves; air_fryer A, B; oven_roast A, B, C, D; slow_cooker A, B; smoker B; steam A |
| Numeric sources | 27 (air_fryer 7, oven_roast 6, slow_cooker 5, smoker 5, steam 4) |
| Non-numeric comparators | 3 (oven_roast 1, slow_cooker 1, steam 1) |
| Negative searches | logged in all five leaves |
| `cooking_methods_researched` | 0 — five declared leaves present; steam lead closed; sous_vide, pressure_cooker, grill and braise searched and below the four-tradition gate |
| Leaf warning markers | none — every leaf clears the 3-numeric-source gate; three records state no internal temperature and are kept as comparators |
| Reviewer sign-off | Round 1 by a fresh Reviewer chat, 2027-01-02 — WITHHELD with 2 small mechanical items (`research/2027-01-02-meatloaf-cut-review.md`); round 2 by a separate fresh Reviewer chat, 2027-01-02 — PASS, 0 items, both round 1 items closed (`research/2027-01-02-meatloaf-cut-review-2.md`) |

## Names for this cut in other languages — reference index

Only names attested in sources fetched in this pass or in the cut frontmatter.

| Group | Language / region | Name | What the source says it is | Status |
|-------|-------------------|------|----------------------------|--------|
| A | Filipino (Philippines) | embutido | "Embutido is a Filipino-style meatloaf made with ground pork, chicken or beef, shredded carrots, crushed pineapple or sweet pickle relish, and raisins." (Kawaling Pinoy, fetched 2026-12-17) | this cut |
| B | German (Germany) | Hackbraten | "in der Form eines länglichen Brotlaibs gebratenes Hackfleisch; falscher Hase" — meatloaf baked in the shape of an elongated loaf (Duden, fetched 2026-12-17) | this cut |
| B | German (Germany) | falscher Hase | Listed by Duden as the synonym of Hackbraten (Duden, fetched 2026-12-17) | this cut |
| B | Italian (Italy) | polpettone | "In Italy, meatloaf is called polpettone and can be filled with eggs, ham and cheese, and other ingredients." (Wikipedia, Meatloaf, fetched 2026-12-17) | this cut |
| B | Greek (Greece) | rolo (ρολό) | "In Greece, meatloaf is called rolo (ρολό) and is usually filled with hard-boiled eggs, although several other variations exist." (Wikipedia, Meatloaf, fetched 2026-12-17) | this cut |
| C | Turkish (Turkey) | dalyan köfte | "Dalyan Köfte – Meatloaf with boiled eggs, peas and carrots"; "It is in the shape of a substantial meatloaf with boiled eggs in it, garnished with peas and carrots in tomato sauce." (Ozlem's Turkish Table, fetched 2026-12-17) | this cut |
| D | Swedish (Sweden) | köttfärslimpa | "Swedish meatloaf is called köttfärslimpa 'minced meat-loaf' and is usually made from a mixture of ground pork and beef." (Wikipedia, Meatloaf, fetched 2026-12-17) | this cut |
| D | Danish (Denmark) | farsbrød | "Danish meatloaf is called forloren hare 'mock hare' or farsbrød 'ground-meat bread', and is usually made from a mixture of ground pork and beef..." (Wikipedia, Meatloaf, fetched 2026-12-17) | this cut |
| D | Danish (Denmark) | forloren hare | Same Wikipedia sentence: Danish meatloaf called forloren hare 'mock hare' (Wikipedia, Meatloaf, fetched 2026-12-17) | this cut |
| D | Finnish (Finland) | lihamureke | "Finnish meatloaf is called lihamureke, and is only seasoned with salt and pepper." (Wikipedia, Meatloaf, fetched 2026-12-17) | this cut |
| A | Chinese (China) | 蒸肉餅 | "Chinese meatloaf '蒸肉餅' is one of the classic homestyle dishes you don't often hear about." (A Dash of Soy, fetched 2027-01-02) | this cut |
| A | Vietnamese (Vietnam) | Chả Trứng Hấp | "Chả trứng hấp is, like chả lụa, a steamed meatloaf." (Diversivore, fetched 2027-01-02) | this cut |
| A | Indonesian (Indonesia) | rolade daging sapi | "Rolade adalah suatu masakan olahan daging sapi yang dibentuk menjadi gulungan memanjang dan dikukus" — a beef roll shaped long and steamed (ResepKoki, fetched 2027-01-02) | this cut |

**Evidence (prose)** — all pages fetched 2026-12-17 unless noted:

- **Kawaling Pinoy** — Lalaine Manalo, "Pork Embutido (Filipino-style Meatloaf)", https://www.kawalingpinoy.com/pork-embutido: "Embutido is a Filipino-style meatloaf made with ground pork, chicken or beef, shredded carrots, crushed pineapple or sweet pickle relish, and raisins."
- **Duden** — https://www.duden.de/rechtschreibung/Hackbraten, Bedeutung: "in der Form eines länglichen Brotlaibs gebratenes Hackfleisch; falscher Hase".
- **Wikipedia, Meatloaf** — https://en.wikipedia.org/wiki/Meatloaf: the Danish, Finnish, German, Greek, Italian and Swedish name sentences quoted in the table above.
- **Ozlem's Turkish Table** — Ozlem Warren, "Dalyan Köfte – Meatloaf with boiled eggs, peas and carrots", https://ozlemsturkishtable.com/2023/04/dalyan-kofte-meatloaf-with-boiled-eggs-peas-and-carrots: "It is in the shape of a substantial meatloaf with boiled eggs in it, garnished with peas and carrots in tomato sauce."
- **A Dash of Soy** — Christine Gong, "Chinese Meatloaf (Steamed Pork Patty) | 蒸肉餅", https://adashofsoy.com/blog-1/2021/06/10/chinese-meatloaf (fetched 2027-01-02): the Chinese name 蒸肉餅 quoted in the table above.
- **Diversivore** — Sean, "Vietnamese Egg Meatloaf (Chả Trứng Hấp)", https://www.diversivore.com/vietnamese-egg-meatloaf (fetched 2027-01-02): "Chả trứng hấp is, like chả lụa, a steamed meatloaf."
- **ResepKoki** — Atsarina Luthfiyyah, "Resep Rolade Daging Sapi", https://resepkoki.id/resep/resep-rolade-daging-sapi (fetched 2027-01-02): "Rolade adalah suatu masakan olahan daging sapi yang dibentuk menjadi gulungan memanjang dan dikukus..."

## Method survey (2026-12-13; updated 2026-12-17)

A fetched survey of what is actually done with a meatloaf found five methods worth a leaf: the oven it is baked in, the slow cooker, the smoker, the air fryer and steam. The 2026-12-17 pass added four fetched records and changed the coverage: the leaves now hold American, Swedish, British, Filipino, Turkish and Indian traditions, with Group A in air fryer, oven roast and slow cooker and Group C in oven roast; the smoker leaf remains Group B only.

The 2027-01-02 pass closed the **steam lead**: the four earlier passes had already seen Filipino embutido steamed, and this pass fetched five full steam recipes across four traditions — Filipino (Panlasang Pinoy and Saveur embutido, both 160 °F), Chinese (A Dash of Soy 蒸肉餅, 160 °F / 71 °C), Vietnamese (Diversivore Chả Trứng Hấp, 71 °C / 160 °F) and Indonesian (ResepKoki rolade daging sapi, 30-minute steam, no internal temperature) — and wrote `meatloaf-steam.md`. `steam` is now registered in `methods:`. The same pass searched the remaining method leads — sous_vide, pressure_cooker, grill and braise/boil — and each returned only Group B American sources, fewer than four distinct-tradition qualifying recipes, so no leaf was written for them and they stay recorded as leads. Because those leads remain open, `cooking_methods_researched` stays 0; all five declared methods have leaves.

## Open gaps

What is open, and where the next pass would gain most:

1. **Smoker leaf has no Group A or C record.** Five American barbecue records, and a fresh search in English, Turkish, Indonesian, Afrikaans and Persian found no qualifying Group A or C smoked bound minced-meat loaf. This is a searched negative, not a proven wall; the leaf's search log records the terms.
2. **Group C is represented by one non-numeric Turkish record in oven_roast only.** Dalyan köfte (Ozlem Warren) states no internal temperature; the other four leaves have no Group C record. Group D sits in oven_roast only (the Tina Nordström book citation and the 2027-01-02 ICA Swedish numeric record); air_fryer, slow_cooker, smoker and steam have no Group D record.
3. **Three non-numeric records sit in the corpus.** The slow-cooker Filipino embutido (Lulu Cooks and Tells, a personal blog, no internal temperature), the Turkish dalyan köfte (oven_roast, no internal temperature) and the Indonesian rolade daging sapi (steam, no internal temperature) are kept as full records under the numeric/non-numeric rule; the numeric ranges of those leaves rest on their numeric records only. The personal-blog source is a weaker authority than a cookbook or magazine and should be re-checked if a stronger Group A slow-cooker source appears.
4. **The 155 °F pulls in the slow-cooker leaf sit below the USDA floor.** Gavin (155–160 °F) and America's Test Kitchen (155 °F, broiled afterwards) are recorded as written and not averaged; a cook who does not broil should not take 155 °F.
5. **Only the air-fryer leaf states minutes per pound, and it still has no thickness probe figure.** Tasty Oven gives 25–27 minutes for 1 lb and 40–47 minutes for 2 lb; no page says how the pull moves when the loaf is 1 inch thick instead of 3.
6. **Steam is now a leaf; the sweep still has open leads.** The 2027-01-02 pass wrote `meatloaf-steam.md` from five fetched sources (Filipino, Chinese, Vietnamese, Indonesian, four numeric at 71 °C / 160 °F); all are Group A, so Groups B, C and D stay open for steam. Sous-vide, pressure-cooker, grill and braise leads were searched and each found fewer than four distinct-tradition qualifying recipes, so no leaf was written; `cooking_methods_researched` stays 0 while those leads remain open. Records 1–4 in oven_roast are book citations without URLs and were not re-verified in this pass.
