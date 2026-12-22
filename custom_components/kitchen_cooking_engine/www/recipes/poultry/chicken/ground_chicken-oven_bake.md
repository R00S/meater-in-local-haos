<!-- KCE:CUT_METHOD
type: cut_method
slug: ground_chicken
method: oven_bake
name: Ground Chicken × Oven Bake
category: poultry
meat: ground_poultry
cut_type: Ground
culinary_groups: [A, C, D]
rest_time_min: 2
rest_time_max: 3
carryover_temp_c: 2
-->
# Ground Chicken × Oven Bake — Recipe Temperature Research

> ✅ **STATUS: CONFORMS TO RECIPE_COLLECTION_TOR.md** — revalidated 2026-12-22

## Cut profile

An oven bake of ground chicken puts the mince in a dish and lets the oven set it: a mince-and-pasta bake, a tray casserole, a scored mince slab, a layered mince-and-egg dish, or a mince-filled pastry. The counted cut is **ground/minced chicken** — Swedish *kycklingfärs*, Russian *куриный фарш*, Japanese *鶏ひき肉* (minced chicken). Whole chicken, legs, thighs, breasts and burgers are other cuts.

**Boundary.** The sibling cut `chicken_burger` owns minced chicken pressed into a patty or rolled into a ball. None of the five records here is a patty or a plain meatball: one is a Swedish mince-and-pasta lasagne (record 1), one is a tray casserole (record 2), one is a scored mince slab (record 3), one is a layered mince-and-egg oven dish (record 4) and one is a baked mince-filled pastry (record 5). Records 1 and 5 brown or cook the mince on the hob first and then bake the dish in the oven; that is a declared stage inside the bake, not a second method. A shaped meatloaf baked open is counted in the sibling leaf `ground_chicken-oven_roast.md`, not here. A stove-top simmer is `braise`/`simmer`, a skillet crumble is `pan_fry`, an air-fryer basket cook is `air_fryer`.

**Overlaps.** No URL in this leaf is counted in any other leaf or cut in `www/recipes/` (tree-wide grep on 2026-12-22, including every `chicken_burger-*.md` and `ground_chicken-*.md` leaf). Three of the five uncovered meatloaf cards first gathered here (TheCookful, Budget Bytes, Easy Chicken Recipes) are counted in `ground_chicken-oven_roast.md`; the other two (A Spicy Perspective and ICA "Kycklingfärslimpa med fetayoghurt") are counted in no leaf, because `oven_roast` already holds enough open-bake loaves and the duplicates had to be resolved to one leaf each. None of the five is counted in this leaf. All five records were fetched and read on 2026-12-22; this leaf did not exist in HEAD.

**Temperature target and numeric convention.** The cut's single band, unchanged from HEAD, is `safe` (**74–77 °C, target 74 °C / 165 °F**; `usda_safe_c: 74`, `usda_safe_f: 165`). Ground poultry has no pink window: every part of the mass must reach the target. A *numeric source* prints a pull or core figure **and** a separate served or rested figure; a single internal figure is counted as pull/core; a bath is counted as a bath figure; a record with neither is counted as no figure. Figures below 74 °C or above 77 °C are flagged.

**Probe placement**: insert the probe into the centre of the thickest part of the casserole, slab, lasagne or filling, clear of the dish wall and of the crust. Pull at 74 °C (165 °F); take the dish out when the centre reads the target and let it rest 2–3 minutes.

**What this leaf holds.** Five records on five distinct URLs: A ×2 (a Japanese baked mince slab and an Indonesian layered mince dish), C ×1 (a Nigerian baked mince pie) and D ×2 (one Swedish ICA lasagne and one Russian tray casserole). No record prints an internal meat temperature.

## Styckesprofil

Ugnsbakning av kycklingfärs ger jämn värme från alla håll och en yta som tar färg mot slutet. För kycklingfärs betyder det att hela den malda massan måste bli genomvarm, eftersom färs är blandad rakt igenom och inte har någon rosa zon, samtidigt som ytan blir gyllene utan att brännas innan mitten är klar. En form med lock av ost eller brödsmulor håller färsen saftig; en tunn skiva eller en fylld form blir klar snabbare.

Tryck ut färsen i en form eller ett ugnsfat och sätt termometern i mitten av den tjockaste delen, inte i formkanten eller i ytskiktet. Låt vila några minuter före servering så att värmen jämnas ut.

## Source recipes

### 1. Lasagne med kycklingfärs och grillad paprika — ICA (Swedish publication)
**Inspired by**: ICA, "Lasagne med kycklingfärs och grillad paprika", ICA.se; https://www.ica.se/recept/lasagne-med-kycklingfars-och-grillad-paprika-722718 (ICAs matkasse v 40 2017; published 2017-09-13; fetched and read 2026-12-22). Publication-as-author (Swedish grocery chain's recipe site; the card is from the ICA meal-kit service).
**Tradition**: Swedish everyday oven cook, Italian dish — *kycklingfärs* browned with oil, soy and pepper, stirred with sun-dried tomato tapenade, cream, milk and cornstarch, layered with lasagne sheets and roasted peppers and topped with grated cheese, baked at 225 °C — **Culinary Group D** (Swedish publication; the lasagne is a declared Italian dish call).
**Serves**: 4 · **Prep**: not stated · **Cook**: about 25 min · **Rest**: not stated

**Ingredients**
- about 500 g *kycklingfärs*
- 1 Tbsp oil
- 1 Tbsp Chinese soy sauce
- 1 pinch pepper
- 130 g sun-dried tomato tapenade
- 3 dl cooking cream
- 3 dl milk
- 1 Tbsp cornstarch
- 1 pack roasted peppers (530 g)
- 1 Tbsp butter or margarine
- 12 lasagne sheets
- 1 1/2 dl grated cheese
- 1 cucumber, for serving

**Method**
1. Set the oven to 225 °C.
2. Fry the mince in the oil in a pot. Season with soy and pepper and stir in the tapenade.
3. Mix the cream and milk with the cornstarch and pour over the mince; stir until the sauce thickens.
4. Drain the peppers and cut them into pieces.
5. Grease an ovenproof dish (about 20 × 30 cm). Layer lasagne sheets with the mince sauce and the peppers, finishing with a sheet, a little sauce and the cheese.
6. Bake in the lower part of the oven for about 25 minutes.
7. Cut the cucumber into sticks and serve with the lasagne.

**What the source publishes about temperature**: oven 225 °C; about 25 minutes in the lower part of the oven; no internal meat temperature is printed. **Pull or core figure: none printed. Served or rested figure: none printed. Not numeric. No figure.** The cues are the thickened sauce, the golden cheese top and the printed time.
**Boundary note**: the mince is browned on the hob and the assembled dish is baked in the oven; the hob stage is a declared step inside the bake, not a `pan_fry` record.
**Source strength**: full quantities and numbered steps; publication-as-author card; no printed internal temperature.

---

### 2. Запеканка из куриного фарша — Ольга Савелова (Olga Savelova), Совет да Еда (Russian)
**Inspired by**: Ольга Савелова (Olga Savelova), "Запеканка из куриного фарша", Совет да Еда (saveda.ru); https://saveda.ru/zapekanka-iz-kurinogo-farsha (published 28 March 2021; fetched and read 2026-12-22). Named author on the Russian home-recipe site.
**Tradition**: Russian home cooking — *куриный фарш* mixed with onion and bread soaked in milk, nutmeg, sour cream and egg yolks, lightened with whipped egg whites, spread in a 22 × 30 cm dish under tomato slices and baked at 180 °C — **Culinary Group D** (Russian).
**Serves**: 8 · **Prep**: 20 min · **Cook**: 50 min · **Rest**: not stated

**Ingredients**
- 900 g minced meat (chicken; the author grinds skinless breast fillet, any mince can be used)
- 5 large chicken eggs
- 2 onions
- 2 slices white bread
- 2 tomatoes
- 2/3 cup milk
- 5 Tbsp sour cream
- 1 Tbsp vegetable oil
- 1/3 tsp ground nutmeg
- ground pepper, to taste
- salt, to taste

**Method**
1. Put the chicken mince in a deep bowl.
2. Soak the slices of white bread in the milk. Put the onions and the bread (not squeezed) in a blender, grind, and add to the mince.
3. Season with salt and pepper, add the ground nutmeg, the sour cream and the egg yolks. Mix well.
4. Whip the egg whites with a pinch of salt to a stiff foam and add them to the mince in parts, folding gently.
5. Oil a 22 × 30 cm baking dish, spread the mixture evenly, slice the tomatoes and arrange them on top.
6. Bake at 180 °C for about 50 minutes, until the top is golden brown; take the dish out as soon as it browns.
7. Cut into portions and serve.

**What the source publishes about temperature**: oven 180 °C; about 50 minutes until golden brown ("Как только запеканка зарумянится, вынимаем её"); no internal temperature is printed. **Pull or core figure: none printed. Served or rested figure: none printed. Not numeric. No figure.** The only cue is the golden-brown top.
**Boundary note**: the mince is not browned first; the whipped egg whites are a declared raising technique (the author's own note).
**Source strength**: named author, full quantities and numbered steps; no printed internal temperature.

---

### 3. Baked Chicken Mince — Hiroko Liston, Hiroko's Recipes (Japanese home cooking, Melbourne)
**Inspired by**: Hiroko Liston, "Baked Chicken Mince", Hiroko's Recipes; https://hirokoliston.com/baked-chicken-mince/ (published 2021-01-06; fetched and read 2026-12-22). Named author, a Japanese home cook based in Melbourne.
**Tradition**: Japanese home cooking — *鶏ひき肉* (chicken mince) mixed with spring onion, shiitake, ginger, red miso, soy sauce, mirin, sugar, egg and panko, formed into a 2–3 cm slab on a foil tray and baked at 180 °C; a baked version of the New Year dish *matsukaze* (Wind in the Pines) — **Culinary Group A** (Japanese; declared).
**Serves**: 4–6 · **Prep**: not stated · **Cook**: 15–20 min · **Rest**: cools completely before cutting

**Ingredients**
- 500 g chicken mince (chicken thigh preferred, breast is fine)
- 1 spring onion, finely chopped
- 2 shiitake, finely chopped (other finely chopped vegetables can be added)
- 1 small piece ginger, grated
- 1 tablespoon red miso (or dark colour miso)
- 1 tablespoon soy sauce
- 1 tablespoon mirin
- 1 teaspoon sugar
- 1 egg
- 1/4 cup panko breadcrumbs
- toasted sesame seeds, for topping

**Method**
1. Preheat the oven to 180 °C. Line a baking tray with a sheet of foil and lightly oil it (or oil an 18 cm square cake tin).
2. Combine the chicken mince, vegetables and seasonings very well. Add the egg and mix well, then add the panko and mix well.
3. On the prepared tray, form the mixture into a 2–3 cm thick square or rectangle.
4. Fold up the edges of the foil to form a box and smooth the surface (or spread the mixture in the tin and smooth the surface).
5. Sprinkle generously with sesame seeds.
6. Bake for 15–20 minutes, or until cooked through.
7. Cool completely, cut into bite-size pieces and serve (on bamboo sticks, the author suggests).

**What the source publishes about temperature**: oven 180 °C; 15–20 minutes, or until cooked through; no internal meat temperature is printed. **Pull or core figure: none printed. Served or rested figure: none printed. Not numeric. No figure.** The cues are the printed time and the "cooked through" wording.
**Boundary note**: a scored slab of mince, not patties or balls; the foil box is a tray liner, not a covered roast.
**Source strength**: named author, full quantities and numbered steps; no printed internal temperature.

---

### 4. Minced Chicken in Oven Dish (Kipgehakt in vuurvaste schotel) — Pauline Chavannes de Senerpont Domis, Pisang Susu (Indonesian, from Beb Vuyk's cookbook)
**Inspired by**: Pauline Chavannes de Senerpont Domis, "Minced Chicken in Oven Dish", Pisang Susu; https://pisangsusu.com/minced-chicken-oven-dish (published 26 September 2017; updated 2 March 2018; fetched and read 2026-12-22). Named author; the recipe is her adaptation of Beb Vuyk's *Groot Indonesisch kookboek*, recipe #304 (p. 258).
**Tradition**: Indonesian-Dutch home cooking from Beb Vuyk's cookbook — minced chicken mixed with onion, garlic, celery, nutmeg and broth, folded with diced boiled potato, spread about 5 cm thick in an oven dish, covered with beaten egg, breadcrumbs and butter and baked at 180 °C — **Culinary Group A** (Indonesian dish from an Indonesian cookbook; declared).
**Serves**: 4 (the author's own version with 500 g mince) · **Prep**: not stated · **Cook**: 40 min ("ready in 1 hour, the way I make it") · **Rest**: not stated

**Ingredients**
- 500 g minced chicken
- 1/2 teaspoon salt
- 1 teaspoon pepper
- 2 teaspoons nutmeg
- 3 tablespoons shredded onion
- 1 slice of a garlic clove
- 1 tablespoon chopped celery
- about 3 tablespoons broth (a broth cube is fine; the author uses beef broth)
- some leftover boiled potatoes, cut into small pieces (optional)
- 1 egg, beaten
- breadcrumbs
- a few lumps of butter

**Method**
1. Mix the minced chicken with the onion, garlic, pepper, salt, nutmeg and chopped celery in a bowl and add about three tablespoons of broth.
2. Cut the leftover boiled potatoes into small pieces and fold them through the mix.
3. Spread a layer of the mixture about 5 cm thick in an oven dish and pour the beaten egg over it.
4. Sprinkle breadcrumbs over the egg and dot with a few lumps of butter.
5. Bake at 180 °C for 40 minutes; check the meat after half an hour, as ovens and dishes differ.
6. Serve with white rice, a cucumber salad and sambal.

**What the source publishes about temperature**: oven 180 °C for 40 minutes (the author's own chosen time; the cookbook prints none); check after half an hour; no internal meat temperature is printed. **Pull or core figure: none printed. Served or rested figure: none printed. Not numeric. No figure.** The cue is the crunchy topping and the printed time.
**Boundary note**: a layered mince dish in an oven dish, not a patty or ball; the page writes the method as prose (not numbered), and the numbered steps above follow its order.
**Source strength**: named author, quantities for every ingredient (the author adds the three seasonings the cookbook leaves out), method in prose; book recipe credited.

---

### 5. How to make Chicken Pie (Nigerian / African Chicken Pie) — Lola Osinkolu, Chef Lola's Kitchen (Nigerian)
**Inspired by**: Lola Osinkolu, "How to make Chicken Pie", Chef Lola's Kitchen; https://cheflolaskitchen.com/african-chicken-pie (published 7 September 2016; updated 16 May 2022; fetched and read 2026-12-22). Named author (Chef Lola's Kitchen).
**Tradition**: Nigerian home cooking — a pastry of flour, butter, margarine and baking powder filled with a hob-cooked stuffing of ground chicken, potatoes, carrots, onion, curry, thyme-like seasoning cube, black pepper and chilli, baked at 350 °F until golden brown — **Culinary Group C** (Nigerian).
**Serves**: 15 (the author says she got 10 average pies) · **Prep**: 1 h · **Cook**: 20–25 min · **Rest**: not stated

**Ingredients**
- Filling: 1 pound ground chicken; 1 cup diced potatoes; 3/4 cup diced carrots; 1 small onion, diced; 1/4 teaspoon black pepper; 1/4 teaspoon chilli powder; 1 seasoning cube; salt to taste; 2 tablespoons vegetable oil; 1/4 teaspoon curry powder; 2 tablespoons flour; 1/2 cup water
- Pastry: 4 cups all-purpose flour; 140 g butter (10 Tbsp); 140 g margarine (10 Tbsp); 1 teaspoon baking powder; a pinch of salt; 1/2 teaspoon nutmeg (optional); 4–5 tablespoons water or milk; 1 egg, for egg wash

**Method**
1. Filling: preheat the oil in a pan, add the diced onion and sauté over medium heat until translucent.
2. Add the ground chicken and cook until it is no longer pink, about 5 minutes.
3. Add the seasoning cube, black pepper, chilli powder, salt, diced potatoes and carrots and cook until the vegetables are tender.
4. Mix the flour with the water and stir it into the filling; simmer for about a minute until it thickens. Set aside to cool.
5. Pastry: mix the flour, salt and baking powder; cut in the butter and margarine with your hands until crumbly. Add the water a little at a time until a slightly stiff dough forms, knead for about a minute and chill for about 20 minutes.
6. Roll out the pastry, cut rectangles or circles, fill with the chicken mixture, brush the edges with the whisked egg, fold and crimp with a fork.
7. Brush the tops with egg, prick each pie two or three times and place on a parchment-lined baking sheet. Bake in a 350 °F preheated oven for 20–25 minutes, or until golden brown.

**What the source publishes about temperature**: oven 350 °F for 20–25 minutes, or until golden brown; no internal meat temperature is printed. **Pull or core figure: none printed. Served or rested figure: none printed. Not numeric. No figure.** The ground chicken is cooked until no longer pink on the hob before the pie is assembled.
**Boundary note**: a baked pastry filled with ground chicken; the oven bake is the pastry stage and the mince is cooked through on the hob first. Counted on the oven-baked mince-filled dish, the same boundary the `air_fryer` leaf used for keema samosas and puffs.
**Source strength**: named author, full quantities and numbered steps; no printed internal temperature.

---

## Temperature evidence — the consensus gate is not met

| # | Record | Group | Pull or core figure | Served or rested figure | Numeric source |
|---|--------|-------|---------------------|-------------------------|----------------|
| 1 | ICA (Swedish publication) | D | none printed; 225 °C, about 25 min | none | no |
| 2 | Совет да Еда / Ольга Савелова (Russian) | D | none printed; 180 °C, about 50 min until golden brown | none | no |
| 3 | Hiroko's Recipes / Hiroko Liston (Japanese home cooking) | A | none printed; 180 °C, 15–20 min or until cooked through | none | no |
| 4 | Pisang Susu / Pauline Chavannes de Senerpont Domis (Indonesian) | A | none printed; 180 °C, 40 min | none | no |
| 5 | Chef Lola's Kitchen / Lola Osinkolu (Nigerian) | C | none printed; 350 °F, 20–25 min until golden brown | none | no |

**Numeric sources: 0. Pull or core figures: 0. Bath figures: 0. Records with no figure: 5 (records 1–5)** (0 + 0 + 0 + 5 = 5). No record prints a pull figure with a separate served or rested figure, so the 3-source gate of `RECIPE_ANALYSIS_TOR.md` is not met; this leaf keeps `## Temperature evidence — the consensus gate is not met` and opens no `## Temperature consensus`. No figure is averaged, and no figure sits outside the cut's 74–77 °C band.

**What the figures say.** All five records print no meat temperature; their cues are the oven temperature and time (180–225 °C / 350 °F for 15–50 minutes), a golden-brown top, a thickened sauce or "cooked through".

## What makes this method special

An oven bake of ground chicken is a set-and-forget cook. The mince is spread or layered in a dish with a wet ingredient (cream sauce, sour cream and egg, beaten egg, or a hob-cooked filling) and the oven sets it from the outside in. Because ground poultry is mixed through, the centre is the slowest point to reach the target, and none of these five cards prints an internal temperature: they rely on time, oven heat and a colour cue.

Two of the five cards brown or cook the mince on the hob first: the Swedish mince-and-pasta lasagne (record 1) and the Nigerian pie filling (record 5). The Russian casserole (record 2) lightens the mince with whipped egg whites, the Japanese *matsukaze*-style slab (record 3) is a shallow 2–3 cm layer done in 15–20 minutes at 180 °C, and the Indonesian dish (record 4) sets a layer of spiced mince under egg and breadcrumbs.

## Summary

Five source recipes for oven-baked ground chicken from three culinary groups: two Group A (a Japanese *matsukaze*-style baked mince slab and an Indonesian layered mince dish from Beb Vuyk's cookbook), one Group C (a Nigerian chicken pie with a ground-chicken filling) and two Group D (one ICA kycklingfärs lasagne and a Russian chicken-mince casserole). The cut had no `oven_bake` leaf before this pass; all five records were fetched and read on 2026-12-22. No record prints an internal meat temperature: 0 numeric, 0 pull or core figures, 0 bath figures and 5 records with no figure. The 3-source gate is not met and no consensus is opened. Groups: `culinary_groups: [A, C, D]`.

## Verified language names

- Swedish: *kycklingfärs* (record 1 ingredient list; the cut's `name_sv` is `Kycklingfärs`).
- Russian: *куриного фарша* (record 2 title), *куриный фарш* (record 2 ingredient list: "мясной фарш (куриный)"), *запеканка* (record 2 title).
- Japanese: *鶏ひき肉* (record 3 Tradition line; the page itself prints "chicken mince").
- Indonesian / Dutch: *kipgehakt in vuurvaste schotel* (record 4 Dutch title), *kipgehakt* (record 4 Dutch title), *minced chicken* (record 4 English title).
- English: *ground chicken* (record 5), *chicken mince* (record 3), *minced chicken* (record 4), *chicken pie* (record 5).
- No printed Danish, Norwegian, Turkish, Polish, Chinese, Korean or Arabic name for the cut appears in this leaf's counted records.

## Collection status and search log

- **New 2026-12-22** in the current format; this leaf did not exist in HEAD. One researcher for this leaf only.
- **Records:** 5 on 5 distinct tree-unique URLs (tree-wide grep across `www/recipes/`, 2026-12-22, including all `chicken_burger-*.md` and `ground_chicken-*.md` leaves; none of the 5 URLs appears anywhere else in the tree). Each record has a URL, fetch date, author or publication, Tradition with a group letter, ingredients with quantities, numbered steps and the temperature note as printed. No URL inside the leaf is repeated.
- **Groups:** A ×2 (records 3, 4), C ×1 (record 5), D ×2 (records 1, 2); `culinary_groups: [A, C, D]`.
- **Temperature markers:** 0 numeric, 0 pull/core figures, 0 bath, 5 with no figure (records 1–5) = 5. Gate not met; no consensus opened. No figure is flagged.
- **The 4-record floor is met** (5 records).
- **Moved to the sibling leaf or dropped:** of the five uncovered meatloaf cards first gathered here, TheCookful (Christine Pittman), Budget Bytes (Jennie Alley) and Easy Chicken Recipes (Becky Hardin) are counted in `ground_chicken-oven_roast.md` (open roast of loaves); A Spicy Perspective (Sommer Collier) and ICA "Kycklingfärslimpa med fetayoghurt" are counted in no leaf. None of the five is counted in this leaf.
- **Search languages and terms (2026-12-22):** English (*ground chicken meatloaf recipe 165°F oven*, *baked ground chicken casserole recipe*, *baked minced chicken recipe oven*, *Nigerian chicken meat pie ground chicken*); Swedish (*kycklingfärs ugnsform recept*, *kycklingfärslimpa recept ugn innertemperatur*); Russian (*запеканка из куриного фарша в духовке рецепт температура*); Turkish (*tavuk kıyması fırında tarif*, *fırında tavuk kıymalı yemek*); Levantine (*kibbeh bil saniyeh ground chicken baked tray recipe*); East/Southeast Asian and Indonesian (*minced chicken baked oven recipe Asian*, *minced chicken oven dish*).
- **Negative searches and uncompleted searches:** no Turkish oven-baked loose ground-chicken dish with a named author and quantities was found — the hits were köfte/patty cards (sibling `chicken_burger`), börek cards with first-name-only authors, or whole-chicken tray bakes; no Lebanese or Egyptian kibbeh bil saniyeh printed with chicken mince was found (The Matbakh's chicken version is a prose variation on a beef recipe); no Chinese- or Korean-language baked-mince card appeared in the returned results; Danish, Norwegian, Polish and Ukrainian queries were not run (time limits) — that is uncompleted, not a proven negative.
- **Examined and not used:**
  - Köket.se, "Kycklingfärslimpa" (Blanka Nandin, from Nyhetsmorgon) — https://www.koket.se/blanka_nandin/varmratter/kyckling_och_fagel/kycklingfarslimpa — 1 kg mince, 150 °C for 30 minutes, no internal temperature; the printed bake is short for 1 kg of mince at that oven temperature, so it is held as a lead, not counted.
  - The Matbakh, "Kibbeh Bil Sanieh (Baked Kibbeh)" (Mariam Nabbout) — https://thematbakh.com/baked-kibbeh-bil-sanieh — the counted recipe is beef; the chicken version is a prose variation only ("I often make this exact same recipe but with an equal amount of minced chicken"); not counted.
  - Güncel Tarif, "Tavuk Kıymalı Börek" (author MERVE, first name only) — https://www.gunceltarif.com/tavuk-kiymali-borek — first-name-only author and no quantities for the seasonings; not counted.
  - FitNigerian "Nigerian Chicken Pie", Immaculate Ruému "Perfectly Stuffed Nigerian Chicken Pies", All Nigerian Recipes "Chicken Pie", My Diaspora Kitchen "Nigerian Chicken Pie" — further Nigerian chicken pie cards seen in search results; not read in full this pass, and one Nigerian record (record 5) already holds Group C.
  - Rutxt.ru, "Запеканка из фарша, кабачков и капусты" (Светлана Гуагова; chicken fillet ground for the mince, 180 °C 35–40 min) — a Russian mince-and-vegetable casserole seen in search results; not read in full.
  - ICA "Lättlagad kycklinglasagne", ICA "Kycklinglasagne med rotfrukter", Kronfågel "Kycklinglasagne Tricolore" — further Swedish kycklingfärs lasagne cards seen in search results; not counted (one ICA lasagne record, record 1).
  - Arla "Kycklinglasagne" — uses chicken breast fillet, not mince; rejected as another cut.
  - Food.ru "Запеканка из куриного филе" — mince from chicken fillet, seen in search results only; not read in full; held as a lead.
- **Boundary notes:** the sibling cut `chicken_burger` owns minced chicken shaped into a patty or ball, and none of the five records here is a patty or plain meatball (pasta bake 1, tray casserole 2, scored slab 3, layered oven dish 4, baked filled pastry 5). Records 1 and 5 cook the mince on the hob first and then bake the assembled dish; that stage is declared in each record. Shaped meatloaves baked open are in `ground_chicken-oven_roast.md`.
- **Uncertainty notes and limits:** record 1 is an ICA meal-kit card published under the publication's byline "ICA" with no individual cook named, and its publication date comes from search metadata; record 2's author grinds skinless breast fillet for the mince and notes any mince works; record 3's author is a Japanese home cook based in Melbourne and the page prints no Japanese script; record 4's page writes the method as prose and the numbered steps follow its order, with the seasoning amounts the author added to Beb Vuyk's cookbook recipe #304 from the 1960s–70s; record 5's card prints 15 servings while the author's text says it made 10 average pies, and the ground chicken is cooked until no longer pink on the hob before the pie is assembled.
- **Verification limits:** none of the five records is carried from HEAD; all five pages were fetched and read on 2026-12-22.

> ✅ **CONFORMS TO TOR** — Verified 2026-12-22. Five saved source recipes on five distinct, tree-unique URLs with full ingredients, quantities, numbered steps and honest temperature markers; Groups A ×2, C ×1, D ×2; 0 numeric sources, 0 single pull or core figures, 0 bath figures and 5 records with no figure; `## Temperature evidence — the consensus gate is not met`, no consensus opened; Styckesprofil in Swedish with no degree signs; headings = Inspired by = Tradition = evidence rows = 5; no duplicate URL and no overlap with any other leaf or cut.
