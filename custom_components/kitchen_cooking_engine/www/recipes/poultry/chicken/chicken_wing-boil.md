<!-- KCE:CUT_METHOD
type: cut_method
slug: chicken_wing
method: boil
name: Chicken Wing × Boil
category: poultry
meat: chicken
cut_type: Dark Meat
culinary_groups: [A, B, D]
rest_time_min: 2
rest_time_max: 3
carryover_temp_c: 2
-->
# Chicken Wing × Boil — Recipe Temperature Research

> ✅ **STATUS: CONFORMS TO RECIPE_COLLECTION_TOR.md** — revalidated 2026-12-22

## Cut profile

The counted cut is the chicken wing — whole wings or wings split into flats (wingettes) and drumettes, bone-in and skin-on (Swedish *kycklingvingar*; Danish *kyllingevinger*; Japanese 手羽先 / 手羽元; Chinese 雞翼 / 鸡翅; Turkish *tavuk kanat*). Whole chickens, legs, thighs, breasts and other cuts are not counted. The dataset for this cut is `chicken_wing`.

**What this leaf holds.** Chicken wings fully submerged in water or a thin broth and cooked through in the liquid, then served as they are (plain, cold, or with a dipping sauce), used as a make-ahead stock of par-boiled wings, or finished afterwards by a dry-heat method. The wing is the smallest chicken cut with skin, so it reaches temperature quickly: the cards in this leaf give 8–30 minutes in the pot.

**Method boundary.** `boil` here is the wing cooked submerged in water or a thin broth as the cooking medium; the liquid is not a sauce that is reduced to glaze the wing. A wing blanched or par-boiled and then finished in a pan is kept as a boundary record and declared. Wings boiled and then stewed in a seasoned sauce belong to `braise`; wings gently poached and served cold in their broth belong to `poach`.

**Numeric convention.** For this cut a numeric source states a pull (or core-check) figure and a separate served or rested temperature. A single pull, core or bath figure is a source with a pull/core or bath figure, not a numeric source. **Numeric sources: 0.** No record in this leaf prints a rested or served temperature, so the 3-source consensus gate is not met and no `## Temperature consensus` is opened.

**The cut's bands.** The cut's bands are `safe` (74–77 °C, target 74 °C / 165 °F) and `dark_meat_optimal` (74–82 °C, target 77 °C / 170 °F); the cut recommends `dark_meat_optimal`. Figures below 74 °C or above 82 °C are flagged.

**Overlaps.** No counted record URL in this leaf appears in any other leaf or cut in the recipe tree (tree-wide grep across `www/recipes/` on 2026-12-22). Three earlier records that were gentle-poach cards — Woks of Love `woksoflove.com/poached-chicken-wings-with-secret-dipping-sauce`, Auntie Emily's Kitchen `auntieemily.com/salt-poached-chicken-wings` and Recipefairy `recipefairy.com/drunken-chicken-wings` — were removed from this leaf at cut assembly on 2026-12-22 and are counted in `chicken_wing-poach.md` only (see the search log).

## Styckesprofil

Kycklingvingar är små med mycket skinn, och kokning i vatten eller tunn buljong är den snällaste vägen till genomkokt kött. Den korta koktiden (cirka 10–20 minuter) och den tunna buljongen gör att vingarna blir möra utan att torka, och spadet kan sparas till sås, ris eller soppa.

Sjud hellre än stormkoka, då spricker inte skinnet. Lägg vingarna i ett lager så att vattnet täcker dem, skumma av och mät i den tjockaste delen. Det är koktiden och köttets färg som avgör, inte en fast temperatur.

## Source recipes

### 1. 茹で手羽先揚げ (Boiled chicken wings, then fried) — 全農チキンフーズグループ (JA-ZCF, Japanese publication)

**Inspired by**: 全農チキンフーズグループ (ZEN-NOH Chicken Foods Group), "茹で手羽先揚げ", お悩み解決 とり肉レシピ; https://ja-zcf.co.jp/learned/recipe/1095 (published 2025-04-08; fetched 2026-12-22).
**Tradition**: Japanese home kitchen make-ahead *shita-yude* (par-boiled) chicken wings — simmered with the green tops of Japanese leek, ginger, sake and salt, kept in the cooking liquid, then seasoned and fried crisp — **Culinary Group A** (Japanese).
**Serves**: 4 (fried portion uses 6 of the 12 wings) · **Prep**: not stated · **Cook**: par-boil 10 min; fry 5 min

**Ingredients (boiled wings)**
- 12 chicken wings (*tebasaki*)
- 6 cups water
- Green tops of 1 Japanese leek (*negi*)
- 1 thin slice ginger
- 2 tbsp sake
- 1 tsp salt

**Ingredients (fried portion)**
- 6 par-boiled wings
- ½ tbsp soy sauce
- ½ tsp salt
- Pinch pepper
- Flour, as needed; frying oil, as needed
- Lettuce and lemon, to serve

**Method**
1. Put the water and all the par-boil seasonings in a pot and bring to a boil; add the wings, skim the scum, and simmer on low heat for 10 minutes. The wings keep in the cooking liquid in a storage container in the fridge.
2. Pat 6 of the boiled wings dry, put them in a bowl and season with the soy sauce, salt and pepper.
3. Dry the seasoned wings again, dust with flour and fry in oil at 170 °C for 3 minutes; drain.
4. Serve with lettuce and lemon.

**What the source publishes about temperature**: **no internal temperature is printed**; the par-boil is timed at 10 minutes on low heat and the fry at 3 minutes in 170 °C oil. **Pull or core figure: none.** Served or rested figure: none. Not numeric.
**Boundary note**: par-boiled wings then deep-fried — a boil-then-fry boundary counted here for its featured 10-minute par-boil (the make-ahead boiled wing is the source's main subject); the finish is the same 170 °C oil as the `deep_fry` leaf.

### 2. Boiled Chicken Wings — Adina Beck, Where Is My Spoon (American card, German-based author)

**Inspired by**: Adina Beck, "Boiled Chicken Wings", Where Is My Spoon; https://whereismyspoon.co/boiled-chicken-wings/ (published 2022-03-14, last modified 2025-06-04; fetched 2026-12-22).
**Tradition**: an English-language "how to boil chicken wings" card (recipe card cuisine: American) by a Romanian-born, Germany-based author — plain boiled wings for rice, or par-boiled wings to finish on the grill, in the oven or in the deep fryer — **Culinary Group B** (American card; declared).
**Serves**: 4 · **Prep**: 2 min · **Cook**: 15 min · **Rest**: none

**Ingredients**
- 8 whole chicken wings or 16 split wings
- 1 chicken stock cube or 1 tsp stock powder or paste (or 1 tsp fine sea salt, ¼ tsp ground black pepper and 2 bay leaves)
- Optional for a fuller stock: 1 chopped onion, 1 chopped carrot, 2 chopped celery sticks, 2 garlic cloves, bay leaves, 3 cloves, 5 juniper berries

**Method**
1. Bring a large pot of water to a boil and dissolve the stock cube (or add the salt, pepper and bay leaves).
2. Add the chicken wings carefully.
3. Boil for 10–15 minutes, until cooked through; remove with a slotted spoon and drain on paper towels.
4. To parboil instead, boil the wings for 8 minutes only, dry them completely, and finish by grilling, baking or deep-frying until cooked through.

**What the source publishes about temperature**: the card's boil line says "until cooked through"; the notes and FAQ name an internal temperature of **165 °F / 74 °C** as the target for wings finished by another method (grill about 15–20 minutes on medium; oven about 20–30 minutes at 450 °F / 230 °C; deep fry at 350 °F / 180 °C; if only reheating boiled wings, 3 minutes in boiling water). **Pull or core figure: 165 °F / 74 °C (notes and FAQ).** Served or rested figure: none. Not numeric.

### 3. Boiled Chicken Wings — Justine, The Typical Mom / Temecula Blogs (American)

**Inspired by**: Justine, "Boiled Chicken Wings", The Typical Mom (temeculablogs.com); https://temeculablogs.com/boiled-chicken-wings/ (published 2025-06-09, updated 2026-12-06; fetched 2026-12-22).
**Tradition**: American home cooking — wingettes and drumettes boiled in seasoned water or broth, served tender with a sauce or crisped afterwards in the air fryer, oven or pan — **Culinary Group B** (American).
**Serves**: 2 · **Prep**: 10 min · **Cook**: 10 min (card; the method text says 10–15 min) · **Rest**: none

**Ingredients**
- 8–10 chicken wings (wingettes and drumettes)
- ½ tsp salt
- ½ tsp paprika
- 2 bay leaves
- ½ small onion, sliced
- Olive oil spray (if air-frying afterwards)
- Water or broth, to cover by ½ inch

**Method**
1. Put the wingettes and drumettes in a saucepan with the onion, bay leaves, salt and spices.
2. Cover with water or broth (½ inch above the top) and cook 10–15 minutes after the water boils at a steady rate, with a lid on; frozen wings take about 3–5 minutes longer.
3. They are done when the meat is tender enough to pull away from the bone, white in color, and 165 °F in the thickest part.
4. Remove the wings; strain the broth for soups or sauces. To crisp the skin, pat the wings dry and pan-fry, air-fry at 400 °F for 5 minutes, or broil 1 minute per side.

**What the source publishes about temperature**: done at a tender, white meat that pulls from the bone **and 165 °F in the thickest part**; the article stresses a safe 165 °F before serving. **Pull or core figure: 165 °F / 74 °C.** Served or rested figure: none. Not numeric.

### 4. Chicken Wings — Chef Wyatt Brege, brege.org (American professional recipe)

**Inspired by**: Chef Wyatt Brege, "Chicken Wings", brege.org (professional recipe pages); https://brege.org/recipes/pro/chicken-wings (published 2020-01-01, updated 2026-04-08; fetched 2026-12-22).
**Tradition**: American chef / food-service batch recipe — a case of wings poached at a gentle simmer in salted water, checked at 165 °F, then tossed with chili powder and salt while partly cooled — **Culinary Group B** (American).
**Yield**: 3 × 8 quarts (1 case, 40 lb wings) · **Prep**: not stated · **Cook**: 30 min poach · **Rest**: partly cooled before tossing

**Ingredients**
- 1 case chicken wings (40 lb)
- ¼ cup kosher salt
- 1 oz chili powder
- 1 oz kosher salt

**Method**
1. In a large stock pot, add the wings and the ¼ cup kosher salt, then fill with water until the wings are fully submerged.
2. Bring the stock pot to a boil, then poach at a gentle simmer for 30 minutes.
3. Check that the chicken has been poached to 165 °F, then strain.
4. Toss the partially cooled wings in the chili powder and 1 oz kosher salt, then let cool.

**What the source publishes about temperature**: poached at a gentle simmer for 30 minutes and checked at **165 °F**. **Pull or core figure: 165 °F / 74 °C.** Served or rested figure: none. Not numeric.
**Boundary note**: a professional batch card (40 lb case) with no consumer step-by-step beyond the four lines; counted as a chef's number-bearing boil source.

### 5. Comforting Chicken Soup with chicken wings — Petro Neagu, Easy Peasy Creative Ideas (Moldovan / Eastern European)

**Inspired by**: Petro Neagu, "Comforting Chicken Soup with chicken wings", Easy Peasy Creative Ideas; https://theseamanmom.com/chicken-wings-soup/ (published 2023-11-26, updated 2024-03-01; fetched 2026-12-22).
**Tradition**: Moldovan / Eastern European sour chicken soup — wings boiled in water, the meat pulled from the bones, then vegetables, borscht (or lemon juice) and beaten eggs added to the wing broth — **Culinary Group D** (Eastern Europe, declared; the card labels its cuisine "European").
**Serves**: 8 · **Prep**: 10 min · **Cook**: 1 h · **Rest**: none

**Ingredients**
- 3 lb chicken wings
- 2 medium carrots, grated
- ¼ cup grated parsnip
- 2 tbsp grated celery
- 2 medium zucchini, diced
- 2 small potatoes, peeled and diced
- 1 red bell pepper, diced
- 1 medium onion, diced
- 1 small can (about 14 oz) diced tomatoes
- 2–3 medium eggs
- 1 handful lovage, chopped
- Salt and pepper, to taste
- 2–3 cups homemade borscht (or lemon juice to taste)

**Method**
1. Cover the wings with water in a large pot, bring to a rolling boil, then turn the heat to medium-high and cook about 20 minutes.
2. Optionally remove the meat from the bones and the skin, return the meat to the pot and keep cooking the broth.
3. Add the potatoes and cook with the wings for 10 minutes.
4. Add 4 cups of water and the rest of the vegetables except the tomatoes; bring to a rolling boil, then turn the heat to low and simmer 20 more minutes until the meat is tender.
5. Add the tomatoes and cook 5 minutes; add the borscht and cook 2 minutes; beat the eggs and stir them in, then cook 3 minutes.
6. Season with salt and pepper, turn off the heat and add the chopped lovage.

**What the source publishes about temperature**: **no internal temperature and no probe step are printed**; doneness is a 20-minute rolling boil followed by simmering "until the meat is tender". **Pull or core figure: none.** Served or rested figure: none. Not numeric.
**Boundary note**: wings boiled for 20 minutes and then finished as a vegetable soup — a boil-then-simmer soup boundary, counted here for its 20-minute rolling boil of the wings.

## Temperature evidence — the consensus gate is not met

| # | Record | Group | Pull or core figure | Served or rested figure | Numeric source |
|---|--------|-------|---------------------|-------------------------|----------------|
| 1 | 全農チキンフーズグループ / JA-ZCF (Japanese) | A | none printed; 10 min low simmer, then 3 min fry at 170 °C | none | no |
| 2 | Where Is My Spoon / Adina Beck (American card) | B | 165 °F / 74 °C in the notes and FAQ; boil card: 10–15 min until cooked through | none | no |
| 3 | The Typical Mom / Justine (American) | B | 165 °F in the thickest part, meat pulls from the bone | none | no |
| 4 | brege.org / Chef Wyatt Brege (American, professional batch) | B | 165 °F after 30 min gentle simmer | none | no |
| 5 | Easy Peasy Creative Ideas / Petro Neagu (Moldovan) | D | none printed; 20 min rolling boil, then "until the meat is tender" | none | no |

**Numeric sources: 0. Pull or core figures: 3 (records 2, 3, 4). Bath figures: 0. Records with no figure: 2 (records 1, 5).** (0 + 3 + 0 + 2 = 5; each record counted once.) Three records name 165 °F / 74 °C, the cut's `safe` target — the common floor for boiled wings. No record prints a rested or served figure; no record prints a figure below 74 °C or above the band. The figures are not averaged.

## What makes this method special

Boiling is the gentlest and fastest way to cook a chicken wing: the wing is small, so water or a thin broth reaches the centre in 10–20 minutes, the skin stays intact if the pot only simmers, and the cooking liquid becomes a wing broth. Wings are the cheapest way to put chicken flavour into a soup, because the skin and small bones give up gelatine quickly.

The cards fall into three groups. The Japanese par-boil card (1) simmers the wings with leek, ginger and sake and keeps them as a make-ahead stock in the cooking liquid before a quick fry. The English-language how-to cards (2–4) boil wings to 165 °F and then either serve them with rice and sauce or crisp them by another method (2, 3), or chill them for food-service service (4). The Moldovan soup card (5) boils the wings first and builds a sour vegetable soup on the wing broth.

## Summary

Five boiled-wing records in the chicken_wing cut: one Group A (全農チキンフーズ, record 1), three Group B (Where Is My Spoon, record 2; The Typical Mom, record 3; Chef Wyatt Brege, record 4) and one Group D (Easy Peasy Creative Ideas, record 5). **Group C absent.** Three records print 165 °F / 74 °C, the cut's `safe` target; two print no internal temperature. There are 0 numeric sources, 3 pull/core figures, 0 bath figures and 2 records with no figure, so the leaf keeps `## Temperature evidence — the consensus gate is not met`.

## Verified language names

- Swedish: *kycklingvingar* is the cut's `name_sv`; no printed Swedish name appears in this leaf's counted records.
- Danish: *kyllingevinger* is the cut's `name_da`; no printed Danish name appears in this leaf's counted records.
- Japanese: 手羽先 (*tebasaki*, wing; record 1 title and ingredient list), 手羽元 in the search results only — no counted record prints it; 下茹で (*shita-yude*, par-boiling; record 1's title page and search-result text).
- English: *chicken wings*, *whole chicken wings*, *split wings*, *wingettes and drumettes* (records 2–5).
- No printed Chinese, Turkish, Russian, Polish, Korean or Thai name for the cut appears in this leaf's counted records.

## Collection status and search log

- **New 2026-12-22.** No earlier `boil` leaf existed for `chicken_wing`; this leaf was built from scratch. All records were fetched and read on 2026-12-22. **Updated the same day at cut assembly:** three records that are poaching cards — Woks of Love (`woksoflove.com/poached-chicken-wings-with-secret-dipping-sauce`, old record 1), Auntie Emily's Kitchen (`auntieemily.com/salt-poached-chicken-wings`, old record 2) and Recipefairy (`recipefairy.com/drunken-chicken-wings`, old record 4) — were removed from this leaf and are counted only in `chicken_wing-poach.md` (records 1, 2 and 3 there). The remaining five records were renumbered old 3, 5, 6, 7, 8 → 1–5; headings, evidence table and prose were updated.
- **Search languages and terms (2026-12-22):** English (*boiled chicken wings recipe*, *boiled chicken wings 165°F*, *boiled chicken wings soup recipe wings cooked in broth*, *poached chicken wings recipe author 165°F*, *chicken wings boiled in broth soup recipe author*); Chinese (*白切鸡翅 做法 煮 鸡翅*, *鸡翅 水煮 recipe white boiled chicken wings*, *boiled chicken wings with dipping sauce recipe*); Japanese (*手羽先 茹でる レシピ 火の通り 温度*); Turkish (*tavuk kanat haşlama tarifi* — rate-limited, then retried and returned only a pressure-cooker card and generic "how long to boil" articles).
- **Records:** 5 saved records on 5 distinct URLs (tree-wide grep across `www/recipes/` on 2026-12-22 found no match in any other leaf or cut). Headings 1–5; each has a URL, fetch date (2026-12-22), tradition, group A–D, ingredients with quantities, numbered steps and a temperature note.
- **Culinary groups:** A ×1 (record 1), B ×3 (records 2–4), D ×1 (record 5). **Group C absent.**
- **Numeric sources: 0** (0 numeric, 3 pull/core, 0 bath, 2 with no figure); the consensus gate is not met and no `## Temperature consensus` is opened.
- **Boundary notes:** record 1 is par-boiled then deep-fried (boil-then-fry); record 5 is a boil-then-simmer soup; records 2 and 3 offer par-boiling or crisping after boiling, and count on the boiling step; record 4 is a professional 40 lb batch card; record 2 is an American-labelled card by a Romanian-born author in Germany counted as Group B; record 5 is labelled "European" on the card and counted as Group D for its borscht and lovage.
- **Negative searches:** no Group C (Turkish, Nigerian, Caribbean, Arabic or Persian) boiled-wing recipe card with a named author, full quantities and numbered steps was found; the Turkish search returned a pressure-cooker *kanat haşlama* card (`klasiktatlar.com/duduklude-pratik-kanat-haslama-21832.html`) and generic boiling-time articles (`yemek.com/tavuk-kac-dakikada-haslanir`, `cnnturk.com`), none a pot-boil wing recipe. The Swedish, Danish, Russian and Polish searches were not completed: the web search hit rate limits on 2026-12-22 and the Japanese sentaku search returned only simmered/glazed *nimono* cards (`kyounoryouri.jp`, `delishkitchen.tv`, `rakuten.co.jp`, `kumiko-jp.com`) that belong to `braise`. These gaps are unsearched or rate-limited, not proven negative.
- **Examined and not used:** `reelsmeals.com/recipes/boiled-chicken-wings` — an Instagram video written down by the aggregator ReelsMeals, not the creator's own written recipe (social video); `chickenvibes.com/boiled-chicken-wings-recipe`, `chickenrecipeslab.com/chicken-wing-boil-recipe`, `justchickenrecipes.com/boil-chicken-wings-recipe`, `ilovechickenrecipes.com/chicken-wing-boil-recipe`, `mamachickenrecipes.com/chicken-wing-boil-recipe` — generic recipe sites with no named human author shown; `castironskilletcooking.com/boil-chicken-wings/` — boil-and-broil hybrid with no named author shown; `cincyshopper.com/no-fry-buffalo-wings-recipe` — boil 9 min then bake, a boil-then-bake hybrid that belongs to the oven leaf; `thefastrecipe.com/parboiled-chicken-wings` — par-boil only (8/10 min), no internal temperature, no named author shown; `cook1cook.com/en/recipe/8860` (Karen Ling) — soy-sauce poached wings steeped off the heat, held as a lead for `braise`/`poach`; `topick.hket.com/article/2612346` — Chef Lee Yuet-fat's master-stock (滷水) wings, a braise-style steep; `kevserinmutfagi.com/aci-tatli-soslu-tavuk-kanat-tarifi.html` — Turkish sweet-sour wings, not boiled; `simplechinesefood.com/recipe/chicken-wing-boiled-rice-non-oven-version` — a rice dish using deboned wings; `tatung.com` "Boiled Chicken Wings" — a rice-cooker appliance recipe, not a pot boil.
- **Uncertainty notes and limits:** records 1 and 5 print no internal temperature; record 1's boil is a par-boil before frying; record 4 is a batch-scale chef card with four short steps; record 2's group follows its card's "American" cuisine label, not the author's birth country; record 5's group is a declared Eastern-European soup call (card says "European"). Group C and the Nordic/Slavic languages remain open.

> ✅ **CONFORMS TO TOR** — Verified 2026-12-22. Five saved source recipes with full ingredients, numbered steps and honest temperature markers; Groups A ×1, B ×3, D ×1; 0 numeric sources, 3 pull or core figures (165 °F / 74 °C), 0 bath figures and 2 records with no figure; `## Temperature evidence — the consensus gate is not met`; no consensus opened; search log with negative searches and limits.
