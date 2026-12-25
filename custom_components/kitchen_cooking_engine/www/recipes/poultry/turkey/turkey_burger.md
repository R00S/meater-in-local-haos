<!-- KCE:CUT
type: cut
slug: turkey_burger
name: Turkey Burger
name_sv: Kalkonburgare
name_da: Kalkunburger
category: poultry
meat: ground_poultry
cut_type: Ground
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: safe
methods:
- air_fryer
- grill
- oven_bake
- pan_fry
- smoker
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
cooking_methods_researched: 1 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-12-25
rest_time_min: 2
rest_time_max: 5
carryover_temp_c: 2
culinary_groups: [A, B, C, D]
-->
# Turkey Burger — Cut Overview

## Cut profile

A grilled turkey burger is a 150–180 g shaped patty made from coarsely-ground turkey thigh — the standard for moisture and flavour because turkey breast (1–4 % fat) dries out on the high heat of a grill before reaching the food-safety threshold for ground poultry. Ground thigh carries 8–14 % fat plus the gelatinous connective tissue that holds patties together without binders. The cooking goal: drive the centre past 74 °C (165 °F) — the FDA/USDA threshold for ground poultry — while developing crisp, lacquered grill marks. Turkey patties tolerate slightly more aggressive aromatics than chicken because the meat is somewhat blander; sage, rosemary, mustard, paprika and lemon all carry well. Probe the geometric centre of the largest patty horizontally; carryover is small (1–2 °C).

Livsmedelsverket, the Swedish food authority, treats minced meat as cooked through at 70 °C; the USDA threshold for ground poultry is 74 °C (165 °F). The Swedish profile quotes the Swedish figure and keeps the file's 74 °C as the app's target.

## Styckesprofil

Kalkonburgare görs med fördel på grovmalt kalkonlår, som har mer fett och bindväv än bröstet och därför håller ihop utan bindemedel. Bröstfärs blir torr redan innan biffen fått färg på grillen, så välj lårfärs om du kan. Biffen formas till 150–180 gram, trycks lite tunnare i mitten och vänds en gång. Livsmedelsverket räknar färs som genomstekt vid 70 °C. Appens måltemperatur är 74 °C.

## Temperature evidence

Three leaves meet the 3-source consensus gate: `air_fryer` (five pull-and-served pairs), `grill`
(five pairs) and `pan_fry` (four pairs). Each of those three leaves opens its own
`## Temperature consensus`. `oven_bake` and `smoker` hold only single figures, so they record
their figures under `## Temperature evidence` and open no consensus. Across the 26 records, 14 are
pull-and-served pairs, 7 are single pull/core figures, 0 are bath figures and 5 state no figure.
One record is flagged: `grill` r6 (Mrs. Island Breeze, 160 °F / 71 °C single with no rested
figure, below the cut's 74 °C safe floor).

| Source | Leaf | Country | Figure | Method |
|---|---|---|---|---|
| America's Test Kitchen | `air_fryer` r1 | US | pull 73–75 °C (163–167 °F) → served 74–76 °C (165–169 °F) | 195 °C air fryer |
| Tina Nordström | `air_fryer` r3 | SE | pull 73–75 °C → served 74–76 °C | 195 °C air fryer |
| Alonna / MyIndianStove (air fryer) | `air_fryer` r5 | IN | pull 160 °F (70 °C) → rested 165 °F (75 °C) | 350 °F (180 °C) air fryer |
| Mütevazı Lezzetler (lezzetler.com) | `air_fryer` r6 | TR | not stated | 200 °C air fryer, 10 min |
| Alonna / MyIndianStove (grill) | `grill` r5 | IN | pull 160 °F (70 °C) → rested about 165 °F (74 °C) | direct grill, 5 + 5 min |
| Mrs. Island Breeze | `grill` r6 | Caribbean (US-published) | 160 °F (71 °C) single — **flagged** | 400 °F (204 °C) grill, 4 min per side |
| Jaymee Sire / Food Network | `oven_bake` r1 | US | 165 °F (74 °C) in the thickest part | 375 °F (190 °C) oven, 30–35 min |
| Tiffany McCauley / The Gracious Pantry | `oven_bake` r2 | US | 165 °F (74 °C) minimum | 350 °F (175 °C) oven, about 30 min |
| Alliance in Partnership | `oven_bake` r3 | GB | not stated (\"until golden and cooked through\") | 200 °C oven, 20 min |
| Rick T Cartman / Mynet | `oven_bake` r4 | TR | not stated | high oven, 4 min |
| Mad Backyard | `smoker` r1 | US | 165 °F (74 °C) final target (130 °F mid-smoke) | 325 °F (163 °C) smoker, 30–40 min + sear |
| Xiao Wang / Think Turkey | `smoker` r2 | CA | 165 °F (74 °C) internal | 275 °F (135 °C) smoker, about 30 min |
| Jess Jankowski / Easy Budget Recipes | `smoker` r3 | US | 165 °F (74 °C) internal | 250 °F (121 °C) smoker, about 1 h |
| Steve Clyka / Bradley Smoker | `smoker` r4 | CA | 165 °F (74 °C) internal | 250 °F (121 °C) smoker, about 2 1/2 h |
| USDA FSIS (safety reference) | cut frontmatter | US | 74 °C / 165 °F | safety floor |

The HEAD records in `air_fryer`, `grill` and `pan_fry` (records 1–4 in each) all print a
pull figure of 73–75 °C that the source pairs with a served figure of 74–76 °C; under the cut's
numeric convention these are counted as pull-and-served pairs and are not flagged. Five records
state no meat figure: `air_fryer` r6 (Turkish air-fryer burger, 200 °C for 10 minutes),
`pan_fry` r5 (Yemek.com, judged by cooking both sides in a pan), `pan_fry` r6 (The Chutney Life,
6–8 minutes per side until no longer pink), `oven_bake` r3 (Alliance in Partnership, "until golden
and cooked through") and `oven_bake` r4 (Mynet, 4 minutes in a hot oven). No leaf averages its
sources, and a pull figure paired with a rest to 165 °F (74 °C) is recorded as the source's
carryover instruction, not a safety claim, while a single figure or a rested figure below 74 °C is
flagged. Printed air-fryer, grill, oven and smoker settings are medium figures.

## Names for this cut in other languages

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| B | American English | turkey burger; turkey patty | Food Network (Jaymee Sire), *Baked Turkey Burgers with Harissa Yogurt Sauce*: "1 pound ground turkey", "Form into 3 or 4 patties"; The Gracious Pantry (Tiffany McCauley), *Baked Turkey Burgers*: "Form 6 patties" | this cut |
| B | British English | turkey burger; turkey mince | Alliance in Partnership, *Oven-baked turkey burgers with hidden veg*: "500g Turkey mince", "Form into four patties" | this cut |
| C | Turkish | hindi burger; hindi köfteli burger; hindi kıyma | Mynet (Rick T Cartman), *Pesto Soslu Hindi Burger*: "400 gr hindi kıyması"; Yemek.com, *Hindi Köfteli Burger*: "120 gram hindi kıyması"; lezzetler.com, *Asya Salatalı Hindi Burger (Airfryer)*: "500 gr hindi kıyma (%15 yağlı)" | this cut |
| D | Swedish | kalkonburgare; kalkonfärs | Tasteline, *Kalkonburgare*: "250 g kalkonfärs , extra mager", "Forma sedan 4 biffar", listed under *Burgare* | this cut |
| A | Indian English | Indian spiced turkey burgers; masala turkey burgers | MyIndianStove (Alonna), *Juicy Indian Spiced Turkey Burgers on the Grill or Stove*: "Cuisine: Indian-ish"; The Chutney Life (Palak Patel), *Masala Turkey Burgers with Tandoori Onions*: garam masala, cumin and tandoori masala | this cut |

The Danish form in this file's frontmatter (*Kalkunburger*) is not recorded here: no Danish page
was read in this pass. The Chinese, Japanese and Korean searches on 2026-12-25 returned no
fetched page that names this cut, so no name in those languages is recorded. The Swedish app name
(*Kalkonburgare*) matches the name used on the fetched Swedish page.

## Prominent recipes

### Juicy Indian Spiced Turkey Burgers (Alonna, MyIndianStove, Indian)
**Source**: myindianstove.com; https://myindianstove.com/turkey-burger (published 24 January 2020, modified 26 October 2021; fetched 2026-12-25) · **Serves** 4
A no-binder patty of ground turkey with scallion, ginger garlic paste, cumin, coriander, garam
masala, Kashmiri chilli, cilantro and mint, cooked 5 minutes a side on a direct grill (or in a
pan) to 160 °F (70 °C) and rested 5 minutes, with the source stating the temperature rises about
5 degrees while resting.

### Taste the Caribbean Turkey Burger (Mrs. Island Breeze, Caribbean)
**Source**: mrsislandbreeze.com; https://www.mrsislandbreeze.com/recipe-items/taste-the-caribbean-turkey-burger (published 17 July 2021; fetched 2026-12-25) · **Serves** 4
A jerk-seasoned ground-turkey patty bound with egg and panko, grilled at 400 °F for about 4
minutes per side to an internal 160 °F (71 °C) — a single figure below the cut's 74 °C safe floor
— then topped with Pepper Jack, mango-pineapple salsa and jerk BBQ sauce.

### Smoked Turkey Burgers (Mad Backyard, American)
**Source**: madbackyard.com; https://www.madbackyard.com/smoked-turkey-burgers (published 24 June 2022; fetched 2026-12-25) · **Serves** 4
Sautéed onion and garlic, parsley, sage and thyme mixed into 85/15 ground turkey, chilled 1–2
hours, then smoked at 325 °F for 30–40 minutes to about 130 °F and finished to 165 °F either in
the smoker or by a high-heat sear on the grill or in a cast-iron skillet.

### Hindi Köfteli Burger (Yemek.com, Turkish)
**Source**: yemek.com; https://yemek.com/tarif/hindi-kofteli-burger (fetched 2026-12-25) · **Serves** 1
A single 120 g turkey patty with garlic, olive oil, salt and pepper, rested 20 minutes in the
fridge and cooked on both sides in a lightly oiled pan, then built into a burger with lettuce,
tomato and red onion. The source prints no internal temperature.

## Research files by cooking method

| Method | Leaf | Records | Traditions | Groups | Numeric sources | Status |
|---|---|---|---|---|---|---|
| Air Fryer | [Air Fryer](./turkey_burger-air_fryer.md) | 6 | US ×2, SE, GB, IN, TR | A, B, C, D | 5 pairs | complete |
| Grill | [Grill](./turkey_burger-grill.md) | 6 | US, SE, Levantine/GB, GB, IN, Caribbean | A, B, C, D | 5 pairs + 1 single | complete |
| Oven Bake | [Oven Bake](./turkey_burger-oven_bake.md) | 4 | US ×2, GB, TR | B, C | 0 pairs + 2 single | complete |
| Pan Fry | [Pan Fry](./turkey_burger-pan_fry.md) | 6 | US ×2, SE, Levantine, TR, IN | A, B, C, D | 4 pairs | complete |
| Smoker | [Smoker](./turkey_burger-smoker.md) | 4 | US ×2, CA ×2 | B | 0 pairs + 4 single | complete |

All five declared methods now have a leaf file and every leaf meets the 4–6-source collection
gate; `methods:` equals the leaves exactly. Searched as methods and not registered this pass
(2026-12-25): `sous_vide` (Pampered Chef, SousVide Supreme, Anova and thymeandjoy — manufacturer
and blog cards, US, bath settings 60–63.5 °C below the cut's 74 °C floor, each finished with a
pan or grill sear; held as a lead), `pressure_cooker` (Simply Low Cal and Foodtalk Instant Pot
turkey burgers — US cards only, held as a lead), `oven_broil` (Peanut Blossom broiler card, 180 °F
target — US, held as a lead), `slow_cooker` (searches returned pressure-cooker and oven cards,
no qualifying slow-cooker turkey burger recipe fetched), `deep_fry` (no full deep-fried turkey
burger recipe found; the deepfriedhoney.com card is pan-fried), and not searched as a separate
method this pass: `braise`, `steam`, `stir_fry`, `poach`, `confit`, `salt_bake`, `cure`, `simmer`,
`charcoal_grill`, `whole_roast`. No empty leaf was created and no method without a qualifying
4–6-source leaf was added to `methods:`.

## Open gaps

### State of the cut — 2026-12-25 (first full pass)

Five leaves, five methods (`methods:` now equals the leaves exactly). This pass rebuilt the three
old leaves in the current format, added one `**Tradition**` line with its culinary group to each
of the thirteen HEAD records (records 1–5 in `air_fryer` and records 1–4 in `grill` and `pan_fry`;
`air_fryer` record 5 already carried its Group A label in its `**Inspired by**` line in HEAD),
added the
`culinary_groups` field to the cut and the leaves, added the temperature evidence table and the
language index, converted the method list to a table, created two new leaves (`oven_bake` and
`smoker`) and added thirteen new records:

1. `oven_bake` is a **new leaf** created from the method sweep (the cut had no oven-baked leaf
   although baked turkey burgers are common): Jaymee Sire / Food Network (US), Tiffany McCauley /
   The Gracious Pantry (US), Alliance in Partnership (UK) and Rick T Cartman / Mynet (Turkish,
   Group C). It adds Group C to an oven leaf and brings two single 165 °F figures.
2. `smoker` is a **new leaf** created from the same sweep: Mad Backyard (US), Xiao Wang / Think
   Turkey (Canadian), Jess Jankowski / Easy Budget Recipes (US) and Steve Clyka / Bradley Smoker
   (Canadian). All four are Group B, because smoked turkey burgers in the sources read are a
   North American barbecue genre; all four target 165 °F as a single internal figure.
3. `air_fryer` went from five to six records with a Turkish air-fryer turkey burger (lezzetler.com,
   Group C), which completes all four culinary groups in that leaf.
4. `grill` went from four to six records: Alonna / MyIndianStove's Indian spiced turkey burgers
   (Group A, 160 °F pull with a rest to about 165 °F) and Mrs. Island Breeze's Taste the Caribbean
   Turkey Burger (Group C, single 160 °F, flagged). The HEAD records 1–4 already covered Groups B,
   C (Ottolenghi's Levantine spicing, following the tree's classification of Ottolenghi as Group
   C) and D.
5. `pan_fry` went from four to six records: Yemek.com's Hindi Köfteli Burger (Turkish, Group C,
   no figure) and Palak Patel / The Chutney Life's masala turkey burgers (Indian, Group A, no
   figure). All four groups are now present.

Still open, as search results rather than assertions:

1. **Single-tradition leaves**: `smoker` is Group B only (two US and two Canadian records);
   `oven_bake` is Groups B and C only; `oven_bake` also holds two US records (one-source-per-
   tradition breach, records 1 and 2).
2. **Numeric gaps**: `oven_bake` has two numeric records (both 165 °F singles) and two records
   with no figure; `smoker` has four single 165 °F figures and no pull-and-served pair. Neither
   leaf meets the 3-source consensus gate.
3. **Group A depth**: `air_fryer` (MyIndianStove), `grill` (MyIndianStove) and `pan_fry` (The
   Chutney Life) each have one Group A record. `air_fryer` and `grill` both cite MyIndianStove,
   at two different URLs (air-fryer recipe and grill-or-stove recipe).
4. **Flagged record**: `grill` r6 (Mrs. Island Breeze) prints 160 °F (71 °C) as a single internal
   figure with no rested figure, below the 74 °C safe floor as written.
5. **Quantity limits in new records**: lezzetler.com gives no author and no internal temperature;
   Mynet prints "1 çay bardağı tuz" (a tea glass of salt) and its step 2 mentions garlic powder
   while the ingredient list gives 2 garlic cloves; Alliance in Partnership gives no author and
   no internal temperature; Mad Backyard carries a byline (Mads Martigan) and a modified date of 27 February 2024; Bradley Smoker's method is
   written as short paragraphs rather than numbered steps (numbered here for the record); The
   Chutney Life does not list salt in the ingredient list (the author confirms salt in the
   comments).
6. **Method leads not yet opened**: `sous_vide`, `pressure_cooker`, `oven_broil`, `slow_cooker`,
   `deep_fry` remain searched and not registered; `braise`, `steam`, `stir_fry`, `poach`, `confit`,
   `salt_bake`, `cure`, `simmer`, `charcoal_grill` and `whole_roast` were not searched as separate
   methods in this pass. None had a qualifying four-record set here.

### Cross-cut URL overlap

The thirteen URLs added on 2026-12-25 and the one HEAD air-fryer URL were checked tree-wide in
`recipes/`:

- `air_fryer`: lezzetler.com/asya-salatali-hindi-burger-airfryer-tarif-188595 (new);
  myindianstove.com/air-fryer-turkey-burgers (HEAD record r5)
- `grill`: myindianstove.com/turkey-burger,
  mrsislandbreeze.com/recipe-items/taste-the-caribbean-turkey-burger
- `pan_fry`: yemek.com/tarif/hindi-kofteli-burger,
  thechutneylife.com/masala-turkey-burgers-with-tandoori-onions-cilantro-jalapeno-sauce
- `oven_bake`: foodnetwork.com/fnk/recipes/baked-turkey-burgers-with-harissa-yogurt-sauce-11469841,
  thegraciouspantry.com/clean-eating-baked-turkey-burgers,
  allianceinpartnership.co.uk/oven-baked-turkey-burgers-with-hidden-veg,
  mynet.com/pesto-soslu-hindi-burger-1155106-myyemek
- `smoker`: madbackyard.com/smoked-turkey-burgers,
  canadianturkey.ca/en/recipe/smoked-turkey-cherry-burgers,
  easybudgetrecipes.com/smoked-turkey-burgers,
  bradleysmoker.com/blogs/recipes-chicken-fowl/smoked-turkey-burgers

One URL is shared with another cut file: the HEAD `air_fryer` record r5
(myindianstove.com/air-fryer-turkey-burgers) also appears in `ground_turkey.md` and
`ground_turkey-air_fryer.md`. It was in this cut before this pass and is kept under the trust
rule; the overlap is declared here. Two domains repeat with different recipe URLs elsewhere in
the tree: madbackyard.com appears in other smoker leaves (for example `tuna_steak-smoker.md`,
`mutton_chop-smoker.md`, `lamb_shank-smoker.md`) and bradleysmoker.com appears in other smoker
leaves (for example `rainbow_trout-smoker.md`, `pork_loin_roast-smoker.md`, `pork_tongue-smoker.md`),
but not with these burger URLs. No other new URL is shared with another cut file or inside this
cut itself: 26 records rest on 26 distinct source citations (14 full `https://` URLs and 12 HEAD
book-and-domain citations kept as written).
