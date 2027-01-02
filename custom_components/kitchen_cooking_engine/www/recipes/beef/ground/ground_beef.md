<!-- KCE:CUT
type: cut
slug: ground_beef
name: Ground Beef
name_sv: Nötfärs
name_da: Hakket oksekød
category: beef
meat: cow
cut_type: Ground
usda_safe_c: 71
usda_safe_f: 160
recommended_doneness: well_done
methods:
- air_fryer
- braise
- grill
- oven_bake
- pan_fry
- smoker
doneness:
- name: well_done
  target_c: 71
  target_f: 160
  min_c: 68
  min_f: 155
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 2
rest_time_max: 5
carryover_temp_c: 2
culinary_groups: [A, B, C, D]
-->
# Ground Beef — Cut Overview

## Cut profile

Ground beef (minced beef) is made by grinding beef, most commonly from the chuck primal or a blend of trimmings. The fat-to-lean ratio is the primary quality variable: 80/20 is standard for most preparations; 85/15 is leaner; 70/30 is richer and juicier. Because grinding ruptures muscle cells and distributes surface bacteria throughout the mass, the USDA and equivalent international food-safety authorities require a minimum internal temperature of 71°C (160°F) — there is no medium-rare option for ground beef the way there is for whole steaks. Carryover is minimal (1–2°C) given the fine grind and rapid heat transfer.

## Styckesprofil

Nötfärs är i svensk butik en egen styckdetalj och märks efter fetthalt — vanligast 5, 12, 15 eller 20 % fett. Den mals av sådant som inte blir stek eller biff, i praktiken framdelskött som bog, bringa, lägg och nacke, och svensk färs omfattas dessutom av kravet att förhållandet mellan kollagen och köttprotein ska ligga under 15 %, vilket begränsar hur mycket senor och puts som får följa med i malen. Fetthalten styr användningen: 12 % är standarden för köttfärssås, köttbullar och tacos, 15–20 % ger saftigare burgare medan 5 % kräver att man tillsätter fett i pannan. Eftersom malningen fördelar bakterierna från köttets yta genom hela massan måste nötfärs vara genomstekt, till 70 °C i kärnan enligt Livsmedelsverket — till skillnad från en hel biff, som kan serveras rosa. Eftervärmningen är liten, 1–2 °C, eftersom den fint malda massan snabbt tar upp och avger värme.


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
| [Air Fryer](./ground_beef-air_fryer.md) | 5 | 4 | 1 | A, B, C, D | 71 °C (160 °F) | Research applied 2026-12-17; every numeric record stops on the USDA floor; appliance air setting 175–200 °C; Group C record non-numeric; Conforms to ToR (2026-12-17) |
| [Braise](./ground_beef-braise.md) | 6 | 5 | 1 | A, B, C, D | 71–92 °C (160–198 °F) | Research applied 2026-12-17; one meat-probe record (Canada Beef 71 °C), four sauce-simmer records, one non-numeric Group C record; Conforms to ToR (2026-12-17) |
| [Grill](./ground_beef-grill.md) | 6 | 4 | 2 | A, B, C, D | 71–74 °C (160–165 °F) | Research applied 2026-12-17; Group D added (Swedish ICA 72 °C numeric; Caucasian Gastronom.ru lyulya-kebab non-numeric); analysis sections, comparator block, search log and marker added; Conforms to ToR (2026-12-17) |
| [Oven Bake](./ground_beef-oven_bake.md) | 5 | 3 | 2 | A, B, C, D | 70–71 °C (158–160 °F) | Research applied 2026-12-17; Group A added 2027-01-02 (Qashang, Chili to Choc, Pakistani oven-baked seekh kebab, non-numeric); Conforms to ToR (2027-01-02) |
| [Pan Fry](./ground_beef-pan_fry.md) | 7 | 5 | 2 | A, B, C, D | 71–75 °C (160–167 °F) | Research applied 2026-12-17; Group C numeric added 2027-01-02 (Hami Sharafi Persian kotlet, 75 °C / 165 °F as printed); Turkish and Arabic/Levantine Group C records non-numeric; no recipe states a pan surface temperature; non-recipe heat guidance rejected and not stored; Conforms to ToR (2027-01-02) |
| [Smoker](./ground_beef-smoker.md) | 6 | 5 | 1 | A, B, D | 65–75 °C (149–167 °F) | Research applied 2026-12-17; Group A added 2027-01-02 (吉川愛歩, Sotorecipe Japanese smoked hamburg, non-numeric); four numeric records 71–75 °C inside the well_done band, Hank's True BBQ (65 °C) below both Livsmedelsverket 70 °C and USDA 71 °C, flagged and not adopted; no Group C; Conforms to ToR (2027-01-02) |
| **Total** | **35** | **26** | **9** | **A, B, C, D** | — | 6 of 6 declared leaves present |

Counts read from the six leaves as they stand after the 2027-01-02 pass: **35 records**, **26 numeric sources**, **9 non-numeric comparators**, **4 culinary groups** (A, B, C, D) and **6 leaf files**. Every method declared in `methods:` has a leaf. Record-level source URLs are in the leaves' own records and search logs.

## Temperature consensus

The six leaves do not share one range, and no figure is averaged here. Each leaf's range rests on its own numeric sources only:

| Leaf | Numeric sources | Final serving range | Why the method sits where it does |
|------|-----------------|---------------------|-----------------------------------|
| Braise | 5 of 6 | 71–92 °C (160–198 °F) | Four records report a sauce at the simmer (86–92 °C), not the meat; only Canada Beef probes the meat, at 71 °C. The Ethiopian Group C record is non-numeric. |
| Grill | 4 of 6 | 71–74 °C (160–165 °F) | Shaped ground beef on skewers and patties; the four numeric sources give 71–74 °C, and the Pakistani and Caucasian records state no internal temperature. |
| Pan Fry | 5 of 7 | 71–75 °C (160–167 °F) | Continuous contact with hot metal; the four numeric book records and the Persian kotlet (75 °C as printed) sit in a four-degree band at 71–75 °C; the Turkish and Arabic/Levantine Group C records are non-numeric. |
| Oven Bake | 3 of 5 | 70–71 °C (158–160 °F) | Dry oven air gives no liquid to overshoot in; the US test kitchen gives 160 °F and the German and Swedish pages give 70 °C; the Arabic tray and Pakistani seekh kebab are non-numeric. |
| Air Fryer | 4 of 5 | 71 °C (160 °F) | Fan-driven hot air; every numeric record stops on the USDA floor at 160 °F / 71 °C while the appliance setting runs 175–200 °C. The Turkish köfte is non-numeric. |
| Smoker | 5 of 6 | 65–75 °C (149–167 °F) | Low pit heat (107–145 °C) forms a bark and a pink smoke ring; four numeric records sit 71–75 °C on or above the floor, the Swedish record at 65 °C sits below both Livsmedelsverket and USDA and is flagged, not adopted, and the Japanese record is non-numeric. |

Across the 26 numeric sources the observed range is **65–92 °C (149–198 °F)**, but neither end is a normal meat target: the 86–92 °C end is a sauce-simmer temperature, not a meat end point, and the 65 °C end is one Swedish smoker record below the safety floor. The meat-probing figures in the corpus run **65–75 °C**, with the lowest conforming meat end point in five of the six leaves at 70–71 °C; the pan-fry and smoker records reach 75 °C, and no leaf averages its spread. The cut's frontmatter keeps `well_done` at 71 °C / 160 °F (USDA) and the Swedish `## Styckesprofil` states Livsmedelsverket's 70 °C for mince; the leaf evidence does not contradict that floor and does not supply a higher meat target.

## Summary

Ground beef is cooked six ways in this tree — air fryer, braise, grill, oven bake, pan fry and smoker — and the six leaves hold 35 source records from all four culinary groups, 26 of them numeric.
Braise turns the mince into a sauce and mostly measures the sauce; only one record probes the meat and it lands on the 71 °C floor. Grill shapes the mince into kebabs and patties and logs 71–74 °C; pan fry browns it in a hot pan and logs 71–75 °C; oven bake sets a shaped mass in dry air and logs 70–71 °C; air fryer browns shaped pieces in a fan-driven basket and stops on 71 °C in every numeric record.
The smoker leaf adds five numeric records from 65 to 75 °C, with its Swedish 65 °C record flagged as below both safety floors.
The 2027-01-02 pass added three fetched records (Pakistani oven-baked seekh kebab, Persian pan-fried kotlet, Japanese smoked hamburg) and searched the five method leads; no lead yet has qualifying sources from enough distinct traditions for a leaf, so `cooking_methods_researched` stays 0.

## Collection status

| Field | Value |
|-------|-------|
| Records | 35 (air_fryer 5, braise 6, grill 6, oven_bake 5, pan_fry 7, smoker 6) |
| Method leaves | 6 (`air_fryer`, `braise`, `grill`, `oven_bake`, `pan_fry`, `smoker`) |
| Culinary groups | A, B, C, D across the leaves; air_fryer A, B, C, D; braise A, B, C, D; grill A, B, C, D; oven_bake A, B, C, D; pan_fry A, B, C, D; smoker A, B, D |
| Numeric sources | 26 (air_fryer 4, braise 5, grill 4, oven_bake 3, pan_fry 5, smoker 5) |
| Non-numeric comparators | 9 (air_fryer 1, braise 1, grill 2, oven_bake 2, pan_fry 2, smoker 1) |
| Negative searches | logged in all six leaves |
| `cooking_methods_researched` | 0 — leads for broil, sous_vide, pressure_cooker, deep_fry and steam searched 2027-01-02; no leaf written yet (each has fewer than 4 distinct-tradition qualifying recipes) |
| Leaf warning marker | none — every leaf clears the 3-numeric-source gate |
| Reviewer sign-off | 2027-01-02 (round 3, 0 items) |

## Names for this cut in other languages — reference index

Partial. Only names attested in the sources and searches gathered so far; the rest of the index is an open gap.

| Language | Name | Attested in |
|----------|------|-------------|
| English | ground beef, minced beef | frontmatter; all English-language sources |
| Swedish | nötfärs, köttfärs, blandfärs, högrevsfärs | frontmatter; Swedish sources; ICA (grill); Koktips (oven bake) |
| Danish | hakket oksekød | frontmatter |
| Turkish | kıyma, köfte | Refika Birgül; Lezzet (air fryer); Task 2 searches |
| Arabic | لحم مفروم, كفتة | Layalina; Sayidaty Kitchen (oven bake) |
| Amharic | ምንቸት አብሽ (minchet abish) | HabeshaSphere |
| Chinese (Cantonese) | 免治牛肉, 蒸牛肉餅 | Task 1 method-sweep leads |
| German | Hackfleisch, Hackbraten, Frikadellen | Familienkost (oven bake); Grillfürst (smoker) |
| French | steak haché | marcwiner.com (air fryer) |
| Russian | фарш, люля-кебаб | Gastronom.ru (grill) |
| Japanese | 牛ひき肉 (gyu hikiniku) | 吉川愛歩, Sotorecipe (smoker) |

## Open gaps

What is open, and where the next pass would gain most:

1. **Oven bake leaf now has a non-numeric Group A record.** The Pakistani oven-baked seekh kebab (Qashang, Chili to Choc) was added on 2027-01-02 but states no internal temperature; the Arabic Group C tray is also non-numeric, so the 70–71 °C range still rests on three Western sources; no Italian, Greek, Japanese, Chinese, African or Persian oven-bake record yet; the German and Swedish records use blended or optionally blended mince and both state Celsius only; the ATK record browns in a skillet before the oven stage.
2. **Air fryer leaf has one non-numeric Group C record and no pull above the floor.** The Turkish Akçaabat köfte is non-numeric; Group A rests on the single Indian record; no African, Caribbean or Persian air-fryer record; every numeric record stops at 160 °F / 71 °C; Kemperyd's "160°F (70°C)" and Pitre's 15-vs-18-minute cook time are contradictions inside the sources; Winer's page was read in Japanese; the /ja/ page bylines 18 September 2026 while its metadata gives `publishDate: 2026-08-25`, and the French/English original was not fetched, so its URL and date remain unconfirmed; Spend With Pennies' page carries metadata `publishDate: 2025-01-29` with a byline date of 15 April 2026.
3. **Smoker leaf has a non-numeric Group A record but no Group C record, and one record below the safety floor.** 吉川愛歩's Japanese smoked hamburg (Sotorecipe) was added on 2027-01-02 but states no internal temperature or pit figure, and Group C still has none; dum ka keema (pot-coal smoke-finishing) is a lead for a separate smoke-finish method, not a smoker record; Hank's True BBQ (Swedish) pulls at 65 °C, below Livsmedelsverket's 70 °C and USDA's 71 °C, kept as a flagged record and not adopted; two records use mixed beef-and-pork mince and two carry publication bylines; The Que Club's printed "75 °C (165 °F)" is internally inconsistent; America's Test Kitchen "Smoked Burgers" was not readable in full; no pit temperature is stated in both °F and °C.
4. **Grill leaf has two Group D records, one numeric burger and one non-numeric Caucasian skewer.** No Group D record probes a skewer-shaped kebab; no Baltic, Ukrainian, Polish or Finnish record was accepted; no African, Caribbean or Persian grilled record; the ICA and Gastronom.ru records give salt and pepper without quantities; Gastronom.ru's lyulya-kebab group assignment rests on the protocol's "Caucasus region / Russia" entry (doubt recorded); A Cedar Spoon's oven and air-fryer lines remain cross-method notes in the grill record.
5. **Braise leaf still measures the sauce in four of five numeric records.** Canada Beef (record 5) probes the meat at 71 °C; records 1–4 state 86–92 °C sauce-simmer figures. Group C is present only as a non-numeric Ethiopian record (HabeshaSphere), and the Task 2 search log is truncated after the Turkish searches because the research reply was cut off.
6. **Pan-fry leaf has no pan surface temperature in any record.** No pan-fried ground-beef recipe states a pan surface temperature or measurable pan-heat cue; a 204–232 °C (400–450 °F) sear band appears in general heat guidance, but it is a non-recipe temperature reference, rejected under the source rubric and held only as a worksheet note; the Persian kotlet (Hami Sharafi) added on 2027-01-02 gives the leaf's first numeric Group C figure (75 °C / 165 °F as printed), while the Turkish Refika Birgül and Arabic/Levantine Layalina Group C records remain non-numeric; African and Caribbean pan-fry sources remain open.
7. **Method survey still has leads beyond the six registered leaves.** The sweep confirmed `oven_bake`, `air_fryer` and `smoker` (now leaves) and found leads for `broil`, `sous_vide`, `pressure_cooker`, `deep_fry` and `steam`. On 2027-01-02 all five leads were searched again, in English and in-language where the tradition is non-English; each is left without a leaf because fewer than the 4–6 full recipes from distinct traditions that a leaf needs (`RECIPE_COLLECTION_TOR.md`) survived the source rubric — a leaf does not require four culinary groups:
   - **broil** — searches (en): "broiled ground beef burgers recipe internal temperature named author", "broiled kofta ground beef recipe temperature", "oven broil ground beef recipe named author". Qualifying recipes: US only (Serious Eats, J. Kenji López-Alt; Vered DeLeeuw; Healthy Recipes Blog; NYT, Pierre Franey Italian-style) plus one Canadian magazine page (Chatelaine, no temperature) — 2 distinct traditions, fewer than 4.
   - **sous_vide** — searches (en/fr): "sous vide burger recipe internal temperature named author", "cuisson sous vide steak haché température", "sous vide kofta kebab ground beef recipe", "sous vide ground beef recipe French named author temperature". Qualifying named-author/publication recipes: US (Serious Eats, J. Kenji López-Alt) and France (61°Degrés, steak haché); British pages are manufacturer marketing (Miele Der Kern) or personal blogs, and Australian/Greek candidates (Bush Cooking, Food For Net) are unnamed personal or product blogs — 2–3 distinct traditions under the source rubric, fewer than 4.
   - **pressure_cooker** — searches (en/es): "pressure cooker ground beef recipe internal temperature", "pressure cooker keema ground beef recipe Indian", "pressure cooker ragù bolognese recipe Italian", "olla a presión picadillo carne molida receta temperatura interna", "autocuiseur hachis parmentier recette viande hachée", "pressure cooker picadillo ground beef recipe". Qualifying named-author/publication recipes: US (Serious Eats chili; NYT chili; Taste of Home; Blue Jean Chef), Italian (Serious Eats and Jamie Oliver ragù bolognese), Indian (This Old Gal / Urvashi Pitre kheema pulao); Mexican picadillo is found only on personal blogs (Simply Happy Foodie, 24bite, Route to Longevity), not respected food media — 3 distinct traditions, fewer than 4.
   - **deep_fry** — searches (en): "deep fried ground beef recipe internal temperature named author", "kibbeh recipe ground beef deep fried temperature", "coxinha ground beef recipe deep fried". Qualifying recipes: Levantine kibbeh (Einat Admony via ICE; Saveur), Brazilian kibe (Leite's Culinaria, Leticia Moreinos Schwartz), Iraqi kubbeh (Asif, Miriam Persi); Japanese menchi katsu appears only on a personal blog with no named author (Daily Cooking Quest), and the Brazilian group placement carries doubt because Latin America is not named in the A–D definitions — 3 distinct traditions, fewer than 4.
   - **steam** — searches (en/zh/vi/tl): "steamed minced beef patties recipe Chinese internal temperature", "steamed beef meatballs recipe Vietnamese", "Filipino steamed embutido recipe". Qualifying ground-beef recipes: Chinese (The Spruce Eats, steamed beef balls) and Vietnamese (Nicole Routhier, *The Foods of Vietnam*, beef balls); Food Network Kitchen's Chinese beef balls start from whole steaks (cut boundary), Filipino steamed embutido belongs to the separate `meatloaf` cut, and the Russian patty page names no author — 2 distinct traditions, fewer than 4.
   No leaf was written for any of the five leads and `methods:` still lists the six registered leaves, so `cooking_methods_researched` stays 0.
