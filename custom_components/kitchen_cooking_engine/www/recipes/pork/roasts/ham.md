<!-- KCE:CUT
type: cut
slug: ham
name: Ham
name_sv: Skinka
name_da: Skinke
category: pork
meat: pig
cut_type: Roasts
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- air_fryer
- boil
- braise
- charcoal_grill
- grill
- oven_bake
- oven_roast
- poach
- pressure_cooker
- simmer
- slow_cooker
- smoker
- sous_vide
- steam
doneness:
- name: medium
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 66
  max_f: 150
  usda_safe: true
- name: well_done
  target_c: 71
  target_f: 160
  min_c: 68
  min_f: 155
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
cooking_methods_researched: 14 # 2026-12-21: all 18 sibling methods surveyed (English, with Swedish, Danish, Norwegian, Finnish, German, French, Dutch, Polish and Chinese searches across the leaves). Leafed: air_fryer, boil, braise, charcoal_grill, grill, oven_bake, oven_roast, poach, pressure_cooker, simmer, slow_cooker, smoker, sous_vide, steam. Honest negatives (no leaf, below the 4-record floor): oven_broil, pan_fry, pan_sear, saute.
quality_assessed: 2026-12-21
rest_time_min: 15
rest_time_max: 30
carryover_temp_c: 8
culinary_groups: [A, B, C, D]
-->
# Ham — Cut Overview

## Cut profile

Ham is the hind leg of the pig — the biceps femoris and surrounding muscles of the upper rear limb — cured with salt, smoke, or both before being sold. The cut runs from the aitch bone (hip socket) down to and including the shank. Curing transforms the leg into a firm, dense joint with a pronounced savoury-sweet flavour and a characteristic mahogany rind once cooked, and many hams are smoked after curing.

**Two sold forms.** The cut's records cover both. (1) **Raw-cured (uncooked) ham** — British *gammon*, Swedish *rimmad julskinka*, Danish *juleskinke*, Finnish *joulukinkku*, German *Schinken* — must be cooked through: the USDA minimum is 63 °C / 145 °F and Swedish practice specifies 72 °C / 162 °F for a cooked ham. (2) **Fully cooked (ready-to-eat) ham** — smoked and pasteurised during commercial curing — only needs warming through (55–63 °C / 130–145 °F) and a glaze. Both forms sit in this cut; the doneness model gives one `well_done` target (68–77 °C, target 71 °C / 160 °F) for both, which is the cut's main structural gap (see Open gaps).

**Cut-form caution and sibling cuts.** This cut is the cured or smoked hind-leg joint. Two sibling cut files cover the neighbouring forms and are not counted here: `pork/ham/cured_ham.md` (*Rökt skinka* — pre-cooked ham, heated through to its `heated_through` band 57–63 °C) and `pork/ham/fresh_ham.md` (*Färsk skinka* — the raw, uncured leg). Ham steaks and slices are a different format and are not core records. Fourteen methods have a leaf; four sibling methods have **no leaf**: `oven_broil`, `pan_fry`, `pan_sear` and `saute` (see the Method sweep and Open gaps). They are not in `methods:`. Every record sits inside Culinary Groups A–D (A ×9, B ×59, C ×10, D ×47). Many records are declared boundaries and are gathered in Open gaps.

**Relationship to sibling cuts and overlaps.** One record URL is a pre-existing cross-cut overlap: `oven_roast` record 5 (Kawaling Pinoy, `https://www.kawalingpinoy.com/filipino-style-pineapple-glazed-ham`) also stands in `pork/ham/cured_ham-oven_roast.md` record 4. It was carried from HEAD, is kept and is declared. All other 124 record URLs are tree-unique across the recipe tree (checked 2026-12-21); no duplicate URL inside the cut.

**Temperature target.** The cut's band is `well_done` (**68–77 °C, target 71 °C / 160 °F**; `usda_safe_c: 63` / `usda_safe_f: 145`), with a declared `medium` band 60–66 °C. The raw-cured records cluster at 70–75 °C (Nordic-leaved records print 62–77 °C and British-leaved records 60–75 °C); figures at or below the band minimum are flagged in their leaves. Fully cooked hams are warmed to 55–63 °C, below the band by design. The figures are not averaged across leaves.

**Numeric convention.** For this cut a numeric source states a pull (or core-check) figure and a separate served or rested temperature. A single pull, core or bath figure without a served figure is recorded as a source with a pull/core or bath figure, not a numeric source. **No record in the whole cut is numeric**: 0 records are numeric, 70 carry a single pull or core figure, 6 carry a bath figure (all in `sous_vide`), and 49 print no meat temperature (70 + 6 + 49 = 125). No leaf reaches the 3-source gate, so no leaf opens `## Temperature consensus`; all 14 leaves keep `## Temperature evidence — the consensus gate is not met`, and the old `ham-oven_roast` consensus section was replaced. The figures are not averaged across leaves.

**Probe placement**: insert the probe from the thick cut end (butt end) into the geometric centre of the largest lean muscle section, clear of the central bone and not resting the tip in a fat seam. Multiple muscle groups are separated by fat seams — avoid those. For fully cooked hams the probe confirms that the centre is warmed through.

**Glazing.** Glazing is universal across the traditions represented: sweet (maple syrup, brown sugar, honey, pineapple juice, fruit jam) balanced with a tangy counterpoint (mustard, citrus) and warm spice (cloves, allspice, cinnamon). The glaze is applied in the final 15–45 minutes at elevated heat (200–225 °C) and basted repeatedly to build a lacquered crust over the scored fat; Nordic *griljering* is a mustard-and-breadcrumb crust applied at the end. In many records the glaze is a separate finish stage counted on the primary cook.

## Styckesprofil

Skinka är grisens bakben — musklerna kring lårbenet — och säljs i svensk butik färsk, rimmad eller som färdigrökt julskinka. Hela benet väger flera kilo och är den stora steken på julbordet; den kan kokas eller ugnsbakas, och ytan griljeras med senap och ströbröd mot slutet. Färsk skinka är mörare och mildare än den rimmade och passar att ugnssteka till skivbar stek. Köttet är magert men segt om det får för hård värme, så det ska stekas länge på låg temperatur.

## Summary

Fourteen leaves record 125 source recipes for ham across Culinary Groups A, B, C and D. The largest sets are the air fryer (13 records), braise, oven bake and poach (10 each), boil, charcoal grill, oven roast, pressure cooker, simmer, slow cooker and smoker (9 each), steam (7), sous vide and grill (6 each). Every leaf meets the 4-record floor. Four methods are documented honest negatives with no leaf: `oven_broil`, `pan_fry`, `pan_sear` and `saute`. The cut holds 0 numeric records, 70 single pull or core figures, 6 bath figures and 49 records with no figure; no leaf opens a temperature consensus.

## Temperature evidence

| Leaf | Records | Groups | Numeric sources (pull + served) | Other single pull/core figures | Bath figures | No figure | Stated targets |
|---|---|---|---|---|---|---|---|
| Air Fryer | 13 | B, C, D | 0 | 11 | 0 | 2 | 70–75 °C (records 1, 2, 4–8, 10–13); record 1 prints 71 °C in the FAQ and 70 °C in the notes; record 4 62 °C (60 °C first check), flagged below the 63 °C floor and the band; record 8 about 75 °C after a 5 min rest |
| Boil | 9 | B, D | 0 | 6 | 0 | 3 | 70–75 °C (records 1–4); 63 °C / 145 °F safety floor only (record 7); 66 °C maximum, broth held at 80 °C (record 9) |
| Braise | 10 | A, B, C, D | 0 | 0 | 0 | 10 | none stated |
| Charcoal Grill | 9 | B, C, D | 0 | 7 | 0 | 2 | 65–68 °C (records 1, 6) and 65 °C / 55–60 °C (records 2, 3) at or below the 68 °C well-done minimum, flagged; 75–77 °C (record 4); 75 °C (record 7); 70–72 °C (record 8) |
| Grill | 6 | B, D | 0 | 5 | 0 | 1 | 68 °C (record 1); 71 °C (record 2); 135 °F / 57 °C, flagged below the 63 °C floor (record 3); 65 °C, flagged below the 68 °C minimum (record 5); 70 °C (record 6) |
| Oven Bake | 10 | B, D | 0 | 8 | 0 | 2 | 70–75 °C (records 1–6 and 9); 68 °C / 155 °F (record 8) |
| Oven Roast | 9 | A, B, C, D | 0 | 6 | 0 | 3 | 72 °C / 162 °F (record 1); 130 °F / 55 °C (record 2); 140 °F / 60 °C (record 5); 135 °F / 57 °C (record 6); 72 °C (record 7); 70 °C (record 8) |
| Poach | 10 | B, C, D | 0 | 5 | 0 | 5 | 71 °C / 160 °F (record 2); 70 °C held 2 min (record 3); 72 °C (record 7); 70 °C (records 8, 9) |
| Pressure Cooker | 9 | B, C, D | 0 | 5 | 0 | 4 | 75 °C minimum (record 4); 63 °C (record 5); 63 °C then 67 °C (record 7); about 63 °C (record 8); 70 °C or higher (record 9) |
| Simmer | 9 | A, B, C, D | 0 | 1 | 0 | 8 | 80–85 °C for the pork in the hock (record 1) |
| Slow Cooker | 9 | B, C, D | 0 | 6 | 0 | 3 | 71 °C / 160 °F (records 3, 5); 68 °C / 155 °F (record 4); 71–73 °C (record 6); 140 °F / 60 °C (record 7); 75 °C / 167 °F (record 8) |
| Smoker | 9 | B, D | 0 | 9 | 0 | 0 | 65–69 °C (records 1–4); 68–70 °C (record 9); 71–75 °C (records 5–8) |
| Sous Vide | 6 | B, D | 0 | 0 | 6 | 0 | baths 60–75 °C for 3–24 h; record 1 at 60 °C below the 63 °C floor, flagged; records 2–3 at 62–65.6 °C below the 68 °C well-done minimum, flagged |
| Steam | 7 | A, B | 0 | 1 | 0 | 6 | 70 °C final probe target with a 60 °C interim step (record 1) |

No leaf meets the 3-numeric-source gate on fetched pages. All 14 leaves keep `## Temperature evidence — the consensus gate is not met` and no leaf opens `## Temperature consensus`. Across the cut, 0 records are numeric, 70 carry a single pull or core figure, 6 carry a bath figure, and 49 print no meat temperature (70 + 6 + 49 = 125). The figures are not averaged across leaves.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Air Fryer | `ham-air_fryer.md` | 13 records (British ×8, South African ×1, Swedish/Danish-site ×4 = B ×8, C ×1, D ×4), Groups B, C, D, 11 pull/core figures, 0 numeric — collection floor met (12 raw-cured joints, record 13 a ready-cooked julskinka; record 4 62 °C flagged below the 63 °C floor and the band; record 1 prints 71 °C and 70 °C), Group A absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Boil | `ham-boil.md` | 9 records (Swedish ×4, Danish ×2 = D ×6; British ×2, French ×1 = B ×3), Groups B, D, 6 pull/core figures, 0 numeric — collection floor met (records 7–8 boil-then-glaze; record 9 French *rouelle de jambon* bound leg slice; records 1, 2, 4 and 6 publication-as-author; records 1, 2, 4, 6 and 8 no printed date; record 2's 72 °C disputed in comments), Groups A and C absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Braise | `ham-braise.md` | 10 records (British ×5, German ×2, Quebec ×1 = B ×7; South African ×1 = C ×1; Hong Kong ×1 = A ×1; Polish ×1 = D ×1), Groups A, B, C, D, 0 pull/core figures, 0 numeric — collection floor met (records 3–4 Kassler loin, record 5 ham hock, record 8 Hong Kong ham hock in yellow bean sauce Group A call, record 9 Polish fresh ham leg comparator, record 10 Quebec smoked picnic shoulder; record 6 short 45–60 min braise for 2 kg gammon), no internal temperatures in any record, `## Temperature evidence`, no consensus (2026-12-21) |
| Charcoal Grill | `ham-charcoal_grill.md` | 9 records (Sweden ×3, Finland ×2, Denmark ×2 = D ×7; British ×1 = B ×1; South African ×1 = C ×1), Groups B, C, D, 7 pull/core figures, 0 numeric — collection floor met (records 1–3 and 6 at or below the 68 °C well-done minimum, flagged; record 3 pre-cooked ham; record 2 grills then oven-finishes; records 5 and 7 fuel not named explicitly; record 8 kettle also called a smoker), Group A absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Grill | `ham-grill.md` | 6 records (British ×2, American ×2 = B ×4; Swedish ×2 = D ×2), Groups B, D, 5 pull/core figures, 0 numeric — collection floor met (records 2–4 fully cooked smoked hams warmed through; record 3 135 °F / 57 °C flagged below the 63 °C floor; record 5 65 °C flagged below the 68 °C minimum; records 1 and 5 Weber pages and record 4 Food Network UK counted on the gas set-up), Groups A and C absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Oven Bake | `ham-oven_bake.md` | 10 records (Swedish ×4, Norwegian ×2 = D ×6; British ×2, German-language ×2 = B ×4), Groups B, D, 8 pull/core figures, 0 numeric — collection floor met (enclosed wash: sealed foil parcel, loose foil cover or lid; records 9–10 fully cooked smoked hams; record 4 loose foil over water; record 7 date from page metadata), Groups A and C absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Oven Roast | `ham-oven_roast.md` | 9 records (Swedish ×2, Danish ×1 = D ×3; British ×1, Australian ×1, German ×1 = B ×3; Filipino ×1, Korean-American ×1 = A ×2; Jamaican ×1 = C ×1), Groups A, B, C, D, 6 pull/core figures, 0 numeric — record 5 pre-existing cross-cut overlap with `pork/ham/cured_ham-oven_roast.md` record 4; records 1–4 full URLs restored and re-fetched 2026-12-21, records 5–6 carried, records 7–9 new; record 6 Group A declared call; record 9 covered with water first hour (boundary); old consensus section replaced, `## Temperature evidence`, no consensus (2026-12-21) |
| Poach | `ham-poach.md` | 10 records (British ×3, French ×2 = B ×5; Caribbean dish call ×1 = C ×1; Swedish ×2, Danish ×1, Norwegian ×1 = D ×4), Groups B, C, D, 5 pull/core figures, 0 numeric — collection floor met (all ten raw-cured joints; boundary vs `boil`: gentle bare simmer and poach-led two-stage with a named finish; record 1's 85 °C is a water figure; record 3's 70 °C from the page FAQ; record 6 Group C declared call), Group A absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Pressure Cooker | `ham-pressure_cooker.md` | 9 records (British ×4 = B ×4; South African ×2 = C ×2; Swedish ×3 = D ×3), Groups B, C, D, 5 pull/core figures, 0 numeric — collection floor met (all raw cured gammon/julskinka; records 5–6 finish in oven or air fryer and records 1, 3, 4 offer an optional oven glaze, counted on the pressure stage; records 5 and 7–8 print 62–63 °C flagged below the 68 °C minimum; record 9 publication-as-author), Group A absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Simmer | `ham-simmer.md` | 9 records (Swedish ×1, Finnish ×2 = D ×3; American ×1, German dish ×1, Dutch ×1 = B ×3; South African ×1 = C ×1; Taiwanese ×1, mainland Chinese ×1 = A ×2), Groups A, B, C, D, 1 pull/core figure, 0 numeric — collection floor met (all nine are ham-hock, ham-bone or cured-ham-piece soups, a declared boundary; record 1 80–85 °C above the well-done band, hock cooked until it falls off the bone; record 5 Group B declared dish call), `## Temperature evidence`, no consensus (2026-12-21) |
| Slow Cooker | `ham-slow_cooker.md` | 9 records (British ×5 = B ×5; Haiti/US ×1, UK/Guadeloupe ×1 = C ×2; Swedish ×2 = D ×2), Groups B, C, D, 6 pull/core figures, 0 numeric — collection floor met (records 1–4 British gammon carried, records 5–9 new; record 7 pre-cooked US spiral ham 140 °F, Group C call, below the well-done band; record 8 Group C call and site's own sauce; record 9 bone-in gammon, no meat figure), Group A absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Smoker | `ham-smoker.md` | 9 records (Swedish ×4 = D ×4; British ×2, American ×2, German ×1 = B ×5), Groups B, D, 9 pull/core figures, 0 numeric — collection floor met (all raw-cured or home-cured joints, none pre-cooked; records 7–8 cure raw ham at home with pink salt; record 2 uses an indirect charcoal grill; record 6 steams in the smoker water pan 3 h first; records 3–4 leave amounts or weight unstated; records 4 and 9 on multi-option pages), Groups A and C absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Sous Vide | `ham-sous_vide.md` | 6 records (British ×3, American ×1 = B ×4; Swedish ×2 = D ×2), Groups B, D, 0 pull/core figures, 6 bath figures, 0 numeric — collection floor met (record 1 bath 60 °C below the 63 °C floor flagged; records 2–3 at 62–65.6 °C below the 68 °C minimum flagged; record 4 US pre-cooked boundary; record 6 counted on its circulator option), Groups A and C absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Steam | `ham-steam.md` | 7 records (British ×1, Swiss ×2 = B ×3; Taiwanese ×3, Japanese-author ×1 = A ×4), Groups A, B, 1 pull/core figure, 0 numeric — collection floor met (record 1 fan oven with added steam; records 2–3 Swiss Rollschinkli pure steam or steam-then-moist heat; records 4–7 dry-cured Jinhua ham 蜜汁火方; record 1 prints 60 °C then 70 °C; record 5 Japanese author, Chinese dish, declared A call; record 7 electric-cooker steaming with a "one bowl" measure), Groups C and D absent (stated in the leaf), `## Temperature evidence`, no consensus (2026-12-21) |
| Reviewer sign-off | Reviewer round 3 signed off 2026-12-21 — cut and 14 leaves conform; 0 blocking items (round 1: 7 items — 1 research, smoker record 2 temperature corrected to 66–68 °C, and 6 mechanical; round 2: 2 mechanical items — smoker derived ranges, cut profile and Open gaps band list; round 3: 4 small text-only mechanical items, applied by the Top agent as a round-3 correction and verified on disk — smoker/grill/air_fryer record numbers in the cut and two leaves, Boil status-row author/date wording — then signed off) |

## Names for this cut in other languages — reference index

An index kept for future passes. Only names printed at record level in the leaves (titles, Tradition lines or their "Verified language names" lines) are listed, except the cut's own catalog labels (`name_sv`, `name_da`).

| Group | Language / region | Name | What the source says it is | Status |
|-------|-------------------|------|----------------------------|--------|
| D | Swedish | *julskinka*, *rimmad skinka*, *färdigkokt skinka*, *kokt julskinka*, *griljering*, *griljera* | `oven_roast` records 1 and 7 (*Ugnsbakad Julskinka*; *rimmad skinka*), `boil` 1–4 (*Kokt julskinka*, *Kokt rimmad julskinka*), `air_fryer` 11–13 (*julskinka i airfryer*), `poach` 7–8, `smoker` 1–4 (*Rökt julskinka*), `sous_vide` 5–6, `pressure_cooker` 7–9, `oven_bake` 1–4, `charcoal_grill` 1–3 (*julskinka*, *färdigkokt skinka*); *griljering* is the mustard-and-breadcrumb crust | this cut; the cut's `name_sv` is `Skinka` (catalog label, not printed at record level) |
| D | Danish | *juleskinke*, *røget skinke*, *skinke*, *hamburgerryg*, *kogt skinke* | `oven_roast` 8 (*Juleskinke med sennepsgratinering*; *røget skinke*), `boil` 5–6 (*Kogt skinke*; *Skinke, bouillonkogt*), `poach` 9 (*Juleskinke*), `charcoal_grill` 6–7 (*røget skinke*; *hamburgerryg*; *Grillet skinke*) | this cut; the cut's `name_da` is `Skinke` |
| D | Norwegian | *juleskinke*, *rå skinke* | `oven_bake` 5–6 (*juleskinke*), `poach` 10 (*Ciderkokt juleskinke*); *rå skinke* named in the `oven_bake` search log | this cut |
| D | Finnish | *joulukinkku*, *kinkku*, *grillikinkku* | `charcoal_grill` 4 (*Grillattu joulukinkku*) and 5 (*Savustettu grillikinkku*; *kinkku*) | this cut |
| D | Polish | *szynka wieprzowa duszona* | `braise` 9 (braised pork ham, a declared fresh-ham comparator; Polish *szynka* = ham) | this cut, comparator |
| B | German | *Schinken*, *Schinkenbraten*, *Weihnachtsschinken*, *Prager Schinken*, *gepökelt*, *Senfkruste*; *Rollschinkli*, *Schinkli*, *Dämpfen*, *Heissluft Beschwaden*; *Kasslerbraten* | `oven_roast` 9 (*Weihnachtsschinken mit Ingwerkruste*; *Schinkenbraten*; *gepökelt*), `oven_bake` 9–10 (*Prager Schinken*; *Honigglasierter Weihnachtsschinken*), `smoker` 9 (*Weihnachtsschinken*; *Julskinka*), `steam` 2–3 (*Rollschinkli*; *Schinkli*; *Dämpfen*; *Heissluft Beschwaden*), `braise` 3–4 (*Kasslerbraten*, a smoked loin, declared boundary) | this cut |
| B | English — British | *gammon*, *gammon joint*, *smoked gammon joint*, *unsmoked gammon*, *cured ham* | nearly all British records (`air_fryer` 1–8, `boil` 7–8, `grill` 1 and 4, `poach` 1–3, `sous_vide` 1–3, `pressure_cooker` 1–4) | this cut |
| B | English — American / Australian | *ham*, *boneless ham*, *pre-cooked ham*, *spiral-cut smoked ham*, *smoked ham, butt end*, *leg ham* | `sous_vide` 4, `grill` 2–3, `oven_roast` 4 (Australian *leg ham*) | this cut, including the pre-cooked form |
| B | French | *jambon*, *jambon à l'os*, *jambon demi-sel*, *jambon saumuré*, *jambon blanc*, *frémir*, *petit frémissement*, *rouelle de jambon* | `poach` 4–5 (*Jambon à l'os*), `boil` 9 (*Jambon Blanc Maison*, *rouelle de jambon* — a thick leg slice bound in a sock, boundary) | this cut |
| B | Dutch | *erwtensoep*, *snert*, *hamschijf* | `simmer` 9 (*Erwtensoep (snert)*; 1 kg *hamschijf*, cured ham piece — a soup boundary record) | this cut, soup comparator |
| A | Chinese | 火腿, 蜜汁火腿, 蜜汁火方, 金華火腿, 家鄉肉, 冬瓜火腿汤, 火腿冬瓜湯 | `steam` 4–7 (蜜汁火腿, 蜜汁火方, 金華火腿, 家鄉肉 — dry-cured Jinhua ham dishes), `simmer` 7–8 (火腿冬瓜湯, 冬瓜火腿汤 — cured ham and winter melon soup) | this cut |
| C | South African English | *gammon*, *kettle braai* | `charcoal_grill` 9 (*Kettle Braai Gammon*), `pressure_cooker` 5–6, `braise` 7, `simmer` 6 | this cut |
| C | Caribbean English | *cutters*, *ham and hops*, *chow chow* | `poach` 6 (OcadoLife page, Caribbean Christmas ham) | dish context, not a cut name |

**Evidence and caveats.** The rows are taken from record-level names in the leaves and their "Verified language names" lines. Swedish, Danish, Finnish, Norwegian, Polish, German, Swiss-German, French, Dutch, Chinese, British, American, Australian, South African and Caribbean usage is represented. No name was invented; search-only terms are marked as such in the leaves.

## Method sweep (2026-12-21)

All 18 sibling methods were surveyed, one research agent per leaf. Fourteen have a leaf: `air_fryer` (13), `boil` (9), `braise` (10), `charcoal_grill` (9), `grill` (6), `oven_bake` (10), `oven_roast` (9), `poach` (10), `pressure_cooker` (9), `simmer` (9), `slow_cooker` (9), `smoker` (9), `sous_vide` (6) and `steam` (7). Four are honest negatives with no leaf and are not in `methods:`:

- `oven_broil`: whole and half hams do not broil — the exterior burns before the centre cooks, and the fetched guides say so. Broiler-primary recipes are ham steaks or slices (a different format), while joint recipes use the broiler only as a 10–25 minute glaze or crust finish (Nordic *griljering*). The sibling `pork/ham/cured_ham-oven_broil.md` holds the finish-step corpus.
- `pan_fry`: every pan-fry recipe found uses ham or gammon steaks or slices, diced ham or strips — a different cut form (UK/US gammon steaks, German *Schinkenscheiben*, Danish *skinkeschnitzel*, Dutch and French slices).
- `pan_sear`: same reason — the corpus is ham steaks and slices; whole-joint recipes that start with a sear then braise or roast treat the sear as a first step, not the method.
- `saute`: Chinese 火腿 stir-fries use dry-cured Jinhua ham as a small umami seasoning, Korean 햄볶음 uses canned or sandwich ham, and Western sauté uses diced or sliced ham as an ingredient. The sibling `pork/ham/cured_ham.md` records the same three negatives.

## What this pass changed (2026-12-21)

- Cut: added the Summary, the 14-row temperature evidence table, the 14-row status table with a reviewer row, the language reference index (new — the old cut had none), the Method sweep and this pass summary; rewrote the Cut profile and Open gaps; removed the old bullet link table, the old Method inventory (`2026-10-24`) and the old 3-item Open gaps. `## Styckesprofil`, `name_sv: Skinka` and `name_da: Skinke` stay byte-identical to HEAD; the `doneness:` block, `usda_safe_c`/`usda_safe_f`, rest and carryover values are unchanged.
- Leaves rebuilt: `oven_roast` 6 → 9, `slow_cooker` 4 → 9, `braise` 5 → 10 (their `## Styckesprofil` stays byte-identical to HEAD). Eleven new leaves: `air_fryer` 13, `boil` 9, `charcoal_grill` 9, `grill` 6, `oven_bake` 10, `poach` 10, `pressure_cooker` 9, `simmer` 9, `smoker` 9, `sous_vide` 6, `steam` 7.
- `methods:` 3 → 14; `cooking_methods_researched` 1 → 14; `quality_assessed` 2026-10-24 → 2026-12-21; `culinary_groups: [A, B, C, D]` added.
- Records 15 (oven_roast 6, slow_cooker 4, braise 5) → 125 on 125 distinct record URLs, 0 duplicates inside the cut. One pre-existing cross-cut overlap declared (`oven_roast` record 5 with `pork/ham/cured_ham-oven_roast.md` record 4); 124 other record URLs tree-unique.
- Every leaf has `culinary_groups`, Tradition lines, a temperature section with the consensus-gate wording, a search log with negative searches and the closing `> ✅ **CONFORMS TO TOR**` marker. The old `ham-oven_roast` `## Temperature consensus` section was replaced by the evidence heading. Records: 125 on distinct record URLs, no book citations.

## Open gaps

### Improvement priorities

1. **Four sibling methods have no leaf.** `oven_broil`, `pan_fry`, `pan_sear` and `saute` are honest negatives below the 4-record floor (see the Method sweep). They are not in `methods:`.
2. **The doneness model gives one target for two opposite products.** A fully cooked 5 kg ham is offered the same `well_done` band (68–77 °C, target 71 °C / 160 °F) as a raw-cured gammon joint, yet fully cooked hams are warmed through to 55–63 °C / 130–145 °F. Fully cooked records inside this cut: `oven_roast` records 2 (55 °C), 5 (60 °C) and 6 (57 °C), `grill` records 2–4, `charcoal_grill` record 3 (55–60 °C), `oven_bake` records 9–10, `air_fryer` record 13, `slow_cooker` record 7 (140 °F / 60 °C), `sous_vide` record 4 (60 °C) and `steam` records 2–3 (Rollschinkli). Splitting the doneness model would need a cut-level change, not a text edit; the `doneness:` block is unchanged.
3. **No numeric record and no consensus.** On the current convention (pull plus served figure) no record in the cut is numeric: 0 numeric, 70 carry a single pull or core figure, 6 carry a bath figure (all in `sous_vide`), and 49 print no meat temperature (70 + 6 + 49 = 125). No leaf reaches the 3-source gate, so no leaf opens `## Temperature consensus`; all 14 leaves keep `## Temperature evidence — the consensus gate is not met`. The old `ham-oven_roast` consensus section was removed.
4. **Doneness gap and flagged figures.** Raw-cured records cluster at 70–75 °C and meet the band: `oven_roast` records 1, 7 and 8 (72 °C, 72 °C, 70 °C), `air_fryer` records 1, 2, 5–8 and 10–12 (70–75 °C), `boil` records 1–4 (70–75 °C), `charcoal_grill` records 4, 7 and 8 (75–77 °C, 75 °C, 70–72 °C), `grill` records 1, 2 and 6 (68 °C at the minimum, 71 °C, 70 °C), `poach` records 2, 3 and 7–9 (70–72 °C), `slow_cooker` records 3–6 (68–73 °C), `oven_bake` records 1–6 and 9 (70–75 °C) and record 8 (68 °C, at the minimum), `pressure_cooker` records 4 and 9 (75 °C; 70 °C or higher), `smoker` records 5–9 (71–75 °C; record 9 68–70 °C), `sous_vide` baths 5–6 (71 °C, 75 °C) and `steam` record 1 (70 °C). Flagged below the band or the 63 °C floor: `air_fryer` record 4 (62 °C, first check 60 °C, below the floor and the band); `grill` record 3 (135 °F / 57 °C, below the floor) and record 5 (65 °C, below the 68 °C minimum); `charcoal_grill` records 1 and 6 (65–68 °C), 2 (65 °C) and 3 (55–60 °C) at or below the minimum, flagged; `smoker` records 1–4 (65–69 °C: record 1 67–69, record 2 66–68, record 3 67–68, record 4 65–67) at or below the 68 °C minimum, flagged; `oven_roast` records 2 (130 °F / 55 °C), 5 (140 °F / 60 °C) and 6 (135 °F / 57 °C), fully cooked hams and below the band; `pressure_cooker` records 5 and 7–8 (62–63 °C, pink-ham targets); `sous_vide` record 1 (60 °C, below the floor) and records 2–3 (62–65.6 °C, in the `medium` band below 68 °C); `simmer` record 1 (80–85 °C for the pork in the hock, above the well-done band — hock cooked until it falls off the bone, not band confirmation). The rest judge doneness by time and by the meat loosening from the bone.
5. **Group coverage is uneven.** Group A in 4 leaves (`braise` 1, `oven_roast` 2, `simmer` 2, `steam` 4; 9 records); Group B in all 14 leaves (59 records); Group C in 8 leaves (`air_fryer` 1, `braise` 1, `charcoal_grill` 1, `oven_roast` 1, `poach` 1, `pressure_cooker` 2, `simmer` 1, `slow_cooker` 2; 10 records); Group D in 13 leaves (all except `steam`; 47 records). No leaf lacks Group B. Holes: no Group A in `air_fryer`, `boil`, `charcoal_grill`, `grill`, `oven_bake`, `poach`, `pressure_cooker`, `slow_cooker`, `smoker`, `sous_vide`; no Group C in `boil`, `grill`, `oven_bake`, `smoker`, `sous_vide`, `steam`; no Group D in `steam`. Declared calls in the leaves: `braise` record 8 (Hong Kong chef on a UK site, A), `oven_roast` record 6 (Korean-American, A), `poach` record 6 (Caribbean dish, UK publication, C), `slow_cooker` records 7–8 (C), `steam` record 5 (Japanese author, Chinese dish, A), `simmer` record 5 (German dish on a US site, B), `air_fryer` record 6 (British blog counted B although its recipe card says Korean) and record 10 (Swedish julskinka on a Danish site, D). No record sits outside A–D.
6. **Boundary forms.** Cut form is the cured or smoked hind-leg joint; the sibling cuts `pork/ham/cured_ham.md` (pre-cooked) and `pork/ham/fresh_ham.md` (raw uncured leg) are separate files, and ham steaks and slices are a different format. Declared boundaries in the leaves: fully cooked hams inside raw-cured leaves (`oven_roast` 2, 5, 6; `grill` 2–4; `charcoal_grill` 3; `oven_bake` 9–10; `air_fryer` 13; `slow_cooker` 7; `sous_vide` 4; `steam` 2–3); other cuts (`braise` 3–4 Kassler and GDR smoked loin, `braise` 5 and 8 and `simmer` all nine ham hocks, `braise` 9 Polish fresh leg, `braise` 10 Quebec smoked picnic shoulder, `boil` 9 French *rouelle de jambon* leg slice); two-stage or hybrid cooks counted on the named stage (`boil` 7–8 boil-then-glaze, `charcoal_grill` 2 grill-then-oven, `oven_bake` 4 loose foil over water, `oven_roast` 9 covered with water first hour, `pressure_cooker` 5–6 finish in oven or air fryer and 1, 3, 4 optional oven glaze, `steam` 1 fan oven with added steam, 3 steam-then-moist heat, 6 boil-then-steam, 7 electric-cooker steaming, `smoker` 2 indirect charcoal grill, 6 water-pan steam, `poach` gentle bare simmer and poach-led two-stage with a named finish vs `boil` boil-primary, no shared URLs); multi-option pages counted on one option (`grill` 1, 4, 5 Weber gas set-up, `steam` 7, `smoker` 4 and 9, `sous_vide` 6); dry-cured Jinhua ham pieces (`steam` 4–7, `simmer` 7–8); home-cured raw ham (`smoker` 7–8); declared fresh-ham comparator (`braise` 9).
7. **Thin or uneven sources.** `grill` and `sous_vide` hold 6 records each; `braise` prints no internal temperature in any of its 10 records; publication-as-author or no-printed-date entries (`boil` 1, 2, 4, 6, 8; `pressure_cooker` 9; `oven_bake` 5, 6; `braise` 10; `air_fryer` 13; `charcoal_grill` pages without a printed date); unquantified amounts (`grill` 4 kosher salt, `smoker` 3–4, `simmer` 8, `steam` 7's "one bowl" lotus seeds, `braise` 2–3 joint weight only, `oven_bake` 2–3 and 4); commenter disputes (`boil` 2's 72 °C, `oven_roast` 7's 125 °C time, `air_fryer` record 13's page claim that raw cured ham cannot be air-fried, which conflicts with records 1–12 and is recorded as printed); two conflicting time guides printed on `oven_bake` record 10 and a prep/cook discrepancy noted on `oven_roast` record 4; `braise` 8's blog sells its own spice blend, `slow_cooker` 8 uses the site's own sauce; `oven_bake` 7's date comes from page metadata, not visible page text.
8. **One cross-cut overlap, pre-existing.** `oven_roast` record 5 (`https://www.kawalingpinoy.com/filipino-style-pineapple-glazed-ham`) also stands in `pork/ham/cured_ham-oven_roast.md` record 4. It was carried from HEAD, is kept and is declared. No duplicate URL inside the cut; all 124 other record URLs are tree-unique across the recipe tree (checked 2026-12-21).
9. **Named comparators and language names.** The language index lists only names printed at record level (titles, Tradition lines or the leaves' "Verified language names" lines) plus the cut's own catalog labels `Skinka` / `Skinke`. No source states that the German *Schinken* / *Weihnachtsschinken* / *Rollschinkli*, the Danish *juleskinke* / *hamburgerryg*, the Finnish *joulukinkku*, the Polish *szynka*, the French *jambon*, the Dutch *hamschijf* or the Chinese 火腿 / 蜜汁火方 is the same cutting line as the British gammon or the Swedish *julskinka*; *gammon* is the raw-cured British form of the hind leg. No name was invented.
10. **No verified safe-temperature authority fetched in this pass.** The 63 °C / 145 °F minimum and the `medium`/`well_done` bands come from the cut's data contract (`usda_safe_c: 63`, `usda_safe_f: 145`, `doneness:` block) and from leaf sources that print them; no USDA or Livsmedelsverket page was fetched this pass.
11. **Verification limits.** 114 records were fetched and read 2026-12-21 (including the re-fetched `oven_roast` records 1–4 whose full URLs were restored). Eleven earlier records — `oven_roast` records 5–6, `slow_cooker` records 1–4 and `braise` records 1–5 — were carried from HEAD (fetched 2026-10-24) and not re-fetched. Several pages could not be rendered or fetched and are logged as limits in the leaves: `air_fryer` (Good Housekeeping UK, BBC Good Food, Airfryeruk.com, Beat The Budget), `oven_bake` (Matklubben, Daffodil Kitchen, SPAR), `sous_vide` (Lifehacker HTTP 403), `braise` (leads not fetched). No recipe in the cut file itself.
