<!-- KCE:CUT_METHOD
type: cut_method
slug: chicken_wing
method: pan_fry
name: Chicken Wing × Pan Fry
category: poultry
meat: chicken
cut_type: Dark Meat
culinary_groups: [A, B, C, D]
rest_time_min: 2
rest_time_max: 3
carryover_temp_c: 2
-->
# Chicken Wing × Pan Fry — Recipe Temperature Research

> ✅ **STATUS: CONFORMS TO RECIPE_COLLECTION_TOR.md** — revalidated 2026-12-22

## Cut profile

The counted cut is the chicken wing — whole wings or the separated flats (wingettes) and drumettes, bone-in and skin-on (Swedish *kycklingvinge*, Danish *kyllingevinge*, Turkish *tavuk kanat*, Russian *куриные крылышки*, Japanese 手羽先, Chinese 雞翼). Wings are dark meat with a very high skin-to-meat ratio and thin bones, so the skin renders and crisps quickly in a hot pan while the meat near the bone cooks in a short time. Pan-frying puts the skin in contact with hot metal and a thin film of oil: the fat under the skin renders, the surface browns, and the wings are turned once or several times. Some cards cover the pan for part of the cook so the meat near the bone heats through before the skin gets too dark.

**Method boundary.** `pan_fry` here is chicken wings cooked in a skillet or frying pan with a thin film of oil, lid on or off, not submerged in oil. Wings cooked in a deep layer of oil belong to `deep_fry`; wings seared in a pan and finished in the oven belong to `pan_sear` / `oven_roast`; wings simmered in a sauce belong to `braise` / `simmer`. Record 1 fries whole wings in about half an inch of oil in a cast-iron skillet (oil at 375 °F) — a shallow-fry at the edge of the boundary, kept and declared. Records 3 and 7 cover the pan with a lid for part of the cook and are counted on their frying steps; record 5 uses a 2-minute optional lid step.

**Numeric convention.** A numeric source states a pull (or core-check) figure and a separate served or rested temperature. A single internal figure without a served figure is a single pull or core figure, not a numeric source. **Numeric sources: 0. Pull or core figures: 5 (records 1, 2, 3, 9 and 10). Bath figures: 0. Records with no figure: 5 (records 4, 5, 6, 7 and 8)** (0 + 5 + 0 + 5 = 10). No record prints a pull figure with a separate served or rested figure, so the 3-source gate of `RECIPE_ANALYSIS_TOR.md` is not met and no `## Temperature consensus` is opened.

**The cut's bands and what the figures say.** The cut's bands are `safe` (74–77 °C, target 74 °C / 165 °F) and `dark_meat_optimal` (**74–82 °C, target 77 °C / 170 °F**); the cut recommends `dark_meat_optimal`. Four records print 165 °F / 74 °C (records 1, 3, 9 and 2; records 2 and 9 print a "75 °C" conversion slip, flagged). Record 10 prints 72 °C on a thermometer — flagged 2 °C below the 74 °C floor. No figure sits above the 82 °C top. No record prints a rested temperature; record 9 prints a 5-minute rest and record 10 a rest of "a few minutes", neither with a figure. The figures are not averaged. The cut's declared rest is 2–3 minutes and its carryover 2 °C.

**Records and overlaps.** All ten records were fetched and read on 2026-12-22; this leaf had no HEAD records (new leaf). Every URL was checked with grep across `www/recipes/` on 2026-12-22: no URL in this leaf is counted in another leaf or cut, and no URL is repeated inside the leaf. Record 9's author (Kemi, Recipe Vibes) also stands in other cuts under different URLs; the URL is unique. The same author as record 2 (Adina Beck, Where Is My Spoon) is counted in `chicken_wing-boil.md` under a different URL.

## Styckesprofil

Pannstekning i panna ger kontaktvärme och en krispig yta utan att vingarna täcks av olja. För den här detaljen betyder det att skinnet ska renderas och bli krispigt medan köttet nära benet blir genomkokt, och metoden ställer därför krav på att värmen hålls jämn och att vingarna inte bränns innan mitten är klar.

Lägg vingarna i ett lager i pannan och vänd dem ofta; täck pannan en stund om skinnet får färg först. Mät i den tjockaste delen, borta från benet, och låt vingarna vila någon minut före servering.

## Source recipes

### 1. Pan Fried Chicken Wings — Debi Morgan, Quiche My Grits (American)

**Inspired by**: Debi Morgan, "Pan Fried Chicken Wings", Quiche My Grits; https://quichemygrits.com/fried-chicken-wings (published 2020-04-15; modified 2024-09-06; fetched and read 2026-12-22). Named author (recipe writer). Source strength: full recipe card with quantities for 4 servings and numbered steps with an instant-read thermometer check.
**Tradition**: American home cooking — whole wings cut into wingettes and drumettes, coated with garlic salt with parsley and black pepper, fried in hot oil in a cast-iron skillet and turned often, then tossed in hot sauce or teriyaki — **Culinary Group B** (American).
**Cut name used**: whole chicken wings, 12.
**Serves**: 4 · **Prep**: 10 min · **Cook**: 15 min · **Rest**: not stated

**Ingredients**
- 12 whole chicken wings (can use a bag of frozen wings, thawed and dried)
- 2 tablespoons garlic salt with parsley (or a favourite dry rub)
- ½ teaspoon black pepper
- ¼ cup vegetable oil
- 1 cup Frank's Red Hot Sauce
- 1 cup Sweet Baby Ray's Teriyaki Sauce
- Celery sticks, to garnish

**Method**
1. Cut the chicken wings into wingettes and drumettes (or use a bag of pre-cut wings).
2. Sprinkle the garlic salt with parsley over the wings and coat both sides; season with the black pepper.
3. Add the oil to a cast-iron skillet and heat to **375 °F** (the prose says about half an inch of hot oil).
4. Add the chicken pieces one at a time and fry for **15 minutes**, turning them frequently with tongs.
5. When the wings reach an internal temperature of **165 °F**, take them off the heat and toss them immediately in the sauce in a large bowl.
6. Garnish with celery sticks and serve with blue cheese dip.

**What the source publishes about temperature**: internal temperature of the wings 165 °F on an instant-read thermometer; oil temperature 375 °F. **Pull or core figure: 165 °F / 74 °C. Served or rested figure: none printed. Not numeric.** Boundary: the prose says the wings fry in about ½ inch of hot oil in a cast-iron skillet — a shallow-fry at the edge of `pan_fry`, declared against `deep_fry`.

---

### 2. Pan-Fried Chicken Wings — Adina Beck, Where Is My Spoon (American cuisine, author based in Germany)

**Inspired by**: Adina Beck, "Pan-Fried Chicken Wings", Where Is My Spoon; https://whereismyspoon.co/pan-fried-chicken-wings (published 2022-04-28; last modified 2025-06-04; fetched and read 2026-12-22). Named author. Source strength: full recipe card with quantities for 4 servings and numbered steps with a meat-thermometer check.
**Tradition**: American home cooking (the card's cuisine label) — wings split at the joint and seasoned with salt, black pepper, sweet and smoked paprika, garlic powder and chilli flakes, fried in canola oil in a cast-iron skillet, skin side down, then turned and cooked on lower heat — **Culinary Group B** (American; the author lives in Germany, no German dish is claimed).
**Cut name used**: chicken wings split (flats and drumettes), 2 lb.
**Serves**: 4 · **Prep**: 5 min · **Cook**: 25 min · **Rest**: not stated

**Ingredients**
- 2 lb (about 8–9 whole) chicken wings, split into flats and drumettes
- 2 teaspoons fine sea salt (less if using table salt)
- ½ teaspoon ground black pepper
- 1 teaspoon sweet paprika
- 1 teaspoon smoked paprika
- 1 teaspoon garlic powder
- ½ teaspoon crushed chilli flakes, to taste
- 2 tablespoons canola oil

**Method**
1. Split the wings into flats and drumettes, if needed, and dry them with a kitchen towel; place in a large bowl.
2. Mix the salt, pepper, sweet and smoked paprika, garlic powder and chilli flakes in a small bowl.
3. Sprinkle the seasoning over the wings and toss well.
4. Heat a large cast-iron skillet or frying pan over high heat. Add the oil and the wings, meatier skin side down, and turn the heat down to medium. Cook **4–5 minutes** without moving.
5. Flip the wings with tongs, turn the heat down to medium-low and cook **7–8 minutes**, then flip again.
6. Continue cooking **8 minutes**, flipping the wings every 2 minutes so the skin does not get too dark. Total cooking time 20–25 minutes.
7. Check doneness with a meat thermometer: the internal temperature should be **165 °F / 75 °C as printed** (a conversion slip — 165 °F is 74 °C, flagged). Cook a few minutes more if needed.
8. Optional: add a few tablespoons of your favourite sauce, stir to coat and turn in the pan for a minute or two. Serve immediately.

**What the source publishes about temperature**: internal temperature 165 °F printed as "165°F/ 75°C" — a conversion slip (165 °F is 74 °C), flagged; smaller pieces are ready after 18–20 minutes, drumettes need a few minutes more. **Pull or core figure: 165 °F / 74 °C as printed "165°F/75°C" — conversion slip flagged. Served or rested figure: none printed. Not numeric.**

---

### 3. Quick Crispy Pan-Fried Chicken Wings — Nataliia Savchenko, Savas Kitchen (American cuisine)

**Inspired by**: Nataliia Savchenko, "Quick Crispy Pan-Fried Chicken Wings", Savas Kitchen; https://savaskitchen.com/quick-crispy-pan-fried-chicken-wings (published 2023-10-17; modified 2026-07-23; fetched and read 2026-12-22). Named author. Source strength: full recipe card with quantities for 2 servings and numbered steps with a thermometer check.
**Tradition**: American home cooking (the card's cuisine label) — wings cut into drumettes and wingettes, tossed in a paprika, garlic, onion, black pepper and cayenne dry rub, seared in a thin layer of oil in a 12-inch cast-iron skillet, then covered with a lid over medium-low heat and crisped uncovered — **Culinary Group B** (American; the author's name is Ukrainian, no Ukrainian dish is claimed).
**Cut name used**: chicken wings, cut into drumettes and wingettes, about 10–12 pieces, 1.5 lb.
**Serves**: 2 · **Prep**: 5 min · **Cook**: 23 min · **Rest**: not stated

**Ingredients**
- 1.5 pounds chicken wings, cut into drumettes and wingettes, about 10–12 pieces
- ½ teaspoon salt
- 1 teaspoon ground paprika
- ½ teaspoon garlic powder
- ½ teaspoon onion powder
- ¼ teaspoon black pepper
- ¼ teaspoon cayenne pepper (optional)
- 2–3 tablespoons vegetable oil (canola or soybean)

**Method**
1. Pat the wings dry with paper towels and place them in a large bowl.
2. Mix the salt, paprika, garlic powder, onion powder, black pepper and cayenne in a small bowl; season the wings with the mix.
3. Heat a 12-inch cast-iron skillet over medium heat for 4–5 minutes. Add enough oil to make a thin layer (2–3 tablespoons) and heat one minute more.
4. Place the wings in the hot oil one by one, leaving space. Fry undisturbed for 4–5 minutes, until golden brown and easy to flip. Flip and fry another 4–5 minutes.
5. Cover the skillet with the lid, turn the heat to medium-low and cook covered for **10–15 minutes**, flipping every 5 minutes, until the wings' internal temperature reaches **165 °F** and the juices near the bone run clear.
6. Remove the lid and crisp the wings over high heat on both sides for about one minute. Serve at once or toss in sauce while hot.

**What the source publishes about temperature**: the internal temperature of cooked wings should be at least 165 °F, and the juices near the bone will run clear. **Pull or core figure: 165 °F / 74 °C floor. Served or rested figure: none printed. Not numeric.** Boundary: the covered stage over medium-low heat is counted on the frying steps; no liquid is added.

---

### 4. Pan-Fried Chicken Wings – The Easist Way — Elaine, China Sichuan Food (Chinese)

**Inspired by**: Elaine, "Pan-Fried Chicken Wings- The Easist Way", China Sichuan Food; https://www.chinasichuanfood.com/pan-fried-chicken-wings-the-easist-way (published 2025-10-04; modified 2025-10-14; fetched and read 2026-12-22). Named author (Chinese home-cooking writer). Source strength: full recipe with quantities for 2 servings and numbered steps; no thermometer step.
**Tradition**: Chinese home cooking — middle wing joints (flats) rubbed with salt, fresh ginger and scallion and left one hour, then pan-fried in a small amount of vegetable oil, started over medium-low heat to form a light shell and finished over higher heat for a crisp skin — **Culinary Group A** (Chinese).
**Cut name used**: chicken middle wings, 10.
**Serves**: 2 · **Prep**: 1 hour seasoning + 5 min · **Cook**: about 11–14 min · **Rest**: not stated

**Ingredients**
- 10 chicken middle wings (the recipe card prints 11; the prose and ingredient list print 10 — see limits)
- ½ teaspoon salt
- ½ tablespoon vegetable oil
- 3–4 scallions, cut into 2-inch pieces
- 1 inch fresh ginger, sliced thinly
- Optional: ¼ teaspoon Sichuan peppercorn, for the marinade

**Method**
1. Pat the chicken wings completely dry with paper towels. Poke several small holes in each wing with a toothpick so the salt penetrates.
2. Season the wings all over with the salt, ginger and scallion; mix well and set aside for **1 hour**.
3. Heat the oil in a large skillet over medium-low heat. Place the wings in a single layer and cook **3–4 minutes** until a light crispy shell forms.
4. Flip them over occasionally and continue cooking about **6–8 minutes**.
5. Remove the extra oil the wings release with kitchen paper. Turn up the heat and cook about **2 minutes** more to achieve a crisp skin.

**What the source publishes about temperature**: no thermometer or probe figure printed; the cues are the printed times and the golden crispy shell, with the aim of keeping the meat "just cooked". **Pull or core figure: none printed. Served or rested figure: none printed. Not numeric.** Limit: the prose ingredient list prints 10 middle wings and the recipe card prints 11 — both printed; 10 is used here.

---

### 5. 香煎香茅雞翼 Pan-fried Lemongrass Chicken Wings — Christine Ho (基絲汀), 簡易食譜 Christine's Recipes (Hong Kong, Chinese)

**Inspired by**: Christine Ho (基絲汀), "香煎香茅雞翼 Pan-fried Lemongrass Chicken Wings", 簡易食譜 Christine's Recipes; https://www.christinesrecipes.com/2012/03/pan-fried-lemongrass-chicken-wings.html (published 2012-03-27; photos updated 2019-05-02; fetched and read 2026-12-22). Named author (Hong Kong home-cooking blogger). Source strength: full ingredients with quantities for 2–3 people and numbered steps; no thermometer step.
**Tradition**: Hong Kong home cooking (Chinese) — wing pieces marinated overnight or at least 2 hours in fish sauce, light soy, dark soy, sugar, Shaoxing wine and lemongrass, pan-fried in a hot oiled wok over medium-high until golden and cooked through, with an optional lid step, served with sautéed cherry tomatoes — **Culinary Group A** (Hong Kong / Chinese).
**Cut name used**: 雞翼 900 克 (chicken wings, 900 g; wing tips removed).
**Serves**: 2–3 · **Prep**: 10 min + at least 2 hours marinate (overnight best) · **Cook**: 20 min · **Rest**: not stated

**Ingredients**
- 雞翼 (chicken wings) 900 g
- 香茅 (lemongrass, white part) 2 stalks
- 車厘番茄 (cherry tomatoes, optional) 10

*Marinade*
- 魚露 (fish sauce) 2 tablespoons
- 生抽 (light soy sauce) ½ tablespoon
- 老抽 (dark soy sauce) ½ tablespoon
- 糖 (sugar) 1 tablespoon
- 紹酒 (Shaoxing wine) ½ tablespoon
- Oil for the wok (no quantity stated)

**Method**
1. Wash and drain the wings; cut at the joint and discard the wing tips. Bruise the white part of the lemongrass with the flat of a knife and chop it.
2. Mix the wings, lemongrass and marinade and leave in the refrigerator overnight, or for at least 2 hours.
3. Take the wings out and bring them to room temperature; brush off the lemongrass on the surface.
4. Heat oil in a wok; over medium-high heat pan-fry the wings until both sides are golden and cooked through, about **4 minutes per side** depending on size and heat. (The author's tip: after browning both sides, add a lid and cook a minute or two so the inside cooks through without losing juice, then remove the lid to let the moisture evaporate.)
5. Plate the wings; pour off the oil, sauté the cherry tomatoes with a little salt and serve alongside. A dip of fish sauce, sugar, lime juice and red chilli is suggested.

**What the source publishes about temperature**: no thermometer figure; the cue is "煎至兩面金黃色，並煮至熟透" — golden on both sides and cooked through; the tip says not to overcook the wings or the meat turns firm. **Pull or core figure: none printed. Served or rested figure: none printed. Not numeric.** Boundary: the optional covered minute or two is a short lid step, counted on the frying.

---

### 6. Pan Fried Chicken Wings — Judy Leung, The Woks of Life (Chinese-American)

**Inspired by**: Judy Leung, "Pan Fried Chicken Wings", The Woks of Life; https://thewoksoflife.com/pan-fried-chicken-wings (posted 2024-09-12; fetched and read 2026-12-22). Named author (cook and cookbook author; born in Shanghai, based in the United States). Source strength: full recipe card with quantities for 3 servings and numbered steps; no thermometer step.
**Tradition**: Chinese-American home cooking — chicken wing flats salted and left 3 hours or overnight, then pan-fried in oil in a nonstick or cast-iron pan over medium-high heat, 6–7 minutes per side, until deep golden brown — **Culinary Group A** (Chinese-American).
**Cut name used**: chicken wing flats, 1½ pounds (about 15 pieces).
**Serves**: 3 · **Prep**: 5 min (+ at least 3 hours salting) · **Cook**: 15 min · **Rest**: not stated

**Ingredients**
- 1½ pounds chicken wing flats (about 15 pieces)
- 1 teaspoon salt
- 2 tablespoons oil

**Method**
1. Put the wing flats in a medium bowl with the salt and toss to coat evenly. Cover and marinate for **at least 3 hours, or overnight**.
2. One hour before cooking, take the wings out of the refrigerator and leave them on the counter.
3. Heat a nonstick or cast-iron pan over medium-high heat. Add the oil and the wings.
4. Pan-fry the wings **6–7 minutes per side**, without moving them while each side cooks, until deep golden brown.
5. Serve immediately.

**What the source publishes about temperature**: no internal temperature printed; the cue is the deep golden-brown colour after 6–7 minutes per side. The notes say the recipe works best with flats; drumettes need more turning and a few minutes longer. **Pull or core figure: none printed. Served or rested figure: none printed. Not numeric.** Limit: flats only (a declared choice of the card); no rest.

---

### 7. フライパンでパリパリに！手羽先の旨塩焼き (Crispy Pan-Fried Chicken Wings, Savoury Salt) — 両角舞 (Mai Morozumi), macaroni (macaro-ni.jp) (Japanese)

**Inspired by**: 両角舞 (Mai Morozumi), "フライパンでパリパリに！手羽先の旨塩焼き", macaroni (macaro-ni.jp); https://macaro-ni.jp/157586 (updated 2024-08-22; fetched and read 2026-12-22). Named author (cook and food coordinator, macaroni creator). Source strength: full recipe with quantities for 2–3 servings and six numbered steps with photos; no thermometer step.
**Tradition**: Japanese home cooking — chicken wings (手羽先) pricked with a fork and marinated 30 minutes in salt, grated garlic, grated ginger and sake, cooked in a frying pan with 1 teaspoon of salad oil, thick side down, covered over medium-low heat, flipped, then finished uncovered for crisp skin; served with lemon — **Culinary Group A** (Japanese).
**Cut name used**: 鶏手羽先 (chicken wings), 8 pieces.
**Serves**: 2–3 · **Prep**: 10 min + 30 min in the refrigerator · **Cook**: 15 min · **Rest**: not stated

**Ingredients**
- 鶏手羽先 (chicken wings) 8 pieces
- 塩 (salt) 小さじ1 (1 teaspoon)
- にんにく（すりおろし） (grated garlic) 小さじ½ (½ teaspoon)
- しょうが（すりおろし） (grated ginger) 小さじ½ (½ teaspoon)
- 酒 (sake) 大さじ1 (1 tablespoon)
- サラダ油 (salad oil) 小さじ2 (2 teaspoons)
- レモン (lemon) as desired

**Method**
1. Prick the chicken wings with a fork so the seasoning penetrates.
2. Put the wings, the salt, garlic, ginger and sake in a plastic bag and rub well; leave in the refrigerator about **30 minutes**.
3. Heat the salad oil in a frying pan. Place the drained wings in the pan thick side down. Cover and cook over medium-low heat about **5 minutes**.
4. Flip the wings, cover again and cook **5 minutes**.
5. Remove the lid and cook over medium heat about **1 minute**, letting the moisture evaporate for crisp skin; do not move the meat much.
6. Plate the wings and serve with lemon.

**What the source publishes about temperature**: no thermometer figure; the cue is the printed times and taking the lid off at the end so the moisture evaporates and the skin crisps. **Pull or core figure: none printed. Served or rested figure: none printed. Not numeric.** Boundary: the two covered stages are counted on the frying steps; the author states the oven and fish grill are not used.

---

### 8. Kanat Kızartma Tarifi (Pan-Fried Chicken Wings) — Çigdem Esastürk (editor), Yemek.com (Turkish)

**Inspired by**: Çigdem Esastürk, "Kanat Kızartma Tarifi", Yemek.com; https://yemek.com/tarif/kanat-kizartma/ (published 9 July 2024; fetched and read 2026-12-22). Named editor (published recipe writer on the publication's editorial staff). Source strength: full ingredient list with quantities and five numbered steps with photos; no thermometer step.
**Tradition**: Turkish home cooking — chicken wings tossed with salça (pepper paste), liquid oil, grated garlic, pul biber, red pepper flakes, black pepper and salt, placed in a non-stick pan without added oil, fried on both sides, and finished with butter — **Culinary Group C** (Turkish).
**Cut name used**: tavuk kanat (chicken wings), 1 kg.
**Serves**: not stated · **Prep**: 10 min · **Cook**: 20 min · **Rest**: not stated

**Ingredients**
- 1 kg tavuk kanat (chicken wings)
- 1 tatlı kaşığı salça (1 teaspoon pepper/tomato paste)
- 1 yemek kaşığı sıvı yağ (1 tablespoon liquid oil)
- 1 diş rendelenmiş sarımsak (1 clove grated garlic)
- 1 tatlı kaşığı (tepeleme) tereyağı (1 heaped teaspoon butter)
- 1 çay kaşığı pul biber (1 teaspoon pul biber)
- 1 çay kaşığı kırmızı toz biber (1 teaspoon red pepper flakes)
- 1 çay kaşığı karabiber (1 teaspoon black pepper)
- 1 çay kaşığı tuz (1 teaspoon salt)

**Method**
1. Wash the chicken wings well. Put all the ingredients for the sauce mixture in a bowl.
2. Add the wings and mix so they are coated.
3. Put the wings in a non-stick pan without adding oil.
4. Fry them on both sides. Near the end of cooking, add the butter and turn the wings once or twice.
5. The wings are ready; serve.

**What the source publishes about temperature**: no thermometer or probe cue printed; the only time cue is the printed 20-minute cook time. **Pull or core figure: none printed. Served or rested figure: none printed. Not numeric.** Limits: no servings printed; the recipe is an editorial page recipe with five short steps; no numeric doneness cue.

---

### 9. Pan Fried Chicken Wings (Stovetop Wings) — Kemi, Recipe Vibes (Nigerian author, international/American cuisine)

**Inspired by**: Kemi, "Pan Fried Chicken Wings (Stovetop Wings)", Recipe Vibes; https://www.recipevibes.com/pan-fried-chicken-wings-stovetop-wings (published 2025-09-18; fetched and read 2026-12-22). Named author (first-name byline; "Kemi" on the site's about page). Source strength: full recipe card with quantities for 6 servings and numbered steps with an internal-temperature instruction and a printed rest.
**Tradition**: home stovetop wings by a Nigerian-born author — wings cut into flats and drumettes, tossed with paprika, garlic granules, onion granules, black pepper, mixed herbs and salt, fried in vegetable oil 7 minutes + 7–8 minutes, optional garlic butter, rested 5 minutes — **Culinary Group C** (declared author-tradition call: Nigerian author; the card itself lists its cuisine as American, Australian, British, Canadian, International and names no Nigerian dish).
**Cut name used**: chicken wings, cut into flats and drummettes, 1 kg (2 lb).
**Serves**: 6 · **Prep**: 5 min · **Cook**: 15 min · **Rest**: 5 min

**Ingredients**
- 1 kg (2 lb) chicken wings, cut into flats and drummettes
- 1 teaspoon paprika
- ¼ teaspoon garlic granules
- ½ teaspoon onion granules
- ¼ teaspoon black pepper (or to taste)
- ¼ teaspoon mixed herbs
- Salt, to taste
- 2 tablespoons vegetable oil

*Optional garlic butter*
- 2 tablespoons butter
- 3 cloves garlic, minced
- 1 tablespoon fresh parsley, chopped

**Method**
1. Cut the chicken wings into flats and drummettes, clean and pat them dry.
2. Mix the paprika, garlic, onion granules, black pepper, mixed herbs and salt. Add the seasoning mix to the chicken wings and mix until evenly coated.
3. Place a frying pan or skillet on medium heat and add the oil.
4. When the oil is hot, arrange the wings in the pan leaving spaces between them. Turn the heat to low and fry for **7 minutes**, then flip and fry another **7–8 minutes**. When cooked there will be no blood inside and the internal temperature should be **at least 165 °F**.
5. Drain the oil from the pan. Add the butter, garlic and parsley (optional) and toss the wings in it.
6. Take off the heat, **rest 5 minutes** and serve.

**What the source publishes about temperature**: internal temperature at least 165F/75C — printed with a "75C" conversion slip (165 °F is 74 °C), flagged; rest the wings 5 minutes before serving so the juices redistribute (no rested temperature printed). **Pull or core figure: 165 °F / 74 °C as printed "165F/75C" — conversion slip flagged. Served or rested figure: none printed (rest 5 min). Not numeric.**

---

### 10. Куриные крылышки на сковороде (Chicken Wings in a Skillet) — Всегда Вкусно! (Vsegda Vkusno), vsegdavkusno.ru (Russian)

**Inspired by**: Всегда Вкусно!, "Куриные крылышки на сковороде", vsegdavkusno.ru; https://vsegdavkusno.ru/recipes/kurinyie-kryilyishki-na-skovorode (published 02.11.2021; fetched and read 2026-12-22). Publication-as-author (recipe-team byline). Source strength: full ingredient list with quantities for 4 servings and ten numbered steps with a thermometer check.
**Tradition**: Russian home cooking — wings cut into three parts (tips removed), rubbed with smoked paprika, cayenne, dried onion, dried garlic and salt, left 30 minutes and fried in a 30 cm skillet in 1 tablespoon of vegetable oil over medium heat 20–25 minutes, turned now and then, then rested a few minutes — **Culinary Group D** (Russian).
**Cut name used**: куриные крылышки (chicken wings), 1 kg.
**Serves**: 4 · **Prep**: 30 min marinate · **Cook**: 20–25 min · **Rest**: a few minutes

**Ingredients**
- Куриные крылышки (chicken wings) 1 kg
- Паприка копчёная (smoked paprika) 1 ст. л. (1 tablespoon)
- Лук сушёный (dried onion) 1 ч. л. (1 teaspoon)
- Чеснок сушёный (dried garlic) 1 ч. л. (1 teaspoon)
- Перец кайенский (cayenne pepper) ½ ч. л. (½ teaspoon)
- Растительное масло (vegetable oil) 1 ст. л. (1 tablespoon)
- Соль (salt) 1 ч. л. (1 teaspoon)

**Method**
1. Wash the chicken wings in cold water.
2. Cut the wings into three parts; the small wing tip is not used.
3. Pat the wings dry with a paper towel.
4. Put the wings in a deep bowl, add the smoked paprika, cayenne, dried onion, dried garlic and salt and mix well so the wings are coated.
5. Leave to marinate **30 minutes**.
6. Heat a skillet over medium heat, add the vegetable oil and lay the wings in it.
7. Fry the wings **20–25 minutes** over medium heat, turning now and then.
8. Check doneness with a thermometer: **72 °C** as printed — flagged 2 °C below the 74 °C floor — or pierce the meat at the bone with a knife; the juice that comes out should be clear.
9. Take the skillet off the heat and leave the wings for a few minutes.
10. Serve hot with vegetables, rice or potatoes, or as a hot snack with sauces.

**What the source publishes about temperature**: check doneness with a thermometer at 72 °C as printed (flagged 2 °C below the 74 °C floor) or by the clear-juice test at the bone. **Pull or core figure: 72 °C / 162 °F — flagged 2 °C below the floor. Served or rested figure: none printed (rest a few minutes). Not numeric.** Limit: publication-team byline, no named person; the printed 72 °C sits below the cut's safe floor and is flagged.

---

## Temperature evidence — the consensus gate is not met

Ten recipes from four culinary groups: Group A ×4 (records 4, 5, 6, 7), Group B ×3 (records 1, 2, 3), Group C ×2 (records 8, 9) and Group D ×1 (record 10). **Numeric sources: 0. Pull or core figures: 5 (records 1, 2, 3, 9 and 10). Bath figures: 0. Records with no figure: 5 (records 4, 5, 6, 7 and 8)** (0 + 5 + 0 + 5 = 10). No record prints a pull figure with a separate served or rested figure, so the 3-source gate of `RECIPE_ANALYSIS_TOR.md` is not met and no `## Temperature consensus` is opened.

| # | Record | Group | Pull or core figure | Served or rested figure | Numeric source |
|---|--------|-------|---------------------|-------------------------|----------------|
| 1 | Quiche My Grits / Debi Morgan (American) | B | 165 °F / 74 °C (internal) | none printed | no |
| 2 | Where Is My Spoon / Adina Beck (American cuisine) | B | 165 °F / 74 °C printed as "165°F/75°C" — conversion slip flagged | none printed | no |
| 3 | Savas Kitchen / Nataliia Savchenko (American cuisine) | B | 165 °F / 74 °C floor | none printed | no |
| 4 | China Sichuan Food / Elaine (Chinese) | A | none printed; crisp-shell cue | none printed | no |
| 5 | Christine's Recipes / Christine Ho (Hong Kong) | A | none printed; golden, cooked-through cue | none printed | no |
| 6 | The Woks of Life / Judy Leung (Chinese-American) | A | none printed; deep golden-brown cue | none printed | no |
| 7 | macaroni / 両角舞 (Japanese) | A | none printed | none printed | no |
| 8 | Yemek.com / Çigdem Esastürk (Turkish) | C | none printed | none printed | no |
| 9 | Recipe Vibes / Kemi (Nigerian author) | C | 165 °F / 74 °C printed as "165F/75C" — conversion slip flagged | none printed (rest 5 min) | no |
| 10 | vsegdavkusno.ru / Всегда Вкусно! (Russian) | D | 72 °C / 162 °F — flagged 2 °C below the 74 °C floor | none printed (rest a few minutes) | no |

**What the figures say.** Five records print a meat figure. Four sit at 165 °F / 74 °C — the `safe` target (records 1, 3, and records 2 and 9, which print a "75 °C" conversion slip — 165 °F is 74 °C, flagged). Record 10 prints 72 °C on a thermometer, flagged 2 °C below the 74 °C floor. No record prints a figure inside the upper half of the `dark_meat_optimal` band (77–82 °C) or above the 82 °C top. The five records with no figure rely on printed times, the golden-brown or crisp-shell cue; record 8 prints only a 20-minute cook time. Record 9 prints a 5-minute rest and record 10 a rest of "a few minutes"; neither prints a rested temperature, so no record is numeric (no pull-plus-rested pair) and the gate is not met. The figures are not averaged.

## What makes this method special

Pan-frying wings on the stove is the flat-pan route to crisp skin without a fryer. Every card here starts with dry skin and a thin film of oil (records 1–10) and lays the wings in a single layer in a hot pan; several start them skin side down and then lower the heat so the skin renders and browns before the meat near the bone dries out (records 2, 4, 9). Because the pan holds heat unevenly, the cards either turn the wings often (records 1, 2, 4, 9, 10) or turn them once and leave them alone for 6–7 minutes per side (records 6 and 5). Three cards cover the pan with a lid for part of the cook — 10–15 minutes over medium-low (record 3), two 5-minute covered stages (record 7) and an optional minute or two (record 5) — a cover-the-pan technique that cooks the meat near the bone before the skin gets too dark. No card adds a braising liquid, so the covered stages stay in `pan_fry`.

The traditions give the same technique different seasonings. The American cards keep to salt, pepper, paprika, garlic and onion (records 1–3), one of them frying whole wings in a shallow layer of oil (record 1). The Chinese and Hong Kong cards use ginger and scallion (record 4), lemongrass, fish sauce and soy (record 5), or nothing but salt on wing flats (record 6); the Japanese card uses salt, grated garlic and ginger with sake and a lemon wedge (record 7). The Turkish card coats the wings in pepper paste, oil and garlic and finishes with butter in a non-stick pan without added oil (record 8); the Nigerian author's stovetop wings are a paprika-and-herb dry rub with an optional garlic butter (record 9); the Russian card uses smoked paprika, cayenne, dried onion and garlic (record 10).

## Summary

Ten fetched recipes for pan-frying chicken wings: Group A ×4 (two Chinese, one Hong Kong, one Japanese), Group B ×3 (American cuisine), Group C ×2 (Turkish, and a Nigerian author's stovetop wings) and Group D ×1 (Russian). Five print a meat figure — 165 °F / 74 °C in four (two with a "75 °C" conversion slip, flagged) and 72 °C in one (flagged 2 °C below the floor) — and five print none. No record is numeric (no pull-plus-rested pair), so the leaf keeps `## Temperature evidence — the consensus gate is not met` and opens no `## Temperature consensus`. The cut's `safe` band (74–77 °C) and `dark_meat_optimal` band (74–82 °C) frame the figures; one figure sits below the 74 °C floor and none above the 82 °C top. Record 1 shallow-fries at the edge of the deep-fry boundary and records 3, 5 and 7 use a lid step; all are declared. Record 4 is counted at 10 middle wings (the card prints 11), and its Chinese name is not printed. Every URL is tree-unique.

## Verified language names

- Turkish: *tavuk kanat* (chicken wings — record 8 ingredient line); *kanat kızartma* (record 8 title, "wing fry"); *salça*, *pul biber*, *tereyağı* (record 8 ingredients).
- Russian: *куриные крылышки* (record 10 ingredient line); *куриные крылья* (record 10 step 1); *на сковороде* (record 10 title, "in a skillet").
- Japanese: 手羽先 (*tebasaki*, chicken wings — record 7 title and *鶏手羽先* in the ingredient list); 旨塩焼き (*umashio-yaki*, savoury salt grill — record 7 title).
- Chinese: 雞翼 (record 5 ingredient line, 雞翼 900 克); 香煎 (*xiāng jiān*, pan-fried — record 5 title, 香煎香茅雞翼); 香茅 (lemongrass — record 5).
- English: chicken wings, whole chicken wings, chicken wing flats, drumettes and wingettes (records 1–3, 6 and 9); the English-language Chinese card prints "chicken middle wings" with no Chinese characters (record 4).
- Swedish (cut's `name_sv` is `Kycklingvinge`), Danish (`Kyllingevinge`), Norwegian, German, Korean or Thai: no printed name for the cut in this leaf's records; no qualifying card in those languages was counted (see search log).

## Collection status and search log

- **New leaf 2026-12-22** in the current format (no HEAD leaf existed). Ten records fetched and read on 2026-12-22: quichemygrits.com, whereismyspoon.co, savaskitchen.com, chinasichuanfood.com, christinesrecipes.com, thewoksoflife.com, macaro-ni.jp, yemek.com, recipevibes.com, vsegdavkusno.ru.
- **Records:** 10 on 10 distinct URLs; no URL repeated inside the leaf. URL grep across `www/recipes/` on 2026-12-22: every URL in this leaf is tree-unique (no other leaf or cut counts any of them); `lynnswayoflife.com` and `recipevibes.com` appear elsewhere under other recipe URLs.
- **Culinary groups:** A ×4 (4, 5, 6, 7), B ×3 (1, 2, 3), C ×2 (8, 9), D ×1 (10); `culinary_groups: [A, B, C, D]`.
- **Temperature markers:** 0 numeric, 5 pull/core figures (records 1, 2, 3, 9, 10), 0 bath, 5 with no figure (records 4, 5, 6, 7, 8) = 10. Gate not met; no consensus opened. Record 2's and record 9's "75 °C" slips and record 10's 72 °C floor figure are flagged.
- **The 4-record floor is met** (10 records).
- **Search languages and terms (2026-12-22):** English (*pan fried chicken wings recipe skillet oil internal temperature 165°F*, *pan-fried chicken wings cast iron skillet recipe*); Chinese (*煎雞翼 平底鍋 做法 材料 步驟 熟*); Japanese (*手羽先 フライパン 焼く レシピ 材料 手順 中心温度*, *手羽先 フライパン 焼く レシピ 材料 手順 火加減*); Turkish (*tavada tavuk kanat kızartma tarifi malzemeler adım adım*, *"tavuk kanat" tavada kızartma tarifi malzemeler adım adım*); Russian (*куриные крылья на сковороде рецепт с фото пошагово*, *куриные крылья жареные на сковороде рецепт пошагово*); Swedish (*kycklingvingar steka i panna recept*, *kycklingvingar stekpanna recept skinnet krispigt*).
- **Negative searches / unsearched gaps:** no Swedish, Danish, Norwegian or Polish pan-fried wing card by a named author with quantities was found (Swedish searches returned no qualifying card); no German card (the Küchengötter "Krosse Chicken Wings" card is breaded and deep-fried, a `deep_fry` card); no Korean, Thai, Vietnamese, Indian or Filipino pan-fried wing card with quantities and a named author was found; no record in any language prints a pull figure with a separate served or rested temperature.
- **Examined and not used:**
  - `lynnswayoflife.com/pan-fried-chicken-wings` (Lynn Polito; 2 lb wings, 2 tbsp olive oil, 6–8 min per side, 165 °F) — a complete Group B card, not counted because the same author already stands in `chicken_wing-oven_broil.md` under a different URL; a lead for a later pass.
  - `recipevibes.com` is counted once (record 9); its other wing cards (deep-fried, air-fryer) are other methods.
  - `chickenandchive.com/crispy-pan-fried-chicken-wings` (1 lb wings, 1 tbsp olive oil + ½ tbsp sesame oil, covered 20 min, 165 °F) — the site's sibling card is counted in `chicken_leg-deep_fry.md`; not read in full here, a lead.
  - `letscookchinesefood.com/en/chinese-recipe-pan-fried-chicken-wings` (900 g wingettes, 1 tbsp oil, ginger juice, rice wine, soy) — no named human author or publication shown on the recipe, not counted.
  - `icook.tw/recipes/344018` (Feng Lin, 香煎雞翅, 6 二節翅) — user-portal card, quantities and steps printed; a user-generated platform, not counted.
  - `cookien.com/recipe/50454/` (つくおき, 手羽先の甘辛焼き, 8 wings, potato starch, 7–10 min + covered 7 min) — publication card, full recipe; a lead, not counted.
  - `kyounoryouri.jp/recipe/15651` (大庭英子, 手羽先の甘辛風, NHK きょうの料理) — rate-limited on fetch 2026-12-22; a lead, not counted.
  - `wholelottayum.com/pan-fried-chicken-wings` (whole wing sections, avocado oil, 165 °F) and `warmfeast.com/pan-fried-chicken-wings` (marinated wings, covered 20 min, 165 °F) — seen in search results only, not opened; leads.
  - `chickenvibes.com/pan-fried-chicken-wings-recipe` (10 min + 10 min, 165 °F/75 °C) — seen in a search result only, not opened; a lead.
  - `kuechengoetter.de/rezepte/krosse-chicken-wings-80238` — breaded buttermilk wings deep-fried in 1 l oil, a `deep_fry` card, not counted here.
- **Uncertainty notes and limits:** all ten records were fetched today, so none is a carried record. Record 1 shallow-fries in about ½ inch of oil at 375 °F and is declared at the deep-fry boundary; its rest is not stated. Record 2 prints 165 °F with a "75 °C" slip, and its card's cuisine label is American while the author lives in Germany. Record 3's card labels its cuisine American, the author's name is Ukrainian and no Ukrainian dish is claimed; the card prints a 2026-07-23 modified date. Record 4 prints 10 middle wings in the prose and 11 in the recipe card (flagged) and prints no internal temperature. Record 5 prints no quantity for the wok oil or the dipping sauce and no internal temperature. Record 6 uses wing flats only, as the card states, and prints no rest. Record 7 prints no internal temperature and covers the pan twice. Record 8 has an editor byline, no servings, and no numeric doneness cue. Record 9 has a first-name byline, lists its cuisine as American/Australian/British/Canadian/International, and is counted in Group C as a declared author-tradition call (Nigerian author); its "165F/75C" is a conversion slip. Record 10 is a publication-team byline and its printed 72 °C sits 2 °C below the cut's 74 °C floor (flagged).

> ✅ **CONFORMS TO TOR** — Verified 2026-12-22. Ten saved source recipes with full ingredients, quantities, numbered steps and honest temperature markers; Groups A ×4, B ×3, C ×2, D ×1; 0 numeric sources, 5 pull or core figures, 0 bath figures and 5 records with no figure; `## Temperature evidence — the consensus gate is not met`; fresh Swedish Styckesprofil with no degree signs; `rest_time_min: 2`, `rest_time_max: 3`, `carryover_temp_c: 2`; boundaries declared for the shallow-fry and the covered stages; no URL shared across the tree.
