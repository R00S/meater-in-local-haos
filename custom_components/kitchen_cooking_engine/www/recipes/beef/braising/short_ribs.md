<!-- KCE:CUT
type: cut
slug: short_ribs
name: Short Ribs
name_sv: Revbensstek
name_da: Oksetværreb
category: beef
meat: cow
cut_type: Braising Cuts
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: pulled
methods:
- braise
- oven_roast
- oven_broil
- slow_cooker
- smoker
- pressure_cooker
- sous_vide
- grill
- pan_fry
- air_fryer
doneness:
- name: pulled
  target_c: 93
  target_f: 200
  min_c: 88
  min_f: 190
  max_c: 96
  max_f: 205
  usda_safe: true
  recommended: true
cooking_methods_researched: 0  # Method sweep still open: pan_fry and air_fryer are leafed but partial (Groups C and D missing); the remaining enum methods are unswept
quality_assessed: 2026-11-01
rest_time_min: 10
rest_time_max: 20
carryover_temp_c: 3
culinary_groups: []  # cut has no recipes of its own; leaves carry A, B, C, D except oven_broil (A, B, C), pan_fry (A, B) and air_fryer (A, B)
-->
# Short Ribs — Cut Overview

## Cut profile

Short ribs are cut from the lower portion of the beef rib cage — either the chuck short ribs (ribs 1–5, with thicker meat and more marbling) or the plate short ribs (ribs 6–10, the longer, meatier "dino rib" cut favoured in American barbecue). The meat consists of the intercostal muscles and the serratus ventralis, muscles that are among the most heavily worked in the animal: constant movement builds dense, collagen-rich fibre bundles that would be inedibly tough cooked quickly. That same density of connective tissue is the source of their culinary value — after sustained low-and-slow cooking the collagen dissolves into gelatin, the intramuscular fat renders, and the result is a self-basting, pull-apart texture with extraordinary depth of flavour.

The bone runs along the underside of each rib section; in the English cut (bone-in cross-cut pieces), the bone and surrounding marrow are visible in cross-section. English-cut short ribs are the standard braising and slow-cooker format. Flanken-cut short ribs slice across multiple bones into thin strips — the Korean galbi format — and are suited to quick grilling rather than long braising. Boneless short ribs are sometimes sold as "beef spare ribs"; they cook similarly to bone-in but finish slightly faster because the bone acts as a heat buffer.

Korean short rib preparations (galbi-jjim for braising, galbi for grilling) cook the same cut to a different target and by different methods than the Western braising tradition. Galbi is thin-sliced across the bone and grilled to medium-rare; galbi-jjim is braised to tenderness: bone-in short ribs for galbi are sliced thinly across the ribs and marinated overnight in a soy-pear-sesame brine before grilling to medium-rare, which corresponds to a different doneness target than the braised pulled preparation.

## Styckesprofil

Revbensstek är de köttiga revbenen från nöt, skurna ur den nedre delen av revbenskorgen — det Svenskt Kött förtecknar som revbensstek och översätter det engelska *short ribs* till. Revbensspjäll däremot är gris. Köttet mellan revbenen, mellangärdes- och serratusmusklerna, hör till de mest arbetade i djuret och är oätligt vid snabb tillagning men blir mört och smakrikt vid långsam tillagning, när kollagenet löses till gelatin och fettet smälter ut. Det finns två format: tjocka, benfasta bitar för brässering och långkok, och tunt skurna flanken- eller LA-skivor — den koreanska galbi-geometrin — som grillas snabbt. Benfria revbensstekar säljs ibland som nötspareribs och blir klara något snabbare, eftersom benet annars fungerar som värmebuffert.

## Research files by cooking method

| Method | Leaf file | Records | Numeric | Groups | Status |
|--------|-----------|---------|---------|--------|--------|
| Braise | [short_ribs-braise.md](./short_ribs-braise.md) | 6 | 5 pull figures | A, B, C, D | ✅ COLLECTED (consensus opened) |
| Oven roast | [short_ribs-oven_roast.md](./short_ribs-oven_roast.md) | 6 | 3 pull figures | A, B, C, D | ✅ COLLECTED (consensus opened) |
| Oven broil | [short_ribs-oven_broil.md](./short_ribs-oven_broil.md) | 4 | 0 | A, B, C | ⚠️ PARTIAL (Group D missing, no numeric source) |
| Slow cooker | [short_ribs-slow_cooker.md](./short_ribs-slow_cooker.md) | 5 | 0 | A, B, C, D | ✅ COLLECTED (collection gate met, no numeric source) |
| Smoker | [short_ribs-smoker.md](./short_ribs-smoker.md) | 6 | 4 (3 English-cut + 1 flanken) | A, B, C, D | ✅ COLLECTED (consensus opened) |
| Pressure cooker | [short_ribs-pressure_cooker.md](./short_ribs-pressure_cooker.md) | 6 | 0 | A, B, C, D | ⚠️ PARTIAL (collection gate met, no numeric source) |
| Sous vide | [short_ribs-sous_vide.md](./short_ribs-sous_vide.md) | 5 | 0 | A, B, C, D | ⚠️ PARTIAL (collection gate met, analysis gate not met) |
| Grill | [short_ribs-grill.md](./short_ribs-grill.md) | 5 | 3 pull figures | A, B, C, D | ✅ COLLECTED (consensus opened) |
| Pan fry | [short_ribs-pan_fry.md](./short_ribs-pan_fry.md) | 4 | 0 | A, B | ⚠️ PARTIAL (Groups C and D missing, no numeric source) |
| Air fryer | [short_ribs-air_fryer.md](./short_ribs-air_fryer.md) | 5 | 4 (3 fall-apart + 1 steak-style) | A, B | ⚠️ PARTIAL (Groups C and D missing; four records American) |

52 recipes across 10 methods.

## Names for this cut in other languages — reference index

Every name below comes from a source fetched for this cut. It is the search key for the next pass, not a glossary.

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| A | Korean | 소갈비 (*sogalbi*), 갈비 (*galbi*) | Korean Bapsang's Instant Pot Galbijjim uses beef short ribs (English-cut) for *galbijjim*; Maangchi titles her grill recipe *Galbi-gui* (갈비구이) (fetched 2026-12-16) | this cut |
| A | Korean | 우대갈비 (*udae galbi*) | LG Electronics / 육식맨's air-sous-vide recipe buys 6 beef ribs sold as 우대갈비 (fetched 2026-12-16) | this cut, thick bone-in format |
| A | Japanese | 牛バラ肉 (*gyū-bara-niku*) | Just One Cookbook's pressure-cooker recipe is titled 牛バラ肉と大根煮 and uses "boneless beef short ribs"; chef 高良康之's sous-vide recipe uses 牛バラ肉 (fetched 2026-12-06 and 2026-12-16) | named comparator, belly band and boneless |
| A | Japanese | 三角バラ肉 (*sankaku bara*), 特上カルビ (*jō-karubi*) | Peatshop / CLUB SMOKE's smoked wagyu recipe buys 黒毛和牛 三角バラ肉 and calls it the 特上カルビ cut (fetched 2026-12-16) | named comparator, wagyu short plate |
| A | Japanese | 骨付き牛カルビ (*honetsuki gyū karubi*) | Cookpad Japan's oven recipe is titled 骨付き牛カルビのオーブン焼き, bone-in beef rib (fetched 2026-12-06) | this cut |
| A | Chinese | 牛肋排 (*niú lèi pái*) | Fetched Chinese smoke-rib pages use 牛肋排 for beef ribs; none was accepted as a record (fetched 2026-12-16) | generic only |
| A | Chinese (Hong Kong) | 牛仔骨 (*ngau jai gwat*) | 香港01 (HK01) 教煮's pan-fried recipe 黑椒牛仔骨（煎） by 鄧穎琪 buys 牛仔骨 3 塊 (three pieces), cuts them smaller and pan-fries them over medium heat until both sides are lightly charred; recorded as the thin bone-in cross-cut short rib, and it is the name the `pan_fry` leaf's record 3 uses (fetched 2026-12-17) | this cut |
| C | Turkish | dana kaburga | Everyday Gourmet's *Dana Kaburga Beef Ribs* lists "beef short ribs" as the ingredient; Turkish Style Cooking's *Oven Baked Beef Ribs* calls the cut *dana kaburga* (fetched 2026-12-06 and 2026-12-16) | this cut |
| D | Danish | okse ribben, oksespareribs (*short ribs*) | Gastromad's title is *Beef Short Ribs \| De bedste okse ribben* and its text calls the cut "ægte amerikanske okse ribben"; MadGuru titles its pressure-cooker recipe *Keto oksespareribs fra trykkoger* (fetched 2026-12-06 and 2026-12-16) | this cut |

**Evidence and caveats.** The Korean rows come from Korean Bapsang's Instant Pot Galbijjim (https://www.koreanbapsang.com/instant-pot-korean-short-ribs, fetched 2026-12-16), Maangchi's Galbi-gui (https://www.maangchi.com/recipe/galbi, fetched 2026-12-16) and LG Electronics / 육식맨 (https://www.lge.co.kr/story/life/oven-recipes-01, fetched 2026-12-16). The Japanese rows come from Just One Cookbook's pressure-cooker short ribs (https://www.justonecookbook.com/pressure-cooker-short-ribs/, fetched 2026-12-16), chef 高良康之's 牛バラ肉の赤ワイン煮 (https://serai.jp/kajin/1157118, fetched 2026-12-06), Peatshop / CLUB SMOKE's 和牛三角バラ肉（特上カルビ）の燻製 (https://peatshop.com/smokedmove/recipe/beef-5, fetched 2026-12-16) and Cookpad Japan's 骨付き牛カルビのオーブン焼き (fetched 2026-12-06). 牛バラ肉 is the belly band Japanese butchers sell boneless short rib as, not the English-cut rib on the bone, so it is recorded as a named comparator rather than as this cut; Peatshop's 三角バラ肉 is the wagyu short plate and is likewise a named comparator. The Mandarin Chinese row (牛肋排) records only the name seen on fetched smoke-rib pages; none of those pages passed the source rule, so that row is recorded as a generic term with no accepted record.
The Hong Kong row rests on an accepted source: 鄧穎琪, 香港01 (HK01) 教煮, 黑椒牛仔骨食譜｜黑椒汁1步驟味道更突出　做法簡易20分鐘完成, https://www.hk01.com/%E6%95%99%E7%85%AE/317298/ (published 2026-04-22; fetched 2026-12-17), which is record 3 of the `pan_fry` leaf.
That page buys 牛仔骨 3 塊 (three pieces), cuts them into smaller pieces, marinates them 20–30 minutes and 中火煎牛仔骨至兩面微焦 (pan-fries over medium heat until both sides are lightly charred), advising that 有骨的位置盡量放近鑊中間 (the bony parts go near the centre of the wok because they take longer to cook through); it states no thickness and no internal temperature.
牛仔骨 is indexed as this cut because the term denotes the thin bone-in cross-cut piece: Hong Kong commercial pages seen in indexed excerpts on 2026-12-17 describe the same term the same way — cookcookland.com's 牛小排 guide calls 橫切牛小排 (flanken cut) 香港人常說的牛仔骨 (2026-09-28), and kukfachi.com's 牛仔骨 guide places it at 牛胸肋骨部位，橫切成薄片，中式牛仔骨約 8–10 mm 厚.
Both are shop pages and are used only to corroborate the cutting line, not as recipe sources. 牛肋排 and 牛仔骨 come from different pages and are not treated as synonyms in this index. The Turkish row rests on Everyday Gourmet's ingredient line "beef short ribs" and on Turkish Style Cooking's *dana kaburga*; neither page states cutting lines beyond the rib name. The Danish rows rest on Gastromad (https://gastromad.dk/beef-short-ribs, fetched 2026-12-06) and MadGuru (https://madguru.dk/opskrift/keto-oksespareribs-trykkoger, fetched 2026-12-16). The earlier Polish row citing Smaker.pl was removed when that user-generated card was removed from the pressure-cooker leaf under the source rule; no accepted record carries a Polish name.

## Temperature consensus

Derived from the records in the ten leaves. No figures are averaged, and the cut's own probe target is shown separately from source-stated temperatures.

- **Braise:** 88–94 °C (190–201 °F) pull across five numeric records (Group A Chinese-American, Group B Australian and Mediterranean/American, Group D Swedish ×2); the Group C Turkish-Australian record states no internal temperature.
- **Grill:** 52–93 °C (125–199 °F) across three numeric records, but the range spans two geometries: thin flanken strips are pulled at 52–54 °C (125–130 °F) medium-rare and 63 °C (145 °F) conditional on thickness, while the thick Danish plate rib is pulled at 92–93 °C (198–199 °F). The Korean and South African records state no internal temperature.
- **Oven roast:** 90–96 °C (194–205 °F) from three numeric records (Group B US/Texas and German, Group D Ukrainian); the Turkish, Italian and Japanese records state no internal temperature.
- **Smoker:** 93–98 °C (199–208 °F) across three numeric English-cut plate-rib records (Group B American ×2 and Austrian); the Norwegian flanken record's 52 °C (125 °F) is a separate geometry, and the South African and Japanese records state no internal temperature.
- **Slow cooker:** 0 numeric sources; all five records (A Korean ×2, B American South, C South African, D Russian) judge by fork-tenderness and time.
- **Pressure cooker:** 0 numeric sources; six records across Groups A–D judge by texture and time under pressure.
- **Sous vide:** 0 numeric sources; five records across Groups A–D give bath or oven settings from 56 to 85 °C (133–185 °F) and no pull or served figure.
- **Oven broil:** 0 numeric sources; four records (A Korean, B American/British, C Zimbabwean, Group D absent) judge by surface browning.
- **Pan fry:** 0 numeric sources; four records (A Korean, A Japanese, A Chinese/Hong Kong, B American) judge the thin cross-cut strip by surface browning and time, the American record giving only "4–5 minutes per side for medium-rare"; Groups C and D are absent.
- **Air fryer:** 54–96 °C (130–205 °F) across four numeric records, but the range spans two endpoints: bone-in English-cut or beef short ribs at 180–204 °C are pulled at 88–96 °C (190–205 °F) for a fall-apart result (Group B American ×3), while one Group B test-kitchen record cooks boneless chuck short ribs at 121 °C and pulls at 54–57 °C (130–135 °F) for a rosy medium. The Group A Taiwanese-American record gives a time-only cue (9–10 min at 160 °C) and states no internal temperature; Groups C and D are absent.

The cut's `pulled` probe band (88–96 °C / 190–205 °F, target 93 °C / 200 °F) is supported by the braise, oven-roast, smoker and thick grill numeric records. Thin flanken records in the grill and smoker leaves sit below it because they describe a steak-style slicing finish; the air-fryer test-kitchen record at 54–57 °C is the same steak-style endpoint for boneless chuck ribs; the pan-fry records work the thin cross-cut strip and state no figure at all; the sous-vide bath settings top out at 85 °C, below the band, and no source there states a core reading. The leaves with no numeric source are not assigned a figure.

## Summary

- **Records:** 52 in **10** method leaves — `braise` 6, `oven_roast` 6, `oven_broil` 4, `pan_fry` 4, `slow_cooker` 5, `smoker` 6, `pressure_cooker` 6, `sous_vide` 5, `grill` 5, `air_fryer` 5.
- **Leaves:** 10; `methods:` lists all ten methods, and all ten hold records. The `air_fryer` leaf was written new in this pass from five records (Groups A and B, four numeric) and is marked ⚠️ PARTIAL; the `pan_fry` leaf was written new in the previous pass from four records (Groups A and B, no numeric source) and is marked ⚠️ PARTIAL; the `grill` leaf was written new in the pass before that from five records; `oven_broil` was corrected by removing an aggregator transcription and adding Tom Kerridge's BBC Good Food recipe.
- **Culinary groups present in the leaves:** A, B, C, D in `braise`, `grill`, `oven_roast`, `slow_cooker`, `smoker`, `pressure_cooker` and `sous_vide`; A, B, C in `oven_broil` (Group D searched negative); A, B in `pan_fry` (Groups C and D searched negative); A, B in `air_fryer` (Groups C and D searched negative). This cut file has no recipes of its own, so its `culinary_groups` is `[]`.
- **Numeric sources:** 19 total — 5 in `braise`, 3 in `grill`, 3 in `oven_roast`, 4 in `smoker` (3 English-cut + 1 flanken), 4 in `air_fryer` (3 fall-apart + 1 steak-style); 0 in `oven_broil`, `pan_fry`, `slow_cooker`, `pressure_cooker` and `sous_vide`.
- **Aggregator removals:** the pressure-cooker leaf's two user-generated cards (10000recipe, Smaker.pl) and the sous-vide leaf's 10000recipe card were replaced by named sources; `oven_broil` replaced its aggregator transcription with BBC Good Food.
- **Negative searches:** logged in nine leaves — the `air_fryer` leaf adds English named-author searches and in-language searches for Groups C and D (Korean, Japanese, Chinese, Turkish, Swedish, Norwegian, Danish, Russian, German) on 2027-01-01; the `pan_fry` leaf adds in-language searches for Groups C and D (Turkish, Arabic, Hebrew, Russian, Polish, Czech/Slovak, Swedish, Norwegian, Danish) and an English named-author search for the numeric gap; the `oven_roast` leaf ran no new web searches in this pass and records only its earlier Turkish-language search. Missing groups and missing numeric sources are recorded in each leaf.
- **Reviewer sign-off:** 2027-01-01 (round 1, 0 items).

## Collection status

| Field | Value |
|-------|-------|
| Records | 52 (`braise` 6, `oven_roast` 6, `oven_broil` 4, `pan_fry` 4, `slow_cooker` 5, `smoker` 6, `pressure_cooker` 6, `sous_vide` 5, `grill` 5, `air_fryer` 5) |
| Method leaves | 10 (`braise`, `oven_roast`, `oven_broil`, `pan_fry`, `slow_cooker`, `smoker`, `pressure_cooker`, `sous_vide`, `grill`, `air_fryer`) |
| Culinary groups | A, B, C, D in seven leaves; A, B, C in `oven_broil`; A, B in `pan_fry`; A, B in `air_fryer` |
| Numeric sources | `braise` 5; `grill` 3; `oven_roast` 3; `smoker` 4; `air_fryer` 4; `oven_broil` 0; `pan_fry` 0; `slow_cooker` 0; `pressure_cooker` 0; `sous_vide` 0 |
| Negative searches | logged in nine leaves (including `pan_fry`, 2026-12-17, and `air_fryer`, 2027-01-01); `oven_roast` records only its earlier (2026-12-06) search, no new search this pass |
| `cooking_methods_researched` | 0 — method sweep still open (`pan_fry` and `air_fryer` leafed but partial; the remaining enum methods are unswept) |
| Leaf warning markers | `oven_broil` partial; `pan_fry` partial; `air_fryer` partial; `pressure_cooker` partial; `sous_vide` collection gate met / analysis gate not met |
| Reviewer sign-off | 2027-01-01 (round 1, 0 items) |

## Open gaps

What is open, and where the next pass would gain most:

1. **`oven_broil` is missing Group D and any numeric source.** Four records cover Groups A, B and C (Korean, American/British, Zimbabwean); the 2026-12-16 Group D search across Russian, Swedish, Danish, Polish and Finnish/Norwegian found no qualifying recipe. No source in the leaf states an internal temperature.
2. **Five leaves have 0 numeric sources.** `oven_broil` (4 records), `pan_fry` (4), `slow_cooker` (5), `pressure_cooker` (6) and `sous_vide` (5) carry no source that states a pull or served figure. The numeric-source searches in each leaf are recorded as negatives; a source in any tradition with both figures would close the analysis gate.
3. **`sous_vide` settings sit below the cut's `pulled` band.** Five sources give bath or oven settings from 56 to 85 °C (133–185 °F), and the highest, 85 °C, is still below 88–96 °C. None states a pull or served figure; the leaf records the divergence between a sliceable low-set rib and a braise-like high-set rib instead of inventing a band.
4. **Thin flanken versus thick English-cut targets are not one range.** The grill leaf's 52–63 °C flanken slicing figures and the smoker's 52 °C Norwegian flanken figure are deliberate steak-style endpoints; the braise, oven-roast, smoker and Danish grill records at 88–98 °C describe the thick cut. The cut's `recommended_doneness: pulled` rests on the thick-cut records.
5. **`pan_fry` and `air_fryer` are leafed but partial, and the rest of the enum is unswept.** The 2026-12-17 pass followed the cut's own lead (Korean Bapsang's pan-fry section for LA-cut ribs, the page behind oven_broil record 3) and wrote `short_ribs-pan_fry.md` with four records from four distinct national traditions — Korean (A), Japanese (A), Chinese/Hong Kong (A) and American (B) — so `pan_fry` is now in `methods:` and leafed. It is marked ⚠️ PARTIAL: Culinary Groups C and D are absent after in-language searches (Turkish, Arabic, Hebrew, Russian, Polish, Czech/Slovak and the Scandinavian languages, where the Group C and D hits were all sear-then-cover braises rejected at the method boundary) and no record states an internal temperature. The 2027-01-01 pass followed the cut's `air_fryer` leads (iheartumami.com, ChihYu Chiang/Smith; kicking-carbs.com, Wendy Polisi), confirmed both live and wrote `short_ribs-air_fryer.md` with five records — Taiwanese-American (A) and American (B) ×4 — so `air_fryer` is now in `methods:` and leafed. It is marked ⚠️ PARTIAL: Culinary Groups C and D are absent after in-language searches (Korean, Japanese, Chinese, Turkish, Swedish, Norwegian, Danish, Russian and German) and four of its five records are American, though four records state internal temperatures (88–96 °C for bone-in/English-cut ribs; 54–57 °C for the America's Test Kitchen boneless chuck-rib recipe). The remaining enum methods have no leaf and were not surveyed in a leafed pass — `charcoal_grill`, `pan_sear`, `oven_bake`, `saute`, `steam` and `boil`. Earlier English checks showed that most `pan_sear` / `oven_bake` hits are sear-then-cover braises that belong in the `braise` leaf. This gap, plus the unswept enum methods, keeps `cooking_methods_researched` at 0.
6. **Duplicate traditions recorded as debt.** The braise leaf holds two Swedish records from koket.se (Kicki Malmö and Erik Videgård, records 4 and 5); the slow-cooker leaf holds two Korean records (Korean Bapsang, Instant Pot Culinary Team); the smoker leaf holds two American records (AmazingRibs, Texas Beef Company). The records stay under the trust rule; the duplicates are recorded as debt in the leaves and here. Across leaves, Korean Bapsang's LA galbi page is the source of both `oven_broil` record 3 and `pan_fry` record 1; the two leaves record different cooking sections of the same published recipe, and the `pan_fry` leaf logs the overlap as debt.
7. **Source contradictions and uncertainties are logged per leaf.** The grill Mexican source gives conflicting times (about 3 minutes vs about 8 minutes per side); the sous-vide South African source states 70 °C in the bath step and "At 74 °C" later; the pressure-cooker Danish source is Danish-published and Danish-language but labels itself "American dinner"; the slow-cooker South African source's site labels itself British; the smoker Japanese record gives soy sauce and sugar in the ingredient list without stating where the steps use them. In the `pan_fry` leaf, the American Bon Appétit record rests on indexed page excerpts plus the identical patient.info reprint because bonappetit.com is listed as blocked in `SOURCE_SURVEY.md`, and the Japanese record attributes the recipe to the creator its このレシピの作成者 block names — 荒谷未来, a フードコーディネーター and Delish Kitchen フードスタイリスト (profile https://delishkitchen.tv/food-stylists/664) — alongside the publication behind the site, Every, Inc.'s Delish Kitchen; the earlier note that the record named only the publication was corrected on the Reviewer's 2026-12-17 round.
