<!-- KCE:CUT_METHOD
type: cut_method
slug: chicken_wing
method: oven_broil
name: Chicken Wing × Oven Broil
category: poultry
meat: chicken
cut_type: Dark Meat
culinary_groups: [A, B, C]
rest_time_min: 2
rest_time_max: 3
carryover_temp_c: 2
-->
# Chicken Wing × Oven Broil — Recipe Temperature Research

> ✅ **STATUS: CONFORMS TO RECIPE_COLLECTION_TOR.md** — revalidated 2026-12-22

## Cut profile

Oven broiling a chicken wing means cooking the split wings (flats and drumettes, skin on, bone in) under the oven's top broiler element, on a wire rack over a rimmed sheet or on a broiler pan. The heat comes from above by radiation: the skin colours and crisps quickly while the thin bones conduct heat through the small pieces, so the full cook is short — 10 to 30 minutes in these eight cards — and almost every card turns the wings once at the halfway mark. The broiler's high heat also catches a sugary sauce fast, so several cards broil the wings bare or with a dry rub first and sauce them after, and one card gives the sauced wings a second, 2-minute run under the element to set the glaze.

The wing's high skin-to-meat ratio means crisp skin is the goal, while the dark meat tolerates a little extra heat. The probe goes into the thickest part of a drumette or flat, away from the bone: bone heats differently and reads false.

**Boundary.** This leaf counts only cooks in which the oven broiler (or the oven's grill function) is the whole cook. Cards that bake or roast wings in the oven and then run them under the broiler for a few minutes to crisp the skin belong to `oven_roast` or `oven_bake`, not here: the warm oven-roast wing cards found in Swedish (Tasteline, Kokaihop, Vinochmatguiden) and the jerk-wing cards that roast and then broil for 2 minutes are logged under examined-and-not-used for that reason. A gas-hob fish grill (両面焼きグリル / 魚焼きグリル) and a tabletop toaster grill are not oven broilers and are not counted. The counted form is the chicken wing (whole wing split into flats and drumettes, or drumettes alone); whole chicken, legs, thighs and breasts are other cuts and were rejected.

**Overlaps.** No record URL in this leaf appears in another leaf or cut in `www/recipes/` (tree-wide grep, 2026-12-22). The leaf is new, so it carries no HEAD records and no pre-existing overlaps.

**The cut's bands and numeric convention.** The cut's bands are `safe` (74–77 °C, target 74 °C / 165 °F) and `dark_meat_optimal` (**74–82 °C, target 77 °C / 170 °F**); the cut recommends `dark_meat_optimal`, with a declared rest of 2–3 minutes and 2 °C carryover. A numeric source states a pull (or core-check) figure and a separate served or rested temperature; a single pull, core or bath figure is a pull/core figure, not a numeric source. **Numeric sources: 0; pull or core figures: 5; bath figures: 0; records with no figure: 3** (0 + 5 + 0 + 3 = 8). No record prints a pull figure with a separate served or rested figure, so the 3-source gate of `RECIPE_ANALYSIS_TOR.md` is not met and the leaf keeps `## Temperature evidence — the consensus gate is not met`; it opens no `## Temperature consensus`. Record 6's 160 °F / 71 °C is flagged 3 °C below the cut's 74 °C minimum; the four 165 °F / 74 °C figures (records 2–5) sit on the `safe` target and the floor of `dark_meat_optimal`.

## Styckesprofil

Grillning i ugn ger intensiv strålvärme ovanifrån. För kycklingvingar betyder det att skinnet får färg och blir krispigt snabbt, medan det mörka köttet runt de tunna benen hinner bli genomhett på kort tid. Det är den snabbaste ugnsvägen till krispig vinge utan fritös.

Lägg vingarna i ett lager på ett galler och vänd dem en gång. Håll koll på ytan mot slutet, särskilt om vingarna är glaserade. Mät i den tjockaste delen, borta från benet, och låt vingarna vila en kort stund före servering.

## Source recipes

### 1. Broiled Buffalo Chicken Wings — Genevieve Ko (developed for LG), Food Network (American)

**Inspired by**: Genevieve Ko (developed for LG), "Broiled Buffalo Chicken Wings", Food Network; https://www.foodnetwork.com/recipes/broiled-buffalo-chicken-wings-3416020 (fetched 2026-12-22; publish date 2014-07-10 in search metadata, no print date on the fetched page). Named recipe developer and named publication. Source strength: full ingredients, numbered steps, a printed broiler distance and time, no internal temperature.
**Tradition**: American Buffalo wings — split wings tossed with oil, salt and pepper, broiled on a rack over a water-lined foil sheet, then tossed in a hot pepper sauce, vinegar, maple syrup and butter glaze — **Culinary Group B** (American).
**Serves**: 24 drumettes and wingettes · **Prep**: 5 min · **Cook**: 20 min · **Total**: 25 min · **Rest**: not stated

**Ingredients**
- 12 chicken wings (3 ½ pounds), tips removed, split
- 1 teaspoon vegetable oil
- Kosher salt and freshly ground black pepper
- ½ cup hot pepper sauce
- ¼ cup apple cider vinegar
- 2 tablespoons maple syrup
- 2 tablespoons unsalted butter
- Celery sticks and blue cheese dip, for serving

**Method**
1. Position an oven rack 6 inches from the broiler. Line a rimmed 17- by 12-inch baking sheet with foil, pour ¼ cup water into the pan, and fit with a wire rack.
2. Toss the wings with the oil, 1 ½ teaspoons salt, and ½ teaspoon pepper in a large bowl. Arrange in a single layer on the rack. Prick the chicken skin with the tip of a knife. Broil until cooked through and browned, about 20 minutes, turning once.
3. While the chicken cooks, mix the hot pepper sauce, vinegar, maple syrup, and butter in a large, deep skillet. Bring to a boil, stirring, then simmer over medium-low heat until thickened slightly, about 3 minutes. Add the hot wings and turn until well-coated. Serve immediately with the celery sticks and blue cheese dip.

**What the source publishes about temperature**: oven rack 6 inches from the broiler; broil until cooked through and browned, about 20 minutes, turning once; no probe or internal temperature is printed. **Pull or core figure: none printed. Served or rested figure: none. Not numeric.** No flag is raised.

---

### 2. Broiled Chicken Wings — Fox Valley Foodie (American publication byline)

**Inspired by**: Fox Valley Foodie (publication byline; no author name shown on the page), "Broiled Chicken Wings", Fox Valley Foodie; https://www.foxvalleyfoodie.com/broiled-chicken-wings/ (published 2020-09-28; updated 2023-08-31; fetched 2026-12-22). Named publication. Source strength: full ingredients, numbered steps, a printed internal temperature.
**Tradition**: American home cooking — split wings broiled plain on a wire rack 6 inches under a high broiler, tossed in wing or BBQ sauce, then returned under the broiler to thicken the glaze — **Culinary Group B** (American).
**Serves**: 4 · **Prep**: 10 min · **Cook**: 12 min · **Total**: 22 min · **Rest**: not stated

**Ingredients**
- 2 pounds chicken wings (cut into flats and drumettes)
- 1 ½ cups wing or BBQ sauce

Equipment: rimmed baking sheet and wire rack.

**Method**
1. Set broiler to high heat.
2. Place chicken wings on a wire rack set over a rimmed baking pan.
3. Place wings 6" under the broiler and cook for 10 minutes, or until the internal temperature reaches 165 degrees.
4. Toss with your favorite sauce in a large bowl.
5. Place sauced wings back on the wire rack and return to the position under the broiler and cook for an additional 2 minutes, or until sauce thickens and wings threaten to burn.
6. Remove from the broiler, let cool briefly, and serve.

**What the source publishes about temperature**: broiler on high; wings 6 inches under the element; 10 minutes plain (or until the internal temperature reaches 165 °F / 74 °C), then 2 minutes sauced. The author adds that a vegetable-oil coating made no noticeable difference to crispness, but the hot oil cooked the wings a bit faster. **Pull or core figure: 165 °F / 74 °C — the cut's `safe` target. Served or rested figure: none printed. Not numeric.**

---

### 3. Crispy Broiled Chicken Wings — Lynn Polito, Lynn's Way of Life (American)

**Inspired by**: Lynn Polito, "Crispy Broiled Chicken Wings", Lynn's Way of Life; https://lynnswayoflife.com/crispy-broiled-chicken-wings (published 2023-12-15; updated 2026-07-01; fetched 2026-12-22). Named author. Source strength: full ingredients, numbered steps and a printed internal temperature.
**Tradition**: American home cooking — oiled and seasoned split wings broiled on a wire rack, flipped once, served plain or tossed in buffalo sauce — **Culinary Group B** (American).
**Serves**: 24 wings · **Prep**: 5 min · **Cook**: 18 min · **Total**: 23 min · **Rest**: not stated

**Ingredients**
- 3 lbs chicken wings, cut into wing pieces and drumettes
- 2 tablespoon olive oil
- ½ teaspoon salt
- 2 teaspoon garlic powder
- ½ teaspoon black pepper
- ½ teaspoon paprika

**Method**
1. Lower the rack in your oven to 6 inches from the broiler element. Preheat the broiler to high heat.
2. Line a rimmed baking sheet with aluminum foil or a silicone mat and top it with a wire rack.
3. In a large bowl, mix the oil and seasonings with the chicken wings.
4. Arrange the wings in a single layer on the wire rack.
5. Broil for 10 minutes and then flip the wings. Broil for another 8–10 minutes until crispy. Serve as is or toss wings in your favorite wing sauce.

**What the source publishes about temperature**: rack 6 inches from the broiler element; broiler on high; 10 minutes on the first side, then 8–10 minutes (the notes say 5–10 minutes on the second side, watching closely); the internal temperature of the wings should reach 165 °F / 74 °C. **Pull or core figure: 165 °F / 74 °C — the cut's `safe` target. Served or rested figure: none printed. Not numeric.**

---

### 4. Broiled Chicken Wings — Melissa Nicholson, Food Faith Fitness (American)

**Inspired by**: Melissa Nicholson, "Broiled Chicken Wings", Food Faith Fitness; https://www.foodfaithfitness.com/broiled-chicken-wings (published 2024-05-31; updated 2026-10-24; editorially reviewed by Amanda BC; fetched 2026-12-22). Named author and named publication. Source strength: full ingredients, numbered steps and a printed internal temperature.
**Tradition**: American home cooking — butter-coated split wings seasoned with salt, pepper, garlic powder and paprika, broiled on wire racks in the upper-middle position — **Culinary Group B** (American).
**Serves**: 10 · **Prep**: 5 min · **Cook**: 20 min · **Total**: 25 min · **Rest**: not stated

**Ingredients**
- 3 pounds chicken wings, split and tips removed
- 2 tablespoons unsalted butter, melted
- 2 teaspoons kosher salt
- ½ teaspoon ground black pepper
- 1 teaspoon garlic powder
- 1 teaspoon paprika or smoked paprika

**Method**
1. Set your broiler to high and let it preheat for 5 minutes. Move the oven rack to the upper-middle position.
2. Line two baking sheets with foil and place a wire rack on top of each one.
3. Pat the chicken wings dry with a paper towel. In a large bowl, mix the chicken wings with melted butter until evenly coated.
4. Arrange the wings on the wire racks in a single layer, ensuring they do not touch. Season the wings with kosher salt, black pepper, garlic powder, and paprika.
5. Broil for 15–20 minutes or until the wings reach an internal temperature of 165 °F. If you are not using a wire rack and the wings are sitting on top of foil, flip them halfway through their cook time.
6. Serve the broiled chicken wings hot with your choice of dipping sauce.

**What the source publishes about temperature**: broiler on high, preheated 5 minutes; oven rack in the upper-middle position; 15–20 minutes; internal temperature 165 °F / 74 °C. **Pull or core figure: 165 °F / 74 °C — the cut's `safe` target. Served or rested figure: none printed. Not numeric.** The page prints no broiler distance in inches and no resting time.

---

### 5. Sweet Soy Broiled Chicken Wings — Chef Ben Kelly, Chef's Notes (Canadian)

**Inspired by**: Chef Ben Kelly, "Sweet Soy Broiled Chicken Wings", Chef's Notes; https://chefsnotes.com/broiled-chicken-wings (published 2021-03-01; updated 2026-09-27; fetched 2026-12-22). Named author (Red Seal chef) and named publication. Source strength: full ingredients, numbered steps and a printed internal temperature.
**Tradition**: Canadian home cooking with an East and Southeast Asian flavour profile — split wings marinated in soy, honey, sriracha, rice vinegar, sesame oil and fish sauce, broiled on a broiler-pan rack and tossed in a soy-honey wing sauce — **Culinary Group B** (Canadian; declared dish-tradition call: the sweet-soy glaze is Asian-inspired, the source labels its cuisine Canadian).
**Serves**: 2 · **Prep**: 20 min (+ 1 h marinade) · **Cook**: 12 min · **Total**: 32 min · **Rest**: not stated

**Ingredients**

Wings:
- 2 teaspoons honey
- 2 tablespoons soy sauce
- 1 teaspoon sriracha
- 1 teaspoon rice vinegar
- 1 teaspoon sesame oil
- ¼ teaspoon fish sauce
- 2 pounds split chicken wings

Sauce:
- 2 tablespoon soy sauce
- 1 teaspoon sriracha
- 1 tablespoon honey
- 1 teaspoon rice vinegar
- 1 sliced green onion

**Method**
1. In a medium mixing bowl, combine the honey, soy sauce, sriracha, rice vinegar, sesame oil, and fish sauce. Mix well.
2. Add the chicken wings to the marinade, cover with plastic wrap and put them in the fridge for an hour (or up to a day).
3. Heat your broiler on high. Line a broiler pan with foil, put the rack in position and lightly oil it.
4. Put the wings on the oiled broiler rack and broil for 6 minutes.
5. Flip the wings and broil for another 6 minutes.
6. While the wings are in the oven, put the sauce ingredients in a small pot, put it on the stove on high and boil for 1 ½ minutes.
7. Take the wings out of the oven, put them in a medium mixing bowl, toss with the sauce and serve (garnished with sesame seeds or green onions).

**What the source publishes about temperature**: broiler on high; rack set slightly above the centre of the oven; 6 minutes per side; check the three biggest wings with a meat thermometer in the thickest part, not touching bone — the internal temperature should be a minimum of 165 °F / 74 °C; fork test as an alternative; add 1–2 minutes if not done. **Pull or core figure: 165 °F / 74 °C — the cut's `safe` target. Served or rested figure: none printed. Not numeric.** The page prints no distance in inches.

---

### 6. Buffalo Broiled Chicken Wings — Danielle Green, The Creative Bite (American)

**Inspired by**: Danielle Green, "Buffalo Broiled Chicken Wings", The Creative Bite; https://www.thecreativebite.com/buffalo-broiled-chicken-wings (published 2022-03-17; fetched 2026-12-22). Named author. Source strength: full ingredients, numbered steps and a printed internal temperature.
**Tradition**: American Buffalo wings — split wings tossed with a dry spice mix and half of a butter, buffalo sauce and brown sugar glaze, broiled on a rack 10 inches below a 550 °F broiler, then tossed in the warmed remaining sauce — **Culinary Group B** (American).
**Serves**: 12 wings · **Prep**: 10 min · **Cook**: 20 min · **Total**: 30 min · **Rest**: not stated

**Ingredients**

Chicken wings:
- 12 chicken wings
- 1 teaspoon garlic powder
- 1 teaspoon onion powder
- ½ teaspoon salt
- ¼ teaspoon black pepper

Buffalo sauce:
- ¼ cup butter
- ½ cup buffalo sauce
- 2 tablespoons brown sugar

**Method**
1. Place your oven rack 10 inches below the broiler element. Turn the broiler on high to 550 °F and preheat for 20 minutes.
2. In a small bowl, mix the garlic powder, onion powder, salt and pepper. Toss the wings in a large bowl with the spices.
3. In a separate microwave-safe bowl, melt the butter and stir in the brown sugar and buffalo sauce.
4. Pour half of the buffalo sauce over the wings and toss until well coated. Microwave the remaining half of the sauce for 90 seconds to thicken it slightly and set it aside.
5. Line a baking sheet with aluminum foil and top it with a cooling rack. Place the chicken wings on the cooling rack. Poke the skin of each chicken wing in a couple of places with the tip of a knife.
6. Broil the wings on high for 10 minutes.
7. Carefully turn the chicken wings over and broil an additional 10 minutes or until they reach an internal temperature of 160 °F.
8. Place the wings in a large clean bowl and toss with the remaining buffalo sauce. Serve with your favorite dipping sauce and enjoy.

**What the source publishes about temperature**: broiler on high at 550 °F, preheated 20 minutes; rack 10 inches below the element; 10 minutes per side; internal temperature 160 °F, with the page adding that the wings continue to cook a few degrees as they rest and that 165 °F is the food-safety guideline figure. **Pull or core figure: 160 °F / 71 °C — flagged 3 °C below the cut's 74 °C floor.** Served or rested figure: none printed (the page states a few degrees of carryover in words, no number). Not numeric.

---

### 7. Epic Oven Grilled Chicken Wings — Precious Nkeih, Precious Core (American blog; West African suya dish call)

**Inspired by**: Precious Nkeih, "Epic Oven Grilled Chicken Wings", Precious Core; https://www.preciouscore.com/epic-oven-grilled-chicken-wings (published 2018-07-21; updated 2023-10-20; fetched 2026-12-22). Named author. Source strength: full ingredients, numbered steps, no internal temperature.
**Tradition**: West African suya-spiced dry-rub party wings cooked under the oven broiler ("oven grilled") on a US-based African recipe blog — suya spice, salt, a bouillon cube and a little oil — **Culinary Group C** (declared dish-tradition call: Nigerian/West African suya spice on an African author's US blog).
**Serves**: 4 · **Prep**: 15 min · **Cook**: 30 min · **Total**: 45 min · **Rest**: not stated

**Ingredients**
- 3 pounds chicken wings (about 1 ½ kg), wing tips cut and discarded, wings split in the middle
- ¼ cup suya spice
- ¼ teaspoon salt
- 1 seasoning cube (Maggi) 4 g
- 1 teaspoon oil (olive oil)

**Method**
1. Cover a large baking tray with foil paper, pour the oil on top and rub it to coat every corner of the tray.
2. Wash the chicken wings thoroughly, then pat dry with paper towels.
3. Sprinkle the seasoning cube and salt over the wings. Toss well to combine.
4. Place the suya spice on a plate, then roll each chicken piece in the spice to coat completely.
5. Place each piece of chicken on the prepared tray in a single layer for even cooking; do not double one piece on top of another.
6. Set the oven to broil, place the chicken in and let it cook for 20 minutes. After that, flip to the other side and let it cook for another 10 minutes. Remove and serve warm.

**What the source publishes about temperature**: oven set to broil ("low broil", the author says in a comment reply), 20 minutes on the first side + 10 minutes on the second; no probe step and no internal temperature are printed. **Pull or core figure: none printed. Served or rested figure: none. Not numeric.** In the comments the author gives an oven-bake alternative at 400 °F / 200 °C.

---

### 8. グリルチキン (Grilled chicken) — tomoko, Recipes site Nadia (Japanese)

**Inspired by**: tomoko (Nadia Artist, recipe developer), "グリルチキン" (Grilled chicken), Recipes site Nadia (レシピサイトNadia); https://oceans-nadia.com/user/13062/recipe/160416 (posted and updated 2017-05-20; fetched 2026-12-22). Named author on a recipe site. Source strength: full ingredients, numbered steps, no internal temperature.
**Tradition**: Japanese home oven-grill cooking — chicken wing drumettes (*手羽元*) opened along the bone, marinated overnight in olive oil, grated garlic and thyme, cooked skin-side down then skin-side up under the oven's grill function — **Culinary Group A** (Japanese).
**Serves**: 3–4 · **Prep**: not timed (+ overnight marinade) · **Cook**: about 19 min (9 + 10) · **Rest**: not stated

**Ingredients**
- 8 chicken drumettes (鶏手羽元)
- Salt, to taste
- Coarse black pepper, to taste
- A: 1 tablespoon olive oil; 1/3 teaspoon grated garlic; 2–3 sprigs thyme (or rosemary)

**Method**
1. Open the drumettes along the bone (so they cook through more easily). Sprinkle both sides with salt and coarsely ground black pepper.
2. Put them in a bag with A (olive oil, grated garlic, thyme) and massage well. Keep in the refrigerator overnight.
3. Line a baking sheet with oven paper and place the drumettes skin-side down. Cook under the oven's grill function until lightly coloured (about 9 minutes). Take out, turn them skin-side up, and cook under the grill function again until coloured (about 10 minutes).

**What the source publishes about temperature**: oven grill function; about 9 minutes skin-side down, then about 10 minutes skin-side up; no probe step and no internal temperature. The tips say cooking times vary by oven and to watch the colour; the author uses a Miele oven. **Pull or core figure: none printed. Served or rested figure: none. Not numeric.**

---

## Temperature evidence — the consensus gate is not met

| # | Record | Group | Pull or core figure | Served or rested figure | Numeric source |
|---|--------|-------|---------------------|-------------------------|----------------|
| 1 | Food Network / Genevieve Ko | B | none printed; cooked through and browned, about 20 min, turning once | none | no |
| 2 | Fox Valley Foodie | B | 165 °F / 74 °C | none printed | no |
| 3 | Lynn's Way of Life / Lynn Polito | B | 165 °F / 74 °C | none printed | no |
| 4 | Food Faith Fitness / Melissa Nicholson | B | 165 °F / 74 °C | none printed | no |
| 5 | Chef's Notes / Chef Ben Kelly | B | 165 °F / 74 °C minimum | none printed | no |
| 6 | The Creative Bite / Danielle Green | B | 160 °F / 71 °C — flagged 3 °C below the 74 °C floor | none printed (a few degrees of carryover stated in words) | no |
| 7 | Precious Core / Precious Nkeih | C | none printed; low broil, 20 + 10 min | none | no |
| 8 | Recipes site Nadia / tomoko | A | none printed; oven grill function, about 9 + 10 min | none | no |

**Numeric sources: 0. Pull or core figures: 5 (records 2–6). Bath figures: 0. Records with no figure: 3 (records 1, 7, 8)** (0 + 5 + 0 + 3 = 8). No record prints a pull figure together with a separate served or rested temperature, so no record is numeric and the 3-source gate of `RECIPE_ANALYSIS_TOR.md` is not met. The leaf keeps `## Temperature evidence — the consensus gate is not met` and opens no `## Temperature consensus`.

**What the figures say.** Four records give 165 °F / 74 °C (records 2–5): that is the cut's `safe` target and the floor of `dark_meat_optimal` (74–82 °C, target 77 °C / 170 °F). One record gives 160 °F / 71 °C (record 6) and is flagged 3 °C below the 74 °C floor; the page calls 165 °F the food-safety guideline and relies on carryover while the wings rest, a position no other record here takes. No record prints a figure above 82 °C. Three records print no internal temperature (records 1, 7, 8) and give only time and visual cues. No page prints a rested temperature; the times are short: 20 minutes with one turn (record 1), 10 + 2 minutes (record 2), 10 + 8–10 minutes (record 3), 15–20 minutes (record 4), 6 + 6 minutes (record 5), 10 + 10 minutes (record 6), 20 + 10 minutes (record 7) and about 9 + 10 minutes (record 8). The figures are not averaged.

## What makes this method special

Broiling is the oven's direct top heat: radiation browns and crisps the skin from above, with no oil bath and no fan. For a chicken wing that means a very short cook — 12 to 30 minutes for most of these cards — with the skin exposed on a rack so the fat drips away and the surface dries. Every record here turns the wings at least once (records 1–8); record 1 turns them once at about 20 minutes, records 5 and 6 at the halfway point (6 + 6 and 10 + 10 minutes), record 7 after 20 minutes, and record 8 flips skin-side up after 9 minutes.

The cards differ in how they treat sauce. Records 1, 2 and 6 broil the wings first and toss them in sauce at the end; record 2 then sends the sauced wings back under the broiler for 2 minutes to thicken the glaze. Records 3, 4, 5 and 7 cook the wings bare or with a rub; record 5's marinade is applied before cooking and its sauce is made on the hob while the wings broil. Distance from the element ranges from "upper-middle position" (record 4, no inches given) through 6 inches (records 1, 2, 3) to 10 inches (record 6, with a 20-minute preheat at 550 °F so the element is fully hot).

The temperature picture is narrow but not unanimous: four cards give 165 °F / 74 °C, one card pulls at 160 °F / 71 °C and argues carryover, and three print no figure. No record is numeric, so the leaf cannot open a consensus and keeps the gate heading. Group D is absent (no oven-broil wing card from a Nordic, Slavic or other Group D source was found) and that is stated in the search log.

## Summary

Eight oven-broiled chicken wing records: six American and Canadian cards (Food Network, Fox Valley Foodie, Lynn's Way of Life, Food Faith Fitness, Chef's Notes, The Creative Bite — Group B), one West African suya-spiced card on a US blog (Precious Core — Group C) and one Japanese oven-grill card (Recipes site Nadia / tomoko — Group A). Five records print a meat figure: 165 °F / 74 °C in four (records 2–5) and 160 °F / 71 °C in one (record 6, flagged 3 °C below the floor); three records print none. Zero records are numeric, the consensus gate is not met, and the leaf keeps `## Temperature evidence — the consensus gate is not met`. Groups A ×1, B ×6, C ×1, D ×0; `culinary_groups: [A, B, C]`. Group D is absent and stated in the search log.

## Verified language names

- Japanese: *手羽元* (chicken wing drumettes — record 8 ingredient, 鶏手羽元), *グリルチキン* (grilled chicken — record 8 title), *グリル機能* (grill function — record 8 step 3).
- English: *chicken wings*, *split chicken wings*, *party wings*, *flats and drumettes* (records 1–7).
- Swedish: *kycklingvingar* (the cut's `name_sv` is `Kycklingvinge`); no Swedish oven-broil wing card was counted (see search log).
- Danish: *kyllingevinger* (the cut's `name_da` is `Kyllingevinge`); no Danish oven-broil wing card was counted.
- No printed Turkish, Russian, Chinese, Korean or Polish name for the cut appears in this leaf.

## Collection status and search log

- **New 2026-12-22** in the current format for the `chicken_wing` pass; no HEAD leaf existed. All eight records were fetched and read on 2026-12-22.
- **Records:** 8 on 8 distinct, tree-unique URLs (tree-wide grep, 2026-12-22). **Groups:** B ×6 (records 1–6), C ×1 (record 7), A ×1 (record 8). `culinary_groups: [A, B, C]`. Group D is absent and stated below.
- **Numeric sources:** 0; **pull or core figures:** 5 (records 2–6); **bath figures:** 0; **records with no figure:** 3 (records 1, 7, 8).
- **The 4-record floor is met** (8 records).
- **Search languages and terms (2026-12-22):** English (*broiled chicken wings recipe oven broiler*, *broiled buffalo chicken wings recipe broiler 165*, *broiled chicken wings recipe NYT / Serious Eats / Food Network*, *jerk chicken wings oven broiler recipe internal temperature*, *broiled chicken wings recipe Nigerian oven grill*); Swedish (*ugnsgrillade kycklingvingar recept grillfunktion*, *kycklingvingar i ugn med grillfunktion recept*, *grillfunktion kycklingvingar ugn recept innertemperatur*); Norwegian and Danish (*kyllingvinger grillfunksjon ovn oppskrift*, *kyllingevinger grillfunktion opskrift*); Russian (*куриные крылышки в духовке режим гриль рецепт*, *куриные крылышки под грилем в духовке рецепт*, *цыплячьи крылышки гриль духовка рецепт с температурой*); Japanese (*手羽先 オーブン グリル レシピ 温度*); Turkish (*tavuk kanat fırın ızgara tarif*); Polish (*skrzydełka z kurczaka pod grillem w piekarniku przepis*).
- **Negative searches / unsearched gaps:** no Swedish, Norwegian or Danish whole-cook oven-broil wing card was found; Swedish *ugnsgrillade kycklingvingar* cards (Tasteline, Kokaihop, Vinochmatguiden, Elsas Kantin, Poppamies) are oven roasts at 150–225 °C with a short grill-finish or an optional grill function, logged below as `oven_roast` boundaries. No Russian oven-broiler wing card was found: Russian hits were air-fryer (аэрогриль) and electric contact-grill (электрогриль) recipes, not oven broilers. No Turkish, Chinese or Korean oven-broiler wing card was read. No Group D card was found, so Group D is absent. Several of the Japanese hits were gas-hob fish-grill (両面焼きグリル / 魚焼きグリル) or toaster-grill recipes, not oven broilers.
- **Examined and not used:**
  - Ina Garten, "Ina's Buffalo Chicken Wings", Food Network (https://www.foodnetwork.com/recipes/ina-garten/buffalo-chicken-wings-recipe-1914068) — broiled 3 inches below the heat 8 + 4 minutes, full quantities and steps; seen in search results only and not read this pass, kept as a lead.
  - Kitchen Divas, "How to Broil Chicken Wings" (https://kitchendivas.com/how-to-broil-chicken-wings) — 10 + 10 minutes, 160 °F printed; seen in search results only, not read this pass; the site hosts other cuts' cards; kept as a lead.
  - Savory Nature, "Buffalo Chicken Wings" (https://savorynature.com/2015/01/29/buffalo-chicken-wings) — broiled 6 inches from the heat, 7–10 + 3–6 minutes, at least 165 °F; seen in search results only, not read this pass; lead.
  - Simply Low Cal, "Broiled Chicken Wings" (https://www.simplylowcal.com/broiled-chicken-wings) — 10 + 10 minutes on high broil; seen in search results only, not read this pass; lead.
  - Tasteline, Najla Gergi, "Jawaneh (Ugnsgrillade kycklingvingar)" (https://www.tasteline.com/recept/jawaneh-kycklingvingar) — 150 °C 35 minutes, then 225 °C; an oven roast, not a whole-cook broil (`oven_roast` boundary).
  - Kokaihop, Cat01, "Ugnsstekta kycklingvingar!" (https://www.kokaihop.se/recept/ugnsstekta-kycklingvingar) — 150 °C 35–40 minutes, then 225 °C with grill effect 20 minutes; an oven roast with a grill finish (`oven_roast` boundary).
  - Vinochmatguiden, Per Morberg, "Chili chicken wings" (https://www.vinochmatguiden.se/recept/per-morberg/chili-chicken-wings) — 225 °C 20–25 minutes, optional grill function at the end; `oven_roast` boundary.
  - Elsas Kantin, "Grillade kycklingvingar" (https://elsaskantin.se/blog/recept-grillade-kycklingvingar.html) — outdoor grill article with an oven-roast variant (180 °C 45 minutes, then 220 °C 5–10 minutes); not a whole-cook broil.
  - Poppamies, "Grillning av kycklingvingar" (https://poppamies.fi/sv/recept/grillning-av-kycklingvingar) — outdoor-grill guide that also gives oven instructions (225 °C 20–30 + 10 minutes) and recommends the oven grill function; a guide, not a measured broil recipe with an endpoint.
  - Tokyo Gas, "エスニック風 手羽先のグリル" (https://uchi.tokyo-gas.co.jp/recipes/topics/4742) — gas-hob fish grill (両面焼きグリル), 8 minutes + 5 minutes residual heat; not an oven broiler.
  - Cookpad Japan, 杏衣◇の節約レシピ, "グリルで簡単！手羽先の塩焼き" (https://cookpad.com/jp/recipes/18241678) — fish grill (魚焼きグリル), about 5 + 5 minutes; not an oven broiler.
  - Cookpad Japan, アンジェ公式キッチン, "オーブントースターで、手羽先の塩焼き" (https://cookpad.com/jp/recipes/20210932) — tabletop toaster grill (両面グリル 10–15 minutes); not an oven broiler.
  - Delish Kitchen, "オーブンで簡単♪ 手羽先のタンドリー風グリル" (http://delishkitchen.tv/recipes/237752284597977473) — oven bake at 220 °C for about 20 minutes, not a broil (`oven_roast` boundary); Kokoro Kitchen, "手羽先といろいろ野菜のオーブングリル焼き" (https://kokorokitchen.jp/archives/recipe/1784) — oven bake at 220 °C then 200 °C; SBS Food, Adam Liaw, "Jerk chicken wings" (https://www.sbs.com.au/food/the-cook-up-with-adam-liaw/recipe/jerk-chicken-wings/gbukvtuck) and Plot Twist Recipes, "Jamaican Jerk Chicken Wings" (https://plottwistrecipes.co/jamaican-jerk-chicken-wings) — baked, then grilled/broiled for a finish (`oven_roast` boundary); This Bago Girl and Caribbean jerk cards — baked.
  - Food52, "Nigerian-style chicken wings" (https://food52.com/recipes/6786-nigerian-style-chicken-wings) — seen in search results only, not read this pass; lead.
- **Boundary notes:** records 1–8 use the oven broiler or the oven's grill function as the whole cook; no bake-then-broil card is counted. Record 8 is a Japanese *grill function* card (Miele oven named by the author) and counts wing drumettes (*手羽元*) as part of the chicken wing cut. Record 1 is a Food Network recipe developed for LG's oven broiler; record 7 gives an oven-bake alternative in a comment reply; record 6 preheats the broiler at 550 °F for 20 minutes.
- **Limits and uncertainty notes:** record 1's print date (2014-07-10) comes from search metadata, the fetched page prints none; record 2's byline is the site name, no human author is shown; record 3's step text says "bake" while the title, FAQ and notes say broil — the steps are the oven's high broiler element; record 4 prints no broiler distance in inches; record 5 is a Canadian chef's Asian-flavoured card, declared Group B; record 6 pulls at 160 °F / 71 °C and is flagged; record 7 prints no internal temperature and its suya spice is a Nigerian/West African dish call on an African author's US blog, counted Group C; record 8 is a Japanese home card with drumettes only, no metric temperature and a grill function that differs by oven make. All eight print quantities and numbered steps.
- **Cross-cut overlaps:** none. Every record URL was checked tree-wide on 2026-12-22 and stands in no other leaf or cut.

> ✅ **CONFORMS TO TOR** — Verified 2026-12-22. Eight saved source recipes on eight distinct, tree-unique URLs with full ingredients, numbered steps and honest temperature markers; Groups B ×6, C ×1, A ×1; 0 numeric, 5 single pull or core figures, 0 bath figures and 3 records with no figure; `## Temperature evidence — the consensus gate is not met`; no `## Temperature consensus`; headings = Inspired by = Tradition = evidence rows = 8.
