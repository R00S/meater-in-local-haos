<!-- KCE:CUT
type: cut
slug: ground_pork
name: Ground Pork
name_sv: Fläskfärs
name_da: Hakket svinekød
category: pork
meat: pig
cut_type: Ground
usda_safe_c: 71
usda_safe_f: 160
recommended_doneness: well_done
methods:
- air_fryer
- boil
- braise
- charcoal_grill
- grill
- oven_bake
- oven_broil
- oven_roast
- pan_fry
- pan_sear
- poach
- pressure_cooker
- saute
- simmer
- slow_cooker
- smoker
- sous_vide
- steam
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
cooking_methods_researched: 18 # 2026-12-21: swept in English, Swedish, Danish, German, Spanish, Italian and other languages: all 18 sibling methods now have a leaf, so the survey is concluded.
culinary_groups: [A, B, C, D]
quality_assessed: 2026-12-21
rest_time_min: 2
rest_time_max: 5
carryover_temp_c: 2
-->
# Ground Pork — Cut Overview

## Cut profile

Ground pork (*fläskfärs* in Swedish, *hakket svinekød* in Danish) is made by grinding pork shoulder, belly or a blend of primal trimmings. Standard ground pork is typically 70–80% lean with 20–30% fat; the fat gives it a juicy, cohesive texture and makes it more forgiving than ground beef or turkey. It is the basis of meatballs, meatloaf, ragù, köttfärssås, patties, dumpling and soup fillings, steamed patties, curries and dozens of other dishes across every culinary group. Because grinding spreads any surface bacteria through the mass, the US (USDA) safe minimum internal temperature for ground pork is **71 °C (160 °F)**; this cut's frontmatter carries `usda_safe_c: 71` and `usda_safe_f: 160`, and the leaf text uses the same minimum throughout. At 63–68 °C the centre can still be pink and is not safe for ground meat; at 71 °C it is safe and juicy; above 77 °C the fat renders out and the crumbles turn dry and grainy. Carryover is small (about 2 °C). The leaves hold 123 source recipes across 18 cooking methods.

**How ground pork behaves at different temperatures**: because the meat is minced, every crumb, patty and meatball must reach the safe minimum at its centre, and the mince has no whole-muscle surface-versus-interior split. Most leaf sources pull at 71–74 °C (160–165 °F); the US-published cards and the Swedish, Danish and German cards give 71–72 °C, and several give 165 °F (74 °C) for meatballs or patties. A few sources print figures below the ground-pork minimum; these are recorded as printed and flagged in their leaves: `charcoal_grill` record 5 (America's Test Kitchen Thai-style burgers, 150 °F / 65 °C with a note that a higher temperature is safer), `smoker` record 1 (A Grill for All Seasons, 150 °F / 66 °C), `grill` record 4 (Food & Wine Chickie, 140–145 °F / 60–63 °C pull with 160 °F / 71 °C recommended) and six of the seven `sous_vide` baths (57.2–65.5 °C; only Suvie sets 71 °C / 160 °F). The cut file's `recommended_doneness` band is well done (71 °C target, 68–77 °C), in line with the ground-pork minimum. The leaves do not average the figures.

**Numeric convention.** For this cut a numeric source states a pull (or core-check) figure and a separate served or rested temperature. A single pull, core or bath figure without a served figure is recorded as a source with a pull/core or bath figure, not a numeric source. **One record in the whole cut is numeric**: `oven_bake` 1 (TheCookful: pull 155 °F / 68 °C, first-stage pull 140 °F / 60 °C, then 160 °F / 71 °C after at least 10 min rest). No leaf reaches the three-source gate, so no leaf opens `## Temperature consensus` and all 18 leaves keep `## Temperature evidence — the consensus gate is not met`. Forty-two other records carry a single pull or core figure; seven `sous_vide` records carry only a bath figure; the other 73 print no meat temperature (1 + 42 + 7 + 73 = 123).

**Boundaries and honesty fixes.** This is raw ground pork, and every leaf states its boundary forms honestly: `air_fryer` uses meatballs and patties (Filipino *bola-bola*, Thai *moo ping* flavour); `boil` is built from soup cooks (browned-then-simmered soups, raw meatballs in broth, spoon-dropped mince); `braise` covers ragùs and *köttfärssås* over short and long simmers; `charcoal_grill` and `grill` cook burgers and meatballs; `oven_bake` bakes meatloaf and meatballs, with several mixed beef-and-pork records; `oven_broil` broils meatballs and patties, two with a simmer finish and two Vietnamese dish records; `oven_roast` roasts *köttfärslimpa*, *forloren hare* and meatballs, with four mixed-mince boundary records; `pan_fry` cooks crumbled mince and patties; `pan_sear` browns patties and includes sear-then-oven, sear-then-simmer and shallow-fry hybrids; `poach` poaches meatballs in soups; `pressure_cooker` cooks loose mince, meatballs and a mixed-mince *Hackfleischtopf*; `saute` stir-fries mince in woks, with one 2-minute coconut-milk simmer boundary; `simmer` simmers keema curries, picadillos, one beef-pork ragù and one cream sauce; `slow_cooker` cooks meatballs, *menudo*, pozole and chilli, with an Asian-style dish by US, Australian and UK authors; `smoker` smokes meatloaf, Bacon Bomb and meatballs, with one half-beef record; `sous_vide` is mostly mixed pork-and-veal or pork-and-beef meatballs and flags the low baths; `steam` steams Cantonese and Chinese patties plus Italian, Spanish, Russian and Australian meatballs. Many Group A and Group C labels follow the dish rather than the author or publisher, with a boundary note on each record. The old `braise` leaf was built from cookbook citations with no web URL; it now holds six fetched online records. Three dead or wrong records were removed from `pan_fry`. Earlier-pass inserted probe and "final temperature" lines were removed or relabelled, and old `**Source**` lines in `grill` and `steam` were converted to `**Inspired by**`.

## Styckesprofil

Fläskfärs görs av bog, bringa eller trimmning från grisen och säljs i svensk butik med fetthalt angiven, oftast mellan tio och tjugo procent. Fettet ger en saftig, sammanhängande textur och gör färsen tolerant mot lite längre tillagning. Fläskfärs ska alltid genomstekas: Livsmedelsverket rekommenderar att köttfärs hettas upp ordentligt, och färgen är ingen garanti — mät i biffen. Vid 63–68 °C kan mitten ännu vara rosa och rå; vid 71 °C har färsen stelnat och är saftig, och över 77 °C smälter fettet ut och färsen blir torr och grynig. Färsen används i köttbullar, färslimpa, kål- och paprikafyllningar och i blandfärs.

## Summary

Eighteen leaves record 123 source recipes for ground pork across Culinary Groups A, B, C and D. Oven baking, oven roasting, sautéing, slow cooking and steaming hold the largest sets (8 records each), followed by boiling, charcoal grilling, pan-frying, poaching, pressure cooking and sous-vide cooking (7 each), air-frying, braising, grilling, pan-searing, simmering and smoking (6 each) and oven broiling (5). Every leaf meets the 4-record floor; the smallest, `oven_broil`, holds 5.

**Numeric convention.** For this cut a numeric source states a pull (or core-check) figure and a separate served or rested temperature. A single pull, core or bath figure without a served figure is recorded as a source with a pull/core or bath figure, not a numeric source.

## Temperature evidence

| Leaf | Records | Groups | Numeric sources (pull + served) | Other single pull/core/bath figures | Stated targets | Served figure |
|---|---|---|---|---|---|---|
| Air Fryer | 6 | A, B | 0 | 3 | at least 160 °F / 71 °C (Hot Thai Kitchen); 160 °F / 71 °C (UNL Food); 165 °F / 74 °C (Thyme and Joy) | none stated |
| Boil | 7 | A, B, D | 0 | 0 | none stated | none stated |
| Braise | 6 | A, B, D | 0 | 0 | none stated | none stated |
| Charcoal Grill | 7 | A, B, C | 0 | 5 | 72 °C / 160 °F (duBreton); 160 °F / 71 °C (Leite's Culinaria; Kingsford; My Lilikoi Kitchen); 150 °F / 65 °C as printed, flagged below the USDA minimum (America's Test Kitchen Thai-style) | none stated |
| Grill | 6 | A, B, C, D | 0 | 5 | 160 °F / 71 °C (Feed the Pudge; Cook Gem; Wyse Guide; Out Grilling); 140–145 °F / 60–63 °C pull with 160 °F recommended (Food & Wine Chickie) | none stated |
| Oven Bake | 8 | A, B, C, D | 1 (TheCookful: first-stage pull 140 °F / 60 °C, pull 155 °F / 68 °C, 160 °F / 71 °C after at least 10-min rest) | 4 | 160 °F / 71 °C (eatpork.org; Well Plated; Sift & Simmer); 70 °C / 158 °F (Elina & Mickes mat) | 160 °F / 71 °C (TheCookful) |
| Oven Broil | 5 | A, B | 0 | 1 | 165 °F / 74 °C (Feral Cooks) | none stated |
| Oven Roast | 8 | A, B, D | 0 | 7 | 72 °C (ICA; Svenskt Kött); 70–72 °C / at least 75 °C printed conflict (Arla); 160 °F / 71 °C (True North Kitchen; Off The Line; Sift & Simmer); 165 °F / 74 °C (Funky Asian Kitchen) | none stated |
| Pan Fry | 7 | A, B, D | 0 | 6 | 160 °F / 71 °C (Momsdish; Club.Cooking; Masala Monk; Savory China); 72 °C (Alltagsrezepte; Hemmaköket) | none stated |
| Pan Sear | 6 | A, B, D | 0 | 2 | 160 °F / 71 °C (Erin Lives Whole); 165 °F / 74 °C (House of G&K) | none stated |
| Poach | 7 | A, B, C, D | 0 | 1 | 160 °F / 71 °C (James Beard Foundation) | none stated |
| Pressure Cooker | 7 | A, B, D | 0 | 0 | none stated | none stated |
| Saute | 8 | A, B, C, D | 0 | 1 | 160 °F / 71 °C then 3–4 min rest (Two Sleevers) | none stated |
| Simmer | 6 | A, B, C, D | 0 | 0 | none stated | none stated |
| Slow Cooker | 8 | A, B, C, D | 0 | 1 | 165 °F / 74 °C, "at least" (Slow Cooker Gourmet) | none stated |
| Smoker | 6 | B | 0 | 6 | 150 °F / 66 °C as printed, flagged below the USDA minimum (A Grill for All Seasons); at least 160 °F / 71 °C (Mommy Hates Cooking); 165 °F / 74 °C (Johnston's); 71 °C / 160 °F (foodandtravel.love); 70–72 °C / 158–162 °F (Grillfürst Magazin); 70 °C / 158 °F (BBQ Nerds) | none stated |
| Sous Vide | 7 | A, B, D | 0 | 7 bath figures | bath 57.2–71 °C (135–160 °F) for 1–3 h; only Suvie sets 71 °C / 160 °F, the six lower baths flagged below the USDA minimum | none stated |
| Steam | 8 | A, B, D | 0 | 0 | none stated | none stated |

**No leaf meets the 3-numeric-source consensus gate.** The cut holds 1 numeric record in one leaf (`oven_bake` 1), against the gate of 3, so all 18 leaves keep `## Temperature evidence — the consensus gate is not met`. Across the cut, 1 record is numeric, 42 carry a single pull or core figure, seven `sous_vide` records carry only a bath figure, and 73 print no meat temperature (1 + 42 + 7 + 73 = 123). The safe minimum for this cut is 71 °C / 160 °F; the lower figures printed by four leaves are recorded as printed and flagged. The figures are not averaged across leaves.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Air Fryer | `ground_pork-air_fryer.md` | 6 sources (Filipino and Thai = A ×2; British ×2 and American ×2 = B ×4), Groups A, B, 3 pull/core figures, 0 numeric — collection floor met (meatballs and patties, stated in the leaf), Groups C and D absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Boil | `ground_pork-boil.md` | 7 sources (Vietnamese, Filipino and Chinese dish by Indonesian site = A ×3; American and Italian = B ×2; Danish ×2 = D ×2), Groups A, B, D, 0 pull/core figures, 0 numeric — collection floor met (all soup cooks: browned-then-simmered, raw meatballs in broth, spoon-dropped mince, stated in the leaf), Group C absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Braise | `ground_pork-braise.md` | 6 sources (Taiwanese and Vietnamese = A ×2; Italian dish by British author and Italian = B ×2; Swedish ×2 = D ×2), Groups A, B, D, 0 pull/core figures, 0 numeric — collection floor met (ragùs and köttfärssås, short and long simmers, stated in the leaf), Group C absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Charcoal Grill | `ground_pork-charcoal_grill.md` | 7 sources (Vietnamese dish by US publisher, Thai-style by US test kitchen and Vietnamese by Australian author = A ×3; Canadian, American and American/Hawaiian = B ×3; Jamaican jerk dish by US author = C ×1), Groups A, B, C, 5 pull/core figures, 0 numeric — collection floor met (burgers and meatballs; the ATK 150 °F figure flagged as printed below the USDA minimum, stated in the leaf), Group D absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Grill | `ground_pork-grill.md` | 6 sources (Vietnamese ×2 = A ×2; American = B ×1; Jamaican dish = C ×1; Bulgarian and Romanian = D ×2), Groups A, B, C, D, 5 pull/core figures, 0 numeric — collection floor met (burgers and meatballs; Food & Wine Chickie's 140–145 °F pull with 160 °F recommended, stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Oven Bake | `ground_pork-oven_bake.md` | 8 sources (Thai-inspired meatballs = A ×1; American ×3 and British = B ×4; Caribbean jerk-style meatloaf = C ×1; Czech and Swedish = D ×2), Groups A, B, C, D, 4 pull/core figures, 1 numeric (pull 155 °F / 68 °C, served 160 °F / 71 °C after at least 10-min rest) — collection floor met (meatloaf and meatballs, mixed beef-pork records stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Oven Broil | `ground_pork-oven_broil.md` | 5 sources (Vietnamese dish by US publication and Vietnamese dish = A ×2; American ×2 and American/UK = B ×3), Groups A, B, 1 pull/core figure, 0 numeric — collection floor met (broiled meatballs and patties, simmer finish and bake-then-broil forms, stated in the leaf), Groups C and D absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Oven Roast | `ground_pork-oven_roast.md` | 8 sources (Thai and Vietnamese = A ×2; Italian-style by US author = B ×1; Swedish ×2, Danish, Danish dish by US blog and Polish = D ×5), Groups A, B, D, 7 pull/core figures, 0 numeric — collection floor met (köttfärslimpa, forloren hare and meatballs, mixed-mince records stated in the leaf), Group C absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Pan Fry | `ground_pork-pan_fry.md` | 7 sources (Chinese-style = A ×1; American ×3 = B ×3; German and Swedish ×2 = D ×3), Groups A, B, D, 6 pull/core figures, 0 numeric — collection floor met (crumbled mince and patties; three dead or wrong records replaced, stated in the leaf), Group C absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Pan Sear | `ground_pork-pan_sear.md` | 6 sources (Vietnamese, Korean-style dish by US author and Thai dish by Canadian author = A ×3; American ×2 = B ×2; Polish = D ×1), Groups A, B, D, 2 pull/core figures, 0 numeric — collection floor met (browned patties, sear-then-oven, sear-then-simmer and shallow-fry hybrids, stated in the leaf), Group C absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Poach | `ground_pork-poach.md` | 7 sources (Vietnamese ×1 and Chinese ×3 = A ×4; American = B ×1; South African = C ×1; Ukrainian = D ×1), Groups A, B, C, D, 1 pull/core figure, 0 numeric — collection floor met (broth-poached meatballs in soups, stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Pressure Cooker | `ground_pork-pressure_cooker.md` | 7 sources (Chinese dish by US author, Vietnamese ×2, Thai larb by British author = A ×4; American ×2 = B ×2; German mixed mince = D ×1), Groups A, B, D, 0 pull/core figures, 0 numeric — collection floor met (loose mince, meatballs, mixed-mince Hackfleischtopf, stated in the leaf), Group C absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Saute | `ground_pork-saute.md` | 8 sources (Thai dish and Vietnamese dish by Australian pork board = A ×2; American ×3 = B ×3; UK Jamaican jerk dish and South African = C ×2; German = D ×1), Groups A, B, C, D, 1 pull/core figure, 0 numeric — collection floor met (minced-pork stir-fries and woks, stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Simmer | `ground_pork-simmer.md` | 6 sources (Filipino and Japanese = A ×2; Italian and Scottish = B ×2; Dominican = C ×1; Swedish = D ×1), Groups A, B, C, D, 0 pull/core figures, 0 numeric — collection floor met (keema curries, picadillos, one beef-pork ragù and one cream sauce, stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Slow Cooker | `ground_pork-slow_cooker.md` | 8 sources (Filipino menudo, Chinese dish on Australian site, and Asian meatballs by US and UK authors = A ×4; American ×2 = B ×2; Mexican-style pozole by US author = C ×1; Swedish meatballs by UK kitchen, mixed pork and turkey = D ×1), Groups A, B, C, D, 1 pull/core figure, 0 numeric — collection floor met (meatballs, menudo, pozole, chilli, stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Smoker | `ground_pork-smoker.md` | 6 sources (American ×3, Canadian, German and Dutch = B ×6), Groups B, 6 pull/core figures, 0 numeric — collection floor met (meatloaf, Bacon Bomb and meatballs; A Grill for All Seasons 150 °F flagged as printed below the USDA minimum, stated in the leaf), Groups A, C and D absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Sous Vide | `ground_pork-sous_vide.md` | 7 sources (Japanese-style dish by Canadian blog = A ×1; American ×4 and German klopse by US publisher = B ×5; Danish = D ×1), Groups A, B, D, 7 bath figures, 0 numeric — collection floor met (mostly mixed pork-and-veal or pork-and-beef meatballs; six baths below 71 °C flagged, stated in the leaf), Group C absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Steam | `ground_pork-steam.md` | 8 sources (Cantonese ×3 and Chinese = A ×4; Italian, Spanish and Australian = B ×3; Russian = D ×1), Groups A, B, D, 0 pull/core figures, 0 numeric — collection floor met (Cantonese and Chinese patties plus Italian, Spanish, Russian and Australian meatballs, stated in the leaf), Group C absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Reviewer sign-off | Signed off — round 3 (2026-12-21) |

## Names for this cut in other languages — reference index

| Group | Language / region | Name | What the source says it is | Status |
|-------|-------------------|------|----------------------------|--------|
| D | Swedish | fläskfärs; köttfärssås; köttfärslimpa | The cut's `name_sv` is `fläskfärs`; it is the label in the leaf Styckesprofil sections; records print *fläskfärs* (braise records 1–2; simmer record 6; pan_fry records 5 and 7), *köttfärssås* (braise records 1–2; simmer record 6) and *köttfärslimpa* (oven_bake record 6; oven_roast records 1–2) | this cut |
| D | Danish | forloren hare | oven_roast records 3–4 (Arla; True North Kitchen, *forloren hare*); the cut's `name_da` is `hakket svinekød` | this cut |
| D | German | Hackfleisch; Hackfleischtopf; Schweinehackfleisch | pressure_cooker record 7 (*Pikanter Hackfleischtopf aus dem Schnellkochtopf*, mixed mince *gemischtes Hackfleisch*); smoker record 5 (*Bacon Bomb vom Smoker*, *Schweinehackfleisch*) | this cut |
| B | Dutch | gehaktbal; half om half | smoker record 6 (BBQ Nerds, *Gerookte gehaktbal van de bbq*; "*half om half* mince"; the leaf's verified-names note prints *half om half gehakt*) | this cut |
| B | Italian | ragù; polpette in brodo | braise records 4–5 (*ragù bianco*); boil record 5 (*polpette in brodo*); simmer record 3 (*ragù alla bolognese*) | this cut |
| B / C | Spanish | albóndigas al vapor; carne picada de cerdo; picadillo | steam record 6 (*albóndigas al vapor*, ingredient *carne picada de cerdo*); simmer records 1 and 5 (*picadillo*) | this cut |
| D | Polish | kotlety mielone; pieczeń rzymska | pan_sear record 5 (*kotlety mielone*); oven_roast record 5 (*pieczeń rzymska*) | this cut |
| D | Russian | Паровые котлеты из свинины с картофелем | steam record 7 (EdimDoma.ru title) | this cut |
| A | Vietnamese | thịt băm; canh; mọc; bánh mì; bún chả | braise record 6 (*thịt băm kho quẹt*); boil record 1 and poach records 2 and 5 (*canh*); poach record 2 (*mọc*); pressure_cooker record 6 (*bánh mì*); charcoal_grill record 6 (*bún chả*) | this cut |
| A | Chinese | 冬瓜丸子汤 | poach record 3 (Omnivore's Cookbook title, winter-melon meatball soup) | this cut |
| A | Filipino | bola-bola; almondigas; menudo | air_fryer record 1 (*bola-bola*); boil record 2 (*almondigas*); slow_cooker record 1 (*menudo*) | this cut |
| A | Thai | larb; moo ping | pressure_cooker record 4 (*larb*); air_fryer record 2 (*moo ping* flavour) | this cut |
| A / B | Japanese | keema curry (キーマカレー) | simmer record 2 (Just One Cookbook) | this cut |

**Evidence and caveats.** The rows are taken from pages fetched in the leaves named above (2026-12-21; a handful of kept records were fetched earlier on 2026-12-06 and re-checked). Names are recorded only where a source in a leaf prints them at record level; search-only terms, cut-profile words and rejected leads are not listed. The Swedish *fläskfärs* row is the cut's own `name_sv`, and the Danish *hakket svinekød* is the cut's `name_da`. No verified record-level name was found in French, Norwegian, Finnish, Korean or an East Asian language other than the Vietnamese, Chinese and Japanese names above.

## Method sweep (2026-12-21)

The sibling method list (18 ids) was swept in English, Swedish, Danish, German, Spanish, Italian and other languages, with one agent per leaf. Four leaves existed before this pass (`braise`, `grill`, `pan_fry`, `steam`); all four were rebuilt. Fourteen new leaves were written: `air_fryer`, `boil`, `charcoal_grill`, `oven_bake`, `oven_broil`, `oven_roast`, `pan_sear`, `poach`, `pressure_cooker`, `saute`, `simmer`, `slow_cooker`, `smoker` and `sous_vide`.

**All 18 methods have a leaf. No method is left without a leaf, and no leaf is below the 4-record floor** (the smallest, `oven_broil`, holds 5 records; five leaves hold 8). The old survey comment in the frontmatter said the enum-wide survey was incomplete and named still-unchecked methods; this pass closes the survey. `braise` rose from 4 book-only records (no web URL) to 6 fetched online records; `grill` 4 → 6; `pan_fry` 4 → 7 (three dead or wrong-cut records removed); `steam` 4 → 8. Dedup and URL scan: no duplicate URL inside the cut and no cross-cut overlap with any other cut (tree-wide scan on 2026-12-21). Boundary forms are stated in each leaf: soup-based `boil` and `poach`, stirred `saute` and `simmer`, mixed-mince records in `oven_bake`, `oven_roast` and `smoker`, and low-temperature source figures flagged in `charcoal_grill`, `grill`, `smoker` and `sous_vide`.

## What this pass changed (2026-12-21)

- Cut: added the Summary with the numeric convention, the 18-row temperature evidence table, the 18-row status table with a reviewer row, the language reference index, the Method sweep and this pass summary; rewrote the Cut profile and Open gaps; removed the old per-method temperature table, the old "Research files by cooking method" link list and the old survey leads; kept `## Styckesprofil` unchanged; set `quality_assessed: 2026-12-21`.
- Frontmatter: `methods:` rose from 4 to 18 sorted ids; `culinary_groups: [A, B, C, D]` added; `cooking_methods_researched: 18` with the 2026-12-21 sweep comment; doneness, rest and carryover keys kept; `usda_safe_c: 71` / `usda_safe_f: 160` kept.
- Leaves rebuilt: `braise` 4 → 6 (book-only citations replaced by real URLs); `grill` 4 → 6; `pan_fry` 4 → 7; `steam` 4 → 8.
- Leaves written: `air_fryer` 6, `boil` 7, `charcoal_grill` 7, `oven_bake` 8, `oven_broil` 5, `oven_roast` 8, `pan_sear` 6, `poach` 7, `pressure_cooker` 7, `saute` 8, `simmer` 6, `slow_cooker` 8, `smoker` 6, `sous_vide` 7.
- Dedup: no URL repeats within the cut; 0 cross-cut overlaps.
- Every leaf has `culinary_groups`, Tree position (full paths), Styckesprofil (label `Fläskfärs`), Summary, What makes this method special, a temperature section, search log with negative searches and the closing `> ✅ **CONFORMS TO TOR**` marker. Records: 123 on 123 distinct record URLs within the cut.

## Open gaps

1. **No method is without a leaf.** All 18 methods have a leaf, and no leaf is below the 4-record floor (`oven_broil` holds 5; the rest hold 6–8). `braise` and `grill` meet the floor at 6; no method was forced with fewer than 4 records.
2. **Numeric evidence is thin; no leaf opens consensus.** The cut holds 1 numeric record in `oven_bake` (TheCookful: pull 155 °F / 68 °C, served 160 °F / 71 °C after at least 10 min rest). No leaf meets the 3-source gate, so all 18 leaves keep `## Temperature evidence — the consensus gate is not met`. Forty-two records carry one pull or core figure, seven `sous_vide` records carry only a bath figure, and 73 print no meat temperature (1 + 42 + 7 + 73 = 123). `oven_bake` needs two more pull-and-serve pairs to open a consensus table; every other leaf needs three.
3. **Group coverage is uneven.** Group B in all 18 leaves; Group A in 17 (absent only from `smoker`); Group C in 7 (`charcoal_grill`, `grill`, `oven_bake`, `poach`, `saute`, `simmer`, `slow_cooker`); Group D in 14 (absent from `air_fryer`, `charcoal_grill`, `oven_broil`, `smoker`). `smoker` is Group B only. Group C records are mostly dish-labelled (jerk, pozole, picadillo) or author-labelled, and `charcoal_grill`, `oven_broil` and `air_fryer` lack Group D. Each leaf states its own gap and negative searches.
4. **Safety flags for ground pork.** The safe minimum for this cut is 71 °C / 160 °F (carried in the frontmatter as `usda_safe_c: 71` and `usda_safe_f: 160`). Four leaves hold sources that print lower figures, recorded as printed and flagged in the record and evidence table: `charcoal_grill` record 5 (America's Test Kitchen Thai-style burgers, 150 °F / 65 °C, with the source's own note that a higher temperature is safer), `smoker` record 1 (A Grill for All Seasons, 150 °F / 66 °C), `grill` record 4 (Food & Wine Chickie, 140–145 °F / 60–63 °C pull with 160 °F / 71 °C recommended) and `sous_vide` (six of seven baths at 57.2–65.5 °C, only Suvie at 71 °C / 160 °F). No USDA or Livsmedelsverket page was fetched in this pass; the 71 °C / 160 °F figure comes from the cut data contract and the leaf sources that print it.
5. **Boundary labels and thin sources**: boundary forms appear in `air_fryer` (meatballs and patties; Filipino and Thai dishes), `boil` (all soup cooks: browned-then-simmered, raw meatballs in broth, spoon-dropped mince), `braise` (ragùs and köttfärssås, short and long simmers), `charcoal_grill` and `grill` (burgers and meatballs), `oven_bake` (meatloaf and meatballs; mixed beef-pork records), `oven_broil` (broiled meatballs and patties, two with a simmer finish, Vietnamese dish records), `oven_roast` (köttfärslimpa, forloren hare, meatballs; four mixed-mince records), `pan_fry` (crumbled mince and patties), `pan_sear` (sear-then-oven, sear-then-simmer and shallow-fry hybrids), `poach` (meatballs poached in soups), `pressure_cooker` (loose mince, meatballs, mixed-mince Hackfleischtopf), `saute` (woks and stir-fries, one 2-minute coconut-milk simmer boundary), `simmer` (keema curries, picadillos, one beef-pork ragù, one cream sauce), `slow_cooker` (meatballs, menudo, pozole, chilli; Asian-style dishes by US, Australian and UK authors; one mixed pork-and-turkey record), `smoker` (meatloaf, Bacon Bomb, meatballs; one half-beef record), `sous_vide` (mostly mixed pork-and-veal or pork-and-beef meatballs) and `steam` (Cantonese and Chinese patties plus Italian, Spanish, Russian and Australian meatballs; Group B by publisher). Several Group A and Group C labels are dish-based with a boundary note on the author or publisher. `oven_broil` is the smallest leaf (5 records); its meal-kit and non-authored cards are stated in the leaf.
6. **No cross-cut URL overlaps found.** The tree-wide scan on 2026-12-21 found no URL from this cut on any other cut's `Inspired by` line and no URL shared between two leaves of this cut.
7. **No recipe in the cut file itself.**
