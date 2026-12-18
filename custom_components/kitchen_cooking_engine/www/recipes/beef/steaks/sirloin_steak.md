<!-- KCE:CUT
type: cut
slug: sirloin_steak
name: Sirloin Steak
name_sv: Ryggbiff
name_da: Bøf af tykstegsfilet
category: beef
meat: cow
cut_type: Steaks
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- air_fryer
- charcoal_grill
- grill
- oven_roast
- pan_fry
- pan_sear
- sous_vide
doneness:
- name: rare
  target_c: 49
  target_f: 120
  min_c: 46
  min_f: 115
  max_c: 52
  max_f: 125
  usda_safe: false
- name: medium_rare
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
  recommended: true
- name: medium
  target_c: 60
  target_f: 140
  min_c: 57
  min_f: 135
  max_c: 63
  max_f: 145
  usda_safe: false
- name: medium_well
  target_c: 66
  target_f: 150
  min_c: 63
  min_f: 145
  max_c: 68
  max_f: 155
  usda_safe: true
- name: well_done
  target_c: 71
  target_f: 160
  min_c: 68
  min_f: 155
  max_c: 77
  max_f: 170
  usda_safe: true
cooking_methods_researched: 0 # Method sweep 2026-12-18 done; smoking, broiling, slow-cooking and rotisserie leads not fetched to four records. Set to '1' only when those leads are researched or closed.
quality_assessed: 2026-04-26
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 3
culinary_groups: []
-->
# Sirloin Steak — Cut Overview

## Cut profile

The sirloin steak is cut from the sirloin primal, which sits between the short loin (where the NY strip originates) and the round. Top sirloin is the most common steak cut from this primal — it is a firm, relatively lean steak with a bold beefy flavour from the greater muscle activity of this region of the carcass. Compared to the NY strip, top sirloin has less marbling and a slightly coarser grain, making it less forgiving of overcooking; compared to the round, it is noticeably more tender. The cap muscle (*picanha* region of the sirloin cap) is sometimes separated and considered a distinct cut; this cut file concerns the main top sirloin steak.

Sirloin steak is cooked seven ways in this tree: air fryer, charcoal grill, grill, oven roast, pan fry, pan sear and sous vide. The lean muscle suits fast dry heat — a hot pan, a hot grill or a hot air-fryer basket — while oven roasting and sous vide give a controlled pull with less grey band, and pan frying adds fat and butter basting. Carryover depends on the method, from about 2–3 °C in a low oven or sous-vide bath to 4–7 °C over a hot pan or charcoal fire. The cut's frontmatter keeps `recommended_doneness: medium_rare` (52–57 °C) and the USDA 63 °C safe floor; several pulls sit below that floor and are recorded as written.

## Styckesprofil

Ryggbiffen är den långa ryggmuskeln (*longissimus dorsi*) som sitter mellan entrecôten och rostbiffen, på utsidan av ryggraden. Det som i amerikansk styckning kallas *sirloin* är den bakre delen av samma muskel, ovanför filén, medan *strip loin* är den främre delen — svensk handel säljer hela stycket som biffrad eller utskuren biff. Jämfört med entrecôten är ryggbiffen fastare och betydligt magrare, med grövre fiber och sparsamt insprängt fett, vilket gör den mindre förlåtande för överkokning men klart mörare än bakdelsköttet. Fibrerna löper snett genom biten, så både stek och skivor ska skäras tvärs över dem. Den magra muskeln klarar både snabb torr värme — panna, grill eller airfryer — och mer kontrollerad ugnsstekning eller sous vide; vid stekning blir den brynta ytan det viktigaste smaktillskottet eftersom det intramuskulära fettet är så sparsamt. Köttet bör inte tillagas förbi medium, och eftervärmen varierar med metoden, från några grader i låg ugn eller sous vide till 4–7 °C över het panna eller kolglöd.

## Research files by cooking method

| Leaf | Records | Numeric | Non-numeric | Culinary groups | Final serving range (numeric sources only) | Status |
|------|---------|---------|-------------|-----------------|--------------------------------------------|--------|
| [Air Fryer](./sirloin_steak-air_fryer.md) | 6 | 6 | 0 | B, C, D | 52–70 °C (126–158 °F) scale; medium-rare pull 52–54 °C; final 55–60 °C where stated | Research applied 2026-12-18; Group A open; partial research |
| [Charcoal Grill](./sirloin_steak-charcoal_grill.md) | 6 | 6 | 0 | A, B, D | 48–60 °C (118–140 °F) pull/target; 54–62 °C served where stated | Research applied 2026-12-18; Group C open; partial research |
| [Grill](./sirloin_steak-grill.md) | 6 | 6 | 0 | B, C, D | 49–62 °C (120–144 °F) pull/target; 54–57 °C served where stated | Research applied 2026-12-18; Group A open; partial research |
| [Oven Roast](./sirloin_steak-oven_roast.md) | 7 | 6 | 1 | A, B, D | 48–70 °C (118–158 °F) pull/target scale; 50–57 °C served where stated | Research applied 2026-12-18; Group C open; partial research |
| [Pan Fry](./sirloin_steak-pan_fry.md) | 6 | 6 | 0 | A, B, D | 50–65 °C (122–149 °F) scale; 53–57 °C served where stated | Research applied 2026-12-18; Group C open; partial research |
| [Pan Sear](./sirloin_steak-pan_sear.md) | 6 | 6 | 0 | A, B, C | 50–60 °C (122–140 °F) pull/target (61–62 °C for risk groups); 53–60 °C (127–140 °F) served where stated; FAQ 50–63 °C scale | Research applied 2026-12-18; Group D open; partial research |
| [Sous Vide](./sirloin_steak-sous_vide.md) | 6 | 6 | 0 | B, D | 54–73 °C (129–163 °F) bath/core scale; 54–57.5 °C in earlier records | Research applied 2026-12-18; Groups A and C open; partial research |
| **Total** | **43** | **42** | **1** | **A, B, C, D** | — | 7 of 7 declared leaves present |

Counts read from the seven leaves as they stand after the 2026-12-18 pass: **43 records** (air_fryer 6, charcoal_grill 6, grill 6, oven_roast 7, pan_fry 6, pan_sear 6, sous_vide 6), **42 numeric sources** and **1 non-numeric comparator**, **4 culinary groups** (A, B, C, D) and **7 leaf files**. The pass added **7 fetched records**, one per leaf, all fetched 2026-12-18: Airfryer Receptbok (Swedish air fryer), Conny Arvidsson / Grilltips (Swedish charcoal grill), Madeleine Landley / Landleys Kök (Swedish grill), USMEF Japan / American Meat Japan (Japanese oven roast), Karolina Sparring / Arla (Swedish pan fry), Halil Şımır / Gezginbirchef (Turkish pan sear) and Frida Jakobsson / Hemmanytt (Swedish sous vide). Earlier records are accepted as written and were not re-fetched in this pass. The Ottolenghi and Tamimi grill record was corrected to Group C (Middle Eastern, Levant); the Argentine Mallmann records in the charcoal and grill leaves stay outside the A–D groups.

## Temperature consensus

The leaves are compared by method without averaging across them.

| Leaf | Numeric sources | Recorded range | Why the method sits where it does |
|------|-----------------|----------------|-----------------------------------|
| Air Fryer | 6 of 6 | 52–70 °C scale; medium-rare pull 52–54 °C; final 55–60 °C where stated | Four records pull at 52–54 °C and serve at 55–57 °C; Samuelsson's berbere record pulls at 54–57 °C and serves at 57–60 °C; the Swedish Airfryer Receptbok record adds a 52/57/63/70 °C scale with 2–3 °C carryover during a 5-minute rest. |
| Charcoal Grill | 6 of 6 | 48–60 °C pull/target; 54–62 °C served where stated | Four records pull at 48–54 °C and serve at 54–57 °C; Maangchi's Korean record pulls at 57–60 °C and serves at 60–62 °C for a glazed wrap dish; the Swedish Grilltips reverse-sear record aims for 48–50 °C before the final sear and prints a 48–62 °C guide. |
| Grill | 6 of 6 | 49–62 °C pull/target; 54–57 °C served where stated | Four records pull at 52–54 °C and serve at 54–57 °C; Mallmann's asado pulls at 49–51 °C and serves at 54–56 °C; the Swedish Landleys Kök record gives a single 62 °C target and no rest time. |
| Oven Roast | 6 of 7 | 48–70 °C pull/target; 50–57 °C served where stated | ATK 48–50 °C pull, Blumenthal 50 °C, Ramsay 50–52 °C, Waters 52 °C and Henderson 52–54 °C; ICA prints a 50–70 °C four-step scale; USMEF Japan states no internal temperature and uses a skewer-to-lip test. |
| Pan Fry | 6 of 6 | 50–65 °C scale; 53–57 °C served where stated | Four records pull at 52–54 °C and serve at 55–57 °C; Child's *saignant* record pulls at 50–52 °C and serves at 53–56 °C; the Swedish Arla record prints a 50/55/60/65 °C scale and rests 5–10 minutes. |
| Pan Sear | 6 of 6 | 50–60 °C (122–140 °F) pull/target (61–62 °C for risk groups); 53–60 °C (127–140 °F) served where stated; FAQ 50–63 °C scale | The five earlier records pull at 50–57 °C and serve at 53–60 °C, with Nobu's teriyaki medium target the warmest; the Turkish Gezginbirchef record adds 53–54 °C medium-rare, 58–60 °C medium and 61–62 °C risk-group pulls, and its FAQ prints a 50–63 °C scale. |
| Sous Vide | 6 of 6 | 54–73 °C bath/core scale; 54–57.5 °C in earlier records | The five earlier records set baths from 54 to 57.5 °C and serve at the bath temperature; the Swedish Hemmanytt record adds a 54/57/63/68/73 °C chart and cooks a 2.5 cm ryggbiff at 57 °C for 1 hour before a 1-minute-per-side sear. |

Across the numeric records the range runs from **48 °C (118 °F)** for a reverse-sear oven pull to **73 °C (163 °F)** for a well-done sous-vide bath; method and doneness goal drive the spread, not disagreement about one target. Rest and carryover figures also differ by method, from 2–3 °C in a low oven or sous-vide bath to 5–7 °C over a hot pan or charcoal fire. The cut's frontmatter keeps `recommended_doneness: medium_rare` (52–57 °C) and USDA's 63 °C safe floor; several pulls sit below that floor and are recorded as written. No figure is averaged.

## Summary

Sirloin steak is cooked seven ways in this tree — air fryer, charcoal grill, grill, oven roast, pan fry, pan sear and sous vide — and the seven leaves hold 43 source records, 42 numeric and 1 non-numeric, across Groups A, B, C and D. The 2026-12-18 pass added seven fetched records, one per leaf: a Swedish Airfryer Receptbok air-fryer record (Group D), a Swedish Grilltips charcoal reverse-sear record (Group D), a Swedish Landleys Kök grill record (Group D), a Japanese USMEF Japan oven-roast record (Group A, non-numeric skewer test), a Swedish Arla pan-fry record (Group D), a Turkish Gezginbirchef pan-sear record (Group C) and a Swedish Hemmanytt sous-vide record (Group D). It added `culinary_groups` to the cut and all seven leaves, filled missing consensus, summaries, search logs, limits and method boundaries, and corrected the Ottolenghi grill record to Group C. Every leaf still has at least one culinary group open. `cooking_methods_researched` stays 0: the sweep found full-recipe smoking, broiling, slow-cooking and rotisserie leads, but none was fetched to the four-record floor.

## Collection status

| Field | Value |
|-------|-------|
| Records | 43 (air_fryer 6, charcoal_grill 6, grill 6, oven_roast 7, pan_fry 6, pan_sear 6, sous_vide 6) |
| Method leaves | 7 (`air_fryer`, `charcoal_grill`, `grill`, `oven_roast`, `pan_fry`, `pan_sear`, `sous_vide`) |
| Culinary groups | A, B, C, D across the leaves; air_fryer B, C, D; charcoal_grill A, B, D; grill B, C, D; oven_roast A, B, D; pan_fry A, B, D; pan_sear A, B, C; sous_vide B, D |
| Numeric sources | 42 |
| Non-numeric comparators | 1 |
| Negative searches | logged in all seven leaves |
| `cooking_methods_researched` | 0 — sweep done 2026-12-18; smoking, broiling, slow-cooking and rotisserie leads not fetched to four records |
| Leaf warning markers | all seven leaves partial: Group A open in air_fryer, grill and sous_vide; Group C open in charcoal_grill, oven_roast, pan_fry and sous_vide; Group D open in pan_sear |
| Reviewer sign-off | signed off 2026-12-18 (0 items) |

## Names for this cut in other languages — reference index

Only names attested in sources fetched in this pass or the cut frontmatter.

| Group | Language / region | Name | What the source says it is | Status |
|-------|-------------------|------|----------------------------|--------|
| A | Japanese (Japan) | サーロイン | "アメリカン・ビーフ(牛肉) サーロイン(かたまり) 1kg" — beef sirloin block (USMEF Japan / American Meat Japan, fetched 2026-12-18) | this cut |
| C | Turkish (Turkey) | kontrfile | "4 dilim kontrfile her biri yaklaşık 200 g, 2-2,5 cm kalınlığında"; "Kontrfile, sığırın bel bölgesinden, bonfilenin hemen üstündeki sırt kasından çıkan, az yağlı ama yumuşak bir et parçasıdır"; "İngilizcede striploin ya da New York strip diye geçer" — boneless sirloin strip steak (Gezginbirchef, fetched 2026-12-18) | this cut |
| D | Swedish (Sweden) | ryggbiff | Cut frontmatter name_sv Ryggbiff; fetched Swedish pages (Airfryer Receptbok, Grilltips, Landleys Kök, Arla, Hemmanytt) all use ryggbiff | this cut |
| D | Danish (Denmark) | Bøf af tykstegsfilet | Cut frontmatter name_da; no Danish source fetched in this pass | this cut |

**Evidence (prose)** — pages fetched 2026-12-18:

- **USMEF Japan / American Meat Japan** — 米国食肉輸出連合会, "アメリカン・ビーフ サーロインのオーブンロースト", https://www.americanmeat.jp/csm/recipe/bepo/041/001.html (undated): ingredient "アメリカン・ビーフ(牛肉) サーロイン(かたまり) 1kg".
- **Gezginbirchef** — Halil Şımır, "Kontrfile Tarifi: Yumuşacık Tavada Pişirme", https://gezginbirchef.com/tavada-kontrfile-tarifi (published 2023-10-15; updated 2026-08-02): ingredient "4 dilim kontrfile her biri yaklaşık 200 g, 2-2,5 cm kalınlığında"; definition "Kontrfile, sığırın bel bölgesinden, bonfilenin hemen üstündeki sırt kasından çıkan, az yağlı ama yumuşak bir et parçasıdır"; note "İngilizcede striploin ya da New York strip diye geçer".
- **Swedish pages** — Airfryer Receptbok ("Oxbiff i airfryer", ingredient "2 oxbiffar av ryggbiff"); Grilltips ("Kolgrillad ryggbiff", ingredient "600 g Ryggbiff"); Landleys Kök ("Grillad ryggbiff", ingredient "4 skivor ryggbiff"); Arla ("Stekt ryggbiff", ingredient "Ryggbiff, a 150 g"); Hemmanytt ("Hel ryggbiff sous vide", ingredient "1 st hel ryggbiff").
- **Cut frontmatter** — `name_da: Bøf af tykstegsfilet`; no Danish source was fetched in this pass.

## Method survey (2026-12-18)

The 2026-12-18 pass started with seven declared methods (`air_fryer`, `charcoal_grill`, `grill`, `oven_roast`, `pan_fry`, `pan_sear`, `sous_vide`), all with leaves. The sweep searched for other common sirloin-steak methods. **Smoking** produced full-recipe leads (smoking-meat.com, Sip Bite Go, Simply Meat Smoking, Rad Foodie, The Online Grill, A Grill for All Seasons, Cuisine at Home); **broiling** produced leads (Simply Recipes, Taste of Recipe); **slow cooking** produced a Taste of Home lead; and **rotisserie** produced leads (DadCooksDinner ×2, Great Tastes of Manitoba, HowToBBQRight, Meal Plan Addict, Theresa Reviews). None was fetched to the four-record floor in this pass, so no new method was registered and `cooking_methods_researched` stays 0. The leads are recorded here and in the oven leaf. The pass also searched Swedish, Turkish, Japanese and English sources for missing culinary groups in each leaf and added one fetched record per leaf.

## Open gaps

What is open, and where the next pass would gain most:

1. **Every leaf still has at least one culinary group open.** Group A is open in air fryer, grill and sous vide; Group C is open in charcoal grill, oven roast, pan fry and sous vide; Group D is open in pan sear. Group C appears in the air fryer, grill and pan-sear leaves, and no leaf holds all four groups.
2. **Method-sweep leads are unverified.** Smoking, broiling, slow-cooking and rotisserie pages were seen with full recipes but not fetched to four records. `cooking_methods_researched` stays 0 until those leads are researched or closed.
3. **Earlier records are book citations without URLs.** They were accepted as written and were not re-fetched in this pass.
4. **Some fetched records state a gap.** USMEF Japan (oven roast) gives no internal temperature and uses a skewer-to-lip test; Landleys Kök (grill) gives no rest time or serving figure; Hemmanytt (sous vide) states no post-sear rest.
