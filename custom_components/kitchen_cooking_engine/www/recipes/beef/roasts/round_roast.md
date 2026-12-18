<!-- KCE:CUT
type: cut
slug: round_roast
name: Round Roast
name_sv: Nötstek
name_da: Lårsteg
category: beef
meat: cow
cut_type: Roasts
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium
methods:
- braise
- oven_roast
- slow_cooker
doneness:
- name: medium_rare
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
- name: medium
  target_c: 60
  target_f: 140
  min_c: 57
  min_f: 135
  max_c: 63
  max_f: 145
  usda_safe: false
  recommended: true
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
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 10
rest_time_max: 20
carryover_temp_c: 5
culinary_groups: []
-->
# Round Roast — Cut Overview

## Cut profile

"Round roast" is a generic term for any oven roast cut from the round primal — the large
hindquarter hip/thigh muscle group. The round primal encompasses several sub-primals: top
round (inner thigh, leanest), bottom round (outer thigh, slightly tougher), and eye of round
(central cylindrical muscle, very lean and uniform). A recipe labelled simply "round roast"
may use any of these, making this the most interchangeable of the round-family slugs.

Round muscles are heavily exercised, producing lean, tight-grained meat with low intramuscular
fat. Connective tissue is modest — enough to benefit from slow heat, not enough to require
braising temperatures. At 54–65 °C the muscle fibres remain moist and the round becomes
sliceable; above ~68 °C the roast turns dry. Africanbites.com explicitly lists eye of round,
top round, bottom round, and top sirloin roast as interchangeable in a round-roast recipe,
confirming that the same method and temperature targets apply across these sub-cuts.

Braising changes the target for the same lean cut: in a covered pot with liquid it can be
taken to 66–96 °C for sliceable beef (150–160 °F) or shreds (195–205 °F), while oven roasting
stops at 54–65 °C and slow cooking ranges from 8–10 hours on low to 2–2¼-hour probe cooks at
54–60 °C.

**Best uses**: Oven roasting (high-start or low-and-slow), braising (for pull-apart pot roast),
slow cooker.

**Slicing**: Always slice against the grain — essential for all round cuts.

## Styckesprofil

Nötstek är samlingsnamnet i svensk butik för en stek ur baklåret — oftast innanlår, ytterlår, rulle eller fransyska, ibland rostbiff — och den svenska motsvarigheten till amerikansk *round roast*, som kan tas ur vilken av baklårets magra detaljer som helst. Den som vill ha en mörare bit frågar efter rostbiff eller rostas, som sitter strax ovanför. Musklerna är hårt arbetade med lite insprängt fett och tät, jämn fiberstruktur, vilket gör dem lättlagade men känsliga: mellan 54 och 65 °C är köttet saftigt och skärbart, medan det blir torrt och kritiskt om det går längre. Bräsering ändrar målet: i täckt gryta med vätska kan samma detalj bli mör och skärbar vid 150–160 °F eller falla sönder vid 195–205 °F, medan ugnsstekning stannar vid 54–65 °C. Tillaga därför vid låg temperatur och skär alltid tvärs över fibrerna. Eftervärmen är måttlig, omkring 5 °C beroende på stekens storlek.

## Research files by cooking method

| Leaf | Records | Numeric | Non-numeric | Culinary groups | Final serving range (numeric sources only) | Status |
|------|---------|---------|-------------|-----------------|--------------------------------------------|--------|
| [Oven Roast](./round_roast-oven_roast.md) | 5 | 4 | 1 | A, B, C, D | 54–65 °C (129–149 °F) | Research applied 2026-12-17; Group A added (Yamasa Japanese hot-air roast, 56 °C core); Conforms to ToR (2026-12-17) |
| [Braise](./round_roast-braise.md) | 6 | 3 | 3 | A, B, D | 66–96 °C (150–205 °F) | Research applied 2026-12-17; Group A (Kurihara Harumi Japanese beef stew) and Group D (Kotiliesi Finnish palapaisti) added, both non-numeric; Group C open; Conforms to ToR (2026-12-17) |
| [Slow Cooker](./round_roast-slow_cooker.md) | 6 | 2 | 4 | B | 54–60 °C stated probe figures; one final figure 58 °C | Research applied 2026-12-17; British olive magazine (60 °C probe) and American Slow The Cook Down (54 °C pull → 58 °C rested) added; Groups A, C and D open; partial research |
| **Total** | **17** | **9** | **8** | **A, B, C, D** | — | 3 of 3 declared leaves present |

Counts read from the three leaves as they stand after the 2026-12-17 pass: **17 records** (oven_roast 5, braise 6, slow_cooker 6), **9 numeric sources** (oven_roast 4, braise 3, slow_cooker 2), **8 non-numeric comparators** (oven_roast 1, braise 3, slow_cooker 4), **4 culinary groups** (A, B, C, D) and **3 leaf files**. The pass added **5 fetched records**, all fetched 2026-12-17: Yamasa Japanese hot-air oven roast (oven_roast, Group A), Kurihara Harumi Japanese beef stew and Kotiliesi Finnish palapaisti (braise, Groups A and D), and olive magazine British slow-cooker roast and Slow The Cook Down American top round roast (slow_cooker, Group B). Earlier records are accepted as written; the oven magazine citations and the earlier braise and slow-cooker records were not re-verified in this pass.

## Temperature consensus

The three leaves are compared by method without averaging across them.

| Leaf | Numeric sources | Recorded range | Why the method sits where it does |
|------|-----------------|----------------|-----------------------------------|
| Oven Roast | 4 of 5 | 54–65 °C (129–149 °F) | BBC Good Food (Red Wine) probes at 65 °C for medium; Africanbites pulls at 130–140 °F / 54–60 °C; Soppa365 roasts at 125 °C to 55–60 °C; Yamasa cooks in hot-air mode at 90 °C to a 56 °C core. BBC Good Food (Easy) states times only. |
| Braise | 3 of 6 | 66–96 °C (150–205 °F) | Renee's Kitchen Adventures pulls at 150–160 °F for slices; Chef Alli pulls at 195–205 °F and Barbara Bakes at least 200 °F for fork-tender shreds; The Spruce Eats, Kurihara Harumi and Kotiliesi state no internal temperature and judge by fork or softness. |
| Slow Cooker | 2 of 6 | 54–60 °C stated probe figures (54–58 °C pull/rest from one record) | Olive reaches 60 °C in a 1.5 kg topside on high 1 h 30–1 h 40 min or low 2 h 20 min; Slow The Cook Down pulls a 1 kg top round at 54 °C after 2 h 15 min and rests to 58 °C. The four earlier American records state no temperature and cook 8–10 h low or 3–6 h high. |

The oven leaf's pull/target records sit at 54–65 °C, while the braise leaf splits into a sliceable 150–160 °F band and a shredding 195–205 °F band; the slow cooker records 54–60 °C probe figures from two newer sources. No figure is averaged across leaves or records. The cut's frontmatter keeps `recommended_doneness: medium` (57–63 °C) and USDA's 63 °C safe floor; the slow-cooker 54 °C pull and the oven 54–65 °C range include figures below that floor and they are recorded as written.

## Summary

Round roast is cooked three ways in this tree — oven roast, braise and slow cooker — and the three leaves hold 17 source records: 9 numeric and 8 non-numeric, with all four culinary groups represented across the cut. Oven roast is the deepest in traditions (A: Japanese; B: British ×2; C: West African / Southern US Creole; D: Finnish), braise now has Japanese Group A and Finnish Group D alongside four American records, and slow cooker has six Group B records including two that state probe figures. The 2026-12-17 pass added five fetched records and identified air-fryer and pressure-cooker method leads that are not yet verified with full sources; `cooking_methods_researched` is set to 0 while those leads remain open.

## Collection status

| Field | Value |
|-------|-------|
| Records | 17 (oven_roast 5, braise 6, slow_cooker 6) |
| Method leaves | 3 (`oven_roast`, `braise`, `slow_cooker`) |
| Culinary groups | A, B, C, D across the leaves; oven_roast A, B, C, D; braise A, B, D; slow_cooker B |
| Numeric sources | 9 (oven_roast 4, braise 3, slow_cooker 2) |
| Non-numeric comparators | 8 (oven_roast 1, braise 3, slow_cooker 4) |
| Negative searches | logged in all three leaves |
| `cooking_methods_researched` | 0 — three declared leaves; air-fryer and pressure-cooker leads not yet verified |
| Leaf warning markers | oven_roast and braise conform; slow_cooker partial (2 numeric sources below gate, Group B only) |
| Reviewer sign-off | signed off 2026-12-17 (0 items) |

## Names for this cut in other languages — reference index

Only names attested in sources fetched in this pass.

| Group | Language / region | Name | What the source says it is | Status |
|-------|-------------------|------|----------------------------|--------|
| A | Japanese (Japan) | 牛もも肉（かたまり） | Ingredient "牛もも肉（かたまり）…600～800g" — beef round/thigh block (栗原はるみ, ゆとりの空間, fetched 2026-12-17) | this cut |
| A | Japanese (Japan) | 牛肉（もも） | Ingredient "牛肉（もも） 500g" — beef (round/thigh) (Yamasa, fetched 2026-12-17) | this cut |
| B | English / Britain | topside | Ingredient "1½kg topside beef roasting joint" — British top round (olive magazine, fetched 2026-12-17) | this cut |
| B | English / United States | top round | Ingredient "2.2 lb top round beef roast (inside round)" — US top round/inside round (Slow The Cook Down, fetched 2026-12-17) | this cut |
| D | Finnish (Finland) | naudan ulkopaisti; kulmapaisti | Ingredient "800 g mureaa naudan ulko- tai kulmapaistia" — tender beef outside round or clod (Kotiliesi, fetched 2026-12-17) | this cut |

**Evidence (prose)** — pages fetched 2026-12-17:

- **栗原はるみ / ゆとりの空間** — "ビーフシチュー", https://www.yutori.co.jp/shop/rp/rp231652, ingredient "牛もも肉（かたまり）…600～800g".
- **ヤマサ醤油** — "もろみ漬け和風ローストビーフ", https://recipe.yamasa.com/recipes/5162, ingredient "牛肉（もも） 500g".
- **olive magazine** — "Slow-cooker roast beef", https://beta.olivemagazine.com/recipes/meat-and-poultry/slow-cooker-roast-beef, ingredient "1½kg topside beef roasting joint".
- **Slow The Cook Down** — Betty Davies, "Slow Cooker Top Round Roast", https://slowthecookdown.com/slow-cooker-top-round-roast, ingredient "2.2 lb top round beef roast (inside round)".
- **Kotiliesi** — Leena Kalliokoski, "Palapaisti", https://kotiliesi.fi/resepti/palapaisti, ingredient "800 g mureaa naudan ulko- tai kulmapaistia".

## Method survey (2026-12-13; updated 2026-12-17)

The 2026-12-13 survey found three methods worth a leaf: oven roast, braise and slow cooker. The 2026-12-17 pass searched the three declared methods in Japanese, Finnish, English, Chinese, Turkish and Swedish for missing culinary groups and checked for further methods. It added a Japanese oven-roast record (Group A), a Japanese braised record (Group A) and a Finnish braised record (Group D), and two slow-cooker records with probe figures (Group B). The oven leaf now covers Groups A–D; braise covers A, B and D; slow cooker covers B only.

The pass also found **method leads** in search results: air-fryer eye-of-round/beef-roast recipes (debsdailydish.com, snackinginsneakers.com, recipes-for-airfryer.com) and pressure-cooker/Instant Pot round-roast recipes (kissglutengoodbye.com, chefalli.com, courtneyssweets.com, shawsimpleswaps.com), plus an air-fryer eye-of-round route from The Salted Pepper. None was fetched with full ingredients and numbered steps in this pass, so none is registered in `methods:` and no leaf is created. `cooking_methods_researched` is set to 0 until these leads are researched or closed.

## Open gaps

What is open, and where the next pass would gain most:

1. **Slow cooker still has only two numeric-temperature records, and all six are Group B.** A Group A, C or D slow-cooker round recipe and one more probe-led source would close the analysis gate (three numeric sources) and widen coverage.
2. **Braise has no Group C record.** The four American records and the new Japanese and Finnish records cover A, B and D; Turkish and Chinese searches returned no qualifying braised round recipe.
3. **Oven roast's Group A is one Japanese record** that uses a commercial steam-convection oven in hot-air mode; a home-oven Group A recipe would deepen coverage. The oven leaf's record 1 states times only.
4. **Two finishes in the braise leaf.** The sliceable 150–160 °F and shredding 195–205 °F ends are different plates, not a disagreement; the cut profile records the contrast and no figure is averaged.
5. **The slow-cooker 54 °C pull sits below the cut's 63 °C USDA floor** (Slow The Cook Down pulls at 54 °C and rests to 58 °C); it is recorded as the source states it.
6. **Air-fryer and pressure-cooker are method leads for round roast.** Search results show full-looking recipes for both, but none was fetched and verified in this pass; `cooking_methods_researched` is 0 until they are written or closed.
