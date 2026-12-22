<!-- KCE:CUT_METHOD
type: cut_method
slug: ground_chicken
method: steam
name: Ground Chicken × Steam
category: poultry
meat: ground_poultry
cut_type: Ground
culinary_groups: [A, B, D]
rest_time_min: 2
rest_time_max: 3
carryover_temp_c: 2
-->
# Ground Chicken × Steam — Recipe Temperature Research

> ✅ **STATUS: CONFORMS TO RECIPE_COLLECTION_TOR.md** — revalidated 2026-12-22

## Cut profile

The counted cut is **ground chicken** — minced chicken meat (*kycklingfärs*; Danish *hakket kyllingekød*; Japanese 鶏ひき肉; Chinese 鸡绞肉 / 鸡肉碎; Russian *куриный фарш*). Whole chicken pieces, wings, legs, thighs and other cuts are not counted. The dataset for this cut is `ground_chicken`.

**What this leaf holds.** Ground chicken cooked by steam: two Cantonese-style salted-fish steamed chicken cakes (records 1 and 2, flat cakes pressed into a steaming dish), a Filipino steamed chicken embutido log (record 3, wrapped in foil and steamed), a Japanese *chawanmushi* with chicken mince (record 4), two Chinese steamed chicken dumpling cards (records 5 and 6, mince in a wrapper, steamed) and a British steamed-then-fried chicken and shiitake dumpling card (record 7), and a Russian *манты* with chicken mince (record 8, mince in a hand-rolled dough, steamed).

**Method boundary.** `steam` here is heat from vapour: the food sits on a dish, a rack or in a steamer basket above boiling water, or is wrapped and placed in a steamer. The sibling methods are declared: `boil` is mince boiled hard in a thin soup or porridge (`ground_chicken-boil.md`); `poach` is forcemeat set in liquid held below a rolling boil (`ground_chicken-poach.md`); `deep_fry` and `pan_fry` are the oil-cooked leaves. Wrapper and foil forms are counted on the **steam stage**, the same way `ground_chicken-deep_fry.md` counts samosas and spring rolls: the dumpling and manti records (5–8) steam the filling in a wrapper or dough, and the embutido (record 3) steams the mince wrapped in foil. The BBC dumplings (record 7) are steamed for 9 minutes and then finished on their flat side in a frying pan; they are counted on the steam stage only and the finish is declared in the record. The sibling cut `chicken_burger` owns minced chicken shaped into a burger **patty or a ball**; the flat steam cakes (records 1–2) are 蒸肉餅-style cakes pressed flat into a steaming dish and are not burger patties or meatballs, and no burger patty, köfte or round meatball card is counted here. The Japanese *chawanmushi* (record 4) is a savoury custard with 50 g of chicken mince stirred into the egg; it is counted as a steamed dish in which the ground chicken is the meat.

**Numeric convention.** For this cut a numeric source states a pull (or core-check) figure and a separate served or rested temperature. A single pull or core figure without a separate rested figure is a pull/core figure, not a numeric source. A cooking-liquid or steamer temperature is context and is not a meat figure. **Numeric sources: 0. Pull or core figures: 1 (record 3). Bath figures: 0. Records with no figure: 7 (records 1, 2, 4, 5, 6, 7, 8)** (0 + 1 + 0 + 7 = 8).

**The cut's band and what the figures say.** The cut's single band is `safe` (**74–77 °C, target 74 °C / 165 °F**; `usda_safe_c: 74`, `usda_safe_f: 165`), with a declared rest of 2–3 minutes and 2 °C carryover. Ground poultry has no pink window: every part of the mass must reach the target. One record prints a meat figure: record 3 states an internal temperature of **165 °F (74 °C)** — the cut's `safe` target and floor, inside the band, no flag. No record prints a served or rested temperature, and no record prints a figure outside the 74–77 °C band. The other seven records rely on printed steam times (8–60 minutes) and on cues: the cake juice pooling in the dish (record 1), the meat thoroughly cooked through (records 2, 5, 6, 7), the filling set inside the wrapper or foil (records 3, 5, 6, 7, 8), clear juice when a skewer is pressed into the centre (record 4). The figures are not averaged.

**Probe placement.** Insert the probe into the centre of the thickest part of the meat: the middle of the flat cake (records 1–2), the middle of the foil-wrapped log (record 3), the centre of the custard (record 4), or the thickest dumpling or manti through the wrapper into the filling (records 5–8). Pull at 74 °C (165 °F), and rest 2–3 minutes.

**Overlaps.** No record URL in this leaf appears in any other leaf or cut in the recipe tree (tree-wide grep across `www/recipes/` on 2026-12-22). Two candidates found in the search — `springtomorrow.com/steamed-minced-chicken-with-broccoli-egg-tofu-recipe` and `icook.tw/recipes/334268` — are counted records of the sibling `chicken_burger-steam.md` and are not counted here (see Examined and not used). `bbc.co.uk/food/recipes/chicken_and_shiitake_07693` is named in `ground_chicken-deep_fry.md` only as a dumpling card that is not deep-fried; it is counted here on its steam stage.

## Styckesprofil

Ångning ger fuktig, jämn värme så att kycklingfärsen blir mjuk och saftig utan brynt yta. I Kina och Vietnam ångas färsen som platt kaka på ett fat, ofta med salt fisk eller salted egg, och i Japan ångas den i en savoury äggstuvning. Färs är blandad rakt igenom, så hela massan måste bli genomkokt: forma kakan tunt och jämnt så att värmen når mitten.

Lägg kakan på ett värmetåligt fat med kant, eller ånga fyllda dumplings och manti i en ångkorg med lock. Håll ångan igång och kontrollera tiden: kakan är klar när köttsaften samlas i fatet och en sticka i mitten ger klar vätska. Mät i den tjockaste delen och låt vila en kort stund före servering.

## Source recipes

### 1. Chinese Steamed Chicken Cake with Salted Fish — Alissa Love, Aly Cooks (Cantonese dish; Singapore publication)

**Inspired by**: Alissa Love, "Chinese Steamed Chicken Cake with Salted Fish", Aly Cooks; https://www.alycooks.com/post/chinese-steamed-chicken-cake-with-salted-fish (published 2020-06-23; fetched 2026-12-22). Source strength: named author, full ingredient list with weights and spoons, six numbered steps; no internal temperature printed.
**Tradition**: Cantonese-style steamed minced meat cake (蒸肉餅), here made with minced chicken and topped with crisply fried salted fish — the author's lighter take on a Cantonese pork cake — **Culinary Group A**.
**Cut name used**: 250 g minced chicken.
**Serves**: 2 · **Prep**: 5 min + at least 30 min marination (page: 45 min total including marination) · **Cook**: 10 min steam + 2–3 min rest in the dish · **Rest**: 2–3 min (in the dish)
**Temperature guidance**:
- No internal temperature printed
- Steam for 10 min in a pre-heated steamer, then let the cake sit for 2–3 min in the dish so the pooled juice is absorbed
- Doneness cue: a liquid sauce pools in the bowl after 10 min of steaming; the author steams in a deep dish because "liquid will be released during the cooking"

**Ingredients**
- 250 g minced chicken
- ½ teaspoon sesame oil
- 2 teaspoons cornstarch
- 2 tablespoons water
- 1 spring onion, chopped
- Dash of baking soda
- Salt and white pepper, to taste
- For the topping: a 3 cm wedge of salted fish, cut into thin slices and fried until crispy; 2 cm fresh ginger, julienned; 1 spring onion, chopped; 1 red chili, thinly sliced

**Method**
1. Fry the thinly sliced salted fish until crispy and golden brown; set aside.
2. In a mixing bowl combine the 250 g minced chicken, ½ teaspoon sesame oil, 2 teaspoons cornstarch, 2 tablespoons water, the chopped spring onion, a pinch of baking soda, salt and white pepper. Leave to marinate for at least 30 minutes.
3. Place the meat in a deep metal dish suitable for steaming and gently form it into a flat cake; the author stresses a deep dish, not a plate, because liquid is released during cooking.
4. Arrange and distribute the fried salted fish, ginger, spring onion and chili on top of the cake.
5. Steam for 10 minutes in a pre-heated steamer (the water already boiling when the dish goes in).
6. After 10 minutes a liquid sauce will have formed in the bowl; let the cake sit for 2–3 minutes before serving so it absorbs the juice. Serve hot with white rice.

### 2. Steamed Minced Chicken with Salted Fish Recipe — Geri, Spring Tomorrow (Singapore publication; Cantonese-style dish)

**Inspired by**: Geri, "Steamed Minced Chicken with Salted Fish Recipe", Spring Tomorrow; https://www.springtomorrow.com/steamed-minced-chicken-salted-fish/ (published 2016-07-22; fetched 2026-12-22). Source strength: named author, full ingredient list with weights and spoons, three numbered steps; no internal temperature printed.
**Tradition**: Cantonese-style steamed minced chicken cake with salted fish, the author's chicken version of her mother-in-law's salted steamed minced pork — **Culinary Group A**.
**Cut name used**: 150 g minced chicken.
**Serves**: 1–2 · **Prep**: not printed · **Cook**: 15 min · **Rest**: none printed
**Temperature guidance**:
- No internal temperature printed
- Steam at high heat for 15 minutes
- Doneness cue: the meat is pressed into a thin cake and steamed at high heat; the dish is served straight from the steaming dish with rice or congee

**Ingredients**
- 150 g minced chicken
- 10 g salted fish, cut into small pieces
- 1 teaspoon ginger juice
- 1 teaspoon light soy sauce
- 1 teaspoon corn starch
- Dash of white pepper
- Julienned carrot, as garnish

**Method**
1. Combine all ingredients in a mixing bowl and transfer onto a steaming dish.
2. Using a spoon, press the meat mixture into a flat cake shape and steam at high heat for 15 minutes.
3. Garnish with carrot and serve.

### 3. Easy Chicken Embutido Recipe – Filipino-Style Steamed Chicken Meatloaf — YUMMYKITCHEN, Yummy Kitchen (Filipino publication)

**Inspired by**: YUMMYKITCHEN, "Easy Chicken Embutido Recipe – Filipino-Style Steamed Chicken Meatloaf", Yummy Kitchen; https://yummykitchentv.com/chicken-embutido/ (published 2021-01-08, updated 2026-09-17; fetched 2026-12-22). Source strength: named publication with a full ingredient list with weights and cups, numbered steps and a printed internal temperature; the byline is the site's editorial name (linked to an author profile), not a named human cook.
**Tradition**: Filipino *embutido* — a sweet-savoury ground-meat log with raisins, carrots, peppers and cheese, wrapped and steamed, served on fiestas and at Christmas — here made with ground chicken — **Culinary Group A**.
**Cut name used**: 1 kg ground chicken.
**Serves**: 10 · **Prep**: 30 min · **Cook**: 45 min–1 h steam (+ optional pan-fry of slices) · **Rest**: cool before slicing
**Temperature guidance**:
- "Ground chicken should reach an internal temperature of 165°F (74°C) when checked with a food thermometer" (step 6, repeated in the step-by-step section)
- Steam over medium-high heat for 45 minutes to 1 hour, depending on the thickness of the rolls
- Doneness cue: the chicken is fully cooked in the centre; cool before opening the foil

**Ingredients**
- 1 kg ground chicken
- ½ cup raisins
- ½ cup carrots, finely minced
- 1 cup breadcrumbs
- 3 eggs
- ½ cup evaporated milk
- ½ cup grated cheese
- ¼ cup sweet pickle relish
- 1 onion, minced
- 4 cloves garlic, minced
- Red bell pepper, finely minced
- Green bell pepper, finely minced
- Salt and pepper, to taste
- Optional fillings: boiled eggs, sliced hotdogs, ham, bacon, additional cheese

**Method**
1. Prepare the ingredients: mince the carrots, onion, garlic and red and green bell peppers; grate the cheese; prepare any optional fillings.
2. In a large bowl combine the ground chicken, raisins, carrots, sweet pickle relish, onion, garlic and bell peppers; season with salt and pepper and mix thoroughly.
3. In a separate bowl combine the eggs, evaporated milk and breadcrumbs; mix until the breadcrumbs absorb the liquid and the mixture is paste-like.
4. Add the egg mixture to the chicken mixture, add the grated cheese and mix until evenly distributed.
5. Lay a sheet of aluminum foil on a flat surface and lightly grease it. Place a portion of the chicken mixture onto the foil and flatten it into a rectangle.
6. Arrange the optional filling (boiled eggs, hotdogs, ham, bacon or cheese) in the centre; roll the chicken mixture into a compact log and wrap the foil tightly, securing both ends.
7. Arrange the wrapped rolls in a steamer and steam over medium-high heat for 45 minutes to 1 hour, depending on thickness; the chicken must reach 165 °F (74 °C) in the centre.
8. Remove the rolls from the steamer and let them cool before opening the foil; cooling firms the log so it slices cleanly.
9. Slice and serve warm with rice and dipping sauce, or pan-fry the slices in a little oil until the edges are golden and crisp.

### 4. 鶏ひき肉の茶碗蒸し (Steamed egg custard with chicken mince) — 吉田 勝彦 (Katsuhiko Yoshida), みんなのきょうの料理 / NHK きょうの料理 (Japanese publication)

**Inspired by**: 吉田 勝彦 (Katsuhiko Yoshida, owner-chef of a Chinese restaurant in Yoyogi-Uehara, Tokyo), "鶏ひき肉の茶碗蒸し", みんなのきょうの料理 (NHK きょうの料理); https://www.kyounoryouri.jp/recipe/20543_%E9%B6%8F%E3%81%B2%E3%81%8D%E8%82%89%E3%81%AE%E8%8C%B6%E7%A2%97%E8%92%B8%E3%81%97.html (published 2015-04-08; fetched 2026-12-22). Source strength: named chef with a teacher profile, full ingredient list with weights and spoons, four numbered steps with two technique notes; no internal temperature printed.
**Tradition**: Japanese *chawanmushi* with chicken mince — a savoury egg custard that the page calls a main-dish chawanmushi, the mince stirred raw into the egg mixture so it sets in the custard — **Culinary Group A**.
**Cut name used**: 鶏ひき肉 50 g (chicken mince, 50 g).
**Serves**: 2 · **Prep**: not printed · **Cook**: 20 min (steam 8–10 min) · **Rest**: none printed
**Temperature guidance**:
- No internal temperature printed
- Steam over medium heat for 8–10 minutes
- Doneness cue: press a bamboo skewer into the centre; if clear juice comes out, it is done (a chopstick laid between pot and lid lets steam escape so the custard does not form holes)

**Ingredients**
- 鶏ひき肉 (chicken mince) 50 g
- 絹さや (snow peas) 4 pods
- 生しいたけ (fresh shiitake) 1 cap
- 卵 (egg) 1
- チキンスープ (chicken stock, from a Chinese-style stock cube) ½ cup
- 酒 (sake) 1 teaspoon
- 塩 (salt) one pinch

**Method**
1. Trim the snow peas and cut into 1 cm lengths; stem the shiitake and cut into 1 cm dice.
2. In a bowl beat the egg, add the chicken stock and mix; add the chicken mince and stir with cooking chopsticks to break it up. Add the snow peas, sake and salt, mix, and pour into a heatproof cup or small bowl.
3. Put 2–3 cm of water in a deep frying pan and bring to a boil; set a steaming plate (or a small dish) on the water, set the bowl on it, lay one cooking chopstick between the pot and the lid, and cover.
4. Steam over medium heat for 8–10 minutes; press a bamboo skewer into the centre and check that the juice runs clear. Lift the bowl out with steaming tongs or a cloth.

### 5. Steamed Chicken Dumplings — Shana Shameer, Recipes are Simple (Chinese dish; publication by Shana Shameer)

**Inspired by**: Shana Shameer, "Steamed Chicken Dumplings", Recipes are Simple; https://www.recipesaresimple.com/recipe/steamed-chicken-dumplings/ (published 2019-05-12; fetched 2026-12-22). Source strength: named author, full ingredient list with weights, spoons and pack sizes, eight numbered steps and a technique note; no internal temperature printed.
**Tradition**: Chinese steamed chicken dumplings in a wheat-starch *sui kow* wrapper, steamed in a bamboo steamer — **Culinary Group A** (declared Chinese dish-tradition call; the author's site does not print a country).
**Cut name used**: 600 g minced chicken.
**Serves**: 30 dumplings · **Prep**: 10 min · **Cook**: 20 min (steam 8–10 min) · **Rest**: none printed
**Temperature guidance**:
- No internal temperature printed
- Steam for 8–10 minutes, covered, over boiling water
- Doneness cue: the filling is cooked through and the wrapper tender; the author says to mix the filling only until just combined so it stays tender and moist

**Ingredients**
- 1 pack dumpling wrappers (30 sheets; the author uses *sui kow* wrappers)
- 600 g minced chicken
- 2 teaspoons Shaoxing Chinese cooking wine
- 2 teaspoons light soy sauce
- 2 teaspoons Asian sesame oil
- 2 teaspoons ginger, finely minced
- 4 tablespoons cilantro/coriander leaves, finely chopped
- 4 tablespoons spring onion/scallion, finely chopped
- 1 teaspoon white pepper powder
- ⅓ teaspoon salt (to taste)

**Method**
1. Add the minced chicken to a bowl along with the wine, soy sauce, sesame oil, ginger, chopped herbs, pepper and salt.
2. Mix with a fork just until nicely combined — overmixing will make the filling less tender and moist.
3. Take one dumpling wrapper at a time and lightly moisten the edges.
4. Place 1 teaspoon of filling in the centre.
5. Gently wrap and seal the moist edges; pleat into a simple dumpling shape.
6. Steam in a bamboo steamer or a regular steamer: line the steamer rack with greaseproof paper and place the dumplings with space between them, not touching.
7. Steam for 8–10 minutes, covered.
8. Serve with a dipping sauce (the author suggests light soy with sesame oil, minced ginger and black rice vinegar).

### 6. Steamed chicken dumplings — Claire Brookman, taste.com.au (Australian publication; Chinese dish)

**Inspired by**: Claire Brookman, "Steamed chicken dumplings", taste.com.au; https://www.taste.com.au/recipes/steamed-chicken-dumplings/51a0246c-5b9c-4dd0-b3af-b3e3b547b9b6 (published 2009-07-01, updated 2026-06-01; fetched 2026-12-22). Source strength: named author on a national food publication, full ingredient list with weights and spoons, three numbered steps; no internal temperature printed.
**Tradition**: Chinese-style steamed chicken dumplings in gow gee wrappers, on an Australian food publication — **Culinary Group B** (Australian publication; declared Chinese dish-tradition call).
**Cut name used**: 250 g chicken mince.
**Serves**: makes 20 dumplings · **Prep**: not printed · **Cook**: 4–5 min per batch · **Rest**: none printed
**Temperature guidance**:
- No internal temperature printed
- Place a large steamer lined with baking paper over a wok or large saucepan of simmering water and cook the dumplings, covered, in batches, for 4–5 minutes
- Doneness cue: "or until cooked through"

**Ingredients**
- 250 g chicken mince
- 2 cm piece ginger, peeled and grated
- 2 garlic cloves, crushed
- 1 tablespoon soy sauce
- 2 teaspoons Chinese rice wine
- 1 tablespoon finely chopped fresh chives
- ½ cup finely shredded wombok (Chinese cabbage)
- 20 gow gee pastry wrappers
- Chilli sauce or soy sauce, to serve

**Method**
1. Using your hands, combine the chicken mince, ginger, garlic, soy sauce, rice wine, chives and cabbage in a bowl.
2. Spoon 2 heaped teaspoons of the mince mixture onto one half of each wrapper; brush the edge with cold water, fold the wrapper over to enclose the filling and pleat the edges together to seal. Place the dumplings on a tray lined with baking paper.
3. Place a large steamer lined with baking paper over a wok or large saucepan of simmering water. Cook the dumplings, covered, in batches, for 4–5 minutes or until cooked through. Transfer to a plate, cover to keep warm, and serve with chilli sauce or soy sauce.

### 7. Chicken and shiitake dumplings — Joe & Chantel Yeung, BBC Food (Saturday Kitchen; British publication; Chinese dumplings)

**Inspired by**: Joe & Chantel Yeung (Chubby Dumpling), "Chicken and shiitake dumplings", BBC Food, from *Saturday Kitchen* (01/02/2025); https://www.bbc.co.uk/food/recipes/chicken_and_shiitake_07693 (published 2025-02-01; fetched 2026-12-22). Source strength: named chefs and a named programme/publication, full ingredient list with weights, eleven numbered steps and a freezing tip; no internal temperature printed.
**Tradition**: Chinese steamed dumplings with a hand-rolled dough and a chicken mince and shiitake filling, finished crisp on one side — British street-food chefs on a British programme — **Culinary Group B** (British publication; declared Chinese dumpling dish).
**Cut name used**: 150 g chicken mince.
**Serves**: makes approximately 30–35 dumplings · **Prep**: overnight (soaked shiitake) + dough rests · **Cook**: 10–30 min (steam 9 min) · **Rest**: none printed
**Temperature guidance**:
- No internal temperature printed
- Steam the dumplings in a bamboo steamer over a wok or saucepan of hot water for 9 minutes, "or until cooked through"
- Finish: fry the steamed dumplings on their flattest side over medium–high heat until crispy; to freeze, steam 9 minutes, freeze, then steam again for 5 minutes from frozen before frying

**Ingredients**
- Dough: 100 g plain flour, plus extra for rolling; pinch of salt
- Filling: 150 g chicken mince; 150 g shallots, peeled and chopped; 150 g dried shiitake mushrooms, soaked overnight and chopped; 150 g shallots, finely chopped (printed twice on the page); 1 teaspoon grated fresh root ginger; pinch of white pepper; 1 teaspoon salt; 1 chicken stock cube, crumbled; 2 teaspoons sugar; 2 tablespoons light soy sauce; 40 ml vegetable oil, plus extra for frying; 1 tablespoon sesame oil
- Garnish: 2–3 spring onions, trimmed and chopped; 2–3 tablespoons chilli oil; 1 red chilli, thinly sliced; chilli sauce and optional gold leaf powder, to serve

**Method**
1. Make the dough: mix the flour, salt and 40 ml water in a bowl.
2. Knead until the dough is firm; leave to rest for 10 minutes.
3. Knead again for 2–3 minutes, rest for 10 minutes; repeat this step once more.
4. Divide the dough into 30–35 equal pieces and roll out 7–8 cm circles on a floured surface to make the wrappers.
5. Make the filling: mix the chicken, mushroom, shallot and ginger in a large bowl.
6. Add the pepper, salt, stock cube and sugar, mix well, then add the soy sauce, vegetable oil and sesame oil.
7. Weigh the filling and divide it equally between the number of wrappers.
8. Place one portion in the centre of each wrapper, fold the dough in half around the filling and pinch the edges into pleats.
9. Heat a bamboo steamer over a wok or saucepan of hot water and steam the dumplings for 9 minutes, or until cooked through.
10. Heat oil in a frying pan and fry the dumplings over medium–high heat on their flattest side until crispy.
11. Serve sprinkled with spring onion, chilli oil, red chilli and optional gold leaf, with chilli sauce on the side.

### 8. Манты с куриным фаршем (Manti with chicken mince) — Даша Петрова (Dasha Petrova), Povar.ru (Russian publication)

**Inspired by**: Даша Петрова (Dasha Petrova), "Манты с куриным фаршем", Povar.ru; https://povar.ru/recipes/manty_s_kurinym_farshem-26381.html (published 2015-01-13; fetched 2026-12-22). Source strength: named author with a site profile, full ingredient list with weights and cups, five numbered steps with photos; no internal temperature printed.
**Tradition**: Russian *манты* — large hand-rolled steamed dumplings of Central Asian origin, here filled with a spicy chicken mince, onion and garlic mixture with a little vinegar — **Culinary Group D**.
**Cut name used**: фарш куриный 300 г (chicken mince, 300 g).
**Serves**: 5 · **Prep**: not printed (page: 1 h total) · **Cook**: 30–40 min steam · **Rest**: none printed
**Temperature guidance**:
- No internal temperature printed
- Steam the assembled manti for 30–40 minutes
- Doneness cue: the dough is cooked and the filling is ready after 30–40 minutes of steaming

**Ingredients**
- Мука (flour) 2 cups
- Вода (water) 1 cup
- Яйцо (egg) 1
- Лук (onion) 3
- Чеснок (garlic) 1 head
- Соль (salt) to taste
- Фарш куриный (chicken mince) 300 g
- Уксус (vinegar) 1 teaspoon
- Масло растительное (vegetable oil) 1 teaspoon (for the dough)
- Перец (pepper) 1 teaspoon (for the filling)

**Method**
1. Make the spiced filling: chop the onion and garlic, add them to the chicken mince, then add salt, pepper and vinegar and mix thoroughly again.
2. Make the dough: combine the water, egg, oil and salt; when the salt has dissolved, add the flour while mixing.
3. Divide the dough into equal pieces, roll each into a small, even flatbread, put the filling in the centre and pinch the edges closed.
4. Steam the manti for 30–40 minutes.
5. Serve.

## Temperature evidence — the consensus gate is not met

| # | Record | Group | Pull or core figure | Served or rested figure | Numeric source |
|---|--------|-------|---------------------|-------------------------|----------------|
| 1 | Aly Cooks / Alissa Love (Singapore; Cantonese dish) | A | none printed; 10 min steam + 2–3 min rest in the dish | none printed | no |
| 2 | Spring Tomorrow / Geri (Singapore; Cantonese-style dish) | A | none printed; 15 min high-heat steam | none printed | no |
| 3 | Yummy Kitchen / YUMMYKITCHEN (Filipino publication) | A | 165 °F / 74 °C in the centre — the cut's `safe` target | none printed (cool before slicing) | no |
| 4 | みんなのきょうの料理 / 吉田 勝彦 (Japanese) | A | none printed; 8–10 min steam, clear-juice skewer cue | none printed | no |
| 5 | Recipes are Simple / Shana Shameer (Chinese dish) | A | none printed; 8–10 min covered steam | none printed | no |
| 6 | taste.com.au / Claire Brookman (Australian publication; Chinese dish) | B | none printed; 4–5 min covered steam, "cooked through" | none printed | no |
| 7 | BBC Food / Joe & Chantel Yeung (British publication; Chinese dumplings) | B | none printed; 9 min steam, "cooked through" | none printed | no |
| 8 | Povar.ru / Даша Петрова (Russian) | D | none printed; 30–40 min steam | none printed | no |

**Numeric sources: 0. Pull or core figures: 1 (record 3). Bath figures: 0. Records with no figure: 7 (records 1, 2, 4, 5, 6, 7, 8).** (0 + 1 + 0 + 7 = 8; each record counted once.) Only record 3 prints a meat figure — 165 °F / 74 °C, the cut's `safe` target and floor, inside the 74–77 °C band. It prints no served or rested temperature beyond the instruction to cool before slicing, so it is a pull/core figure, not a numeric source. No record prints a separate served or rested figure, so the 3-source gate of `RECIPE_ANALYSIS_TOR.md` is not met and this leaf keeps `## Temperature evidence — the consensus gate is not met` with no `## Temperature consensus`. The other seven records give steam times and cues: the pool of juice in the dish after 10 minutes (record 1), high-heat steam for 15 minutes (record 2), clear juice on a skewer in the centre (record 4), "until cooked through" (records 5, 6, 7) and 30–40 minutes of steaming (record 8). No figure is below the 74 °C floor or above the 77 °C top, so none is flagged. The figures are not averaged.

## What makes this method special

Steaming cooks ground chicken in vapour above boiling water, so the mince stays moist and never browns: no record in this leaf gets a crust from the steam itself, and the one record that wants a crisp surface (record 7) fries the steamed dumplings afterwards. That shapes the recipes. The Cantonese cakes (records 1 and 2) mix the mince with cornstarch, water or ginger juice and press it into a thin layer on a deep dish so the steam reaches the centre, then top it with salted fish for salt and umami. The Filipino embutido (record 3) binds the mince with breadcrumbs, egg and evaporated milk, rolls it into a foil-wrapped log and steams it for up to an hour, then slices it cold. The Japanese chawanmushi (record 4) stirs 50 g of raw mince into an egg-and-stock custard and steams it gently with a chopstick under the lid so the custard stays smooth.

The wrapper family (records 5–8) is the other half of the leaf. Chinese dumplings (records 5 and 6) steam for only 4–10 minutes because the filling is a thin layer inside a thin wrapper; the British card (record 7) uses a hand-rolled dough with dried shiitake and adds a frying-pan finish; the Russian manti (record 8) are larger, with a firmer dough and a 30–40 minute steam. Across the leaf the steam times run from 4–5 minutes for small dumplings (record 6) to 45–60 minutes for a 1 kg embutido log (record 3), tracking the thickness of the meat.

Where the cards agree, it is on the cue rather than a number: the cake is done when juice pools in the dish (record 1) and a skewer in the centre gives clear juice (record 4), the dumplings when the filling is cooked through and the wrapper tender (records 5, 6, 7), and the embutido when the centre reaches 165 °F (74 °C) (record 3). Only record 3 prints a figure.

## Summary

Eight steamed ground-chicken records: five Group A cards (two Cantonese-style salted-fish chicken cakes by Singapore authors, records 1 and 2; a Filipino steamed chicken embutido, record 3; a Japanese chicken-mince chawanmushi by a named chef, record 4; Chinese steamed chicken dumplings, record 5), two Group B cards (Australian taste.com.au steamed chicken dumplings, record 6; British BBC Food chicken and shiitake dumplings, record 7) and one Group D card (Russian chicken manti, record 8). Group C is absent. One record prints a meat figure — 165 °F / 74 °C (record 3), the cut's `safe` target and floor; seven print none. 0 numeric sources, 1 pull/core figure, 0 bath figures, 7 records with no figure (0 + 1 + 0 + 7 = 8); the gate is not met and no consensus is opened. Figures below 74 °C or above 77 °C: none flagged.

## Verified language names

- English: *chicken*, *minced chicken* (records 1, 2, 5, 6, 7 ingredients and titles); *ground chicken* (record 3 ingredients and text); *steamed*, *steamed chicken cake* (records 1, 2 titles); *embutido* (record 3 title and text, Filipino steamed meatloaf); *steamed chicken dumplings* (records 5, 6 titles); *dumplings* (record 7 title and text); *salted fish* (records 1, 2).
- Japanese: 鶏ひき肉 (chicken mince, record 4 ingredient); 茶碗蒸し (*chawanmushi*, record 4 title and text); 絹さや (snow peas, record 4); 生しいたけ (fresh shiitake, record 4); チキンスープ (chicken stock, record 4).
- Russian: Манты с куриным фаршем (manti with chicken mince, record 8 title); фарш куриный (chicken mince, record 8 ingredient); мука (flour), тесто (dough), лук (onion), чеснок (garlic) (record 8 ingredients and text).
- Swedish and Danish: the cut's `name_sv` is *Kycklingfärs* and `name_da` is *Hakket kyllingekød*; no printed Swedish or Danish name appears in this leaf's counted records.
- No printed Chinese, Korean, Thai, Turkish or Polish name for the cut appears in this leaf's counted records.

## Collection status and search log

- **New 2026-12-22.** No earlier `steam` leaf existed for `ground_chicken`; this leaf was built from scratch. All eight records were fetched and read on 2026-12-22.
- **Records:** 8 saved records on 8 distinct URLs. Tree-wide grep across `www/recipes/` on 2026-12-22 found no URL of this leaf counted in any other leaf or cut (including all `chicken_burger-*.md` and `ground_chicken-*.md` leaves). Two candidate URLs (`springtomorrow.com/steamed-minced-chicken-with-broccoli-egg-tofu-recipe`, `icook.tw/recipes/334268`) are counted records of `chicken_burger-steam.md` and are not counted here; `bbc.co.uk/food/recipes/chicken_and_shiitake_07693` appears in `ground_chicken-deep_fry.md` only under examined-and-not-used as "dumplings, not deep-fried".
- **Culinary groups:** A ×5 (records 1–5), B ×2 (records 6, 7), D ×1 (record 8); `culinary_groups: [A, B, D]`. Records 1, 2 and 5 are Chinese dish-tradition calls (Cantonese steamed mince cakes; Chinese dumplings); record 3 is a Filipino dish; record 4 is a Japanese dish; records 6 and 7 are Chinese dishes on Australian and British publications (grouped B by publication); record 8 is a Russian-language recipe for manti. No Group C card qualified.
- **Temperature markers:** 0 numeric, 1 pull/core figure (record 3: 165 °F / 74 °C), 0 bath figures, 7 with no figure (records 1, 2, 4, 5, 6, 7, 8) = 8. Gate not met; no consensus opened; no figure outside the 74–77 °C band.
- **The 4-record floor is met** (8 records).
- **Search languages and terms (2026-12-22):** English (*steamed minced chicken patty recipe*, *steamed ground chicken recipe*, *steamed chicken mince cake*, *steamed chicken dumplings recipe*, *steamed chicken meatloaf*, *Chinese steamed chicken cake salted fish*, *steamed chicken 165°F*); Chinese (*蒸肉餅 雞肉*, *蒸雞肉餅 食譜 雞絞肉*, *鸡肉饼 蒸*); Japanese (*鶏ひき肉 蒸し レシピ*, *鶏ひき肉 茶碗蒸し*, *鶏ひき肉 蒸し物 豆腐*); Russian (*манты с куриным фаршем рецепт*); Turkish and Swedish (*steamed minced chicken Turkish/Swedish*).
- **Negative searches / unsearched gaps:** no Group C (Turkish, Arabic, Iranian, African or Caribbean) steamed ground-chicken dish was found — Turkish results were köfte patties (sibling cut) and a pressure-cooker *kanat haşlama*; no qualifying Scandinavian steamed loose-mince dish was found (Swedish hits were patties or *frikadeller*, sibling cut); Korean, Thai and Vietnamese-language searches were not run. No simple plain loose mince steamed on a plate without a wrapper, cake shape or custard was found in any language; the nearest English-language plain crumbled-mince card is skillet-cooked (`pan_fry`).
- **Examined and not used:**
  - `springtomorrow.com/steamed-minced-chicken-with-broccoli-egg-tofu-recipe` (Geri, 2014-02-20; 150 g minced chicken, egg tofu, steam 10–12 min) and `icook.tw/recipes/334268` (小林的幸福廚房, 蒸蛋白雞肉餅, 2020-04-28; 250 g chicken mince, steam 10–12 min) — counted records of `chicken_burger-steam.md` (fetched 2026-12-21); held there and not double-counted.
  - `tasteofhome.com/recipes/asian-chicken-dumplings` (Susan Bronson, "Chinese Chicken Dumplings", Taste of Home; 1 lb ground chicken, steam 10–12 min, "until a thermometer inserted into them reads 165°F") — a qualifying card, but the fetched page returned only the ingredients summary and the final direction (truncated page); left as a lead until read in full, not counted.
  - `icook.tw/recipes/61150` (Lina / 布魯媽媽, 超軟嫩香菇蒸雞肉餅) — the cake is pan-fried on both sides first and then steamed; a pan-fry-then-steam hybrid left out on the boundary.
  - `icook.tw/recipes/32858`, `icook.tw/recipes/40750`, `icook.tw/recipes/122004` — 鹹蛋豆腐蒸肉餅 / 肉餅蒸蛋豆腐 cards shown as related recipes; pork, not chicken.
  - `huangkitchen.com/steamed-meat-with-salted-egg` — 咸蛋蒸肉饼 with minced meat; not read in full; no chicken option printed in the snippet.
  - `yummykitchentv.com` counted; `thefoodiebunch.com` Himalayan chicken momos (10–12 min steam, 165 °F / 74 °C printed) — blog with no named human author shown, AI-style formatting; not counted. `chickenandchive.com/steamed-chicken-dumplings` — byline "Joeshungry" (a handle), no full name; not counted. `steamandbake.com/chicken-steamed-dumplings` — steam-oven card, no author name shown; not counted. `bellakitchenware.com/blog/recipes/steamed-dumplings` — product blog, byline "bella", pork or chicken option; not counted. `quickplatedaily.blogspot.com` — no author, AI-style; not counted. `kitchenpanguide.com/steaming-chicken-dumplings` — timing guide by "Staff Writer", not a recipe; rejected.
  - `health-promotion.nnswlhd.health.nsw.gov.au/portfolio/chicken-dumplings` — government health-service recipe (400 g chicken mince), no named human author and not read in full; not counted. `maggi.ru/recipes/manty-s-rublenym-myasom-kuricy` — brand site; `gourmetfoodstore.com` — retailer card; `tasteofhome.com` held; `djurenko.com/en/recipes/main-dishes/steamed-chicken-patties.html` (Sergey Djurenko, Russian author; 4–5 thighs ground, 8 oval patties, 8–10 min steam) — shaped patties belong to the sibling `chicken_burger` cut and are not counted here. `yemek.com/tarif/tavuk-koftesi-8` — chicken patties; sibling cut.
  - `povar.ru` manti counted (record 8); other манты/пельмени cards seen in search results (receptino.ru, maggi.ru) not read in full; not counted.
- **Uncertainty notes and limits:** record 3's byline is the site's editorial name YUMMYKITCHEN (linked to an author profile), not a named human cook; the page was updated 2026-09-17 and gives 165 °F (74 °C) as a safety check rather than a tested endpoint. Records 1 and 2 are home-blog cards by named authors Geri and Alissa Love; their group is a declared Cantonese dish-tradition call (the pages are in English). Record 4 is a Japanese-language card; the amount of chicken mince is small (50 g) relative to the egg custard. Record 5's author site does not print a country, so its group is a declared Chinese dish-tradition call. Record 6's publication date shows 2009-07-01 with an update on 2026-06-01; record 7 lists 150 g shallots twice in its printed ingredient list (quoted as printed) and its finish is a pan-fry after steaming (counted on the steam stage only); record 8's manti dough is hand-rolled and the card is counted for the chicken mince filling. No record prints a rested temperature.

> ✅ **CONFORMS TO TOR** — Verified 2026-12-22. Eight saved source recipes with full ingredients, numbered steps and honest temperature markers; Groups A ×5, B ×2, D ×1; 0 numeric sources, 1 pull or core figure (165 °F / 74 °C), 0 bath figures and 7 records with no figure; `## Temperature evidence — the consensus gate is not met`; no consensus opened; search log with negative searches and limits.
