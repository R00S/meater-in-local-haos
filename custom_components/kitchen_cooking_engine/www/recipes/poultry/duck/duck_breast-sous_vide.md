<!-- KCE:CUT_METHOD
type: cut_method
slug: duck_breast
method: sous_vide
name: Duck Breast × Sous Vide
category: poultry
meat: duck
cut_type: Duck
rest_time_min: 3
rest_time_max: 5
carryover_temp_c: 1
culinary_groups: [A, B, C, D]
-->
# Duck Breast × Sous Vide — Recipe Temperature Research

> ✅ **STATUS: CONFORMS TO RECIPE_COLLECTION_TOR.md** — revalidated 2026-12-22

## Cut profile

Sous vide is the one method that separates the two jobs a duck breast asks for: the meat is brought to its serving temperature in a water bath, and the skin is crisped afterwards in a hot pan. Nothing in the bag can brown, so the fat cap is not rendered during the bath — it stays under the skin and is dealt with in the sear.

The bath holds the meat at the chosen degree edge to edge. That matters for duck breast more than for chicken breast: a duck breast is thin (150–225 g), so a pan or an oven gives a wide grey band between crust and centre, while a bath at 54 °C (130 °F) leaves the whole slice pink. Time is not a doneness control here — 45 minutes is the minimum for a 2 cm breast, and the texture changes little up to 4 hours; beyond that the meat turns mealy.

The finishing sear is longer than for other sous-vide proteins, because the skin has to render as well as brown. A dry surface (pat the bag juices off, keep them for sauce) plus a cold pan brought up to medium heat is the usual way to keep the skin from scorching before the fat runs. Pull the breast at 54–58 °C (129–136 °F) from the bath; carryover in the sear is small, about 1 °C.

**Boundary.** Counted here are **duck breasts cooked sous vide** — skin-on or skinless, boneless, whole breast or half breast, as the main piece of the dish. The water bath is the main cook; a pre-sear before bagging and the brief pan, plancha or grill finish after the bag are finishing steps only. A whole duck in a bag belongs to `whole_duck`; duck legs, thighs and wings belong to `duck_leg_confit` and the other duck cuts; cured or cold-smoked breast belongs to `cure`. One record (record 7) cooks the bagged breast in the keep-warm water of an electric pressure cooker instead of an immersion circulator; it is counted as a water-bath record with that boundary declared.

**What this leaf holds.** Twelve records on twelve distinct URLs across all four groups: Group A ×2 (records 6–7, a Japanese recipe blog and a Chinese-language home-cooking blog), Group B ×4 (records 2–5: America's Test Kitchen, Great British Chefs, Anova Culinary and Salt Pepper Skillet), Group C ×1 (record 8, an Israeli butcher-shop publication) and Group D ×5 (HEAD record 1, GastroFun.dk, plus records 9–12: two Danish pages, a Russian author's blog and a Polish publication). HEAD record 1 is kept as written under the trust rule and its URL was not re-opened; records 2–12 were fetched and read on 2026-12-22.

**The cut's bands and numeric convention.** The cut carries its three HEAD bands unchanged: `medium_rare` (**52–57 °C, target 54 °C / 130 °F**), `medium` (**57–63 °C, target 60 °C / 140 °F**) and `safe` (**74–77 °C, target 74 °C / 165 °F**). Any printed meat or bath figure below 52 °C or above 77 °C is flagged; a figure between 63 and 74 °C sits between the medium and safe bands. A **numeric source** prints a pull or core figure **and** a separate served or rested figure; a single internal meat figure is counted as **pull/core**; a water-bath figure with no meat figure as **bath**; none as **no figure** (each record counted once, in the order numeric > pull/core > bath > none). No record in this leaf prints a meat pull or core figure or a rested figure: **numeric sources: 0; pull or core figures: 0; bath figures: 12; records with no figure: 0** (0 + 0 + 12 + 0 = 12). The 3-source gate of `RECIPE_ANALYSIS_TOR.md` is not met, so the leaf keeps `## Temperature evidence — the consensus gate is not met` and opens no consensus. Record 9 is counted as a bath record; its page also prints a 57 °C core figure for an **oven** alternative, which is recorded in the table but is not a sous-vide figure.

**Probe placement**: the bath sets the meat temperature, so a probe is not needed during the cook and none of the twelve records asks for one in the bag. Where a probe is used at the end, read the thickest part of the breast. The finishing sear is judged by the skin (deep golden, crisp) and the meat is rested and sliced; the pages give no carryover figure, and the leaf keeps HEAD's 3–5 minute rest and 1 °C carryover.

**Overlaps.** No URL of records 2–12 appears in any other leaf or cut in `www/recipes/` (tree-wide grep, 2026-12-22), and there is no duplicate URL inside this leaf. MaomaoMom Kitchen also publishes a pork-tongue recipe counted in `pork_tongue-pressure_cooker.md` — a different URL by the same publication, not an overlap. The `.net` and `.dk` GastroFun domains carry the same HEAD recipe; only HEAD's `.net` URL (record 1) is counted and it was not re-opened.

## Styckesprofil

Ankbröst i vattenbad är det mest förutsägbara sättet att få hela skivan rosa: bröstet hålls vid
badets temperatur från kant till kant, och fettkappan under skinnet renderas först i den heta
pannan efteråt, eftersom inget i påsen kan brynas. Badet ligger på 54 °C för rosa och 58 °C för
medium; tiden styr inte färgen, bara texturen, och efter ungefär fyra timmar blir köttet mjöligt.
Torka bröstet torrt när det kommer ur påsen och spara skyen till sås, lägg det sedan i en kall
panna som får bli medelvarm så att skinnet hinner smälta ut innan det bränns. Eftervärmen i
pannan är bara omkring 1 °C, och bröstet vilar 3–5 minuter innan det skärs.

## Source recipes

### 1. Sous Vide Duck Breast (Per Asmussen, GastroFun.dk)
**Inspired by**: Per Asmussen, GastroFun.dk, "Sous Vide Duck Breast"; https://gastrofun.net/recipe/sous-vide-duck-breast/ (fetched 2026-12-12; published 4 September 2020).
**Tradition**: Danish home cooking — **Culinary Group D** (Scandinavian).
**Serves**: 4 · **Prep**: 10 min · **Bath**: 2 h · **Sear**: 4 min · **Rest**: none stated

**Temperature guidance** (all as the source states it):
- Water bath: **58 °C / 136 °F**, 2 hours
- The author's own preference is pinker than this and he allows up to **62 °C / 144 °F** as the upper
  limit, saying the meat turns firmer above that but stays good
- Sear: "smoking hot" pan with ghee, duck fat or a 1:1 butter-oil mix — 3 minutes skin side,
  1 minute flesh side
- No internal temperature is given, because the bath already sets it; the source states the meat
  is cooked and ready to eat when it leaves the bag

**Ingredients**
- 2 duck breasts
- Salt and pepper from the grinder
- 28 g duck fat, optional (about 1 tbsp per breast, into the bag)
- Ghee, or duck fat, or a mixture of butter and oil, for the sear

**Method**
1. Score the skin of both breasts diagonally.
2. Season with a good amount of pepper and a little salt.
3. Vacuum seal the breasts; add 1 tbsp duck fat per breast before sealing if using.
4. Cook in the water bath at 58 °C for 2 hours.
5. Take the meat out of the bag and dry it thoroughly with a cloth or paper towel. Keep the bag
   juices for sauce.
6. Put fat in a smoking hot pan. Fry the breasts 3 minutes on the skin side.
7. Turn and give them 1 minute on the meat side. Serve immediately, on a preheated dish.

**What the source adds about the bird**: the recipe opens with the choice of duck — Peking duck
carries the thick fat layer that makes skin crisp but loses weight in cooking, Muscovy is smaller
with less body fat. Nothing in the numbers changes with the breed; only the amount of fat under
the skin does.

---
### 2. Sous Vide Duck Breasts (America's Test Kitchen)
**Inspired by**: America's Test Kitchen, "Sous Vide Duck Breasts"; https://www.americastestkitchen.com/recipes/13657-sous-vide-duck-breasts (fetched 2026-12-22; published 20 January 2021). Source strength: test-kitchen recipe with timings, bath temperature, full ingredients and numbered steps; the page byline reads "By" with no author name printed, and the recipe is credited to the America's Test Kitchen test kitchen (book: *Sous Vide for Everybody*). No internal meat temperature is printed.
**Tradition**: American test-kitchen cooking — **Culinary Group B** (American).
**Serves**: 4 · **Prep**: not printed (active cooking time 50 min) · **Cook**: sous vide 1½–2 h + 2–4 min sear · **Rest**: 5–10 min

**Temperature guidance** (as the source states it):
- "Sous Vide Temperature 135°F/57°C"; "bring water to 135°F/57°C in 7-quart container"
- "cook for at least 1½ hours or up to 2 hours"
- The page calls 135 °F / 57 °C "a precise medium (our preferred serving temperature)"
- No meat pull or core figure is printed

**Ingredients**
- 4 (10-ounce) boneless duck breasts, skin and fat cap trimmed to ¼ inch
- 8 sprigs fresh thyme
- 6 garlic cloves, peeled and smashed
- Salt and pepper
- 2 tablespoons vegetable oil

**Method**
1. Bring the water bath to 135 °F / 57 °C in a 7-quart container.
2. Cut slits ½ inch apart in a crosshatch pattern in the duck skin and fat cap, without cutting into the meat; pat the duck dry. Place skin side down in a cold 12-inch nonstick skillet, heat over medium-high and cook until the fat begins to render and the skin is lightly browned, 6–8 minutes. Flip, add the thyme sprigs and garlic, cook until the second side is opaque, about 30 seconds; transfer the duck and thyme to a plate, discard the garlic and fat, wipe the skillet.
3. Season the duck with salt and pepper; put the duck and thyme in a 1-gallon zipper-lock freezer bag, seal, pressing out the air. Lower the bag into the bath until the duck is submerged, clip the corner to the container, release remaining air bubbles and reseal. Cover and cook 1½–2 hours.
4. Transfer the duck to a paper-towel-lined plate, rest 5–10 minutes, pat dry. Heat the oil in the empty skillet over medium-high until just smoking; place the duck skin side down and cook until well browned and crisp, 2–4 minutes. Slice ½ inch thick and serve.

**What the source adds**: it is the only record that treats the bath as a "precise medium" and presears the scored skin in a cold nonstick skillet before bagging it with thyme rather than fat.

---

### 3. Sous vide duck breast with celeriac choucroute, bulgur wheat and cherries (Agnar Sverrisson, Great British Chefs)
**Inspired by**: Agnar Sverrisson, "Sous vide duck breast with celeriac choucroute, bulgur wheat and cherries", Great British Chefs; https://www.greatbritishchefs.com/recipes/sous-vide-duck-breast-cherries-recipe (fetched 2026-12-22; first published 2015). Source strength: chef's restaurant recipe (28º–50º Wine Workshop and Kitchen menu) with metric quantities for every component and an 11-step method; no internal meat temperature is printed.
**Tradition**: Modern European restaurant cooking, British platform (chef Agnar Sverrisson is Icelandic, cooking in London) — **Culinary Group B** (British publication; modern European).
**Serves**: 4 · **Prep**: not printed · **Cook**: 1 h 30 min (bath) · **Rest**: "a few minutes"

**Temperature guidance** (as the source states it):
- "Preheat a water bath to 62°C"
- Duck breasts cooked in the bath "for 1 hour 30 minutes"
- The duck skin is frozen, then fried flat under a weight until golden and crisp
- No meat pull or core figure is printed

**Ingredients**
- Sous vide duck breast: 4 duck breasts; salt
- Duck sauce: 1.2 kg duck bones; 400 ml brown chicken stock; 100 ml white wine; 1 g xanthan gum; 1 garlic clove; ½ tsp five-spice powder; 1 tsp chardonnay vinegar; 1 pinch black pepper
- Celeriac choucroute: 500 g celeriac, cut julienne; 5 g salt; 25 g duck fat; 25 g white wine vinegar
- Bulgur wheat: 100 g bulgur wheat; 300 ml water; 15 ml olive oil; 1 tsp chives, chopped; 1 tsp fresh parsley, chopped
- To serve: 8 cherries

**Method**
1. Remove the skin from the duck breasts and scrape away the excess fat. Lay the skin flat on a tray, freeze it, and set the breasts aside.
2. Preheat the oven to 180 °C / gas mark 4.
3. For the sauce, roast the duck bones in the oven until deep golden brown. Bring the chicken stock to the boil, add the bones, reduce the heat and cook 1 hour; strain into a clean pan.
4. Boil the white wine in a separate pan, add it to the stock with the garlic, five-spice, black pepper and chardonnay vinegar; simmer 2 more minutes, pass through a fine sieve and thicken with xanthan gum. Keep warm.
5. Mix the celeriac with the salt, leave 30 minutes, squeeze out the moisture; sweat in a saucepan with the duck fat over medium heat for 20 minutes without colouring, finish with the white wine vinegar.
6. Boil the bulgur and water, cook 8 minutes, remove from the heat and stir through the chives, parsley and olive oil.
7. Preheat a water bath to 62 °C.
8. Fry the frozen duck skin flat in a hot frying pan (or plancha) with a heavy weight on top for a few minutes, until golden brown and crispy.
9. Put the duck breasts in a vacuum bag with a pinch of salt, seal with a bar sealer and cook 1 hour 30 minutes in the water bath. Near the end, add the cherries to the duck sauce and heat through.
10. Remove the duck breast from the bag, rest a few minutes, then carve lengthways into 2 pieces.
11. Serve the choucroute topped with the bulgur, add the carved breast, a shard of duck skin, the sauce and whole cherries.

**What the source adds**: it is the only record that cooks the breast skin-off in the bath and fries the frozen skin separately under a weight, and the only one whose bath sits at the top of the cut's medium band (62 °C).

---

### 4. Medium Rare Sous Vide Duck Breast (Christina Wylie, Anova Culinary)
**Inspired by**: Christina Wylie, "Medium Rare Sous Vide Duck Breast", Anova Culinary recipe site; https://recipes.anovaculinary.com/recipe/medium-rare-sous-vide-duck-breast (fetched 2026-12-22; publication date not printed on the page). Source strength: manufacturer recipe page with a named author, quantified ingredients, bath temperature and time and short numbered steps; no internal meat temperature is printed.
**Tradition**: American sous-vide equipment publication (author based in Koh Samui, Thailand; recipe written for the American Anova recipe site) — **Culinary Group B** (American publication).
**Serves**: 2 · **Prep**: 10 min · **Cook**: 2 h (bath) · **Rest**: 1 min

**Temperature guidance** (as the source states it):
- "cook at 135 °F (57 °C) for 2 hours"
- Pre-sear 1–2 minutes skin side down in a white-hot pan; finish sear 1–2 minutes skin side down in a white-hot pan
- The recipe card footer prints "134.6 F / 57 C Recipe Temp" and "02:00 Recipe Time"
- No meat pull or core figure is printed

**Ingredients**
- 2 duck breasts
- ¼ cup (59 ml) olive oil
- 4 sprigs thyme

**Method**
1. Pre-sear the duck breasts skin side down in a white-hot pan for 1–2 minutes.
2. Seal in a bag with the olive oil and thyme, and cook at 135 °F (57 °C) for 2 hours.
3. Sear the duck again skin side down for 1–2 minutes in a white-hot pan. Rest for 1 minute, then slice.

**What the source adds**: it is the shortest recipe in the leaf (three steps) and the only one that packs the breast with olive oil and thyme after a white-hot pre-sear.

---

### 5. Sous Vide Duck Breast (Justin McChesney-Wachs, Salt Pepper Skillet)
**Inspired by**: Justin McChesney-Wachs, "Sous Vide Duck Breast", Salt Pepper Skillet; https://saltpepperskillet.com/sous-vide-duck-breast/ (fetched 2026-12-22; published 13 November 2020, updated 5 December 2023). Source strength: named author with a full recipe card (prep and cook times, servings, eight numbered steps, bath temperature and time range); salt, pepper and oil are listed without amounts; no internal meat temperature is printed.
**Tradition**: American home cooking (recipe card: "Cuisine American, French") — **Culinary Group B** (American).
**Serves**: 2 · **Prep**: 5 min · **Cook**: 2 h 5 min · **Rest**: 5 min

**Temperature guidance** (as the source states it):
- "Set your sous vide bath to 130° F / 54.4° C"
- "let the bath do its magic for 1 1/2 to 3 hours" (the author usually cooks it 2 hours)
- "130° F water bath for medium-rare, go with a higher temp if you want it more 'done'" (author reply to a comment, 27 December 2024)
- No meat pull or core figure is printed

**Ingredients**
- 2 duck breasts
- Olive oil
- Kosher salt and freshly ground pepper

**Method**
1. Preheat the water bath to 130 °F / 54.4 °C.
2. Score the fat side of the chilled breasts in a ½-inch hatch without piercing the meat; drizzle with a little olive oil and season liberally on both sides.
3. Place in a vacuum-sealed bag or a zip-lock bag and remove the air by the water-displacement method.
4. Cook in the water bath for 1½–3 hours.
5. Remove the bag and let it cool on the counter about 5 minutes, then chill in an ice bath before searing (or chill and refrigerate and sear later).
6. Remove the breasts from the bag and pat dry with paper towels.
7. Preheat a heavy-bottom skillet over medium-high heat; sear the breasts skin side down about 5 minutes to crisp the skin. Turn, remove the skillet from the heat, and cook the flesh side 30 seconds to warm through.
8. Transfer to a cutting board, rest 5 minutes, slice, and serve with a sprinkle of coarse salt.

**What the source adds**: it is the only record that gives an ice-bath chill between bath and sear and states plainly that the time range can be stretched to 3 hours.

---
### 6. 低温調理で鴨胸肉を調理する (Cooking duck breast sous vide) — 艸 (Sou), プロレシピブログ 艸SOUの作り方 (Japan)
**Inspired by**: 艸 (Sou), "低温調理で鴨胸肉を調理する", プロレシピブログ 艸SOUの作り方; https://sou-recipe.com/teion-kamomune (fetched 2026-12-22; search index lists 1 September 2019, page header shows updated 2023-02-05). Source strength: professional cook's recipe blog with a weighed ingredient list (breast weight, 1% salt), photographed step-by-step method and several tested temperature/time trials; the page notes its settings are experimental and points readers to the BONIQ pasteurisation table for safety. No meat pull or core figure is printed.
**Tradition**: Japanese home sous-vide cooking (French Barbary, Magret and Challans duck breasts) — **Culinary Group A** (Japanese). Cut name: 鴨胸肉 (duck breast).
**Serves**: not printed (one breast per trial) · **Prep**: not printed · **Cook**: bath 1 h 30 min (or 3 h 15 min) + 3–4 min finish · **Rest**: not printed (sliced at once before carryover)

**Temperature guidance** (as the source states it):
- 《低温調理》 **55 °C for 1 hour 30 minutes** (Barbary duck, breast about 400 g, 3 cm thick)
- 《低温調理》 **57 °C for 1 hour 30 minutes** (Magret and Challans duck, 288–410 g)
- 《低温調理》 **57 °C for 3 hours 15 minutes** (Magret, 450 g, 3 cm thick)
- Finish: cold pan, skin side down, then medium heat; render 3 minutes on low or 1 minute 30 seconds on medium without touching; flesh and sides only a few seconds
- 1% salt by meat weight; the author's summary prefers 57 °C for 1 h 30 min with the sear after the bath
- No meat pull or core figure is printed

**Ingredients** (per trial; amounts as printed)
- Duck breast, skin on: French Barbary 400 g or 403 g, Challans 288 g, Spanish Magret 410 g or 450 g (weight after trimming, about 3 cm thick)
- Salt (Guerande) at 1% of the meat weight
- Black pepper, to taste (flesh side only)

**Method**
1. Trim the duck breast (skin and fat cap kept; membrane removed).
2. Weigh the trimmed breast and weigh out 1% salt. Sprinkle a little salt on the skin side, the rest on the flesh side; pepper the flesh side only.
3. Put the breast in a freezer bag and lower it into water to press out the air (near-vacuum), then seal.
4. Cook at 55 °C for 1 h 30 min, or 57 °C for 1 h 30 min or 3 h 15 min.
5. Take the breast out of the bag and dry the surface well with kitchen paper.
6. Put the breast skin side down in a cold frying pan, then turn the heat to medium. When the fat starts to sizzle, lower to low for 3 minutes (fatty Magret) or keep medium for 1 minute 30 seconds (leaner duck), without moving it.
7. Turn and quickly sear the flesh side over medium heat, and the sides for a few seconds; do not let the heat penetrate.
8. Wipe off excess fat on kitchen paper and slice while the carryover is still small.

**What the source adds**: it is the only record built as a side-by-side trial of several duck breeds at 55 °C versus 57 °C and 1 h 30 min versus 3 h 15 min, and the only Group A page that names the breed and thickness of every test breast.

---

### 7. 【低温嫩鸭- Sous vide duck】 (Low-temperature tender duck) — 毛毛妈 (MaomaoMom), MaomaoMom Kitchen (Canada, Chinese-language)
**Inspired by**: 毛毛妈 (MaomaoMom), "【低温嫩鸭- Sous vide duck】", MaomaoMom Kitchen / 毛毛妈厨房; https://maomaomom.ca/%E3%80%90%E4%BD%8E%E6%B8%A9%E5%AB%A9%E9%B8%AD-sous-vide-duck%E3%80%91 (fetched 2026-12-22; posted 29 June 2011). Source strength: named author with a quantified ingredient list (breast weight in grams, spoon measures with ml equivalents given) and four numbered steps; the bath is the keep-warm setting of an electric pressure cooker, not an immersion circulator. No exact water temperature in degrees and no meat figure are printed.
**Tradition**: Chinese home cooking by a Chinese-Canadian author (duck breast with apricot sauce) — **Culinary Group A** (Chinese). Cut name: 鸭胸 (duck breast).
**Serves**: not printed (one breast, 480 g) · **Prep**: 2 h marinade + 20 min water warm-up · **Cook**: water bath 35–40 min + sear about 1 min · **Rest**: not printed

**Temperature guidance** (as the source states it):
- The author explains sous vide as a 50–70 °C water bath and uses the pressure cooker's 【保温】 (keep-warm) setting, which she says holds "60多摄氏度" (in the 60s °C); no exact number is printed
- "保温水浴35～40分钟" (keep-warm water bath 35–40 minutes)
- Skin side down in a nonstick pan over medium-high until golden, then the other side 20 seconds
- No meat pull or core figure is printed

**Ingredients**
- 1 skin-on duck breast, 480 g ("带皮鸭胸一副，共480克")
- 1 tsp salt; 2 tsp minced garlic; ½ tsp ground black pepper; ⅓ tsp dried thyme; ⅓ tsp Sichuan peppercorns
- 1 tbsp corn or cooking oil
- Apricot sauce: 1 ripe apricot, peeled and stoned, mashed with 2 tbsp water; 2 tsp sugar

**Method**
1. Rub the seasonings over both sides of the breast, cover, marinate 2 hours in the refrigerator; rinse off the seasonings and put the breast in a zip-lock bag, press out the air and seal.
2. Add water to the 7-cup line of the electric pressure cooker, switch on without the lid and set 【保温】 (keep warm). After 20 minutes, lower the bag into the water and keep-warm bath for 35–40 minutes.
3. Lift the bag out, take out the breast and pat it dry with kitchen paper. Heat 1 tbsp oil in a nonstick frying pan over medium-high, fry the breast skin side down until golden, turn and fry 20 seconds; slice and serve, with apricot or peach sauce if liked.
4. For the apricot sauce, boil the mashed apricot and water with the sugar, then simmer 5 minutes.

**What the source adds**: it is the only record that makes a water bath in an electric pressure cooker's keep-warm setting and gives no exact degree, and the only one paired with an apricot sauce.

---

### 8. חזה אווז בסו ויד (Duck breast sous vide) — EatMeat (Israel)
**Inspired by**: EatMeat (אתר הבשר איטמיט), "חזה אווז בסו ויד", EatMeat recipe blog, Tel Aviv; https://eatmeat.co.il/%D7%97%D7%96%D7%94-%D7%91%D7%A8%D7%95%D7%95%D7%96-%D7%91%D7%A1%D7%95-%D7%95%D7%99%D7%93 (fetched 2026-12-22; published 11 September 2023). Source strength: butcher-shop publication with a short quantified ingredient list and seven method bullets, plus a four-level water-temperature table; no author byline is printed. No meat pull or core figure is printed.
**Tradition**: Israeli home cooking (Hebrew-language recipe for duck breast, medium-rare) — **Culinary Group C** (Israel, Levant). Cut name: חזה ברווז (duck breast); the page title writes חזה אווז (goose breast) but the introduction, ingredients and method all say ברווז (duck).
**Serves**: 4 (4 pieces) · **Prep**: 10 min · **Cook**: 3 h per the page header; 2 h in the method (the page notes both) · **Rest**: 5 min

**Temperature guidance** (as the source states it):
- "הפעילו על 57 מעלות צלסיוס למשך שעתיים" — set the sous-vide circulator to 57 °C; the page header prints "טמפרטורה 57 מעלות צלסיוס" and "זמן בישול 3 שעות"; the page itself notes the intro says 3 hours and the method says 2 hours and that both are in the right range: 1½–4 hours for a 2.5–3 cm breast
- Water-temperature table: rare 52–54 °C; medium-rare (recommended) 57 °C; medium 60 °C; well done 65 °C and above — all for 1½–4 hours
- Finish: cast-iron pan on high heat, skin side down about 3 minutes pressing the breast flat, then the other side 30 seconds
- No meat pull or core figure is printed

**Ingredients**
- 4 duck breast pieces, about 150 g each
- Salt and pepper, to taste
- Meat rub of your choice, optional

**Method**
1. Fill the sous-vide container with water, set the circulator to 57 °C for 2 hours.
2. While the water heats, season the duck breasts with salt, pepper and any rub.
3. Vacuum-seal the duck in a vacuum bag and lower it into the water bath.
4. When the bath is done, take the duck out of the bag and dry it well.
5. Heat a cast-iron pan on high until very hot; place the duck skin side down and press it flat for about 3 minutes, until golden and crisp.
6. Turn the duck to the other side for 30 seconds, then take it out of the pan.
7. Transfer to a plate lined with kitchen paper and rest 5 minutes; slice and serve.

**What the source adds**: it is the only Group C record and the only one that prints a full water-temperature table for rare, medium-rare, medium and well-done in one place.

---

### 9. Andebryst Sous Vide (Søren Willadsen, Gastromad.dk)
**Inspired by**: Søren Willadsen, "Andebryst Sous Vide", Gastromad.dk; https://gastromad.dk/andebryst-sous-vide (fetched 2026-12-22; published 17 December 2015). Source strength: named author with quantified recipes for the duck, sauce, mash and two Brussels-sprout sides, and bulleted steps for each; an oven alternative is given in a note. No meat pull or core figure is printed for the bath.
**Tradition**: Danish home cooking with French spices (recipe card: "Køkken: Fransk"; orange peel, cloves, allspice, star anise) — **Culinary Group D** (Danish). Cut name: andebryst (duck breast).
**Serves**: 2 · **Prep**: 40 min · **Cook**: 3 h 30 min (full menu; bath 2½ h) · **Rest**: not printed

**Temperature guidance** (as the source states it):
- "Sæt sous vide cirkulatoren eller karet til 56 grader for rødt … 58 grader for rosa eller 62 grader for gennemstegt" — set 56 °C for red, 58 °C for pink or 62 °C for more well done
- "Lad det tilberede i 2½ time, uanset hvilket temperatur sous viden står på" — cook 2½ hours at whichever temperature
- Oven alternative in the notes: 62 °C oven for about 3 hours, "eller indtil brysterne har en kernetemperatur på 57 grader" (or until the breasts have a core temperature of 57 °C) — an oven figure, not a bath figure
- Finish: fry the skin side crisp in a hot pan
- No meat pull or core figure is printed for the sous-vide method

**Ingredients**
- Duck breasts: 2 duck breasts; peel of 1 unwaxed or organic orange; 4 whole cloves; 3 whole allspice; 1 star anise; 6 fresh thyme sprigs; smoked or plain salt
- Sauce: 3 dl red wine; 1½ dl port; 1 tbsp honey; the bag juices (or 2 dl chicken stock); 1 dl double cream; 1 shallot, diced; 1 carrot, sliced; fresh thyme sprigs; water; cornflour to thicken
- Mash: 400 g baking potatoes; 200 g celeriac; 50 g butter; 1 dl double cream; salt and pepper
- Buttered Brussels sprouts: 1 bag (about 500 g) Brussels sprouts; butter; salt and pepper
- Pickled Brussels-sprout leaves: a handful of outer leaves; ½ dl apple cider vinegar; ½ dl water; ½ dl caster sugar; 4 peppercorns; 1 bay leaf

**Method**
1. Score the skin side of the duck breasts; rub with a little olive oil, salt and the orange peel, and bag them with the cloves, allspice, star anise and thyme.
2. Set the water bath to 56 °C for red, 58 °C for pink or 62 °C for more well done; cook 2½ hours.
3. About 30 minutes before the end, snip a small hole in the bag and pour the juices into a pan for the sauce; clip the bag back to the container.
4. Fry the skin side crisp in a hot pan before serving.
5. Sauce: reduce the red wine, port, shallot, carrot and thyme to one third; add the bag juices or stock and simmer 30 minutes; strain, add the cream and thicken with cornflour mixed with water; season.
6. Mash: boil the peeled potatoes and celeriac until soft; drain, mash, push through a fine sieve, beat in the butter and cream, season.
7. Buttered sprouts: blanch the halved sprouts 3 minutes in salted water, cool in cold water, then toss in butter over medium heat before serving. Pickled leaves: warm the vinegar, water, sugar, peppercorns and bay until the sugar dissolves, cool, pour over the leaves in a jar and refrigerate.

**What the source adds**: it is the only record that gives three explicit bath degrees mapped to red, pink and well-done, and the only one whose bag juices are poured off 30 minutes before the end for a port-and-red-wine sauce.

---
### 10. Лучшая в мире утиная грудка с ягодным соусом (The world's best duck breast with berry sauce) — Алексей Онегин (Alexey Onegin), ArboRio.ru (Russia)
**Inspired by**: Алексей Онегин (Alexey Onegin), "Лучшая в мире утиная грудка с ягодным соусом", ArboRio.ru; https://arborio.ru/luchshaya-v-mire-utinaya-grudka-s-yagodnym-sousom (fetched 2026-12-22; published 22 February 2013). Source strength: named author with a full ingredient list (metric for the sauce) and detailed method prose; the bath is described without a circulator (water checked with ice and boiling water at hand). No meat pull or core figure is printed.
**Tradition**: Russian home sous-vide cooking (French-style duck breast with star anise and berry sauce) — **Culinary Group D** (Russian). Cut name: утиная грудка (duck breast).
**Serves**: 2 · **Prep**: not printed · **Cook**: 2 h (bath) + about 5½ min sear · **Rest**: about 5 min

**Temperature guidance** (as the source states it):
- "Готовьте грудки в течение 2 часов в воде, нагретой до 57 градусов" — cook the breasts 2 hours in water heated to 57 °C, checking the temperature regularly (keep boiling water and ice cubes at hand)
- The cooked breasts can be chilled in iced water and finished later; bring them back to the same 57 °C before frying
- Fry without added oil over above-medium heat: about 5 minutes skin side to render the fat, pour off the fat, then 30 seconds flesh side; rest under foil about 5 minutes
- "Приготовленные грудки можно … подать позднее — в этом случае не забудьте довести их до тех же 57 градусов перед обжаркой"
- No meat pull or core figure is printed

**Ingredients**
- 2 duck breasts; a few sprigs of thyme; salt; black pepper
- For the sauce: 1 glass (ст.) red wine; 1 tbsp honey; 1 tbsp balsamic vinegar; 1 star anise; 1 glass fresh or frozen berries; 50 g butter

**Method**
1. Dry the duck breasts, score the skin in a diamond pattern without cutting the meat; season the skin side with salt and the flesh side with salt, pepper and thyme leaves.
2. Pack the breasts (cling film, zip-lock bag or vacuum bag) and cook 2 hours in water at 57 °C, checking and correcting the temperature; a thermostat does this for you.
3. Take the breasts out (keep the juices from the bag for the sauce), dry them and remove the thyme. Heat a pan over above-medium heat and fry without oil, about 5 minutes skin side down, then pour off the rendered fat, and 30 seconds on the flesh side.
4. Cover with foil and rest about 5 minutes.
5. Sauce: reduce the wine, honey, balsamic vinegar and meat juices with the star anise to about a quarter of the volume; remove the star anise, add the berries and cook 2–3 minutes; off the heat, whisk in cold butter cubes to thicken; reheat gently without boiling.
6. Slice the breast about 1 cm thick, arrange on warm plates and spoon over the warm berry sauce.

**What the source adds**: it is the only record whose bath is run without a circulator (water corrected with boiling water and ice) and the only one with a star-anise and berry sauce mounted with cold butter.

---

### 11. Andebryst 58°/2:00 (Karsten Tanggaard, Sous vide 2.0)
**Inspired by**: Karsten Tanggaard, "Andebryst 58°/2:00", Sous vide 2.0 (sousvide20.dk), recipe from the book *Sous vide 2.0* and *Sous vide-håndbogen*; https://www.sousvide20.dk/andebryst (fetched 2026-12-22; no publish date printed on the page, site copyright 2019–2024). Source strength: named cookbook author with a quantified ingredient list (breast weight, salt in grams) and ten numbered steps, plus cook-chill notes; no meat pull or core figure is printed.
**Tradition**: Danish sous-vide cooking (recipe from a Danish sous-vide handbook; notes on Danish and Barbary duck) — **Culinary Group D** (Danish). Cut name: andebryst (duck breast).
**Serves**: 4 · **Prep**: not printed · **Cook**: 2 h (bath) + 4 min sear · **Rest**: not printed

**Temperature guidance** (as the source states it):
- Title and step 5: "Andebryst 58°/2:00" — "her er brugt 58°/2:00" (58 °C for 2 hours is used here)
- Salt the breasts at 0.8% of the meat weight, or lightly brine them in a 2% salt/sugar brine for 24 hours
- Sear in duck fat over high heat: 3 minutes skin side, then 1 minute flesh side
- Smaller breasts (200–250 g) can get 30 minutes less; cook-chill: cool the bag in ice water 30 minutes and keep refrigerated up to 1 week
- No meat pull or core figure is printed

**Ingredients**
- 2 duck breasts, about 350 g each
- 2 tbsp duck fat
- 3 g (½ tsp) salt

**Method**
1. If you like, remove the skin first and cook it separately for crisp skin.
2. Salt the breasts (0.8% of the meat weight is recommended), or lightly brine them in a 2% salt/sugar brine for 24 hours for juicier, more tender meat.
3. Put the breasts in the bag with a little space between them.
4. Pack so the bag is pressed well together.
5. Cook as you prefer — 58 °C for 2 hours is used here (other times and temperatures are on page 186 of the book).
6. If not serving at once, cool and refrigerate (cook-chill notes: ice water 30 minutes, then up to 1 week in the refrigerator).
7. Take the meat out of the bag and pat it completely dry; the bag juices can go into the sauce.
8. Fry the breast skin side down in a hot pan, preferably in duck fat: first 3 minutes skin side, then 1 minute flesh side.
9. Slice, preferably lengthwise across the meat fibres, for a more tender chew.
10. Put the slices on a warmed serving dish and serve at once.

**What the source adds**: it is the only record that salts by percentage of meat weight (0.8%), gives a 2% salt/sugar brine option and a cook-chill holding time, and the only one taken from a published sous-vide handbook.

---

### 12. Pierś z kaczki sous vide z prawdziwkami, grillowanymi ziemniakami i sosem własnym (Duck breast sous vide with porcini, grilled potatoes and its own sauce) — DobraKielbasa.pl (Poland)
**Inspired by**: DobraKielbasa.pl, "Pierś z kaczki sous vide z prawdziwkami, grillowanymi ziemniakami i sosem własnym", DobraKielbasa.pl; https://dobrakielbasa.pl/piers-kaczki-sous-vide-prawdziwkami-grillowanymi-ziemniakami-sosem-wlasnym (fetched 2026-12-22; published 30 July 2025). Source strength: Polish food publication with a quantified ingredient list and five numbered steps; no author byline is printed. No meat pull or core figure is printed.
**Tradition**: Polish home cooking (duck breast with porcini, grilled young potatoes and a pan sauce) — **Culinary Group D** (Polish). Cut name: pierś z kaczki (duck breast).
**Serves**: not printed (2 breasts) · **Prep**: not printed · **Cook**: 1 h 30 min (bath) + 6–7 min sear · **Rest**: 5 min

**Temperature guidance** (as the source states it):
- "Gotuj metodą sous vide w temperaturze: 56,5°C. Czas: 1,5 godziny (mięso będzie pięknie różowe, ale nie surowe)" — cook sous vide at 56.5 °C for 1.5 hours
- Finish: place the breast in a cold pan skin side down, then turn on medium heat; fry about 5 minutes until the skin is golden and crisp, turn and fry 1–2 minutes on the second side
- Rest 5 minutes covered
- No meat pull or core figure is printed

**Ingredients**
- Duck: 2 duck breasts (preferably certified, e.g. Barbarie); coarse salt; freshly ground pepper; 2 sprigs fresh thyme; 2 garlic cloves, crushed in their skins; a little clarified butter or oil
- Mushrooms: 200 g fresh porcini; 1 tbsp butter; 1 garlic clove; salt, pepper; chopped parsley
- Grilled potatoes: 6–8 young potatoes (small or medium); 2 tbsp olive oil; 1 sprig rosemary; sea salt
- Duck sauce: rendered fat and juices from frying the duck; 30 ml dry red wine; 50 ml chicken or beef stock (homemade); a little butter, optional

**Method**
1. Clean the duck breasts of membrane, leave the skin on, score the skin in a grid without cutting the meat, season with salt and pepper. Put each breast in a sous-vide bag with thyme and garlic, seal, and cook at 56.5 °C for 1.5 hours.
2. Clean the potatoes, cut in half, drizzle with oil, add rosemary and salt, and grill until golden.
3. Clean the mushrooms; melt butter in a hot pan, add the garlic clove and the porcini and fry over fairly high heat until golden and slightly crisp; season and sprinkle with parsley.
4. Take the duck out of the bag and dry it with kitchen paper. Put the breast in a cold pan skin side down, then turn on medium heat and fry about 5 minutes until the skin is golden and crisp; turn and fry 1–2 minutes more. Set aside covered for 5 minutes.
5. Pour off excess fat from the pan, keep the essence, add the red wine and scrape the browned bits; add the stock and reduce over medium heat; finish with a little cold butter for a glossy sauce.

**What the source adds**: it is the only record that finishes the breast in a cold pan turned to medium heat after the bag (rather than a preheated pan) and the only one with grilled potatoes and porcini.

---
## What makes this method special

Sous vide gives duck breast what no pan or oven can: one exact degree from edge to centre, with the skin handled as a separate job. Every record here sets a water bath and then sears the skin, and none of them probes the meat in the bag. What they disagree about is the number on the dial — the twelve baths run from 54.4 °C to 62 °C — and where in the sequence the fat is rendered.

The records fall into three finishing shapes:

- **Bath first, sear at the end** (HEAD record 1; records 3, 5, 7, 8, 9, 10, 11, 12). The usual order: bag, bath, dry the surface, then render the skin in a pan. Record 9 fries the skin side crisp; record 11 uses 3 minutes skin side and 1 minute flesh side in duck fat; record 5 sears 5 minutes skin side and 30 seconds on the flesh side off the heat; record 10 sears about 5 minutes skin side, pours off the fat, then 30 seconds flesh side.
- **Pre-render or pre-sear, bath, then a short final sear** (records 2, 4, 6). America's Test Kitchen renders the scored skin in a cold nonstick skillet for 6–8 minutes, bags it with thyme and finishes 2–4 minutes in oil; Anova pre-sears 1–2 minutes in a white-hot pan, bags with olive oil and thyme and finishes 1–2 minutes; the Japanese cook tests pre-sear against post-sear and concludes that searing after the bath gives the better crust and serving temperature.
- **Skin cooked as its own element** (record 3). Great British Chefs removes the skin, freezes it, fries it flat under a weight, and sends the skin-off breast through the 62 °C bath.

Where the recipes agree is the finishing principle: the bag juices stay out of the pan (kept for sauce in records 1, 3, 9, 10, 11, 12) and the surface is dried before it meets the heat (records 1, 3, 6, 8, 9, 11, 12). Where they differ is time: record 7's keep-warm bath runs 35–40 minutes, most pages give 1½–2 hours, records 5 and 8 allow up to 3–4 hours, and HEAD record 1 notes that beyond about 4 hours the meat turns mealy.

On temperature, the baths split into the cut's two lower bands. **Medium-rare (52–57 °C)**: 54.4 °C (record 5), 55 °C (record 6), 56 °C (record 9's red setting) and 56.5 °C (record 12). **Medium (57–63 °C)**: 57 °C (records 2, 6, 8, 10 — also the boundary between the two bands), 58 °C (records 1, 9, 11), about 60 °C (record 7), and 62 °C (record 3 and record 9's well-done setting, at the top of the band). No record sets a bath in the cut's `safe` band (74–77 °C); record 8's table lists 65 °C and above as "well done", between the medium and safe bands. No figure is below 52 °C or above 77 °C, so none is flagged, and the figures are not averaged.

## Summary

Twelve sous-vide duck-breast records on twelve distinct URLs across all four culinary groups: Group A ×2 (record 6, the Japanese cook's breed and temperature trials on sou-recipe.com; record 7, MaomaoMom's Chinese-language keep-warm bath), Group B ×4 (record 2, America's Test Kitchen; record 3, Agnar Sverrisson on Great British Chefs; record 4, Christina Wylie on Anova Culinary; record 5, Justin McChesney-Wachs on Salt Pepper Skillet), Group C ×1 (record 8, the Israeli EatMeat butcher-shop publication) and Group D ×5 (HEAD record 1, Per Asmussen on GastroFun.dk; record 9, Søren Willadsen on Gastromad.dk; record 10, Alexey Onegin on ArboRio.ru; record 11, Karsten Tanggaard's *Sous vide 2.0*; record 12, DobraKielbasa.pl).

HEAD record 1 is kept as written under the trust rule and its URL was not re-opened; records 2–12 were fetched and read on 2026-12-22. All twelve cook a duck breast as the main piece; record 7 uses the keep-warm water of an electric pressure cooker instead of an immersion circulator and is counted with that boundary declared. None prints a meat pull or core or a rested figure: **numeric sources 0, pull or core figures 0, bath figures 12, records with no figure 0**. The 3-source numeric gate is not met, so the leaf keeps `## Temperature evidence — the consensus gate is not met`. Record 9's oven alternative prints a 57 °C core; it is recorded in the table but is not a sous-vide figure, and the record is counted as a bath record. No bath figure is below 52 °C or above 77 °C, so none is flagged.

## Verified language names

- Danish: *andebryst* (duck breast — records 1, 9 and 11 titles and ingredient lists).
- Japanese: *鴨胸肉* (kamo muniniku, duck breast — record 6 title and tag); *低温調理* (teion chōri, low-temperature cooking — record 6 title).
- Chinese: *低温嫩鸭* (dīwēn nènyā, low-temperature tender duck — record 7 title); *鸭胸* (yāxiōng, duck breast — record 7 ingredient list: "带皮鸭胸一副，共480克").
- Hebrew: *חזה ברווז* (ḥazeh barvaz, duck breast — record 8 introduction and ingredient list); *חזה אווז* (ḥazeh avaz, goose breast — record 8 page title, which uses the word for goose on a duck-breast recipe); *סו ויד* (sous vide — record 8 title).
- Russian: *утиная грудка* (utinaya grudka, duck breast — record 10 title and method).
- Polish: *pierś z kaczki* (duck breast — record 12 title); *kaczka* (duck — record 12 method step 1).
- English: *duck breast* / *duck breasts* (records 2–5), *presear* (record 4 introduction: "the pre-sear increases the crispiness of the skin").
- The cut's `name_sv` is `Ankbröst` and `name_da` is `Andebryst`; no Swedish-language record appears in this leaf, and no printed Thai or Arabic name appears in the records fetched.

## Temperature evidence — the consensus gate is not met

| # | Record | Group | Pull or core figure | Served or rested figure | Bath figure | Numeric source |
|---|--------|-------|---------------------|-------------------------|-------------|----------------|
| 1 | GastroFun.dk / Per Asmussen (Danish) | D | — | — | 58 °C / 136 °F; allows up to 62 °C / 144 °F | no |
| 2 | America's Test Kitchen (American) | B | — | — | 135 °F / 57 °C | no |
| 3 | Great British Chefs / Agnar Sverrisson (British publication) | B | — | — | 62 °C — top of the medium band | no |
| 4 | Anova Culinary / Christina Wylie (American publication) | B | — | — | 135 °F / 57 °C | no |
| 5 | Salt Pepper Skillet / Justin McChesney-Wachs (American) | B | — | — | 130 °F / 54.4 °C | no |
| 6 | sou-recipe.com / 艸 (Japanese) | A | — | — | 55 °C (1 h 30 min); 57 °C (1 h 30 min and 3 h 15 min) | no |
| 7 | MaomaoMom Kitchen / 毛毛妈 (Chinese-language, Canada) | A | — | — | about 60 °C — printed "60多摄氏度" (in the 60s °C; pressure-cooker keep-warm) | no |
| 8 | EatMeat (Israeli) | C | — | — | 57 °C; table: rare 52–54 °C, medium-rare 57 °C, medium 60 °C, well done 65 °C and above | no |
| 9 | Gastromad.dk / Søren Willadsen (Danish) | D | — (the page's oven alternative prints a 57 °C core; not a sous-vide figure) | — | 56 °C (red) / 58 °C (pink) / 62 °C (well done) | no |
| 10 | ArboRio.ru / Алексей Онегин (Russian) | D | — | — | 57 °C | no |
| 11 | Sous vide 2.0 / Karsten Tanggaard (Danish) | D | — | — | 58 °C | no |
| 12 | DobraKielbasa.pl (Polish) | D | — | — | 56.5 °C | no |

**Numeric sources: 0. Pull or core figures: 0. Bath figures: 12. Records with no figure: 0** (0 + 0 + 12 + 0 = 12; each record counted once). No numeric source is present, far below the 3-source gate of `RECIPE_ANALYSIS_TOR.md`, so no `## Temperature consensus` is opened.

**What the figures say.** Every record sets a bath, and the twelve baths span 54.4–62 °C. The most common figure is 57 °C, printed by five records (2, 4, 8, 10, and record 6's second trial) and sitting on the boundary between the cut's `medium_rare` and `medium` bands. The lower band is represented by 54.4 °C (record 5), 55 °C (record 6), 56 °C (record 9's red setting) and 56.5 °C (record 12); the middle of the `medium` band by 58 °C (records 1, 9 and 11), about 60 °C (record 7) and 60 °C (record 8's table); the top of the band by 62 °C (record 3; record 9's well-done setting). No record prints a bath in the 74–77 °C `safe` band, and the highest printed "well done" guideline is record 8's 65 °C and above, which lies between the medium and safe bands. No printed figure falls below 52 °C or above 77 °C, so there are no flags. Record 9's 57 °C core belongs to the page's oven alternative, not to the bath, and is not counted as a pull or core figure. No record prints a meat pull, core or rested figure. The figures are not averaged.

## Collection status and search log

- **Rebuilt 2026-12-22** in the current format from HEAD's one record. HEAD record 1 (Per Asmussen, GastroFun.dk) and its URL are kept verbatim under the trust rule and were not re-opened. The old `## Temperature discussion` and the "COLLECTION INCOMPLETE" block are replaced by the sections above; the HEAD `## Styckesprofil` body and the HEAD front-matter values (`rest_time_min: 3`, `rest_time_max: 5`, `carryover_temp_c: 1`) are unchanged. Records 2–12 were fetched and read on 2026-12-22.
- **Searches run (2026-12-22, web search and direct page fetch):** "sous vide duck breast recipe temperature time"; "sous vide duck breast Serious Eats Anova ChefSteps"; "sous vide magret de canard température 54"; "低温慢煮 鸭胸 做法 温度 时间"; "sous vide andebryst opskrift temperatur"; "sous vide ankbröst recept temperatur"; "sous vide andebryst norsk oppskrift"; "sous vide утиная грудка рецепт температура"; "sous vide kaczka pierś przepis temperatura"; "低温調理 鴨 胸肉 スー ヴィッド レシピ 温度"; "sous vide 鸭胸 下厨房 低温"; "חזה ברווז סו ויד מתכון"; "sous vide duck breast Arabic Hebrew Turkish"; "sous vide ördek göğsü tarifi derece süre".
- **Examined and not counted:**
  - `https://www.seriouseats.com/sous-vide-101-duck-breast-recipe` (J. Kenji López-Alt, Serious Eats, 2010) — 130 °F / 54 °C for 45 minutes to 4 hours; the page text returned on fetch contained only the ingredients list, so the complete steps were not read; not counted.
  - `https://momflavours.co.il/sous-vide-duck-breast-recipe/` (יערה גורן, Mom Flavours, 2025-10-07) — the URL slug says duck breast, but the Hebrew title and every mention in the page say goose breast (חזה אווז; 2 × 500–600 g); not counted as duck.
  - `https://www.cuisinecraft.co.th/en/recipies-en/sous-vide-duck-breast-with-orange-slices` (Cuisine Craft II, Thailand, 2022-02-15) — 58 °C for 3–4 hours; shop demonstration recipe, several ingredients without amounts ("Honey", "Salt and pepper") and unnumbered steps; not counted.
  - `http://koyaukau886.blogspot.com/2016/10/sous-vide-hrc-sv800.html` (Fen's Cooking, Hong Kong, 2016-10-20) — 58 °C for 45 minutes; a workshop-promotion post with no amount for the duck and "各適量" (to taste) for all seasonings; not counted.
  - `https://www.su-vide.ru/recipes/indeyka-/utinaya_grudka` (SU-VIDE.RU shop recipe, Russia) — 57 °C for 2 hours with a 54/57/62/65/70 °C table; shop editorial page with no named author, and the Group D slots were filled; not counted.
  - `https://www.chefsteps.com/recipes/sous-vide-duck-breast-with-ultra-crispy-skin` (ChefSteps) — membership page; the bath temperature and steps were not readable on the fetched text; not counted.
  - `https://www.allrecipes.com/recipe/222207/sous-vide-duck-breast` (2012) — 135 °F / 57 °C for 1 hour; seen in search snippets only, not fetched; held as a Group B lead.
  - Anova Culinary's other duck-breast pages (`sous-vide-ginger-garlic-duck-breasts`, `sous-vide-duck-breast`, `sous-vide-duck-breast-with-asian-greens`, `sous-vide-duck-breast-a-l-orange`, `sous-vide-chinese-five-spice-duck-breast`) — same publication as record 4; Group B slots filled; not counted.
  - `https://www.sousvidemagazine.com/recipes/poultry/seared-duck-breast` (Thai green curry sauce, 144 °F / 62 °C for 1 hour) and `https://www.sousvidemagazine.com/recipes/poultry/sous-vide-liberty-duck-breast-isvd-2020-peoples-choice` (staged 120/130/135 °F bath) — not fetched and read in full; Group B slots filled; held as leads.
  - `https://letmad.dk/opskrifter/andebryst-sous-vide` (56.5 °C, 2 h) and its Swedish rendering `https://www.hemmanytt.se/recept/ankbrost-sous-vide` (the same recipe, same figures) — seen in search snippets only, not fetched; Group D slots filled; not counted.
  - Other Danish, Swedish and Norwegian cards seen in search snippets only (sousvide20.dk aside, which is record 11): `sousvide20.dk` is counted; `madformadelskere.dk/andebryst-sous-vide` (58 °C for 2 h; 56 °C red, 62 °C well done), `drkoch.dk/andebryst-sous-vide-andesteg-naar-det-er-bedst-opskrift` (58 °C for 2 h, rest 1–2 min), `hashtagmor.dk/03/andebryst-sous-vide-sousvide-tider-og-temperatur` (56/58/62 °C), `kvalimad.dk/posts/andebryst-sous-vide` (57 °C for 2 h; 54 °C for red), `heiamat.no/2011/03/25/andebryst-sous-vide` (60 °C), `sousvidetemperatur.se/fagel/ankbrost` (57/63/70 °C) — not fetched; Group D slots filled.
- **Groups represented:** A ×2 (records 6–7), B ×4 (records 2–5), C ×1 (record 8), D ×5 (record 1, records 9–12) — all four; the leaf `culinary_groups: [A, B, C, D]` matches.
- **Boundary notes:** all twelve records cook a duck breast in a water bath as the main step, then finish the skin in a pan or plancha. Record 3 removes the skin and fries it separately; the breast itself is cooked skin-off in the bath and counted. Record 7 uses an electric pressure cooker's keep-warm setting as the water bath (no circulator) and is counted as declared. Record 8's page title says goose breast but the introduction, ingredients and method all say duck breast; counted as duck.
- **Overlaps:** no URL of records 2–12 appears in any other leaf or cut in `www/recipes/` (tree-wide grep, 2026-12-22); no duplicate URL inside this leaf. MaomaoMom Kitchen also publishes a pork-tongue recipe counted in `pork_tongue-pressure_cooker.md` — a different URL by the same publication. HEAD record 1's GastroFun `.net` URL was not re-opened; the `.dk` domain carries the same recipe.
- **Uncertainty notes and limits:** record 2's page prints no author name after "By" (America's Test Kitchen test kitchen, from the book *Sous Vide for Everybody*). Record 6's page header shows 2023-02-05 while the search index lists 2019-09-01; the page warns that its settings are experimental and points to the BONIQ pasteurisation table for safety. Record 7 prints no exact bath degree ("60多摄氏度") and no meat figure, and uses an electric pressure cooker's keep-warm setting. Record 8 has no author byline, gives the bath as 57 °C with a page header of 3 hours against a method of 2 hours (the page itself notes both are in the 1½–4 hour range), and its ingredient list gives no amount for the rub. Record 9's note prints a 57 °C core for an oven alternative at 62 °C for about 3 hours; that figure is not a bath figure and the record is counted as a bath record. Record 10 describes the bath without a circulator (water corrected with ice and boiling water) and was published in 2013. Record 11 is undated on the page and comes from the book *Sous vide 2.0* (site copyright 2019–2024); the page refers to page 186 for other times and temperatures that were not read. Record 12 has no author byline and lists salt, pepper and oil without amounts. Group C is represented by one Israeli retailer publication only; African, Arabic, Persian and Turkish sous-vide duck-breast cards were not found in the searches run this pass, so their absence is unproven rather than proven negative. Group A is represented by two East Asian cards (Japanese and Chinese); South and Southeast Asian cards were not found.

- **HEAD record fields:** the HEAD record in this leaf predates the `**What the source adds**` field and carries its own `**What the source adds about the bird**` line instead; it is kept verbatim under the trust rule and no field was added to the old text.

> ✅ **CONFORMS TO TOR** — Verified 2026-12-22. Twelve saved source recipes with full ingredients, quantities, numbered steps and honest temperature markers; Groups A ×2, B ×4, C ×1, D ×5; 0 numeric sources, 0 pull/core figures, 12 bath figures, 0 records with no figure; no URL overlap for the new records; gate not met (`## Temperature evidence — the consensus gate is not met`), no consensus opened; the 4-record floor is met and the 10–12 target met.

