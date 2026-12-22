<!-- KCE:CUT_METHOD
type: cut_method
slug: whole_chicken
method: smoker
name: Whole Chicken × Smoker
category: poultry
meat: chicken
cut_type: Whole
rest_time_min: 10
rest_time_max: 20
carryover_temp_c: 5
culinary_groups: [A, B, C, D]
-->
# Whole Chicken × Smoker — Recipe Temperature Research

> ✅ **STATUS: CONFORMS TO RECIPE_COLLECTION_TOR.md** — revalidated 2026-12-22

## Cut profile

Smoking a whole chicken is an indirect, low-temperature cook in wood smoke: the bird sits in a smoker or a covered grill away from the fire, and hot smoke circulates round it for one to five hours. The smoke colours the skin and flavours the meat, while the low chamber temperature gives the lean breast time to come up gently and the thigh time to render and tenderise. The challenge is the same as in every whole-bird method — the breast is safe and juicy at 74 °C / 165 °F, while the thigh wants about 79 °C / 175 °F — and a long smoke widens that gap unless the cook pulls on the breast figure, spatchcocks the bird, or rests it so the carryover closes the difference.

**Boundary.** This leaf counts whole chickens on the bone cooked primarily in wood smoke: electric, pellet, offset and cabinet smokers, a charcoal kettle used as a smoker with wood chunks or chips, and the covered-pot and wok smoke methods (stovetop pot smoke, Chinese tea-smoking after steaming). Whole, trussed, spatchcocked, butterflied, beer-can and tea-smoked birds all count; single pieces (breast, thigh, leg, wing) belong to the sibling chicken cuts, and minced chicken belongs to `ground_chicken` / `chicken_burger`. Direct charcoal grilling without a smoke stage is `charcoal_grill`, not this leaf; a foil-covered oven bake with a little smoke is `oven_bake`; a rotisserie over coals with wood smoke is `whole_roast` only when the spit is the cook. Two-stage tea-smoked chickens (steam, then wok smoke) are counted here on their named smoking stage.

**What this leaf holds.** Twelve records on twelve distinct URLs from all four culinary groups: Group A ×3 (two Chinese-language tea-smoked cards and one Chinese tea-smoked recipe on a US publication), Group B ×5 (American smoker cards: one kettle charcoal smoker, one pellet-grill recipe, one electric smoker and two general smoker cards), Group C ×2 (one South African stovetop pot-smoke recipe and one South African braai-smoke card) and Group D ×2 (two Swedish-language smoker cards). All twelve were fetched and read on 2026-12-22. This replaces the HEAD stub, which had 0 records and placeholder prose.

**The cut's band and numeric convention.** The cut has two bands, unchanged from HEAD: `safe` (**74–77 °C, target 74 °C / 165 °F**) and `thigh_optimal` (**77–85 °C, target 79 °C / 175 °F**, recommended for the thigh). A printed figure below 74 °C is flagged below the safety floor, and a figure above 85 °C is flagged above the thigh_optimal top. A *numeric source* prints a pull (or core) figure **and** a separate served or rested figure; a single pull or core figure is counted as pull/core; a water bath is not used by this method; a record with neither is counted as no figure. **Numeric sources: 1** (record 2: 160 °F pull, then 165 °F after a 15-minute rest); **single pull or core figures: 6** (records 1, 3, 4, 5, 11, 12); **records with no figure: 5** (records 6–10) — 1 + 6 + 0 + 5 = 12. One numeric source is below the 3-source gate, so this leaf keeps `## Temperature evidence — the consensus gate is not met` and opens no `## Temperature consensus`. The figures are not averaged. Two records print a figure below the 74 °C floor: record 2 (160 °F / 71 °C pull) and record 12 (72 °C), each flagged.

**Overlaps.** No URL in this leaf is counted in any other leaf or cut in `www/recipes/` (tree-wide grep, 2026-12-22), and there is no duplicate URL inside this leaf. At cut assembly one duplicate was removed: record 3 of the first draft, Salt Pepper Skillet's `/smoked-chicken` (`https://saltpepperskillet.com/smoked-chicken`), is counted in the sibling chicken leaves `chicken_breast-smoker.md`, `chicken_thigh_bone_in-smoker.md` and `chicken_wing-smoker.md`, so it is not counted here (see Collection status and search log). Same-site pages with shorter slugs (for example Salt Pepper Skillet's `/smoked-chicken-thighs`, `/smoked-chicken-wings` and `/smoked-chicken-breast`, counted in the sibling chicken leaves) are different URLs and are not counted here either.

**Probe placement**: insert the probe into the thickest part of the thigh, away from the bone, and in the thickest part of the breast, away from the bone. Read the breast against the 74 °C floor and the thigh against the 79 °C target; a poultry figure above 85 °C is flagged. A clear-juice skewer test in the breast or thigh, and a set skin colour, are cues, not measurements.

## Styckesprofil

Rökning är en långsam, indirekt värmekälla där fågeln ligger i rök från glödande ved eller pellets och värms av luften runt omkring. Bröstet och låret vill olika mycket: bröstet är klart vid 74 °C medan låret mår bättre av att gå mot 79 °C, och därför sitter sonden i låret eller i både bröst och lår. En brine eller torr saltlake hjälper det magra bröstet att hålla kvar vätska under den långa tiden, och spatchcockning eller en fågel som ligger platt gör att bröst och lår närmar sig varandra i tid.

Håll röktemperaturen jämn och låg, oftast mellan 100 och 120 °C, och lita på termometern i stället för på klockan; temperaturen fortsätter att stiga en stund efter att fågeln tas ut, så vila den tio till tjugo minuter. Skinnet blir mjukt av den fuktiga röken — höj värmen mot slutet om du vill ha krispigt skinn. Den kinesiska varianten ångkokar fågeln först och röker den sedan snabbt i en wok med te, ris och socker, medan den sydafrikanska grytan röks i en gjutjärnsgryta på spisen.

## Source recipes

### 1. Smoked Whole Chicken — Joe Carroll and Nick Fauchald, Epicurious (American)
**Inspired by**: Joe Carroll and Nick Fauchald, "Smoked Whole Chicken", Epicurious (adapted from *Feeding the Fire*, Artisan Books, 2015); https://www.epicurious.com/recipes/food/views/slow-smoked-chicken (page dated 2025-06-17, first published May 2015; fetched and read 2026-12-22). Named authors; the page states it was adapted for style from their book. Source strength: full recipe with quantities, numbered steps and printed internal temperatures.
**Tradition**: Southern American barbecue — a coffee-espresso dry rub (or wet brine from the same rub), smoked over hardwood charcoal and wood chunks on a kettle grill with the chicken over a drip pan — **Culinary Group B** (American). Cut name: whole chicken (3½–4 lb).
**Serves**: 4 · **Prep**: dry rub 10 min, or wet brine 4–8 h + 6 h air-dry · **Cook**: 3–5 h · **Rest**: 10 min
**Temperature guidance**:
- Smoker between 200 °F and 225 °F, 3–5 h
- Instant-read thermometer inserted into both the centre of a thigh and the thickest part of the breast registers 165 °F
- Rest 10 min; optional 450 °F oven or hot/cool grill finish 5–10 min for crisp skin

**Ingredients**
- *Dry rub:* ¾ cup (150 g, packed) dark brown sugar; ½ cup Diamond Crystal or ¼ cup plus 1½ tsp Morton (72 g) kosher salt; ½ cup ground espresso beans; 2 Tbsp freshly ground black pepper; 2 Tbsp garlic powder; 1 Tbsp ground cinnamon; 1 Tbsp ground cumin; 1 Tbsp cayenne pepper (makes about 2½ cups)
- 1 whole chicken, 3½–4 lb, giblets removed
- *Wet brine option:* 1 cup dry rub; 8 cups water; 8 cups cold water

**Method**
1. Combine all dry rub ingredients in a resealable container, cover tightly and shake well. (Do ahead: the rub keeps covered in a cool, dry place up to 2 months.)
2. Dry-rub option: coat the chicken all over with ½ cup dry rub (you may not need it all). Wet-brine option: boil 1 cup rub with 8 cups water until the sugar and salt dissolve, add 8 cups cold water, cool, add the chicken and refrigerate 4–8 h; pat dry, set breast up on a rack over a baking sheet and refrigerate 6 h more uncovered.
3. Light a chimney of hardwood charcoal until the coals glow red and are coated in ash, about 15 min; dump them on one side of the kettle, leaving the other half free, and put a disposable aluminium tray on the other side as a drip pan.
4. Place a few hardwood chunks or a foil packet of wood chips over the coals; add the top grate and arrange the chicken over the drip pan. Cover, with the lid vents over the chicken; open both vents about halfway.
5. Smoke 3–5 h, holding the smoker at 200–225 °F and replenishing wood as needed, until an instant-read thermometer in the centre of the thigh and the thickest part of the breast both read 165 °F.
6. Transfer to a cutting board and rest 10 min. Quarter or shred, or crisp the skin briefly in a 450 °F oven or over the cool side of a hot grill for 5–10 min.

**Probe / doneness cue**: instant-read thermometer in both thigh centre and breast thickest part, both at 165 °F; rest 10 min; the skin finish is optional.
**Source strength**: named authors, full quantities, numbered steps and printed internal temperatures at two locations; an adaptation of a published cookbook recipe.

---

### 2. Whole Smoked Chicken — Traeger Kitchen, Traeger Grills (American)
**Inspired by**: Traeger Kitchen, "Smoked Chicken" / "Traeger Whole Smoked Chicken", Traeger Grills; https://www.traeger.com/learn/how-to-smoke-whole-chicken (published 2020-06-11; fetched and read 2026-12-22). Named publication (Traeger Kitchen) and a named pitmaster authority (Matt Pittman, quoted on brine). Source strength: full recipe card with quantities, numbered steps and a pull figure with a rested figure.
**Tradition**: American pellet-grill barbecue — brined whole chicken rubbed with chicken rub and stuffed with lemon, onion, garlic and thyme, mesquite-smoked on a pellet grill — **Culinary Group B** (American). Cut name: whole chicken, 3–3½ lb.
**Serves**: 6 · **Prep**: 10 min · **Cook**: 3 h (card); brine overnight · **Rest**: 15 min
**Temperature guidance**:
- Set the pellet grill to 225 °F (the article gives 180–225 °F for smoke flavour and 3–4 h)
- Smoke until the internal temperature reaches 160 °F, 2½–3 h
- Rest 15 min; the internal temperature rises to 165 °F while the chicken rests

**Ingredients**
- *Brine:* 1 gallon water; ½ cup kosher salt; 1 cup brown sugar; 1 whole (3–3½ lb) chicken
- *Seasoning:* 1 tsp minced garlic; Traeger Chicken Rub to taste; 1 lemon, halved; 1 medium yellow onion, quartered; 3 whole garlic cloves; 5 sprigs fresh thyme
- Pellets: Mesquite (card)

**Method**
1. Make the brine: combine the salt, sugar and water, stirring to dissolve; submerge the chicken, weighing it down if needed, and refrigerate overnight.
2. Set the pellet grill to 225 °F and preheat with the lid closed for 15 min; use Super Smoke if available.
3. Remove the chicken from the brine, rinse well, pat dry; rub outside with minced garlic and chicken rub; stuff the cavity with lemon, onion, garlic cloves and thyme; tie the legs together.
4. Insert the meat thermometer into the thickest part of the breast; place the chicken directly on the grates, close the lid and smoke until the internal temperature reaches 160 °F, 2½–3 h.
5. Remove and rest 15 min before carving; the internal temperature rises to 165 °F during the rest.

**Probe / doneness cue**: meat thermometer in the thickest part of the breast; pull at 160 °F, rest 15 min to 165 °F.
**Source strength**: full recipe card, named publication and pitmaster quotes, quantities, numbered steps, pull figure and rested figure.

---

### 3. Smoked Whole Chicken — Aubrey, Aubrey's Kitchen (American)
**Inspired by**: Aubrey, "Smoked Whole Chicken", Aubrey's Kitchen; https://aubreyskitchen.com/smoked-whole-chicken (published 2022-11-15, modified 2023-02-13; fetched and read 2026-12-22). Named author (first name) with an author page. Source strength: full recipe card with quantities, numbered steps and two printed internal temperatures.
**Tradition**: American pellet/electric-smoker barbecue — optional dry brine, sweet-smoky rub, breast up at 225 °F — **Culinary Group B** (American). Cut name: whole chicken.
**Serves**: 4 · **Prep**: 5 min · **Cook**: 3 h (2.5–4 h in the method) · **Rest**: 15–20 min
**Temperature guidance**:
- Preheat the smoker to 225 °F; smoke 2.5–4 h
- Thickest part of the chicken breast reaches 165 °F; thickest part of the thigh should be 175 °F, away from the bone
- Optional: raise the smoker to 375 °F for the last 20–30 min for crisp skin

**Ingredients**
- 1 whole chicken
- 4 Tbsp olive oil
- *Optional dry brine:* 2 Tbsp kosher salt
- *Rub:* 2 Tbsp smoked or sweet paprika; 2 Tbsp onion powder; 2 Tbsp brown sugar; 1 Tbsp garlic powder; 1 Tbsp Italian seasoning; 2 tsp kosher salt; 1 tsp cumin; 1 tsp black pepper; ½ tsp cayenne pepper

**Method**
1. Defrost if frozen; remove the giblets; pat dry; tie the legs together with butcher twine.
2. *Optional dry brine:* rub kosher salt over the chicken and leave uncovered in the fridge at least 2 h or overnight.
3. Mix the rub ingredients in a small bowl.
4. Preheat the smoker to 225 °F. Rub the chicken with olive oil and sprinkle the rub all over, tucking the wing tips.
5. Place breast-side up in the smoker; hold 225 °F and smoke 2.5–4 h until the thickest part of the breast reaches 165 °F and the thigh 175 °F.
6. Optional: raise to 375 °F for the last 20–30 min for crisp skin or to set barbecue sauce; rest 15–20 min before carving.

**Probe / doneness cue**: thickest part of the breast 165 °F and thickest part of the thigh 175 °F, away from the bone; rest 15–20 min.
**Source strength**: named author, full quantities, numbered steps and two printed internal temperatures. The page's FAQ misstates the FDA recommendation as 145 °F (63 °C); that statement is wrong and is not used (see Uncertainty notes).

---

### 4. How To Smoke A Whole Chicken — Jeremy Pike, Angry BBQ (American)
**Inspired by**: Jeremy Pike, "How To Smoke A Whole Chicken", Angry BBQ; https://www.angrybbq.com/how-to-smoke-a-whole-chicken (published 2022-10-08, updated 2026-10-21; fetched and read 2026-12-22). Named author (backyard BBQ writer). Source strength: full recipe card with quantities, numbered steps and a printed internal temperature.
**Tradition**: American backyard barbecue — oil and rub on a whole or spatchcocked bird in a pellet or offset smoker — **Culinary Group B** (American). Cut name: whole chicken, 3–5 lb.
**Serves**: 4 · **Prep**: 45 min · **Cook**: 2 h 30 min · **Rest**: 15 min
**Temperature guidance**:
- Preheat the smoker to 225 °F (a pellet smoker was used; any smoker works)
- Smoke until the chicken reaches 165 °F; monitor both breast and thigh
- Rest 10–15 min; optional crisp-skin burst at about 400 °F when within 10–15 degrees of the finish

**Ingredients**
- 1 whole chicken, 3–5 lb
- 2 Tbsp olive oil (enough to coat lightly)
- 2 Tbsp preferred chicken rub
- Equipment: smoker, instant-read thermometer, kitchen shears

**Method**
1. Preheat the smoker to 225 °F.
2. Optional: spatchcock the chicken — cut out the backbone with kitchen shears and press the breastbone flat; spread the legs and tuck the wings under.
3. Coat the chicken with oil and season both sides with the rub.
4. Place on the smoker, insert temperature probes, and smoke until the chicken reaches 165 °F.
5. Remove and rest 10–15 min before serving. For crisper skin, raise the smoker to about 400 °F near the end of the cook.

**Probe / doneness cue**: probes in the breast and thigh; smoke to 165 °F; rest 10–15 min.
**Source strength**: named author, quantities, numbered steps and a printed internal temperature.

---

### 5. How to Smoke a Whole Chicken in an Electric Smoker — Ben Isham-Smith, TheOnlineGrill.com (American)
**Inspired by**: Ben Isham-Smith, "How to Smoke a Whole Chicken in an Electric Smoker", TheOnlineGrill.com; https://theonlinegrill.com/whole-chicken-electric-smoker/ (published 2021-02-15; fetched and read 2026-12-22). Named author with an author page. Source strength: full recipe with quantities, numbered steps and a printed internal temperature.
**Tradition**: American electric-smoker barbecue — brine, herb BBQ rub, applewood chips, low and slow — **Culinary Group B** (American). Cut name: whole chicken.
**Serves**: 4 · **Prep**: 30 min · **Cook**: 4 h · **Rest**: 15 min (article)
**Temperature guidance**:
- Electric smoker at 225 °F (107 °C), about 45 min per lb, 2–4 h
- Smoke until the internal temperature reaches 165 °F (the page prints "165°F (75°C)"; 165 °F is 74 °C — logged)
- Rest about 15 min before carving

**Ingredients**
- 1 whole chicken, washed
- 3 Tbsp olive oil
- *BBQ dry rub:* 1 Tbsp thyme; 2 Tbsp chili powder; 2 Tbsp cayenne pepper; 1 Tbsp garlic powder; 1 Tbsp onion powder; 1 Tbsp kosher salt; 2 Tbsp ground black pepper
- Smoking wood chips: apple, peach or cherry

**Method**
1. Coat the chicken thinly with olive oil; mix the rub and apply it all over, including inside the cavity.
2. Loosen the breast skin and rub some seasoning directly on the meat.
3. Heat the electric smoker to 225 °F (107 °C) and load the wood chips in the tray.
4. Place the chicken in the smoker and smoke for 4 h, or until the internal temperature reaches 165 °F, checking about once an hour.

**Probe / doneness cue**: internal temperature 165 °F; check hourly; rest about 15 min.
**Source strength**: named author, quantities, numbered steps and a printed internal temperature (with a °C conversion slip logged).

---

### 6. Jasmine Tea-Smoked Chicken — Asia Society, from Charmaine Solomon's *Encyclopedia of Asian Food* (Chinese preparation; US publication)
**Inspired by**: Asia Society, "Jasmine Tea-Smoked Chicken"; https://asiasociety.org/blog/asia/jasmine-tea-smoked-chicken (published 2008-08-25; recipe excerpted from *Encyclopedia of Asian Food* by Charmaine Solomon, Periplus Editions, 1998; fetched and read 2026-12-22). Named publication and named cookbook author. Source strength: full recipe with quantities and numbered directions; no internal temperature printed (skewer cue).
**Tradition**: Chinese tea-smoked chicken — marinated whole bird, steamed, then wok-smoked over jasmine tea, raw rice, brown sugar and star anise — **Culinary Group A** (declared Chinese dish-tradition call; Asia Society is a US publication). Cut name: roasting chicken, 1.5 kg / 3 lb.
**Serves**: 6 · **Prep**: 30 min marinate + setup · **Cook**: steam 15–20 min + smoke 15 min · **Rest**: 15 min covered
**Temperature guidance**:
- No internal temperature is printed
- Skewer cue: a fine skewer inserted into the thigh enters easily and the juice that runs out is clear, not pink

**Ingredients**
- 1 × 1.5 kg / 3 lb roasting chicken
- 1 Tbsp Chinese rose wine; 1 Tbsp light soy sauce; 1 tsp salt; 1 tsp sugar
- 4 slices ginger; 1 spring onion
- Smoking mixture: 6 Tbsp jasmine tea leaves; 100 g / 3½ oz / ½ cup raw rice; 3 Tbsp brown sugar; 1 whole star anise (or 8 sections)

**Method**
1. Remove the fat from inside the cavity and rinse the chicken; dry well inside and out. Combine the wine, soy sauce, salt and sugar and rub inside the cavity and over the chicken. Put the ginger and spring onion in the cavity; cover and marinate 30 min.
2. Bring about 5 cm / 2 in water in a large lidded pan to the boil; place the chicken on a heatproof plate on a trivet over the water, cover and steam 15–20 min.
3. Remove the chicken; pour away the water; line the base and sides of the pan with heavy-duty foil. Crush and combine the tea, rice, brown sugar and star anise, sprinkle evenly over the foil, return the trivet and set the chicken on it (without the dish).
4. Cover tightly and place over medium heat; when smoke escapes from under the lid, turn the heat very low and smoke 15 min, until the thigh skewer cue is met. Remove from the heat and let stand covered 15 min before carving.

**Probe / doneness cue**: fine skewer into the thigh — enters easily, juices clear and not pink; stand covered 15 min.
**Source strength**: full recipe with quantities and directions from a named cookbook author via a named publication; no printed internal temperature.

---

### 7. 【梁厨美食】在家烟熏、烘烤茶香鸡 — 梁志生 (Liang Zhisheng), 大纪元 (Epoch Times) (Chinese)
**Inspired by**: 梁志生 (Liang Zhisheng), "【梁厨美食】在家烟熏、烘烤茶香鸡～齿颊留香", 大纪元 (Epoch Times); https://www.epochtimes.com/gb/20/4/10/n12019198.htm (published 2020-04-10, updated 2025-10-22; fetched and read 2026-12-22). Named author (chef with 40+ years' experience) and named publication. Source strength: full recipe with quantities and numbered steps for a flat-spatchcocked tea-smoked chicken; no internal temperature printed.
**Tradition**: Chinese tea-smoked chicken — the chicken is opened flat, marinated in oolong tea with soy and spices, steamed 20 min, then wok-smoked over flour, rice, tea and brown sugar — **Culinary Group A** (Chinese-language publication, Chinese chef). Cut name: 新鲜鸡一只 (one fresh whole chicken).
**Serves**: not printed · **Prep**: marinate 1 h + 10 min tea soak · **Cook**: steam 20 min + smoke about 5 min · **Rest**: 5 min in the covered wok
**Temperature guidance**:
- No internal temperature is printed
- Cues: steam 20 min over high heat; wok-smoke until the smoke changes from white to yellow, then 5 min off the heat

**Ingredients**
- 1 fresh whole chicken
- *Aromatics:* 3 slices ginger; 2 spring onions; 3 star anise; 3 bay leaves
- *Seasoning:* ½ tsp five-spice powder; 1 packet oolong tea, leaves out; 3 Tbsp light soy sauce; 1 tsp dark soy sauce; 1 tsp salt; 1 tsp sugar; 1 Tbsp Shaoxing wine; 1 tsp Sichuan red peppercorns
- *Smoking mixture:* 5 Tbsp flour; 2 Tbsp white rice; tea leaves from 1 packet; 2 Tbsp brown sugar

**Method**
1. Cut the chicken open along the back and remove the central backbone; lightly crack the breastbone without breaking it, turn flat on the board and press down to flatten the whole bird.
2. Soak the tea leaves in boiling water 10 min and strain off the leaves (keep the tea water).
3. Chop the ginger and spring onion; add them with the star anise, bay leaves, five-spice, light soy and dark soy to the tea water and mix.
4. Soak the flattened chicken in the marinade about 1 h.
5. Put the chicken on a steaming plate and steam over high heat about 20 min.
6. For the smoked version: line a large wok with foil, put the smoking mixture (flour, rice, tea leaves, brown sugar) on the foil and set a steamer rack over it; put the steamed chicken on the rack and cover. Heat over medium-high: white smoke first appears at the edge and then turns yellow; turn off the heat and leave 5 more minutes. Remove, chop and serve. (The article also gives an oven-roast version at 400 °F / 200 °C with a soy-honey-oyster glaze; only the smoked version is counted here.)

**Probe / doneness cue**: no thermometer figure; cues are the 20-minute steam and the wok smoke colour change, then 5 min covered off the heat.
**Source strength**: named chef and publication, quantities and numbered steps; no internal temperature printed.

---

### 8. Tea Smoked Chicken — Edward Bottone, The Cook's Cook (Chinese Sichuan dish; US publication)
**Inspired by**: Edward Bottone, "Tea Smoked Chicken", The Cook's Cook; https://www.thecookscook.com/recipes/tea-smoked-chicken (no publication date printed on the page; fetched and read 2026-12-22). Named author (food and lifestyle journalist, former chef and restaurateur). Source strength: full recipe with quantities and numbered steps; no internal temperature printed.
**Tradition**: Sichuan tea-smoked chicken — Sichuan peppercorn-salt rub, steamed, then wok-smoked with Lapsang souchong tea and dark brown sugar — **Culinary Group A** (declared Chinese dish-tradition call on a US publication). Cut name: chicken, 1.4–1.6 kg (3–3½ lb).
**Serves**: not printed · **Prep**: not printed · **Cook**: steam 25 min + smoke 12 min · **Stand**: 15 min covered
**Temperature guidance**:
- No internal temperature is printed
- Cue: steam 25 min, or until the chicken is just cooked through; then wok-smoke 6 min per side

**Ingredients**
- 1 Tbsp Sichuan peppercorns
- 2½ tsp coarse salt
- 1 chicken, 1.4–1.6 kg (3–3½ lb)
- ¼ cup loose Lapsang souchong tea (or the tea from 11 tea bags)
- 2 Tbsp packed dark brown sugar
- Sesame oil, for brushing

**Method**
1. Toast the peppercorns in a dry heavy skillet over moderate heat, shaking, 5 min; cool and coarsely grind; stir together with the salt.
2. Pat the chicken dry and rub inside and out with the peppercorn mixture. Steam breast up in a covered steamer over boiling water 25 min, or until just cooked through.
3. While the chicken steams, line the bottom and lid of a wok with heavy-duty foil; stir the tea and brown sugar together in the wok and set a metal rack about 5 cm (2 in) above the mixture.
4. Transfer the chicken breast up to the rack; heat the covered wok over moderately high heat until wisps of smoke appear, 2–3 min; smoke covered 6 min, turn and smoke covered 6 min more. Remove from the heat and let stand covered 15 min; brush lightly with sesame oil.

**Probe / doneness cue**: no thermometer figure; steam until just cooked through (25 min), smoke 6 min per side, stand covered 15 min.
**Source strength**: named author, quantities and numbered steps; no internal temperature printed.

---

### 9. Smoked Chicken — Ina Paarman, Ina Paarman's (South African)
**Inspired by**: Ina Paarman, "Smoked Chicken", Ina Paarman's; https://paarman.co.za/blogs/all-recipes/smoked-chicken (no date printed on the page; search-listing date 2015-10-28; fetched and read 2026-12-22). Named author and founder of the South African seasoning house; the page states she developed the method at her cookery school. Source strength: full recipe with quantities and numbered steps; no internal temperature printed.
**Tradition**: South African homegrown stovetop smoking — a trussed chicken in a foil container inside a heavy cast-iron pot, smoked over wood shavings on a stove plate — **Culinary Group C** (South African). Cut name: fresh chicken.
**Serves**: 4–5 · **Prep**: not printed · **Cook**: 10 min high + 45 min low + 15 min off the heat · **Rest**: 15 min in the covered pot
**Temperature guidance**:
- No internal temperature is printed
- Method timing: high heat 10 min, low heat 45 min, then 15 min with the hob off and the pot unopened

**Ingredients**
- *Seasoning blend:* 1 tsp (5 ml) Ina Paarman's Chicken Flavour Stock Powder; 2 tsp (10 ml) Ina Paarman's Braai & Grill Seasoning; 1 Tbsp (15 ml) flour
- 1 fresh chicken, well rinsed, wing tips and oil glands removed
- 1 small lemon, cut in half
- A small handful of fresh herbs (oregano, thyme or parsley)
- Wood shavings

**Method**
1. Mix the dry seasonings.
2. Season the chicken cavity with half the blend; put the lemon halves and herbs in the cavity and truss the chicken.
3. Rub the remaining seasoning into the skin.
4. Sprinkle 1 tsp (15 ml) wood shavings on the base of a heavy cast-iron pot.
5. Place the chicken in a foil container on a metal stand in the pot.
6. Cover the pot with foil, shiny side towards the chicken.
7. Close the lid tightly over the foil (important to keep the chicken moist).
8. Set the stove plate on high (preheat solid or glass hobs for 3 minutes) and put the pot on it for 10 minutes.
9. Switch the hob to low and smoke slowly for 45 minutes.
10. Switch off the hob and do not open the pot for another 15 minutes. Serve warm with vegetables or at room temperature with salads, with the smoky gravy that has formed.

**Probe / doneness cue**: no thermometer figure; fixed timings and the 15-minute covered stand after the heat is off.
**Source strength**: named author, quantities and numbered steps; no internal temperature printed.

---

### 10. Smoked chicken — Megan Paulse, Food & Home Magazine (South African)
**Inspired by**: Megan Paulse, "Smoked chicken", Food & Home Magazine; https://www.foodandhome.co.za/recipes/smoked-chicken (published 2024-04-22; fetched and read 2026-12-22). Named author and publication. Source strength: full recipe with quantities and numbered steps; no internal temperature printed (skewer cue).
**Tradition**: South African braai smoke — a spice-rubbed whole chicken smoked in a lidded braai over coals with woodchips and rosemary — **Culinary Group C** (South African publication). Cut name: whole chicken, 1.2–1.6 kg.
**Serves**: 4–6 · **Prep**: 1.5 h (rub cure 45 min + woodchip soak 30 min) · **Cook**: 1.5–3 h · **Rest**: not printed
**Temperature guidance**:
- No internal temperature is printed
- Skewer cue: poke the breast; if the liquid runs clear the chicken is cooked, if it has a pink hue return it to the smoker for 30 minutes

**Ingredients**
- 1 whole (1.2–1.6 kg) chicken
- ¼ cup chicken spice rub
- ½ lemon; 3 sprigs rosemary; 2 cloves garlic
- ¼ cup honey; ½ cup apple juice or water
- *For the spice rub:* 2 Tbsp black peppercorns; 4 rosemary sprigs; ¼ cup coarse salt; 3 Tbsp table salt; ¼ cup sugar
- *For smoking:* 4 cups woodchips; 4 rosemary sprigs

**Method**
1. For the rub, pulse the ingredients in a blender to combine; spread all over the chicken and leave to cure 45 min.
2. Soak the woodchips and rosemary sprigs in 2 cups water 30 min, then drain. Light the braai; once hot, scatter 1½ cups woodchips over the coals.
3. Rinse the chicken and stuff the cavity with lemon and rosemary; mix the garlic, honey and apple juice or water and use to baste the chicken.
4. Once the woodchips are smoking, place the chicken on the grid breast-side up, cover with the lid and smoke 1.5–3 h, adding extra woodchips, until the skewer cue is met.

**Probe / doneness cue**: skewer into the breast; clear juices mean cooked, a pink hue means another 30 min.
**Source strength**: named author and publication, quantities and numbered steps; no internal temperature printed.

---

### 11. Rök rostad hel kyckling — Dan Shahin, Bradley Smoker Europe (Swedish publication)
**Inspired by**: Dan Shahin, "Rök rostad hel kyckling", Bradley Smoker Europe; https://bradleysmoker.se/blogs/recipes-chicken-fowl/rok-rostad-hel-kyckling (no date printed on the page; fetched and read 2026-12-22). Named author and named publication (the Swedish-language site of Bradley Smoker). Source strength: full recipe with quantities and numbered steps and a printed internal temperature.
**Tradition**: Swedish-language smoker recipe — a dry-brined whole chicken with butter rubbed under the skin, hickory bisquettes at 110 °C — **Culinary Group D** (Swedish-language publication; the recipe is presented in Swedish on the Swedish Bradley Smoker site). Cut name: 1 hel kyckling (one whole chicken).
**Serves**: not printed · **Prep**: dry brine 4–8 h · **Cook**: 3–4 h · **Rest**: not printed
**Temperature guidance**:
- Smoker set to 110 °C
- Smoke 3–4 h until the internal temperature is 75 °C

**Ingredients**
- 1 whole chicken
- 150 g unsalted butter, at room temperature
- *Dry brine:* 3 Tbsp sea salt; 1 Tbsp soft brown sugar; 4 sprigs thyme or lemon thyme, leaves stripped; 1 tsp ground black pepper; 1 tsp garlic powder; 1 lemon, zested
- Hickory bisquettes (or another Bradley flavour)

**Method**
1. Grind all the dry-brine ingredients to a fine powder in a mortar or spice grinder; rub well inside and out; put the chicken on a rack on a tray and leave uncovered in the fridge 4–8 h.
2. Pat the chicken dry with paper towels.
3. Gently loosen the skin from the flesh and rub the softened butter over all the meat.
4. Set the smoker to 110 °C; when it reaches temperature, turn on the smoke using hickory bisquettes.
5. Put the chicken in the smoker with a tray on the rack below to catch drips; smoke 3–4 h until the internal temperature is 75 °C.

**Probe / doneness cue**: internal temperature 75 °C; no rested figure printed.
**Source strength**: named author and publication, quantities and numbered steps, one printed internal temperature.

---

### 12. Rökt kyckling — Jimps, Jimps Grill (Swedish)
**Inspired by**: Jimps, "Rökt kyckling", Jimps Grill; http://jimpsgrill.blogspot.com/2015/03/rokt-kyckling.html (published 2015-03-24; fetched and read 2026-12-22). Named blog author (first name only, blog owner). Source strength: full recipe with quantities, numbered steps and a printed internal temperature next to the breastbone.
**Tradition**: Swedish BBQ blog — a whole chicken stuffed with onion, root vegetables and a chilli-soy-wine mix, smoked with alder chips in an offset smoker — **Culinary Group D** (Swedish). Cut name: 1 hel färsk kyckling (one whole fresh chicken).
**Serves**: not printed · **Prep**: not printed · **Cook**: about 3 h · **Rest**: not printed
**Temperature guidance**:
- Smoker 100–120 °C for about 3 h
- Internal temperature next to the breastbone 72 °C — flagged 2 °C below the 74 °C floor
- Tip: a few briquettes directly under the chicken at the start for a good skin surface

**Ingredients**
- 1 whole fresh chicken
- 1 small yellow onion; 1 small carrot; ½ handful diced sweet potato; ½ handful diced zucchini; 1 sliced garlic clove
- ½ dl chilli sauce; 1 Tbsp soy sauce; ½ tsp Worcestershire sauce; 3 Tbsp red wine
- Olive oil; salt, white pepper, smoked paprika and curry
- 2 handfuls alder chips, soaked

**Method**
1. Mix the coarsely chopped onion, sliced carrot, diced sweet potato and zucchini, chilli sauce, soy, Worcestershire and wine; season with salt and white pepper; stuff the chicken and tie the legs together.
2. Brush the chicken with olive oil and season with salt, white pepper, smoked paprika and curry; massage in.
3. Smoke at 100–120 °C for about 3 h, or until the internal temperature next to the breastbone reaches 72 °C; scatter soaked alder chips over the briquette bed at intervals.
4. Optional indirect-grill variation on the same page is not counted (higher heat, shorter time).

**Probe / doneness cue**: internal temperature next to the breastbone 72 °C — 2 °C below the cut's 74 °C floor; no rested figure printed.
**Source strength**: named blog author, quantities and numbered steps, one printed internal temperature.

---

## What makes this method special

The twelve records show smoke used in five different kitchens, and the temperature evidence splits along the same lines. **The American smoker cards (records 1–5)** treat the smoker as a low oven and rely on a probe: chamber temperatures of 200–275 °F, times from 2.5 to 5 hours, and pull figures from 160 °F to 175 °F for the breast and 165 °F to 180 °F for the thigh. Record 2 (Traeger) is the only card in the leaf that prints a pull figure (160 °F) **and** a rested figure (165 °F after 15 minutes): the rest is part of the recipe, not a serving note. Record 3 (Aubrey's Kitchen) gives 165 °F breast and 175 °F thigh — both inside the cut's bands — and record 5 (TheOnlineGrill) prints 165 °F as "75 °C", a conversion slip logged in the record.

The **Chinese tea-smoked cards (records 6–8)** cook the bird in two stages — steam first, then smoke in a covered wok over tea, rice and sugar — and print no thermometer figure at all. Record 7 flattens the bird before marinating it; records 6 and 8 keep it whole; all three judge doneness by the steam time and a skewer or "just cooked through" cue. **The South African cards (records 9–10)** are the two ends of that same spectrum on the other side of the world: record 9 smokes in a cast-iron pot on a stove plate with wood shavings and fixed times (10 + 45 + 15 minutes), while record 10 smokes on a braai over coals with woodchips and a clear-juice skewer test. **The Swedish cards (records 11–12)** use the smoker as a low oven with a printed internal figure — 75 °C (record 11) and 72 °C next to the breastbone (record 12, below the floor) — in the 100–120 °C range also seen on the American cards.

Across all twelve, the recurring technique is the same: keep the chamber low and steady, give the lean breast protection (brine, butter under the skin, cavity aromatics, spatchcocking or the two-stage steam-then-smoke method), and decide doneness in the thigh or in both breast and thigh. Only one record opens a numeric pairing, so the leaf records the spread rather than claiming a consensus.

## Summary

Twelve smoked whole-chicken records on twelve distinct URLs from all four culinary groups: Group A ×3 (records 6–8, Chinese tea-smoked chicken — two Chinese-language sources and one US publication), Group B ×5 (records 1–5, American smoker cards: kettle charcoal, pellet, electric and general smoker methods), Group C ×2 (records 9–10, South African stovetop pot smoke and braai smoke) and Group D ×2 (records 11–12, Swedish-language smoker cards). All twelve were fetched and read on 2026-12-22; this is a new leaf replacing the HEAD stub.

One record is a numeric source (record 2: 160 °F pull, 165 °F after the 15-minute rest); six records print a single pull or core figure (records 1, 3, 4, 5, 11, 12); five print no figure (records 6–10). Two printed figures sit below the cut's 74 °C floor and are flagged: record 2's 160 °F / 71 °C pull and record 12's 72 °C. No figure is above the 85 °C thigh_optimal top. With one numeric source the 3-source gate is not met, so the leaf keeps `## Temperature evidence — the consensus gate is not met` and opens no `## Temperature consensus`.

## Verified language names

- Chinese: 熏鸡 (smoked chicken — record 7 title), 茶熏鸡 / 茶香熏鸡 (tea-smoked chicken — record 7 title), 烟熏 (smoke — record 7 title), 白米 (white rice — record 7 smoking mixture), 黄糖 (brown sugar — record 7), 茶叶 (tea leaves — record 7), 乌龙茶 (oolong tea — record 7), 五香粉 (five-spice powder — record 7), 花椒 (Sichuan pepper — record 7), 绍兴酒 (Shaoxing wine — record 7), 蒸 (steam — record 7 step 5), 青葱 (spring onion — record 7).
- English: *smoked whole chicken*, *smoked chicken* (records 1–5, 9–10 titles), *tea smoked chicken* / *tea-smoked chicken* / *jasmine tea-smoked chicken* (records 6–8 titles), *spatchcock* (records 2, 4, 7), *dry brine* / *wet brine* (records 1–2, 3, 11), *carryover* (record 4).
- Swedish: *hel kyckling* (whole chicken — records 11 and 12, ingredient lists), *rök rostad hel kyckling* (record 11 title), *rökt kyckling* (record 12 title), *torr saltlake* (dry brine — record 11), *innertemperatur* (internal temperature — record 11 method). The cut's `name_sv` is `Hel kyckling`.
- Danish: the cut's `name_da` is `Hel kylling`; no Danish card is counted in this leaf.
- No printed name for the cut appears in Korean, Japanese, Russian, Turkish or Polish in the counted records.

## Temperature evidence — the consensus gate is not met

| # | Record | Group | Pull or core figure | Served or rested figure | Bath figure | Numeric source |
|---|--------|-------|---------------------|-------------------------|-------------|----------------|
| 1 | Epicurious / Joe Carroll and Nick Fauchald (American) | B | 165 °F / 74 °C in both the thigh centre and the thickest part of the breast | none printed (rest 10 min, no figure) | none | no |
| 2 | Traeger Grills / Traeger Kitchen (American) | B | 160 °F / 71 °C in the thickest part of the breast — flagged 3 °C below the 74 °C floor | 165 °F / 74 °C after the 15-minute rest | none | yes |
| 3 | Aubrey's Kitchen / Aubrey (American) | B | 165 °F / 74 °C breast; 175 °F / 79 °C thigh | none printed (rest 15–20 min, no figure) | none | no |
| 4 | Angry BBQ / Jeremy Pike (American) | B | 165 °F / 74 °C | none printed (rest 10–15 min, no figure) | none | no |
| 5 | TheOnlineGrill / Ben Isham-Smith (American) | B | 165 °F as printed (page prints 75 °C; 165 °F is 74 °C — logged) | none printed (rest 15 min in the article) | none | no |
| 6 | Asia Society / Charmaine Solomon (Chinese preparation; US publication) | A | none printed; skewer in the thigh, juices clear and not pink | none printed (stand 15 min covered) | none | no |
| 7 | Epoch Times / 梁志生 (Chinese) | A | none printed; 20-minute steam then wok smoke | none printed (5 min covered off the heat) | none | no |
| 8 | The Cook's Cook / Edward Bottone (Chinese dish; US publication) | A | none printed; 25-minute steam then wok smoke | none printed (stand 15 min covered) | none | no |
| 9 | Ina Paarman (South African) | C | none printed; timed stovetop pot smoke (10 + 45 min) | none printed (15 min covered off the heat) | none | no |
| 10 | Food & Home / Megan Paulse (South African) | C | none printed; skewer in the breast, juices clear | none printed | none | no |
| 11 | Bradley Smoker Europe / Dan Shahin (Swedish publication) | D | 75 °C internal | none printed | none | no |
| 12 | Jimps Grill / Jimps (Swedish) | D | 72 °C next to the breastbone — flagged 2 °C below the 74 °C floor | none printed | none | no |

**Numeric sources: 1. Pull or core figures: 6. Bath figures: 0. Records with no figure: 5** (1 + 6 + 0 + 5 = 12; each record counted once). One numeric source is below the 3-source gate of `RECIPE_ANALYSIS_TOR.md`, so the gate is not met and no `## Temperature consensus` is opened.

**What the figures say.** Record 2 is the only numeric source: it pulls the breast at 160 °F / 71 °C — flagged 3 °C below the 74 °C floor — and prints 165 °F / 74 °C after a 15-minute rest, exactly the carryover the cut describes. Records 1, 3, 4 and 5 print single breast/thigh figures inside the cut's bands: record 1 at 165 °F / 74 °C in both thigh and breast, record 3 at 165 °F / 74 °C breast and 175 °F / 79 °C thigh, record 4 at 165 °F / 74 °C, and record 5 at 165 °F with the page's "75 °C" conversion slip. Record 11 prints 75 °C — inside the safe band and below the thigh_optimal target — and record 12 prints 72 °C, 2 °C below the floor and flagged. Five records (records 6–10) print no figure and rely on steam time, smoke colour, fixed pot timings or a clear-juice skewer test. The figures are not averaged.

## Collection status and search log

- **New leaf, written 2026-12-22** in the current format, replacing the HEAD stub (`⚠️ STATUS: STUB` with 0 records and placeholder prose). Twelve records fetched and read on 2026-12-22.
- **Records:** 12 on 12 distinct URLs; tree-wide grep across `www/recipes/` on 2026-12-22 found no counted URL overlap with any other leaf or cut, and no duplicate inside this leaf. **Removed at cut assembly:** the first draft's record 3, Salt Pepper Skillet, `https://saltpepperskillet.com/smoked-chicken`, is counted in `chicken_breast-smoker.md`, `chicken_thigh_bone_in-smoker.md` and `chicken_wing-smoker.md`; it was removed from this leaf and the leaf was renumbered. Same-site pages with different slugs (Salt Pepper Skillet's `/smoked-chicken-thighs`, `/smoked-chicken-wings`, `/smoked-chicken-breast`, counted in the sibling chicken leaves) are not this URL.
- **Temperature markers:** 1 numeric source (record 2), 6 pull/core figures (records 1, 3, 4, 5, 11, 12), 0 bath figures, 5 with no figure (records 6–10) = 12. Gate not met; no consensus opened. Two printed figures are below the 74 °C floor and flagged (records 2, 12); none is above the 85 °C top. Groups: A ×3, B ×5, C ×2, D ×2 — the leaf `culinary_groups: [A, B, C, D]` matches.
- **The 4-record floor is met** (12 records); the 8–12 target was reached because the American, Chinese, South African and Swedish slots each filled.
- **Search languages and terms (2026-12-22):** English (*smoked whole chicken recipe*, *electric smoker whole chicken*, *pellet grill smoked whole chicken*, *Traeger smoked whole chicken*, *smoked whole chicken 165 internal temp*, *tea smoked chicken recipe*, *Chinese tea smoked chicken*, *South African smoked chicken*, *smoked whole chicken Middle Eastern spices*); Chinese (熏鸡 做法 整鸡, 茶熏鸡 做法, 茶叶熏鸡, 烟熏鸡); Swedish (rökt hel kyckling recept, varmrökt kyckling recept, rökt kyckling ugn/smoker); Turkish (füme tavuk tarifi bütün); English–Turkish (smoked whole chicken Turkish recipe); English–African (smoked whole chicken recipe South African Nigerian).
- **Negative searches / unsearched gaps:** no qualifying Japanese, Korean, Thai, Vietnamese, Indian, Filipino or Indonesian smoked-whole-chicken card was found in the English and Chinese queries; no Russian, Polish, Danish or Finnish card was found in searches — the Nordic slot is filled by Swedish-language sources. No Group C card with a printed internal temperature was found; the two South African records use fixed timings or a skewer. British and Australian searches returned single-piece smoked chicken cards (breast, thigh, wings) rather than whole birds. Whether 160–165 °F is enough after carryover for a whole bird is not stated as a safety claim on any counted page; the leaves keep the cut's 74 °C floor and flag pulls below it. Japanese, Korean and Russian-language queries were not run.
- **Examined and not used:**
  - `https://saltpepperskillet.com/smoked-chicken` (Justin McChesney-Wachs, Salt Pepper Skillet; full recipe card fetched and read in the first draft) — removed at cut assembly: the URL is already counted in `chicken_breast-smoker.md`, `chicken_thigh_bone_in-smoker.md` and `chicken_wing-smoker.md`, so it is not counted again here.
  - `https://www.foodaholic.biz/azerbaijani-smoked-chicken-hisə-verilmis-toyuq` (Maria Nasir, Foodaholic, 2023-04-21; Azerbaijani "Hisə Verilmiş Toyuq", butterfly-cut chicken marinated in garlic, tomato paste and lemon, grilled on a charcoal kettle grill 15 + 20 min) — the main cook is direct charcoal grilling, not a smoker or wood-smoke stage; belongs to the `charcoal_grill` boundary, so not counted here.
  - `https://bradleysmoker.se/blogs/recipes-chicken-fowl/hur-man-gor-olburk-rokt-kyckling` (Bradley Smoker Europe, "Hur man gör ölburk rökt kyckling", recipe by "Röker med Joe", 2023-09-07; smoker 240 °F / 115 °C, 4 h, 175 °F / 79 °C, beer can) — a qualifying smoked whole-chicken card, held as a lead because the Swedish slot is filled by records 11–12 on the same publication.
  - `https://bradleysmoker.se/blogs/recipes-chicken-fowl/rokt-kyckling` (Bradley Smoker Europe, "Rökt kyckling", recipe by "Spel och Flames", 2022-02-08; brine a day, hot charcoal finish, 75 °C) and `.../rokt-bbq-pulled-chicken-1` (halved chicken, 225 °F to 160 °F, pulled) — further Bradley Smoker cards; held as leads (the first is a hybrid smoker/very-hot-grill page, the second a pulled-chicken recipe on halved birds).
  - `https://elsaskantin.se/blog/varmrokt-kyckling-recept.html` (Alexandra Wedel Hedqvist, Elsas Kantin, 2026-09-16) — an article on hot-smoking with a short recipe sketch (breast about 72 °C, thigh 82 °C) but no complete ingredient quantities or numbered recipe card; not counted as a full recipe record.
  - `https://www.gardenandhome.co.za/recipes/smoked-chicken` (SA Garden and Home, 2021-12-24) — the same smoked-chicken recipe as record 10; counted once at Food & Home.
  - `https://redhousespice.com/chinese-smoked-chicken/` (Wei Guo, Red House Spice, "Chinese Smoked Chicken (熏鸡)") — appeared in search results, but every fetch attempt returned a Cloudflare challenge on 2026-12-22 and the page could not be read; not counted (verification limit, not a rejection).
  - `https://www.americastestkitchen.com/recipes/16369-smoked-whole-chicken` (America's Test Kitchen, 2024-04-30; kettle grill with wood chips, breast 160 °F / thigh 175 °F) — a qualifying charcoal-grill/smoker boundary card; held as a lead for a charcoal-grill or smoker slot and not counted here to avoid a boundary collision with a sibling leaf.
  - `https://www.americastestkitchen.com/recipes/1069-tea-smoked-chicken` (America's Test Kitchen, 2012-03-21; whole chicken, foil-lined wok, 3½–4½ lb, thermometer through the foil in the leg/thigh) — a qualifying tea-smoked card held as a lead; the tradition is filled by records 6–8.
  - `https://food52.com/recipes/20817-tea-smoked-chicken` (user handle ChrisandAmy, 2019-08-20) — tea-smoked chicken on the stovetop then oven; author is a user handle with no full name, and the cook is a stove-top smoke plus oven bake hybrid; not counted.
  - `https://home.meishichina.com/recipe-29923.html` (梅依旧, 美食天下, 2011-07-13; half a 仔公鸡, Longjing tea) and `https://www.xiachufang.com/recipe/100542645` (食尚厨娘, 下厨房, 2015-08-12) and `https://www.dachu.co/recipe/136350` / `https://www.dachu.co/zh/recipe/133513` (aggregator copies, one from a TV show) — further Chinese tea-smoked cards: user/aggregator authorship and, in the first, half a bird; not counted because records 6–8 already cover the tea-smoked tradition with named sources.
  - `https://www.foodandwine.com/...` and other British/German/Australian search hits — smoked chicken pieces only; not counted.
  - `https://honestcooking.com/spiced-smoked-chicken` (2017-06-20) and `https://wildgreensandsardines.com/2017/05/smoked-whole-chicken-with-middle-eastern-spices.html` (2017-05-06) — whole-bird smoker cards with a Middle Eastern spice rub on US blogs; held as leads because the group call is uncertain (American publication, spice-rub seasoning rather than a named tradition).
- **Groups represented:** A ×3 (records 6, 7, 8), B ×5 (records 1–5), C ×2 (records 9, 10), D ×2 (records 11, 12) — all four; the leaf `culinary_groups: [A, B, C, D]` matches.
- **Boundary notes:** record 1 smokes on a charcoal kettle; record 2 on a pellet grill; record 3 on a pellet/electric smoker; record 4 on a pellet/offset smoker; record 5 in an electric smoker; records 6–8 are two-stage steam-then-wok-smoke methods counted on the smoke stage; record 9 is a stovetop cast-iron pot smoke; record 10 is a lidded braai over coals; records 11–12 are electric/offset smoker cooks. No single-piece or minced-chicken record is counted.
- **Overlaps:** no counted URL appears in any other leaf or cut in `www/recipes/` (tree-wide grep, 2026-12-22); no duplicate inside this leaf; the first-draft Salt Pepper Skillet record was removed at cut assembly (see Records).
- **Uncertainty notes and limits:** record 1 is adapted from *Feeding the Fire* and the page carries both a 2015 first-publication note and a 2025 page date. Record 2's page gives 180–225 °F and 3–4 h in the article, while the recipe card gives 225 °F, 2½–3 h to a 160 °F pull and 165 °F after the rest; both are quoted as printed. Record 3's FAQ misprints the FDA recommendation as 145 °F (63 °C) — that statement is wrong, the recipe's own targets are 165 °F breast and 175 °F thigh, and only those are used. Record 5 prints "165°F (75°C)"; 165 °F is 74 °C — quoted as printed. Record 6 is a Chinese recipe excerpted from Charmaine Solomon's *Encyclopedia of Asian Food* on the Asia Society site (US publication) and is labelled Group A as a declared dish-tradition call. Record 7 is printed in two forms (roast and smoked); the smoked version uses the chicken prepared in steps 1–5 and gives no separate chicken quantity list, and it prints no temperature. Record 8 prints no publication date; the author description is the only byline. Record 9 prints no date on the page (search-listing date 2015-10-28) and smokes in a covered cast-iron pot on a stove, not a conventional smoker. Record 10 is duplicated on SA Garden and Home and is counted once. Records 11 and 12 have no printed publication dates on the Bradley Smoker Europe page; record 12's blog author gives only the first name "Jimps" and its 72 °C figure is 2 °C below the floor. The 72 °C figure is kept as the page prints it and flagged, not corrected.

> ✅ **CONFORMS TO TOR** — Verified 2026-12-22. Twelve saved source recipes with full ingredients, quantities and numbered steps; Groups A ×3, B ×5, C ×2 and D ×2; 1 numeric source (record 2), 6 pull/core figures (records 1, 3, 4, 5, 11, 12), 0 bath figures and 5 records with no figure (records 6–10) = 12; two figures below the 74 °C floor flagged (records 2, 12); no URL overlap in the tree; gate not met (`## Temperature evidence — the consensus gate is not met`), no consensus opened; the 4-record floor is met (12 records); the first-draft Salt Pepper Skillet duplicate was removed at cut assembly.
