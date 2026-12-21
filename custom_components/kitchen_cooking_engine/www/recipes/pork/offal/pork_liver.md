<!-- KCE:CUT
type: cut
slug: pork_liver
name: Pork Liver
name_sv: Grislever
name_da: Svinelever
category: pork
meat: pig
cut_type: Other / Offal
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
- oven_roast
- pan_fry
- pan_sear
- poach
- pressure_cooker
- saute
- simmer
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
cooking_methods_researched: 16 # 2026-12-21: all 18 sibling methods surveyed in English, Spanish, French, Chinese, Vietnamese, Japanese, Korean, Polish, Czech, Russian and German. Leafed: air_fryer, boil, braise, charcoal_grill, grill, oven_bake, oven_roast, pan_fry, pan_sear, poach, pressure_cooker, saute, simmer, smoker, sous_vide, steam. Honest negatives (no leaf, below the 4-record floor): oven_broil and slow_cooker.
quality_assessed: 2026-12-21
rest_time_min: 2
rest_time_max: 5
carryover_temp_c: 2
culinary_groups: [A, B, C, D]
-->
# Pork Liver — Cut Overview

## Cut profile

Pork liver is a large, bilobed organ weighing 1–1.5 kg whole, commonly sold pre-sliced into 6–12 mm portions. It is milder, slightly sweeter and more delicate than beef liver — a paler chestnut-brown with finer-grained structure and a thinner capsule. The lower iron intensity means it tolerates assertive aromatics (onion, sage, juniper, allspice, capers, paprika, vinegar) well. Because it contains almost no connective tissue or intramuscular fat, it cooks by direct heat applied to its surfaces: a hard sear develops a browned exterior while the centre stays as moist as the chosen doneness allows. Overcooking above **75 °C (167 °F)** produces a dry, grainy, strongly mineral result. The traditional European preparation — a brief milk soak to mellow the iron, a dusting of flour, a sear in fat — appears across French, Italian, British and Scandinavian traditions.

**Cut-form caution and negatives.** The cut form is fresh pork liver, whole or sliced. Sixteen methods have a leaf. Pâté, leverpostej and liverwurst are the minced, baked or steamed loaf form — a declared boundary form, not the cut itself — and appear in `oven_bake` (records 1–9), `pressure_cooker` (2 of 4), `smoker` (record 4), `sous_vide` (4 of 6) and `steam` (3 of 5). Other boundary records are declared in their leaves and gathered in Open gaps. Two sibling methods have **no leaf**: `oven_broil` and `slow_cooker` — see the Method sweep and Open gaps. They are not in `methods:`. One record sits outside Culinary Groups A–D and is declared: `simmer` record 6 (Whats4eats, candinga Hondureña, Honduras).

**Relationship to `liver_pork`.** Both `pork_liver` and `liver_pork` describe the same organ. Ten record URLs in the four rebuilt leaves already sit in `liver_pork-*` leaves: `braise` records 1–4, `oven_bake` records 1–4, `pan_fry` record 5 and `pan_sear` record 5. They are kept and declared. All new web URLs in this pass are tree-unique.

**Temperature target**: the `well_done` band (68–77 °C, target 71 °C / 160 °F; `usda_safe_c: 71` / `usda_safe_f: 160`) is the cut's band. Pork liver is raw pork and must reach the 71 °C minimum. The band is supported only by scattered single figures: `oven_bake` centres 70–90 °C, `grill` record 5 target 71 °C, `charcoal_grill` record 3 160 °F / 71 °C, `saute` record 1 160 °F / 71 °C safety target, `smoker` record 4 72 °C, `poach` record 7 74 °C target, `air_fryer` 70 °C and at least 71 °C (the 70 °C figures sit just under the minimum). Most records print no internal figure at all, and several carried book records print pull bands far below 71 °C. Carryover in thin slices is 1–2 °C (the file's `carryover_temp_c` is 2 °C), so pull early if a pink centre is wanted. The doneness gap from the old cut stays open.

**Numeric convention.** For this cut a numeric source states a pull (or core-check) figure and a separate served or rested temperature. A single pull, core or bath figure without a served figure is recorded as a source with a pull/core or bath figure, not a numeric source. **Nine records in the whole cut are numeric**: `grill` record 5 (Savori Urbane, fetched: stop at 65–66 °C with 4–5 °C carryover to the 71 °C target) and the carried-over book or column citations in `pan_fry` records 1–4 (Hazan, Bourdain, Jaffrey, Nordström; pull 60–66 °C, served 62–68 °C, no URL) and `pan_sear` records 1–4 (Henderson, Pizarro, Nilsson, Henry; pull 56–63 °C, served 59–65 °C, no URL). Because those carried book records print a pull-plus-served pair, `pan_fry` and `pan_sear` open `## Temperature consensus` on them; the other 14 leaves keep `## Temperature evidence — the consensus gate is not met`. The cut states plainly that these eight figures are book citations, not fetched pages, and that both carried bands sit below the 71 °C minimum. Across the cut, 13 further records carry a single pull or core figure, 5 carry only a bath figure (6 bath figures in all; one `sous_vide` record is counted as both the single figure and a bath record), and 74 print no meat temperature (9 + 13 + 5 + 74 = 101).

**Probe placement**: insert the probe into the thickest part of the lobe or slice, away from the bile ducts and major blood vessels. For thin slices, probe from the side edge into the centre.

## Styckesprofil

Grislever är ett tvålovat organ som säljs helt eller färdigskuret i tunna skivor. Den är ljusare och sötare än nötlever, med finare cellstruktur och tunnare hölje, och den låga järnhalten gör att den klarar kraftiga kryddor som lök, salvia, enbär, kapris och paprika. Levern har varken fett eller bindväv, så den tillagas av ytvärme: snabb bryning som ger färg medan mitten förblir mjuk. Den klassiska metoden — kort mjölkbad, vänd i mjöl, bryn i fett — gäller i svensk husmanskost likaväl som i fransk och italiensk. Fyra metoder finns nu: pannstek och plancha där de bokbaserade källorna tar ut vid 56–66 °C, bräsering i 40 minuter till 2 timmar, och ugnsbakad pastej där källorna anger 70 °C, 75 °C och i ett danskt recept 80–90 °C. Vid 60–65 °C är mitten rosa och mjuk; vid 71 °C är den fast; vid 75–77 °C blir den torr och grynig. Eftervärmen i tunna skivor är bara 1–2 °C.

## Summary

Sixteen leaves record 101 source recipes for pork liver across Culinary Groups A, B, C and D, plus one declared record outside A–D. The largest sets are braising, oven-baking and pan-frying (9 records each), then pan-searing (8), poaching (7), boiling, charcoal grilling, grilling, sautéing, simmering and sous-vide (6 each), air-frying, oven-roasting and steaming (5 each), and pressure-cooking and smoking (4 each). Every leaf meets the 4-record floor; `pressure_cooker` and `smoker` sit at the floor.

## Temperature evidence

| Leaf | Records | Groups | Numeric sources (pull + served) | Other single pull/core figures | Bath figures | No figure | Stated targets |
|---|---|---|---|---|---|---|---|
| Air Fryer | 5 | A, B, D | 0 | 2 | 0 | 3 | 70 °C centre (record 1); at least 71 °C centre (record 2); "a little less done" preference, flagged (record 5) |
| Boil | 6 | A, D | 0 | 0 | 0 | 6 | none stated |
| Braise | 9 | A, B, C, D | 0 | 0 | 0 | 9 | none stated |
| Charcoal Grill | 6 | A, B | 0 | 1 | 0 | 5 | 160 °F / 71 °C (record 3) |
| Grill | 6 | B, D | 1 (record 5, Savori Urbane: stop 65–66 °C, 4–5 °C carryover to the 71 °C target) | 0 | 0 | 5 | 65–66 °C stop + carryover to 71 °C (record 5); "mai în sânge" pink cue, flagged (record 5) |
| Oven Bake | 9 | A, B, D | 0 | 6 | 0 | 3 | 70 °C (record 1); 80–90 °C (record 2); about 75 °C (record 3); 75 °C (record 4); 160 °F / 71 °C (record 8); 165 °F / 74 °C (record 9) |
| Oven Roast | 5 | B, D | 0 | 0 | 0 | 5 | none stated |
| Pan Fry | 9 | A, B, D | 4 (records 1–4, carried book citations, no URL: pull 60–66 °C, served 62–68 °C — flagged below 71 °C) | 0 | 0 | 5 | 60–66 °C pull / 62–68 °C served (records 1–4, carried citations, flagged) |
| Pan Sear | 8 | A, B, C, D | 4 (records 1–4, carried book and column citations, no URL: pull 56–63 °C, served 59–65 °C — flagged below 71 °C) | 0 | 0 | 4 | 56–63 °C pull / 59–65 °C served (records 1–4, carried citations, flagged) |
| Poach | 7 | A | 0 | 1 | 0 | 6 | 74 °C / 165 °F core target held 1 min (record 7); water held at 60–70 °C (record 1) and 80–90 °C (record 2); pink cue, flagged (record 6) |
| Pressure Cooker | 4 | A | 0 | 0 | 0 | 4 | none stated |
| Saute | 6 | A | 0 | 1 | 0 | 5 | 160 °F / 71 °C safety target (record 1); pinkish "in the middle" cues, flagged (records 3 and 5) |
| Simmer | 6 | A, D (+1 outside A–D) | 0 | 0 | 0 | 6 | none stated |
| Smoker | 4 | A, D | 0 | 1 | 0 | 3 | 72 °C core at the end of the poach (record 4) |
| Sous Vide | 6 | A, B | 0 | 1 | 6 | 0 | baths 78 °C 90 min, 78 °C 60 min, 76 °C 70 min, 63 °C 4 h (145 °F, also the single figure) and 60 °C 2 h — both low baths flagged — and 74 °C 20–30 min |
| Steam | 5 | A | 0 | 0 | 0 | 5 | none stated |

No leaf meets the 3-numeric-source gate on fetched pages. `pan_fry` and `pan_sear` open `## Temperature consensus` on their 4 carried book or column records each (the gate is met on the records as written; the figures are not from fetched pages and sit below the 71 °C minimum). The other 14 leaves keep `## Temperature evidence — the consensus gate is not met`. Across the cut, 9 records are numeric, 13 carry a single pull or core figure, 5 carry only a bath figure, and 74 print no meat temperature (9 + 13 + 5 + 74 = 101). The figures are not averaged across leaves.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Air Fryer | `pork_liver-air_fryer.md` | 5 sources (Portuguese ×1 and Spanish ×1 = B ×2; Russian ×2 = D ×2; Taiwanese iCook ×1 = A ×1), Groups A, B, D, 2 pull/core figures, 0 numeric — collection floor met (Portuguese iscas, two Russian sour-cream air-fryer pot braises, Taiwanese marinated cubes, Spanish onion liver; record 5 "a little less done" flagged), Group C absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Boil | `pork_liver-boil.md` | 6 sources (Japanese ×1, Vietnamese ×1, Chinese ×2 and Korean ×1 = A ×5; Danish ×1 = D ×1), Groups A, D, 0 pull/core figures, 0 numeric — collection floor met (Japanese yude liver, Vietnamese gan heo luộc, two Chinese white-cut and Sichuan water-boiled liver records, Korean rice-cooker liver, Danish Finker; records 4–6 boundary calls stated in the leaf), Groups B and C absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Braise | `pork_liver-braise.md` | 9 sources (British ×2, Italian ×1, East Indian ×1 and Japanese ×1 = A ×2, B ×3; Danish ×1, Hungarian ×1 and Polish ×1 = D ×3; Jamaican ×1 = C ×1), Groups A, B, C, D, 0 pull/core figures, 0 numeric — collection floor met (4 carried records kept and declared as overlaps; five new records added; records 7–9 boundary notes stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Charcoal Grill | `pork_liver-charcoal_grill.md` | 6 sources (Italian ×5 = B ×5; Filipino ×1 = A ×1), Groups A, B, 1 pull/core figure, 0 numeric — collection floor met (four Tuscan fegatelli in caul fat over embers, a Spanish-edition grilled liver, a Filipino pork-and-liver skewer; ember-option and fuel boundaries stated in the leaf), Groups C and D absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Grill | `pork_liver-grill.md` | 6 sources (Czech ×2, Bulgarian ×1, Polish ×1 and Romanian ×1 = D ×5; German site ×1 = B ×1), Groups B, D, 1 numeric (record 5, Savori Urbane), 0 single pull figures, 0 bath figures, 5 none — collection floor met (five D records and one Swiss-style B record; record 5 pink cue flagged), Groups A and C absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Oven Bake | `pork_liver-oven_bake.md` | 9 sources (Swedish ×1 and Danish ×2 = D ×3; French ×2, Belgian French ×1 and Australian publication of a French pâté ×1 = B ×4; two Vietnamese-style pâtés = A ×2), Groups A, B, D, 6 pull/core figures, 0 numeric — collection floor met (all nine records are pâté, the pâté boundary form; records 5–9 added this pass; record 8 thin collection and record 9 pork-liver option stated in the leaf), Group C absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Oven Roast | `pork_liver-oven_roast.md` | 5 sources (Russian ×3 = D ×3; French ×1 and Italian ×1 = B ×2), Groups B, D, 0 pull/core figures, 0 numeric — collection floor met (three Russian cream-sauce bakes, a whole French caul-wrapped liver, Italian Trieste-style caul parcels; records 1–3 pan-browned first, stated in the leaf), Groups A and C absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Pan Fry | `pork_liver-pan_fry.md` | 9 records (carried book citations Italian ×1, French-American ×1, Indian ×1 and Swedish ×1 = A ×1, B ×2, D ×1, no URL; earlier fetched Chinese ×1 = A ×1; four added fetched records: German ×1 and French ×1 = B ×2, Russian ×2 = D ×2), Groups A, B, D, 4 numeric (carried book citations records 1–4, no URL; pull 60–66 °C, served 62–68 °C, flagged), 0 single, 0 bath, 5 none — collection floor met (record 5 Omnivore's Cookbook stir-fry declared a saute border; records 6–9 floured skillet fries), Group C absent (stated in the leaf), `## Temperature consensus` (2026-12-21) |
| Pan Sear | `pork_liver-pan_sear.md` | 8 records (carried book and column citations British ×2, Spanish ×1, Swedish ×1 = B ×3, D ×1, no URL; earlier fetched Cuban ×1 = C ×1; three added fetched records: Vietnamese ×2 = A ×2, Spanish ×1 = B ×1), Groups A, B, C, D, 4 numeric (carried book citations records 1–4, no URL; pull 56–63 °C, served 59–65 °C, flagged), 0 single, 0 bath, 4 none — collection floor met (records 6–8 added; "al gusto" and pork-option boundaries stated in the leaf), `## Temperature consensus` (2026-12-21) |
| Poach | `pork_liver-poach.md` | 7 sources (Taiwan ×4, mainland China ×1, Singaporean Chinese ×1 and Hong Kong ×1 = A ×7), Groups A, 1 pull/core figure, 0 numeric — collection floor met (below-boiling water steeps 60–90 °C, soy-seasoned steeps, claypot residual-heat soup, quick-poach noodle soup; record 6 pink cue flagged), Groups B, C and D absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Pressure Cooker | `pork_liver-pressure_cooker.md` | 4 sources (Chinese ×2 and Vietnamese ×2 = A ×4), Groups A, 0 pull/core figures, 0 numeric — collection floor met (two whole-liver pressure braises, two pressure-steamed pâtés; pâté boundary form stated in the leaf), Groups B, C and D absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Saute | `pork_liver-saute.md` | 6 sources (Chinese ×3, Thai ×2 and Singaporean ×1 = A ×6), Groups A, 1 pull/core figure, 0 numeric — collection floor met (six Asian stir-fries; pink cues flagged, stated in the leaf), Groups B, C and D absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Simmer | `pork_liver-simmer.md` | 6 sources (Goan ×2, Filipino ×1 and Ilocano ×1 = A ×4; Norwegian ×1 = D ×1; Honduran ×1 outside A–D), Groups A, D (+1 declared outside A–D), 0 pull/core figures, 0 numeric — collection floor met (Goan sorpotel, Filipino higadillo, Ilocano igado, Norwegian liver in cream sauce, Honduran candinga; records 4–5 short-finish boundaries stated in the leaf), Groups B and C absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Smoker | `pork_liver-smoker.md` | 4 sources (Japanese ×3 = A ×3; Polish ×1 = D ×1), Groups A, D, 1 pull/core figure, 0 numeric — collection floor met (three Japanese home-smoked pork liver records and one Polish smoked pâté; record 4 pâté boundary form stated in the leaf), Groups B and C absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Sous Vide | `pork_liver-sous_vide.md` | 6 sources (German ×3 and American ×1 = B ×4; Japanese ×1 and Taiwanese ×1 = A ×2), Groups A, B, 1 pull/core figure, 6 bath figures, 0 numeric — collection floor met (four liverwurst records, three by the same German author; a Japanese 60 °C bath; a Taiwanese soy-glazed liver; two low baths flagged, stated in the leaf), Groups C and D absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Steam | `pork_liver-steam.md` | 5 sources (Taiwan ×1, mainland China ×1 and Vietnamese ×3 = A ×5), Groups A, 0 pull/core figures, 0 numeric — collection floor met (soy-steamed whole liver in an electric cooker, steamed liver with lean pork, three Vietnamese steamed pâtés; pâté boundary form stated in the leaf), Groups B, C and D absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Reviewer sign-off | Reviewer round 2 signed off 2026-12-21 — cut and 16 leaves conform; no blocking items (round 1: 4 mechanical items — Summary tally missing sous-vide, grill Group A removed, oven_bake pâté range widened to records 1–9, 71 °C support list expanded; applied; round 2: 0 items, signed off) |

## Names for this cut in other languages — reference index

| Group | Language / region | Name | What the source says it is | Status |
|-------|-------------------|------|----------------------------|--------|
| D | Swedish | grislever; fläsklever | The cut's `name_sv` is `Grislever`; `pan_fry` record 4 (*Stekt Fläsklever med Lingon*) and `pan_sear` record 3 (*Seared Fläsklever*) print *fläsklever* | this cut |
| D | Danish | svinelever; leverpostej; Finker | `braise` record 4 (*Helstegt svinelever*), `oven_bake` records 1–3 (*leverpostej*), `boil` record 6 (*Finker*) | this cut |
| B | French | foie de porc; pâté de foie de porc | `pan_fry` record 7 (*Foie de porc poêlé aux oignons*), `oven_roast` record 4 (*Foie de porc au four*), `oven_bake` records 5–6 (*Pâté de foie de porc*) | this cut |
| B | Italian | fegato di maiale; fegatelli; fegato alla triestina | `pan_fry` record 1 (*Fegato di Maiale alla Salvia*), `charcoal_grill` records 1–4 (*fegatelli*), `oven_roast` record 5 (*Fegato alla triestina*) | this cut |
| B | Spanish | hígado de cerdo; hígado encebollado | `pan_sear` record 2 (*Hígado de Cerdo a la Plancha*), `pan_sear` record 8 (*Filetes de hígado a la plancha aliñados*), `air_fryer` record 5 (*Hígado encebollado en freidora de aire*) | this cut |
| B | Portuguese | iscas | `air_fryer` record 1 (*Fígado (iscas) na airfryer*) | this cut |
| D | Russian | свиная печень | `pan_fry` records 8–9, `oven_roast` records 1–3 (*Свиная печень в духовке*), `air_fryer` records 2–3 | this cut |
| D | Polish | wątróbka wieprzowa | `braise` record 6 (*Wątróbka wieprzowa duszona z cebulką*), `grill` record 3 (*Wątróbka z grilla*) | this cut |
| D | Hungarian | sertésmájpörkölt | `braise` record 5 (*Sertésmájpörkölt*) | this cut |
| D | Czech | vepřová játra | `grill` records 1 and 4 (*Vepřová játra na grilu*, *Marinovaná vepřová játra na grilu*) | this cut |
| D | Bulgarian | черен дроб на скара | `grill` record 2 (*Черен Дроб на Скара*) | this cut |
| D | Romanian | ficat de porc | `grill` record 5 (*Ficat de porc sau vitel prajit la tigaie sau gratar*) | this cut |
| B | German | Leberspieße; Leberwurst | `grill` record 6 (*Leberspieße nach schweizer Art*), `sous_vide` records 1–4 (*Leberwurst*) | this cut |
| A | Chinese | 炒猪肝; 卤猪肝; 五香卤猪肝; 白切猪肝; 水煮豬肝; 鹽水豬肝; 醬滷豬肝; 滷豬肝 | `pan_fry` record 5, `pressure_cooker` records 1–2, `boil` records 3–4, `poach` records 2–5, `steam` record 1 | this cut |
| A | Japanese | ゆでレバー; 豚レバーの燻製; レバーの燻製; 豚レバー低温調理 | `boil` record 1, `smoker` records 1–2, `sous_vide` record 5 | this cut |
| A | Korean | 돼지 간 삶기 | `boil` record 5 (*밥솥으로 돼지 간 삶기*) | this cut |
| A | Vietnamese | gan heo luộc; gan heo ngũ vị áp chảo; gan heo cháy tỏi; pate gan heo | `boil` record 2, `pan_sear` records 6–7, `oven_bake` record 9, `steam` records 3–5 | this cut |
| A | Filipino | atay; higadillo; igado | `charcoal_grill` record 6 (*Pork and Liver Barbecue on Stick*, *atay*), `simmer` records 3–4 (*Pork Higadillo*, *Igado*) | this cut |

**Evidence and caveats.** The rows are taken from pages fetched in the leaves named above (2026-12-21, plus earlier passes for the carried records). Names are recorded only where a source in a leaf prints them at record level. Search-only terms and rejected leads are not listed.

## Method sweep (2026-12-21)

The sibling method list (18 ids) was swept in English, Spanish, French, Chinese, Vietnamese, Japanese, Korean, Polish, Czech, Russian and German, with one agent per candidate leaf. Sixteen methods have a leaf: `air_fryer`, `boil`, `braise`, `charcoal_grill`, `grill`, `oven_bake`, `oven_roast`, `pan_fry`, `pan_sear`, `poach`, `pressure_cooker`, `saute`, `simmer`, `smoker`, `sous_vide` and `steam`.

**Two methods are honest negatives and have no leaf: `oven_broil` and `slow_cooker`.** For `oven_broil` only 2 marginal records exist (Snug Valley Farm chopped pork liver spread; a Grillfuerst oven-grill variant of a pan-fry); most broiled-liver recipes use calf's, beef or chicken liver or are a braise-then-broil finish. For `slow_cooker` only 1 weak tree-unique record exists (The Whisking Kitchen); the two real pork-liver slow-cooker recipes (Lovefoodies, Krumpli) already sit in the tree and were not duplicated. Both methods are below the 4-record floor, so they are not in `methods:`.

**All 16 leafed methods have a leaf, and no leaf is below the 4-record floor** (the smallest, `pressure_cooker` and `smoker`, hold 4 records; `braise`, `oven_bake` and `pan_fry` hold 9).

## What this pass changed (2026-12-21)

- Cut: added the Summary, the 16-row temperature evidence table, the 16-row status table with a reviewer row, the language reference index, the Method sweep and this pass summary; rewrote the Cut profile and Open gaps; removed the old bullet link list and the old Open gaps; `## Styckesprofil` stays byte-identical to HEAD.
- Frontmatter: `methods:` rose from 4 to 16 sorted ids (the 2 negatives are documented, not listed); `culinary_groups: [A, B, C, D]` added; `cooking_methods_researched: 16` with the 2026-12-21 sweep comment; `quality_assessed: 2026-12-21`; `name_sv: Grislever`, `usda_safe_c: 71`, `usda_safe_f: 160`, `recommended_doneness: well_done`, doneness, rest and carryover keys kept.
- Leaves rebuilt: `braise` 4 → 9 (five new records), `oven_bake` 4 → 9 (five new pâté records), `pan_fry` 5 → 9 (four new records; the 4 carried book records have no URL), `pan_sear` 5 → 8 (three new records; the 4 carried book records have no URL). Their `## Styckesprofil` sections stay byte-identical to HEAD.
- Leaves written: `air_fryer` 5, `boil` 6, `charcoal_grill` 6, `grill` 6, `oven_roast` 5, `poach` 7, `pressure_cooker` 4, `saute` 6, `simmer` 6, `smoker` 4, `sous_vide` 6, `steam` 5.
- Dedup: no URL repeats within the cut; **10 pre-existing cross-cut overlaps** with `liver_pork-*` leaves, all kept and declared: `braise` records 1–4 with `liver_pork-braise.md`, `oven_bake` records 1–4 with `liver_pork-oven_bake.md`, `pan_fry` record 5 with `liver_pork-pan_fry.md`, `pan_sear` record 5 with `liver_pork-pan_sear.md`. All new web URLs are tree-unique.
- Every leaf has `culinary_groups`, Tree position (full paths), Styckesprofil (label `Grislever`; rebuilt leaves keep their HEAD text), Summary, What makes this method special, a temperature section with the consensus-gate wording, a search log with negative searches and the closing `> ✅ **CONFORMS TO TOR**` marker. Records: 101 (93 on distinct record URLs + 8 carried book citations with no URL).

## Open gaps

1. **Two methods are honest negatives; every leafed method meets the floor.** All 16 leaves hold 4–9 records. `oven_broil` and `slow_cooker` have no leaf: only 2 marginal and 1 weak valid tree-unique record exist, below the 4-record floor (see the Method sweep). They are not in `methods:`.
2. **Numeric evidence rests on carried-over book records.** The cut holds 9 numeric records: `grill` record 5 (Savori Urbane, fetched: stop at 65–66 °C with 4–5 °C carryover to the 71 °C target) and the 8 carried book or column citations in `pan_fry` records 1–4 (pull 60–66 °C, served 62–68 °C) and `pan_sear` records 1–4 (pull 56–63 °C, served 59–65 °C), which have no URL and are not re-verified. `pan_fry` and `pan_sear` open `## Temperature consensus` on those carried records; the other 14 leaves keep `## Temperature evidence — the consensus gate is not met`. Thirteen further records carry a single pull or core figure, 5 carry only a bath figure, and 74 print no meat temperature (9 + 13 + 5 + 74 = 101).
3. **Doneness gap stays open.** Only scattered single endpoints reach or approach the `well_done` target (71 °C): `oven_bake` centres 70–90 °C, `grill` record 5 target 71 °C, `charcoal_grill` record 3 160 °F / 71 °C, `saute` record 1 160 °F / 71 °C safety target, `smoker` record 4 72 °C, `poach` record 7 74 °C target, `air_fryer` 70 °C and at least 71 °C (the 70 °C figures sit just under the minimum). Most records print no internal figure.
4. **Group coverage is uneven.** Group A in 14 leaves (all except `oven_roast` and `grill`); Group B in 9 (`air_fryer`, `braise`, `charcoal_grill`, `grill`, `oven_bake`, `oven_roast`, `pan_fry`, `pan_sear`, `sous_vide`); Group C in 2 (`braise`, `pan_sear`); Group D in 9 (`air_fryer`, `boil`, `braise`, `grill`, `oven_bake`, `oven_roast`, `pan_fry`, `simmer`, `smoker`). Group A only: `poach`, `pressure_cooker`, `saute`, `steam`; Group B only: `sous_vide`. One record sits outside A–D and is declared: `simmer` record 6 (Whats4eats, candinga Hondureña, Honduras).
5. **Safety and flagged low figures.** Pork liver is raw pork; the cut keeps `usda_safe_c: 71`, `usda_safe_f: 160`, `recommended_doneness: well_done` (band 68–77 °C, target 71 °C / 160 °F), rest 2–5 min and carryover 2 °C. Low or soft figures are recorded as printed and flagged in the leaves, evidence table and here: `pan_fry` carried pull 60–66 °C / served 62–68 °C and `pan_sear` carried pull 56–63 °C / served 59–65 °C (both below the 71 °C minimum and below the well_done minimum 68 °C); `grill` record 5 pink "mai în sânge" cue; `air_fryer` record 5 "a little less done" preference; `poach` record 6 "should be pink" cue; `saute` records 3 and 5 pinkish cues and record 2 no-blood cue; `sous_vide` low baths 60 °C (kunnogohan) and 63 °C (Matt the Butcher) below 71 °C; `smoker` records 1–3 print no internal figure.
6. **Boundary forms.** Cut form is fresh pork liver, whole or sliced. Pâté, leverpostej and liverwurst are the minced loaf boundary form: `oven_bake` records 1–9, `pressure_cooker` records 3–4, `smoker` record 4, `sous_vide` records 1–4, `steam` records 3–5. Other boundaries declared in the leaves: `pan_fry` record 5 poached-then-wok stir-fry; `pan_sear` record 7 printed pork option and record 8 "al gusto" amounts; `simmer` records 1–4 add pork meat and records 4–5 are short finishes; `air_fryer` records 2–3 covered air-fryer pot braises and records 4–5 community cards with "to taste" seasonings and a header-time mismatch; `boil` record 4 Sichuan shuǐzhǔ slices in broth, record 5 rice-cooker cycle, record 6 mixed liver and heart; `charcoal_grill` records 3–4 count ember options inside pan or guide pages, record 6 mixed-meat skewer with no fuel named, records 1–4 Tuscan fegatelli in caul fat; `grill` record 3 and record 5 counted on printed pork options, record 6 pan-first hybrid; `oven_roast` records 1–3 pan-brown before baking in cream sauce, record 4 whole 1 kg liver, record 5 slices in caul fat; `poach` records 4–5 soy-seasoned barely-bubbling steeps and records 6–7 sliced liver; `saute` all six Asian stir-fries; `pressure_cooker` record 2 thin share page and record 4 mixed pork/chicken liver; `smoker` records 1–3 Japanese home-smoking (one essay-style note post); `sous_vide` three German liverwurst by the same author; `steam` record 1 electric-cooker steam with no printed time and record 2 "适量" quantities; `oven_bake` record 8 personal collection with placeholder tokens; `braise` record 7 glaze edge with sugar in step not list, record 8 beef stock in step not list, record 9 newspaper feature with "a small amount" oil.
7. **Carried-over records.** `pan_fry` records 1–4 and `pan_sear` records 1–4 are earlier book or column citations kept as written, with no URL and not re-verified. `braise` records 1–4 and `oven_bake` records 1–4 are earlier fetched records kept as written.
8. **Ten cross-cut overlaps with `liver_pork-*` leaves.** All pre-existing and kept: `braise` records 1–4 (Krumpli, Antonio Carluccio Foundation, East Indian Recipes, slagtehuse.dk) with `liver_pork-braise.md`; `oven_bake` records 1–4 (Gustavs Kitchen, Lausenheim, Nordic Food Living, Taste of France) with `liver_pork-oven_bake.md`; `pan_fry` record 5 (omnivorescookbook.com) with `liver_pork-pan_fry.md`; `pan_sear` record 5 (recetacubana.com) with `liver_pork-pan_sear.md`. No duplicate URL inside the cut; all new URLs are tree-unique.
9. **Thin leaves and sources.** `pressure_cooker` and `smoker` sit at the 4-record floor. `sous_vide` record 5 prints no quantities; `pressure_cooker` record 2 is a thin share page; `steam` record 2 gives all amounts as "适量"; `pressure_cooker` records 2–4 are small or mixed-liver corpora.
10. **No verified safe-temperature authority fetched in this pass.** The 71 °C / 160 °F minimum and the well_done band come from the cut's data contract (`usda_safe_c: 71`, `usda_safe_f: 160`, `well_done` band 68–77 °C) and from leaf sources that print them; no USDA or Livsmedelsverket page for pork liver was fetched.
11. No recipe in the cut file itself.
