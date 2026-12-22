<!-- KCE:CUT
type: cut
slug: chicken_burger
name: Chicken Burger
name_sv: Kycklingburgare
name_da: Kyllingeburger
category: poultry
meat: ground_poultry
cut_type: Ground
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: safe
methods:
- air_fryer
- boil
- braise
- charcoal_grill
- deep_fry
- grill
- oven_bake
- oven_broil
- oven_roast
- pan_fry
- pan_sear
- pressure_cooker
- simmer
- slow_cooker
- smoker
- sous_vide
- steam
doneness:
- name: safe
  target_c: 74
  target_f: 165
  min_c: 74
  min_f: 165
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
cooking_methods_researched: 17 # 2026-12-21: all 24 sibling methods present in the recipe tree surveyed, one researcher per method (English, with Swedish, Danish, Norwegian, German, French, Italian, Spanish, Polish, Russian, Japanese, Chinese, Thai, Indonesian, Greek, Dutch, Turkish, Arabic and other searches across the leaves). Leafed (17): air_fryer, boil, braise, charcoal_grill, deep_fry, grill, oven_bake, oven_broil, oven_roast, pan_fry, pan_sear, pressure_cooker, simmer, slow_cooker, smoker, sous_vide, steam. Honest negatives (no leaf): confit, cure, poach, salt_bake, saute, stir_fry, whole_roast.
quality_assessed: 2026-12-21
rest_time_min: 2
rest_time_max: 5
carryover_temp_c: 2
culinary_groups: [A, B, C, D]
-->
# Chicken Burger — Cut Overview

## Cut profile

A chicken burger is minced chicken pressed into a disc or rolled into a ball: in practice thigh meat, breast meat, or the two blended, at 3–15 % fat, bound with egg, breadcrumbs, oats, potato starch or cream and seasoned with whatever the tradition puts in its meatball spice canon. Mincing is what defines the cut. It destroys the muscle structure that gives a whole cut its gradient, multiplies the surface area, and distributes surface bacteria through the whole mass — which is why ground poultry has no pink window, and why every leaf in the tree is organised around a safety endpoint rather than a doneness preference. The second defining fact is water: the mixture is roughly three-quarters water and very little fat, so heat that drives moisture out faster than the binder can hold it produces a dry, mealy patty while the centre is still cool. The methods differ less in their temperature than in how they move heat — contact (pan fry, pan sear), radiation (grill, charcoal grill, broil), a fast dry airstream (air fryer), still or moving hot air (oven bake, oven roast, smoker, steam), a slow cooker, a pressure cooker, a water bath (sous vide), hot oil (deep fry), or convection from a liquid held just under the boil (simmer, braise, boil).

**Cut form and sibling cuts.** This cut is minced chicken shaped into a patty or a ball, in the current tree under `category: poultry`, `meat: ground_poultry`, `cut_type: Ground`. A breaded whole chicken fillet sold as a "burger" is the separate cut `chicken_breast`; loose ground chicken cooked as crumbles (larb, keema, loose stir-fry) is the separate cut `ground_chicken`. Those forms are not counted here, and the leaves declare the boundary where a record comes close. Seventeen methods have a leaf; seven sibling methods have **no leaf**: `confit`, `cure`, `poach`, `salt_bake`, `saute`, `stir_fry` and `whole_roast` (see the Method sweep and Open gaps). They are not in `methods:`. Every record sits inside Culinary Groups A–D (A ×44, B ×75, C ×14, D ×30).

**Relationship to sibling cuts and overlaps.** No URL in this cut appears in any other cut or leaf in `www/recipes/` (tree-wide grep, 2026-12-21), and there is no duplicate URL inside the cut: **163 records stand on 163 distinct URLs**. All old URLs carried from HEAD (air_fryer, grill, oven_bake, pan_fry and simmer records from the 2026-12-05/06 pass) are kept. One candidate URL, `amindfullmom.com/bbq-chicken-burger`, sits in the sibling `grill` leaf and was deliberately not double-counted in `smoker` (see that leaf's search log).

**Temperature target and numeric convention.** The cut's single band is `safe` (**74–77 °C, target 74 °C / 165 °F**; `usda_safe_c: 74` / `usda_safe_f: 165`), with a declared rest of 2–5 minutes and 2 °C carryover. For this cut a numeric source states a pull (or core-check) figure and a separate served or rested temperature; a single pull, core or bath figure is a source with a pull/core or bath figure, not a numeric source. Across the cut: **7 numeric records, 54 single pull or core figures, 8 bath figures (all in `sous_vide`), and 94 records that print no meat temperature** (7 + 54 + 8 + 94 = 163). Only `grill` reaches the 3-numeric-source gate and opens `## Temperature consensus`; the other 16 leaves keep `## Temperature evidence — the consensus gate is not met`. The figures are not averaged across leaves.

**Probe placement**: insert the probe from the side into the centre of the thickest patty or ball, away from any cheese filling or bone fragment, and read the centre. Pull at 74 °C (165 °F), or at 70–72 °C (158–162 °F) when the recipe states a rested carryover to 74 °C, and rest 2–5 minutes. A patty that is firm or floats is a visual cue, not a measurement.

## Styckesprofil

Kycklingburgare är mald kyckling formad till en biff — i praktiken lår, bröst eller en blandning, med
ägg, ströbröd, havregryn, potatismjöl eller grädde som bindemedel. Malningen är det som definierar
detaljen: den slår sönder muskelstrukturen, fördelar bakterierna i hela massan och gör att hela biffen
måste värmas igenom, till skillnad från en hel kycklingfilé där ytan är det som gäller. Färsen består
dessutom till tre fjärdedelar av vatten och har mycket lite fett, så den blir torr så fort värmen driver
ut mer vatten än bindemedlet kan hålla kvar. Därför skiljer sig metoderna mindre i temperatur än i hur
de flyttar värme: kontakt i pannan, strålning på grillen, snabb torr luft i airfryern och stilla varm luft
runt om i ugnen. Livsmedelsverket räknar färs som genomstekt vid 70 °C. Appens måltemperatur för malet fjäderfä är
74 °C enligt USDA:s tabell. Mät alltid i mitten av den tjockaste biffen, från sidan, och lita mer på
termometern än på tiden — ytan kan se färdig ut långt innan kärnan är det.

## Summary

The chicken burger cut — minced chicken shaped into a patty or ball — is cooked in 17 distinct methods across four culinary groups in 163 fetched recipes. The patty on a bun is only one shape: the same mince is rolled into balls and boiled in broth (Indonesian *bakso ayam*, Japanese *鶏団子*, Greek *youvarlakia*, Italian *polpettine in brodo*), steamed (Taiwanese and Japanese patties, Russian *котлеты на пару*), simmered in a sauce (*kofta curry*, *polpette al sugo*, *boller i karry*, *kycklingbiffar i gräddsås*), braised (Russian *тефтели*, Polish *pulpety*), seared, fried, deep-fried (*tod mun kai*, *satsuma-age*, *bakso goreng*), baked, roasted, broiled, grilled over gas or charcoal, smoked, air-fried, pressure-cooked, slow-cooked or cooked sous vide. Every leaf meets the 4-record floor; the smallest is `pan_sear` (6) and the largest `grill` (13).

The temperature picture is uniform where numbers exist: **74 °C / 165 °F** is the endpoint in the clear majority of the 61 records that print a meat figure, and the 7 numeric sources pull at 70–73 °C (158–163 °F) and rest to 74 °C. `grill` is the only leaf with 3 numeric sources and therefore the only one with a `## Temperature consensus` (all three rest at 165 °F / 74 °C). Eight baths in `sous_vide` run 62.7–95 °C, seven of them below the cut's band, and several single pulls sit below 74 °C; all are flagged in their leaves. The `doneness:` block is unchanged from HEAD.

## Temperature evidence

| Leaf | Records | Groups | Numeric sources (pull + served) | Other single pull/core figures | Bath figures | No figure | Stated targets |
|---|---|---|---|---|---|---|---|
| Air Fryer | 11 | A3, B3, C2, D3 | 1 | 6 | 0 | 4 | 165 °F / 74 °C; 160 °F pull resting to 165 °F (record 5, numeric); 160 °F / 71 °C single pulls flagged below the band |
| Boil | 10 | A6, B3, D1 | 0 | 0 | 0 | 10 | none printed; one 70–80 °C cooking-liquid range (record 4) |
| Braise | 10 | A3, B2, D5 | 0 | 3 | 0 | 7 | 165 °F / 74 °C (records 1–3); others none |
| Charcoal Grill | 10 | A1, B5, C3, D1 | 1 | 8 | 0 | 1 | 160 °F pull resting to 165 °F (record 7, numeric); 165 °F / 74 °C in six; 160 °F / 71 °C and 72 °C single pulls flagged |
| Deep Fry | 10 | A6, B2, C1, D1 | 0 | 0 | 0 | 10 | no meat figure; two oil temperatures (170 °C; 175–190 °C) |
| Grill | 13 | A3, B6, C2, D2 | 3 | 7 | 0 | 3 | 160–163 °F pulls resting to 165 °F / 74 °C (records 6, 8, 9, numeric); 165 °F / 74 °C; 72 °C, 70 °C and 160 °F pulls flagged below the band |
| Oven Bake | 10 | A1, B4, C1, D4 | 0 | 5 | 0 | 5 | 165 °F / 74 °C and Danish 75 °C as single endpoints (records 1, 2, 6, 7, 8) |
| Oven Broil | 9 | A2, B7 | 0 | 2 | 0 | 7 | 165 °F / 74 °C (records 1, 3); others none |
| Oven Roast | 8 | B4, C1, D3 | 1 | 4 | 0 | 3 | 160 °F pull resting 5 min to 165 °F (record 6, numeric — pull flagged 3 °C below the band); 165 °F / 74 °C in four; others none |
| Pan Fry | 10 | A1, B5, C2, D2 | 0 | 4 | 0 | 6 | 165 °F / 74 °C (records 5, 8, 9, 10); others none |
| Pan Sear | 6 | B5, D1 | 1 | 3 | 0 | 2 | about 160 °F after the oven stage and 165 °F after the cheese (record 2, numeric); 165 °F / 74 °C (records 3, 5, 6); others none |
| Pressure Cooker | 10 | A2, B7, D1 | 0 | 0 | 0 | 10 | no meat figure; pressure settings, modes and times recorded per record |
| Simmer | 10 | A2, B3, C2, D3 | 0 | 2 | 0 | 8 | 165 °F (record 1); 72 °C (record 4, flagged below the band); others none |
| Slow Cooker | 10 | A4, B6 | 0 | 3 | 0 | 7 | 165 °F / 74 °C endpoint checks (records 6, 7, 8); others none |
| Smoker | 8 | B8 | 0 | 7 | 0 | 1 | 165 °F / 74 °C in six records; 160 °F article figure (record 6) flagged below the band; one none |
| Sous Vide | 8 | A3, B5 | 0 | 0 | 8 | 0 | baths 62.7–65.5 °C (records 1–7, flagged below the band); 95 °C bath (record 8, above the band) |
| Steam | 10 | A7, D3 | 0 | 0 | 0 | 10 | no meat figure; time and doneness cue only |
| **Total** | **163** | **A44, B75, C14, D30** | **7** | **54** | **8** | **94** | 7 + 54 + 8 + 94 = 163 |

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Air Fryer | `chicken_burger-air_fryer.md` | 1 numeric, 6 pull/core, 0 bath, 4 none; 4 old URLs kept, 7 records added; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Boil | `chicken_burger-boil.md` | 10 records (A6, B3, D1), 0 numeric, 0 pull/core, 0 bath, 10 none — collection floor met (Group C absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Braise | `chicken_burger-braise.md` | 10 records (A3, B2, D5), 0 numeric, 3 pull/core, 0 bath, 7 none — collection floor met (Group C absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Charcoal Grill | `chicken_burger-charcoal_grill.md` | 10 records (A1, B5, C3, D1), 1 numeric, 8 pull/core, 0 bath, 1 none — collection floor met (all four groups); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Deep Fry | `chicken_burger-deep_fry.md` | 10 records (A6, B2, C1, D1), 0 numeric, 0 pull/core, 0 bath, 10 none — collection floor met (all four groups); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Grill | `chicken_burger-grill.md` | 3 numeric, 7 pull/core, 0 bath, 3 none; 5 old URLs kept, 8 records added; `## Temperature evidence` and `## Temperature consensus` opened over the 3 numeric sources (2026-12-21) |
| Oven Bake | `chicken_burger-oven_bake.md` | 0 numeric, 5 pull/core, 0 bath, 5 none; 5 old URLs kept, 5 records added; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Oven Broil | `chicken_burger-oven_broil.md` | 9 records (A2, B7), 0 numeric, 2 pull/core, 0 bath, 7 none — collection floor met (Groups C and D absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Oven Roast | `chicken_burger-oven_roast.md` | 8 records (B4, C1, D3), 1 numeric, 4 pull/core, 0 bath, 3 none — collection floor met (Group A absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Pan Fry | `chicken_burger-pan_fry.md` | 0 numeric, 4 pull/core, 0 bath, 6 none; 5 old URLs kept, 5 records added; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Pan Sear | `chicken_burger-pan_sear.md` | 6 records (B5, D1), 1 numeric, 3 pull/core, 0 bath, 2 none — collection floor met (Groups A and C absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Pressure Cooker | `chicken_burger-pressure_cooker.md` | 10 records (A2, B7, D1), 0 numeric, 0 pull/core, 0 bath, 10 none — collection floor met (Group C absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Simmer | `chicken_burger-simmer.md` | 0 numeric, 2 pull/core, 0 bath, 8 none; 5 old URLs kept, 5 records added; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Slow Cooker | `chicken_burger-slow_cooker.md` | 10 records (A4, B6), 0 numeric, 3 pull/core, 0 bath, 7 none — collection floor met (Groups C and D absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Smoker | `chicken_burger-smoker.md` | 8 records (B8), 0 numeric, 7 pull/core, 0 bath, 1 none — collection floor met (Groups A, C and D absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Sous Vide | `chicken_burger-sous_vide.md` | 8 records (A3, B5), 0 numeric, 0 pull/core, 8 bath, 0 none — collection floor met (Groups C and D absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Steam | `chicken_burger-steam.md` | 10 records (A7, D3), 0 numeric, 0 pull/core, 0 bath, 10 none — collection floor met (Groups B and C absent); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-21) |
| Reviewer sign-off | Signed off 2026-12-21, Reviewer round 3 — cut and 17 leaves conform, 0 blocking items (round 1: WITHHELD, `simmer` Styckesprofil had been reworded — restored to HEAD verbatim with `72 grader`; round 2: WITHHELD, `smoker` temperature heading did not match its gate wording — renamed to `## Temperature evidence — the consensus gate is not met`; round 3: 0 items, SIGN-OFF, no further round). |

## Names for this cut in other languages — reference index

| Group | Language / region | Name | What the source says it is | Status |
|-------|-------------------|------|----------------------------|--------|
| D | Swedish | kycklingburgare | Köket.se: "Burgare på kycklingfärs med getost"; ingredient line "400 g kycklingfärs" | this cut |
| D | Swedish | kycklingfärs | Arla: the ingredient of *kycklingsliders*, "små grillade kycklingburgare gjorda på kycklingfärs" | this cut, the mince itself |
| D | Danish | kyllingefrikadeller | Mad for Madelskere: "Saftige og sundere frikadeller af hakket kyllingekød laver i airfryeren" | named comparator, the Danish open-shaped patty of the same mince |
| D | Danish | hakket kylling | Mad for Madelskere ingredient line, 3–7 % fat | this cut, the mince itself |
| C | Turkish | tavuk köftesi | Yemek.com: "Tavuk kıymasından köfte"; 50 g portions, grilled both sides in a pan | this cut, patty form |
| C | Turkish | tavuk kıyması | Yemek.com ingredient line, 750 g | this cut, the mince itself |
| C | Turkish | ızgara tavuk köfte | Sabah: köfte for "ızgara tavanız veya mangalınız" (grill pan or charcoal grill) | this cut, grilled form |
| A | Japanese | 鶏つくね (tsukune) | Delish Kitchen: "鶏ひき肉と玉ねぎで作る"; shaped into 8 patties and pan-glazed | this cut, Japanese patty form |
| A | Japanese | 鶏ひき肉 | Delish Kitchen and ナカシ ingredient line, "ground chicken" | this cut, the mince itself |
| A | Japanese | つくねバーグ | Nadia: a tsukune shaped as a hamburger patty (*バーグ*), grilled over charcoal | this cut, patty form |
| B | English (US) | ground chicken | Salt & Lavender: "1 pound ground chicken"; Always Use Butter: "1 lb ground chicken" | this cut |
| B | English (US) | chicken patty | Always Use Butter: "Chicken Patties in Air Fryer", pressed to ½ inch | this cut |
| B | German | Chicken Patties / Gehacktes vom Huhn | Big Green Egg Deutschland: "800 g Gehacktes vom Huhn (am besten vom Hähnchenschenkel)", shaped into four Burger-Patties | this cut, grilled form |
| D | Swedish | kycklingbiffar | ICA: "Kycklingbiffar med gräddsås", ingredient line "ca 500 g kycklingfärs", fried then simmered in the sauce | this cut, the simmered form |
| D | Danish | kyllingeboller | Anna-mad.dk: "Boller i karry – med kylling", "Form farsen til boller", poached and served in curry sauce | this cut, the boiled-then-sauced form |
| D | Danish | kyllingefars | Anna-mad.dk: "Ælt salt ind i den hakkede kylling" — the farce the balls are shaped from | this cut, the mince itself |
| B | Italian | polpette di pollo | Lo scrigno del buongusto: "500 g Macinato di pollo (preferibilmente la parte della coscia)", shaped and simmered in tomato | this cut, the simmered form |
| A | Indian | chicken kofta | Sinfully Spicy: "454 g (1 lb) ground chicken … shape into a small round or oval-shaped kofta" | this cut, the ball form |
| C | Arabic | كفتة الدجاج | Sayidaty Kitchen: "3 صدور (مفروم / مطحون)" — three minced chicken breasts shaped into kefta balls | this cut, the ball form |
| A | Indonesian | bakso ayam, bakso goreng | `boil` 1–3 (boiled *bakso ayam*), `deep_fry` 5–7 (*bakso goreng*); ingredient line "ayam giling" / "daging ayam giling" | this cut, ball form (boiled and fried) |
| A | Thai | ลูกชิ้นไก่, ทอดมันไก่ | `boil` 6 (*ลูกชิ้นไก่*, boiled chicken balls); `deep_fry` 1 (*ทอดมันไก่*, fried chicken fish-cake style patties) | this cut, ball and patty form |
| A | Japanese | 鶏団子, さつま揚げ | `boil` 4–5 (*鶏団子*, soup balls); `deep_fry` 3–4 (*さつま揚げ* chicken cakes) | this cut, ball and cake form |
| A | Chinese | 蒸雞肉餅 | `steam` 1, 3, 4, 5 — steamed minced-chicken patty on a plate | this cut, steamed patty form |
| B | Greek | γιουβαρλάκια (youvarlakia) | `boil` 7–8 — chicken-and-rice balls simmered in broth | this cut, ball form |
| D | Russian | котлеты на пару, тефтели | `steam` 8–10 (*котлеты на пару*, steamed kotlety); `braise` 4–6 (*тефтели*, braised tefteli) | this cut, patty and ball form |
| D | Polish | pulpety | `braise` 9–10 — *pulpety* from minced chicken, braised in sauce | this cut, ball form |
| B | Dutch | kipgehaktballetjes | `smoker` 8, PitmasterX Dutch edition "Gerookte kipgehaktballen met citroen en peterselie" | this cut, ball form |

**Evidence and caveats.** Each row is the source's own wording on a page fetched in this pass (2026-12-21, the leaf rows) or in the 2026-12-05/06 pass (koket.se, arla.se, madformadelskere.dk, yemek.com, sabah.com.tr, delishkitchen.tv, oceans-nadia.com, nakashisama.com, saltandlavender.com, alwaysusebutter.com, biggreenegg.eu, ica.se, anna-mad.dk, blog.giallozafferano.it, sinfullyspicy.com, kitchen.sayidaty.net). The italic and non-Latin rows are written in the source's own script as printed at record level. A name that no fetched page in either pass defined is not in the table.

## Method sweep (2026-12-21)

All 24 sibling methods present in the recipe tree were surveyed, one research agent per method. Seventeen have a leaf: `air_fryer` (11), `boil` (10), `braise` (10), `charcoal_grill` (10), `deep_fry` (10), `grill` (13), `oven_bake` (10), `oven_broil` (9), `oven_roast` (8), `pan_fry` (10), `pan_sear` (6), `pressure_cooker` (10), `simmer` (10), `slow_cooker` (10), `smoker` (8), `sous_vide` (8) and `steam` (10). Seven are honest negatives with no leaf and are not in `methods:`:

- `confit`: 0 qualifying records. Every chicken confit found is made from whole pieces (legs, thighs, wings, quarters, whole bird); duck-confit burger cards use duck, not ground chicken. Searches: English, Swedish, Danish, Norwegian, French, Italian, Spanish, German.
- `cure`: 0 qualifying records. Cured chicken recipes found are whole-muscle products (breast, thigh, leg); ground-chicken patties use salt only as seasoning and contain no curing salt or cure step. Searches: English, German, Swedish, Danish, Russian, Polish, Japanese, Turkish, Arabic.
- `poach`: 1 standalone qualifying record (a US card poaching ground-chicken balls then drizzling a separately made teriyaki sauce). The poaching form is absorbed by `boil` (balls and patties cooked in water or thin broth, 10 records) and `simmer` (raw balls finished in a sauce); below the 4-record floor. Searches: English, Swedish, Danish, Turkish, Arabic, French, Spanish, Italian, Thai, German, Japanese, Chinese.
- `salt_bake`: 0 qualifying records. Salt-baking chicken is a whole-bird method (the `whole_chicken` cut); the closest ground-meat hits are pan-fried patties on a thin salt layer, not salt-baked. Searches: English, German, Italian, Spanish, Swedish, Norwegian, Danish, Russian, Chinese.
- `saute`: 0 qualifying records for a patty or ball. Loose sautéed ground chicken (larb gai, chicken keema, Swedish *kycklingfärs i stekpanna*) belongs to the separate `ground_chicken` cut — some of those URLs are already in `ground_chicken` leaves — and sautéed whole patties are `pan_fry`. Searches: English, Swedish, Danish, Turkish, Chinese, Indian-English.
- `stir_fry`: 0 qualifying records for a formed patty or ball. Loose wok-cooked mince belongs to `ground_chicken`; browned balls in a skillet are `pan_fry`; simmered or pre-cooked balls are `boil`/`simmer`. Searches: English, Chinese, Japanese, Thai.
- `whole_roast`: 0 qualifying records. Whole-animal roasting is the `whole_chicken` cut; rotisserie and spit-roast chicken use whole birds or whole thighs, and ground-chicken gyros cards are tray bakes or regulator pages. Searches: English, Swedish.

## What this pass changed (2026-12-21)

- Cut: rebuilt in the current format — added the Summary, the 17-row temperature evidence table, the 17-row status table with a reviewer row, the extended language reference index, the Method sweep and this pass summary; rewrote the Cut profile and Open gaps; removed the old "Prominent recipes" block, the old 5-row status table, the old Method survey prose and the old Improvement priorities. `## Styckesprofil`, `name_sv: Kycklingburgare`, `name_da: Kyllingeburger`, the `doneness:` block, `usda_safe_c`/`usda_safe_f`, rest 2–5 and carryover 2 are unchanged from HEAD.
- Five old-format leaves rebuilt and kept on their own HEAD `## Styckesprofil` prose: `air_fryer` 4 → 11, `grill` 5 → 13, `oven_bake` 5 → 10, `pan_fry` 5 → 10, `simmer` 5 → 10. The old `## Tree position` tables and old temperature sections were removed; old records were re-read on 2026-12-21 and corrections recorded in the leaves.
- Twelve new leaves: `boil` 10, `braise` 10, `charcoal_grill` 10, `deep_fry` 10, `oven_broil` 9, `oven_roast` 8, `pan_sear` 6, `pressure_cooker` 10, `slow_cooker` 10, `smoker` 8, `sous_vide` 8, `steam` 10.
- `methods:` 5 → 17; `cooking_methods_researched` 1 → 17; `quality_assessed` 2026-12-05 → 2026-12-21; `culinary_groups: [A, B, C, D]` added.
- Records 24 → 163 on 163 distinct URLs, no intra-cut duplicate, no cross-cut overlap; all old URLs kept.
- Every leaf has `culinary_groups`, Tradition lines with a group letter, a temperature section with the consensus-gate wording (plus `## Temperature consensus` in `grill` only), a search log with negative searches and the closing conformance marker.

## Open gaps

### Improvement priorities

1. **Seven sibling methods have no leaf.** `confit`, `cure`, `poach`, `salt_bake`, `saute`, `stir_fry` and `whole_roast` are honest negatives below the 4-record floor (see the Method sweep). They are not in `methods:`.
2. **Only one leaf reaches a consensus.** `grill` has 3 numeric sources (pulls at 160–163 °F resting to 165 °F / 74 °C) and opens `## Temperature consensus`; four other leaves hold 1 numeric record each (`air_fryer`, `charcoal_grill`, `oven_roast`, `pan_sear`) and `grill` holds 3 (1 + 1 + 1 + 1 + 3 = 7). No other leaf reaches the 3-source gate. 54 records carry a single pull/core figure and 94 print no meat temperature.
3. **The 74 °C `safe` band and low-temperature cooks disagree.** Seven of the eight `sous_vide` baths run 62.7–65.5 °C, below the band, and record 1's chart runs down to 120 °F; one bath (record 8) is 95 °C, above the band. Single pulls below the band are flagged in their leaves: `air_fryer` 5 (160 °F pull), `charcoal_grill` records 7, 9, 10 (160 °F, 72 °C), `grill` records 5, 10, 11 (72 °C, 70 °C, 160 °F), `oven_roast` 6 (160 °F pull), `pan_sear` 2 (160 °F intermediate), `simmer` 4 (72 °C), `smoker` 6 (article 160 °F vs card 165 °F). The `doneness:` block is unchanged; changing it would need a cut-level decision.
4. **Group coverage is uneven.** Group A in 44 records, B in 75, C in 14, D in 30. All four groups: `air_fryer`, `charcoal_grill`, `deep_fry`, `grill`, `oven_bake`, `pan_fry` and `simmer`. Single-group leaf: `smoker` (B only: 7 American, 1 Dutch). Missing groups: `boil`, `braise`, `pressure_cooker` lack C; `oven_broil` lacks C and D; `oven_roast` lacks A; `pan_sear` lacks A and C; `slow_cooker` and `sous_vide` lack C and D; `steam` lacks B and C.
5. **`smoker` is narrow.** The old cut rejected smoker as "American pellet-grill sites only". This pass found a full 8-record leaf including burger patties and one Dutch ceramic-barbecue source, so it is registered, but every record is Group B. A smoked minced-chicken patty outside Group B would widen it.
6. **Boundary forms.** Declared boundaries in the leaves: stuffed or cheese-filled balls (`smoker` 6–7, `deep_fry` 8), home-minced whole thighs (`smoker` 8), sear-then-oven patties (`pan_sear` 1–6, `oven_bake` 4, 9), open-tray roasts only in `oven_roast` (dish, foil and lower-heat bakes stay in `oven_bake`), thin sauce or trivet pressure cooks (`pressure_cooker`), sauce-finished patties in `simmer` vs bare balls in water or thin broth in `boil`, separate sauces added after steaming (`steam` 5–7), children's shaped dish and loose egg-tofu mixture (`steam` 2–3), multi-method card counted on the pressure-cooker option only (`pressure_cooker` 10), frozen-meatball and broiler tips not counted, one pressure-multicooker stew mode (`pressure_cooker` 9), sauced-after-poaching record not counted in `poach`.
7. **Thin or uneven sources.** `pan_sear` holds 6 records, `oven_roast` and `smoker` and `sous_vide` 8 each, `oven_broil` 9. Many leaves print no figure in most records: `boil` and `deep_fry` and `pressure_cooker` and `steam` 10 of 10, `braise` 7 of 10, `simmer` 8 of 10, `slow_cooker` and `oven_broil` 7, `charcoal_grill` 1. `steam` records 5, 6 and 10 were read from full search extracts because the live fetches were rate-limited on 2026-12-21; several leaves note pages without printed publication dates or with author-country gaps.
8. **Overlaps declared.** No duplicate URL inside the cut and no URL shared with another cut or leaf (tree-wide grep, 2026-12-21). One candidate URL, `amindfullmom.com/bbq-chicken-burger`, is held only in `grill` and not double-counted in `smoker`.
9. **No verified safe-temperature authority fetched in this pass.** The `safe` band (74–77 °C) comes from the cut's data contract (`usda_safe_c: 74`, `usda_safe_f: 165`, `doneness:` block) and from leaf sources that print it. No USDA or Livsmedelsverket page was fetched this pass.
10. **Verification limits.** All 163 records were opened and read on 2026-12-21 by the research agents, except pages that rendered only in part or were read from full search extracts and are stated in the leaves. Other limits, negative searches and excluded leads are stated per leaf.
