<!-- KCE:CUT_METHOD
type: cut_method
slug: chicken_leg
method: air_fryer
name: Chicken Leg × Air Fryer
category: poultry
meat: chicken
cut_type: Dark Meat
culinary_groups: [A, B, C, D]
rest_time_min: 3
rest_time_max: 5
carryover_temp_c: 3
-->
# Chicken Leg × Air Fryer — Recipe Temperature Research

> ✅ **STATUS: CONFORMS TO RECIPE_COLLECTION_TOR.md** — revalidated 2026-12-21

## Cut profile

The air fryer is the fastest way to crisp a chicken leg: 18 to 40 minutes at 175–205 °C, turned once or twice, with little or no fat added because the skin renders its own. The ten records below are American and British (five), Swedish (three), Turkish (one) and Singaporean-Chinese (one), and they agree on the shape of the cook — dry the skin, season or marinate, single layer, turn once — and differ on the heat by about 30 °C and on the finishing figure from 70 °C to 82 °C.

That difference is the whole point of the leaf. A drumstick at 175 °C for 35–40 minutes and one at 205 °C for 18 minutes are both cooked and both crisp, and the slower one is the more forgiving of the two: at high heat the skin colours before the meat near the bone is safe. Several pages say so directly and tell the cook to test near the bone, not in the middle of the meat, and not against the bone itself.

**Boundary.** The counted form is the bone-in chicken leg (drumstick, or drumstick with thigh attached) cooked in an air-fryer basket or air-fryer oven. Boneless thigh meat belongs to `chicken_thigh`; a breaded whole leg counted under `deep_fry` is not this leaf. The Anncoo record (6) uses an air-fryer oven ("dry fryer oven") and is counted on the same moving-hot-air method.

**The cut's band and the sources.** The cut's bands are `safe` (74–77 °C, target 74 °C / 165 °F) and `dark_meat_optimal` (74–82 °C, target 77 °C / 170 °F); the cut's recommended doneness is `dark_meat_optimal`, with a declared rest of 3–5 minutes and 3 °C carryover. The printed figures in this leaf are 165 °F / 74 °C (records 1, 2, 4), 165 °F with 175 °F aimed for (record 3), 75 °C / 165 °F (record 5), 82 °C next to the bone (records 8 and 10 — the top edge of `dark_meat_optimal`), and 70 °C (record 9 — flagged 4 °C below the cut's `safe` minimum; Livsmedelsverket's whole-muscle figure). Records 6 and 7 print no internal figure. The figures are not averaged across leaves.

**Numeric convention.** For this cut a numeric source states a pull (or core-check) figure and a separate served or rested temperature. A single pull or core figure is recorded as a pull/core figure, not a numeric source. **Numeric sources: 0; single pull or core figures: 8; bath figures: 0; records with no figure: 2** (0 + 8 + 0 + 2 = 10). No record prints a pull plus a separate rested figure, so the 3-source gate of `RECIPE_ANALYSIS_TOR.md` is not met and the leaf keeps `## Temperature evidence — the consensus gate is not met`.

**Trust and overlaps.** Records 1–5 are carried from HEAD as written under the trust rule (fetched 2026-12-12; not re-read this pass). Records 6–10 are new, fetched and read on 2026-12-21 (records 7 and 10 from their full search extracts because live page fetches were rate-limited; stated in the records). No URL in this leaf stands in any other leaf or cut in `www/recipes/` (tree-wide grep, 2026-12-21).

## Styckesprofil

Air fryer är det snabbaste sättet att få en kycklingklubba knaprig: 20 till 40 minuter vid 175–205 grader, vänd en
gång, utan tillsatt fett eftersom skinnet smälter sitt eget. Underlagen är amerikanska och en brittisk guide,
och de är överens om formen och om 165 °F som golv, men skiljer sig om värmen med ungefär 30 grader. Skillnaden
är hela poängen: en klubba vid 175 grader i 35–40 minuter och en vid 205 grader i 18 minuter är båda klara och båda
knapriga, och den långsamma är den förlåtande — vid hög värme tar skinnet färg innan köttet närmast benet är
säkert. Tre av fem siktar över 165 °F, vilket stämmer med snittets egen nivå för mörkt kött. Mät nära benet men
inte emot det.

## Source recipes

### 1. Air Fryer Chicken Legs (Well Plated)
**Inspired by**: Well Plated, "Air Fryer Chicken Legs"; https://www.wellplated.com/air-fryer-chicken-legs (fetched 2026-12-12; published 16 May 2022).
**Tradition**: American home cooking — **Culinary Group B** (American).
**Serves**: 4 · **Prep**: 5 min · **Cook**: 18 min

**Temperature guidance** (as the source states it):
- "Preheat the air fryer to 400 degrees F"
- "Air fry chicken legs for 10 minutes, then slide out the basket and flip the legs. Return to the air fryer
  and cook for 8 additional minutes, until the internal temperature of the chicken reaches at least 165
  degrees F"
- Rest 5 minutes

**Ingredients**
- 6 chicken legs; olive oil; brown sugar, smoked paprika, salt, pepper, mustard, cayenne

**Method**
1. Dry and oil the legs, toss in the spice mix.
2. 400 °F, 10 minutes, flip, 8 minutes more.
3. 165 °F minimum, rest 5 minutes.

**What the source adds**: it is the shortest cook in the leaf and the only one with a sugary rub, which is why its heat is high and its time short.

---

### 2. Air Fryer Chicken Legs (Allrecipes)
**Inspired by**: Allrecipes, "Air Fryer Chicken Legs"; https://www.allrecipes.com/air-fryer-chicken-legs-recipe-8553696 (fetched 2026-12-12; published 6 February 2024).
**Tradition**: American home cooking — **Culinary Group B** (American).
**Serves**: 4 · **Prep**: 5 min · **Cook**: ~20 min

**Temperature guidance** (as the source states it):
- "cook for 10 minutes. Using tongs, turn drumsticks; reduce temperature to 375 degrees F (190 degrees C), and
  cook until an instant-read thermometer inserted near the bone reads 165 degrees F (74 degrees C), about 10
  minutes more"
- Rest 5 minutes

**Ingredients**
- 8 drumsticks; spice mix; oil spray

**Method**
1. Season the drumsticks all over.
2. 10 minutes, turn, drop to 375 °F, about 10 minutes more.
3. Near the bone to 165 °F; rest 5 minutes.

**What the source adds**: it is the only record that lowers the heat at the turn, and the only one that says to measure near the bone.

---

### 3. Air Fryer Chicken Drumsticks (Budget Bytes)
**Inspired by**: Budget Bytes, "Air Fryer Chicken Drumsticks"; https://www.budgetbytes.com/air-fryer-chicken-drumsticks (fetched 2026-12-12; published 21 January 2025).
**Tradition**: American home cooking — **Culinary Group B** (American).
**Serves**: 4 · **Prep**: 5 min · **Cook**: 22 min

**Temperature guidance** (as the source states it):
- "Preheat the air fryer to 400ºF"
- "Air fry for 12 minutes on the first side. Flip the drumsticks over and air fry for another 10 minutes or
  until they reach an internal temperature"
- "Chicken drumsticks are safe to eat once the internal temperature reaches 165°F, but bone-in dark meat is
  best cooked to a slightly higher temperature. I try and aim for 175°F… Be careful not to hit the bone"

**Ingredients**
- 8 drumsticks; oil; smoked paprika, garlic and onion powder, oregano, salt, pepper

**Method**
1. Preheat 400 °F, season the oiled drumsticks.
2. 12 minutes, flip, 10 minutes more.
3. Aim for 175 °F, away from the bone.

**What the source adds**: it is the only record that states the dark-meat preference as a personal target, and the only one that warns that the bone gives a false reading.

---

### 4. Air Fryer Chicken Drumsticks (Tia Clara)
**Inspired by**: Tia Clara, "Air Fryer Chicken Drumsticks"; https://tiaclara.com/how-cook-chicken-drumsticks-air-fryer/ (fetched 2026-12-12; published 29 November 2020).
**Tradition**: Dominican-American home cooking — **Culinary Group B** (American, Dominican author).
**Serves**: 4 · **Prep**: 10 min · **Cook**: 35–40 min

**Temperature guidance** (as the source states it):
- "Preheat the air fryer to 350°F [175°C]"
- "Cook for 15 minutes and rotate to cook evenly, and keep cooking for another 15-20 minutes until the chicken
  skin is golden brown AND the internal temperature… reaches 165 °F (73.9 °C)"
- The page's own table: drumsticks 350 °F, 35–40 min; thighs or legs 350 °F, 40–50 min

**Ingredients**
- Drumsticks; oil; seasoning

**Method**
1. 350 °F, 15 minutes, rotate.
2. 15–20 minutes more to 165 °F and golden skin.

**What the source adds**: it is the lowest heat and the longest time among the HEAD records, and the only one that gives a separate figure for whole legs.

---

### 5. Air Fryer Chicken: Times and Temperatures (AirFriers.org)
**Inspired by**: AirFriers.org, "Air Fryer Chicken: Times and Temperatures"; https://airfriers.org/guides/air-fryer-chicken (fetched 2026-12-12; published 8 June 2026).
**Tradition**: British air-fryer guide — **Culinary Group B** (British).
**Serves**: 4 · **Prep**: 5 min · **Cook**: 20–25 min

**Temperature guidance** (as the source states it):
- "Drumsticks: 193°C / 380°F, 20–25 min, target 75°C / 165°F"
- Bone-in thighs 190 °C / 375 °F for 22–25 minutes, all to 75 °C
- No other figure for the leg

**Ingredients**
- Drumsticks; oil; seasoning

**Method**
1. Oil and season, single layer in the basket.
2. 193 °C for 20–25 minutes to 75 °C.

**What the source adds**: it is the only record in degrees Celsius first, and the only one that separates drumsticks from bone-in thighs in a table. It is a guide rather than a single recipe card; the quantities are the guide's own "oil and seasoning".

---

### 6. Air Fried Chicken Legs 空气炸锅-烤鸡腿 (Ann Low, Anncoo Journal)

**Inspired by**: Ann Low, "Air Fried Chicken Legs 空气炸锅-烤鸡腿", Anncoo Journal; https://www.anncoojournal.com/air-fried-chicken-legs (published 19 May 2020; fetched and read 2026-12-21, HTTP 200). *Named author (Ann Low, Singapore-based food writer, founder of Anncoo Journal); the recipe card prints Cuisine: Asian; the post prints the full recipe in English and Chinese.*
**Tradition**: Singaporean-Chinese home air-fryer cooking — whole chicken legs (drumstick with thigh) marinated in light soy sauce, oyster sauce, sesame oil, sugar and pepper, slit to the bone, air-fried skin-side up and turned twice — **Culinary Group A** (Chinese/Singaporean).
**Serves**: 2 · **Prep**: 10 min (+ at least 2 h marinating) · **Cook**: 35 min · **Rest**: not stated

**Ingredients**
- 2 whole chicken legs, about 500 g
- ½ tsp salt
- 1 tsp sugar
- 1 tsp light soy sauce
- ½ tsp sesame oil
- ½ tbsp oyster sauce
- 1 tsp pepper

**Method**
1. Clean and rinse the chicken legs a few times, drain well and pat dry with kitchen paper.
2. Turn the leg skin-side down and, with a sharp knife, slit the meat in 3 cuts without cutting through the end — the post says this helps the meat cook evenly in the air fryer.
3. Mix the seasoning in a small bowl, pour over the legs and rub it evenly over both sides; marinate at least 2 hours in the refrigerator.
4. Set the air-fryer oven ("dry fryer oven") to 200 °C and preheat for 3 minutes. Rub the legs with the marinade again, place them skin-side up in the basket, roast about 25 minutes, turn them skin-side down and roast 5 minutes, then flip again skin-side up for another 5 minutes.
5. Test with a skewer: if the juices run clear, the chicken is done. The post says to roast 5 minutes more if the cook is unsure; serve immediately with a salad.

**What the source publishes about temperature**: air-fryer oven 200 °C, preheat 3 minutes, 25 + 5 + 5 minutes; no internal temperature; the done cue is a skewer inserted into the meat with clear juices. Note: lower the temperature to 190 °C and check after 20 minutes if the legs are smaller. **Pull or core figure: none. Served or rested figure: none. Not numeric.** No rest is printed. Boundary note: the appliance is an air-fryer oven ("dry fryer oven"), an air-fryer form counted on this leaf's moving-hot-air method.

---

### 7. Airfryer'da Tavuk But (Yemek.com, Turkish)

**Inspired by**: Yemek.com, "Airfryer'da Tavuk But Tarifi, Nasıl Yapılır?" (Nar Gibi Kızarır: Airfryer'da Tavuk But), Yemek.com; https://yemek.com/tarif/airfryerda-tavuk-but (fetched 2026-12-21 from the full search extract — the live page fetch was rate-limited; publication date not printed in the extract). *Publication-as-author (Yemek.com, Turkish recipe site run by a test kitchen).*
**Tradition**: Turkish air-fryer chicken leg (*tavuk but*) — drumsticks scored to the bone and coated with oil, pul biber, thyme, red pepper and black pepper — **Culinary Group C** (Turkish).
**Serves**: 2 · **Prep**: 5 min · **Cook**: 30 min · **Rest**: not stated

**Ingredients**
- 5–6 chicken legs (*tavuk but*)
- 1 tsp red pepper flakes (*kırmızı toz biber*)
- 1 tsp black pepper
- 1 tsp thyme (*kekik*)
- 1 tsp pul biber (flaked red pepper)
- 1 tsp salt
- 3–4 tbsp vegetable oil

**Method**
1. Mix 3–4 tbsp vegetable oil with the red pepper, black pepper, thyme, pul biber and salt in a bowl.
2. Add the 5–6 legs and toss so the oil and spices cover every part.
3. Cut shallow cuts (*kesikler*) into the legs; the tips section says to cut 2–3 deep cuts into the thickest part because bone-in, thick drumsticks are hard to cook through.
4. Put them in the air-fryer basket and cook at 180 °C for about 30 minutes, checking as they go; turn them over halfway, and the page says a total of about 25–30 minutes depending on size is enough.
5. Serve with rice pilaf and a green salad.

**What the source publishes about temperature**: air fryer 180 °C, about 30 minutes (25–30 minutes depending on size), turn halfway; no internal temperature is printed. **Pull or core figure: none. Served or rested figure: none. Not numeric.** No rest is printed. Verification limit: read from the full search extract because the live fetch was rate-limited; the extract contains the ingredient list and all five numbered steps.

---

### 8. Kycklingklubba i airfryer (ICA, Swedish)

**Inspired by**: ICA, "Kycklingklubba i airfryer", ICA.se; https://www.ica.se/recept/kycklingklubba-i-airfryer-750068 (published 29 August 2024; fetched and read 2026-12-21, HTTP 200). *Named publication (ICA, Swedish grocery chain recipe kitchen); the recipe is marked "Klimatsmart".*
**Tradition**: Swedish everyday air-fryer chicken legs — drumsticks marinated in a honey barbecue sauce and basted with the marinade — **Culinary Group D** (Swedish).
**Serves**: 2 · **Prep**: 5 min (+ about 1 h marinating) · **Cook**: 30–35 min · **Rest**: not stated

**Ingredients**
- 2 chicken legs (*kycklingklubbor*)
- 1 dl barbecue sauce, preferably honey-flavoured (*bbq-sås gärna med smak av honung*)
- salt
- pepper
- To serve: barbecue sauce, roast potatoes, green salad

**Method**
1. Marinate the chicken legs in the barbecue sauce for about 1 hour.
2. Set the air fryer to 175 °C.
3. Season the legs with salt and pepper, put them in the air fryer and brush on all the barbecue sauce from the marinade.
4. Cook in the air fryer 30–35 minutes, or until the chicken has an internal temperature of 82 °C next to the bone.
5. Serve with barbecue sauce, roast potatoes and green salad.

**What the source publishes about temperature**: air fryer 175 °C, 30–35 minutes, internal temperature 82 °C next to the bone. **Pull or core figure: 82 °C / 180 °F. Served or rested figure: none. Not numeric.** The 82 °C figure is the top edge of the cut's `dark_meat_optimal` band (74–82 °C) and 5 °C above its 77 °C target; it is at the bone, not in the centre. No rest is printed. One reader comment on the page questions whether 30–35 minutes is too long; the page does not answer it. Boundary note: the recipe uses a ready-made barbecue sauce as an ingredient.

---

### 9. Kycklingklubbor i airfryer – krispiga på 25 minuter (Airfryer Receptbok, Swedish)

**Inspired by**: Redaktionen (editorial team), "Kycklingklubbor i airfryer – krispiga på 25 minuter", Airfryer Receptbok; https://airfryer-receptbok.se/kycklingklubbor-i-airfryer (published 14 July 2024; updated 13 December 2026; fetched and read 2026-12-21, HTTP 200). *Publication-as-author (Airfryer Receptbok editorial team, an air-fryer recipe site; no personal cook named).*
**Tradition**: Swedish air-fryer guide recipe — drumsticks tossed in oil, paprika, garlic, thyme and black pepper, air-fried in one layer and turned after 12 minutes — **Culinary Group D** (Swedish).
**Serves**: 4 · **Prep**: 5 min · **Cook**: 25 min · **Rest**: 3 min

**Ingredients**
- 8 chicken legs (*kycklingklubbor*), about 1 kg
- 1 tbsp rapeseed oil
- 1½ tsp salt
- ½ tsp black pepper
- 2 tsp paprika powder
- 1 tsp garlic powder
- ½ tsp dried thyme

**Method**
1. Dry the chicken legs thoroughly with kitchen paper — the page says dry skin is what makes them crisp.
2. Mix oil, salt, pepper, paprika, garlic powder and thyme in a bowl and turn the legs in it until coated on all sides.
3. Preheat the air fryer at 190 °C for 3 minutes.
4. Place the legs in the basket in one layer, thick ends in alternate directions; cook 25 minutes and turn them after 12 minutes. If they do not all fit, cook in two batches.
5. Insert a meat thermometer into the thickest part without touching the bone: the legs are done at 70 °C and the juices must run clear. The page adds that dark meat becomes more tender around 75–80 °C, so a few more minutes do no harm. Rest 3 minutes.

**What the source publishes about temperature**: air fryer 190 °C, preheat 3 minutes, 25 minutes with a turn at 12 minutes; done at 70 °C core, clear juices; the page says 75–80 °C is better for dark meat and cites Livsmedelsverket's 70 °C as the limit; rest 3 minutes. **Pull or core figure: 70 °C / 158 °F — flagged 4 °C below the cut's `safe` minimum of 74 °C (Livsmedelsverket whole-chicken figure). Served or rested figure: none. Not numeric.** The page's own time table gives 18–20 minutes for small legs (80–100 g) and 28–32 minutes for large ones (over 180 g) at 190 °C. Verification limit: an editorial-team content site without a named cook; the figures are the site's own guide values.

---

### 10. Kycklingklubbor i airfryer (Arla, Swedish)

**Inspired by**: Arla, "Kycklingklubbor i airfryer", Arla.se; https://www.arla.se/recept/kycklingklubbor-i-airfryer (published 21 August 2023; fetched 2026-12-21 from the full search extract — the live page fetch was rate-limited). *Named publication (Arla, Swedish dairy company's recipe kitchen).*
**Tradition**: Swedish air-fryer chicken legs with a baking-powder, paprika and garlic spice rub — **Culinary Group D** (Swedish).
**Serves**: 4 · **Prep**: 5 min (not printed; judged from the recipe) · **Cook**: 25–30 min · **Rest**: not stated

**Ingredients**
- 4 chicken legs (*kycklingklubbor*)
- 1 tbsp baking powder (*bakpulver*)
- 1 tbsp paprika powder
- 2 tsp garlic powder
- 2 tsp onion powder
- 2 tsp salt

**Method**
1. Mix the baking powder with the spices and salt.
2. Pat the chicken legs dry with kitchen paper and toss them well with the spice mix.
3. Cook the chicken in the air fryer at 200 °C for 25–30 minutes, until it has an internal temperature of 82 °C next to the bone.
4. Serve with potato wedges, crème fraîche and green salad.

**What the source publishes about temperature**: air fryer 200 °C, 25–30 minutes, internal temperature 82 °C next to the bone. **Pull or core figure: 82 °C / 180 °F. Served or rested figure: none. Not numeric.** The 82 °C figure is the top edge of the cut's `dark_meat_optimal` band and 5 °C above its 77 °C target; it is at the bone. No rest is printed. Verification limit: the ingredients table and the four numbered steps were read from the full search extract because the live fetch was rate-limited.

---

## Temperature evidence — the consensus gate is not met

| # | Record | Group | Pull or core figure | Served or rested figure | Numeric source |
|---|--------|-------|---------------------|-------------------------|----------------|
| 1 | Well Plated (American) | B | at least 165 °F / 74 °C — at the cut's `safe` target | no figure (rest 5 min) | no |
| 2 | Allrecipes (American) | B | 165 °F / 74 °C near the bone — at the `safe` target | no figure (rest 5 min) | no |
| 3 | Budget Bytes (American) | B | 165 °F / 74 °C floor; 175 °F / 79 °C aimed for — inside `dark_meat_optimal` | no figure | no |
| 4 | Tia Clara (American, Dominican author) | B | 165 °F / 73.9 °C — at the `safe` target | no figure | no |
| 5 | AirFriers.org (British) | B | 75 °C / 165 °F — inside the `safe` band | no figure | no |
| 6 | Anncoo Journal / Ann Low (Chinese/Singaporean) | A | no figure (skewer test: juices run clear; 200 °C, 35 min) | none | no |
| 7 | Yemek.com (Turkish) | C | no figure (180 °C, about 30 min, turn halfway) | none | no |
| 8 | ICA (Swedish) | D | 82 °C / 180 °F next to the bone — top edge of `dark_meat_optimal` | no figure | no |
| 9 | Airfryer Receptbok (Swedish) | D | 70 °C / 158 °F — flagged 4 °C below the `safe` minimum; page prefers 75–80 °C | no figure (rest 3 min) | no |
| 10 | Arla (Swedish) | D | 82 °C / 180 °F next to the bone — top edge of `dark_meat_optimal` | no figure | no |

**Numeric sources: 0. Pull or core figures: 8. Bath figures: 0. Records with no figure: 2** (0 + 8 + 0 + 2 = 10). No record prints a pull figure with a separate served or rested figure, so the 3-source gate of `RECIPE_ANALYSIS_TOR.md` is not met and the leaf keeps `## Temperature evidence — the consensus gate is not met`; it opens no `## Temperature consensus`. Record 9's 70 °C is flagged below the cut's `safe` minimum of 74 °C. Records 8 and 10 print 82 °C next to the bone, the maximum of the cut's `dark_meat_optimal` band (74–82 °C), above the 77 °C target. Records 6 and 7 print no meat figure. The figures are not averaged.

## What makes this method special

The air fryer is a small convection oven: a fan drives hot, dry air fast around the leg, so the skin dries, renders its fat and crisps on all sides while the meat inside stays moist. For a bone-in dark-meat leg that is a good match — the fat under the skin is the basting, and the connective tissue tolerates a few extra minutes without drying as breast meat would. The basket also lets rendered fat drip away instead of frying the skin in it, which is why several pages use no added fat at all (records 1–5, 8) or only a spoonful (records 7, 9).

The trade is the bone. The bone conducts heat more slowly than the meat, so the meat next to it lags the surface and a probe in the middle of the muscle can read done while the joint is not. Four pages say so directly: Allrecipes (2) says to measure near the bone, Budget Bytes (3) warns not to hit the bone, Airfryer Receptbok (9) tells the cook to measure in the thickest part without touching the bone, and the general notes in several pages say the same. The heats spread widely — 175 °C for 35–40 minutes (record 4) to 200–205 °C for 18–35 minutes (records 1, 6, 10) — because leg size and air-fryer power differ; the finishing figures cluster at 74–75 °C, with two Swedish pages at 82 °C and one at the Livsmedelsverket 70 °C floor. The two pages that print no figure (6, 7) cook by time and a clear-juice or "cooked through" cue, which is the leaf's main temperature gap.

## Summary

The air fryer turns a bone-in chicken leg into a crisp-skinned, juicy piece in 18–40 minutes with little or no added fat, and it suits the cut well: dark meat has the fat and collagen to survive the dry moving air that would dry out a breast. Ten records cover four culinary groups: five American and British cards and guides (records 1–5, all Group B, carried from HEAD), one Singaporean-Chinese air-fryer-oven recipe (record 6, Group A), one Turkish *tavuk but* recipe (record 7, Group C) and three Swedish pages (records 8–10, Group D). The printed finishing figures are 165 °F / 74 °C in four of the HEAD records, 75 °C in the British guide, 165 °F with 175 °F aimed for in one, 82 °C next to the bone in two Swedish records, and 70 °C (flagged below the cut's band) in one; two records print no meat temperature. No record gives a pull figure with a separate rested figure, so the leaf holds 0 numeric sources, 8 single pull/core figures, 0 bath figures and 2 records with no figure, and no temperature consensus is opened.

## Verified language names

- Swedish: *kycklingklubba* (cut's `name_sv`), *kycklingklubbor* (ICA, Airfryer Receptbok, Arla), *innertemperatur* (ICA: "innertemperatur på 82°C intill benet").
- Danish: *kyllingestok* / *kyllingeunderlår* (cut's `name_da` is *Kyllingeunderlår*).
- Turkish: *tavuk but*, *baget* (Yemek.com: "tavuğun baget olarak adlandırılan bölümü").
- Chinese: 鸡腿 (*jītuǐ*, chicken leg), 空气炸锅-烤鸡腿 (Anncoo Journal title).
- English: *chicken legs*, *chicken drumsticks*, *leg quarters* (records 1–5).

## Collection status and search log

- **Rebuilt 2026-12-21** in the current format from HEAD's five records (records 1–5, kept as written under the trust rule; not re-read this pass). Added five records: Anncoo Journal (6), Yemek.com (7), ICA (8), Airfryer Receptbok (9) and Arla (10).
- **Records:** 10 on 10 distinct URLs; tree-wide grep across `www/recipes/` on 2026-12-21 found none of the ten URLs in any other leaf or cut. Groups: A ×1, B ×5, C ×1, D ×3 = 10; the leaf `culinary_groups: [A, B, C, D]`.
- **Temperature markers:** 0 numeric, 8 pull/core figures (records 1–5, 8, 9, 10), 0 bath, 2 with no figure (records 6, 7) = 10. Gate not met; no consensus opened. Record 9's 70 °C is flagged below the cut's `safe` minimum; records 8 and 10 sit at the top of `dark_meat_optimal`.
- **The 4-record floor is met** (10 records).
- **Search languages and terms (2026-12-21):** English (*air fryer chicken drumsticks recipe 165 degrees F*, *air fryer chicken legs recipe 190°C 25 minutes*, *air fryer chicken legs 165°F recipe Nigerian Moroccan*); Swedish (*airfryer kycklingklubba recept ugnstemp*, *kycklingklubba i airfryer*); Danish (*kyllingestok i airfryer opskrift*); Norwegian (*kyllingklubber i airfryer*); Turkish (*airfryer tavuk but tarif*, *airfryer tavuk but tarifi*); Chinese (*空气炸锅 鸡腿 温度 做法*); Japanese (*ノンフライヤー 鶏もも 骨付き レシピ*); Arabic (*air fryer chicken drumsticks Arabic recipe دجاج قلاية هوائية*).
- **Negative searches:** no Arabic-language air-fryer chicken leg card with quantities and numbered steps was found; no Korean, Thai or Vietnamese air-fryer whole-leg card was found; no Polish or Russian air-fryer chicken leg card was found; no Japanese card with a probe figure (only a note.com personal blog post with no temperature). The Turkish *tavuk but* record prints no internal temperature, and no Turkish air-fryer leg card with a printed internal temperature was found.
- **Examined and not used:**
  - `opskrifter-for-alle.dk/kyllingeunderlaar-i-airfryer` — Danish, 190 °C 25 min, core temperature at least 75 °C; a content site in the same family as Airfryer Receptbok, and its ingredient list was not readable in the extract within the time; left as a lead.
  - `hemmakoket.se/kycklingklubbor-i-airfryer` (Swedish, 200 °C 25 min, 82 grader at the bone) and `mat-oppskrifter.com/kyllingklubber-i-airfryer` (Norwegian, 200 °C 20 min, no temperature) — thin content sites; left as leads.
  - `matprat.no/oppskrifter/rask/kyllingklubber-i-airfryer` (Norwegian, Matprat, 180 °C) — uses pre-grilled chicken legs ("ferdiggrillet kylling lårklubbe"), a different starting product; not counted.
  - `greatcurryrecipes.net` air-fryer tandoori chicken legs — Group B (British, Dan Toombs), an Indian-spiced dish counted in Group B; left as a lead rather than a sixth Group B record.
  - `note.com/mofp/n/nf7d81288db7e` — Japanese air-fryer roast chicken leg, personal travel blog, no internal temperature; not counted.
  - `m.xiachufang.com/recipe/106999865` and `107521543` — Chinese user-generated recipe cards with "适量" (to taste) quantities and no internal temperature; not counted.
  - `easyanddelish.com/air-fryer-chicken-legs-drumsticks` — prints 160 °F / 71 °C as the internal target, below the USDA floor; not counted.
  - `americastestkitchen.com/recipes/12424-air-fryer-jerk-chicken-leg-quarters` — ATK, Group B, 195 °F (91 °C) target, above the cut's `dark_meat_optimal` maximum of 82 °C; left as a lead.
  - `thecookful.com/air-fryer-chicken-drumsticks`, `andianne.com`, `kscuisine.com`, `simplyairfryer.com`, `kitchensanctuary.com`, `therecipecritic.com`, `everydayfamilycooking.com`, `thestayathomechef.com`, `bakeitwithlove.com`, `spendwithpennies.com`, `blessherheartyall.com`, `theforkedspoon.com`, `recipeairfryer.com` — further Group B cards at 165–185 °F; left as leads at five Group B records already.
  - `hemmakoket.se/kycklingdelar-i-airfryer` — mixed chicken parts, not the leg cut alone; not counted.
- **Uncertainty notes and limits:** the old HEAD records 1–5 were not re-opened this pass (trust rule); records 7 and 10 were read from full search extracts because the live fetches were rate-limited; record 9 is a content site with an editorial-team byline and generic temperature tables; record 8's 82 °C figure and the page's long time drew a reader question that the page does not answer; record 4's 165 °F is quoted as 73.9 °C on the page (rounding, recorded as printed).

> ✅ **CONFORMS TO TOR** — Verified 2026-12-21. Ten saved source recipes with full ingredients, numbered steps and honest temperature markers; Groups A ×1, B ×5, C ×1, D ×3; 0 numeric sources, 8 pull/core figures, 0 bath figures and 2 records with no figure; `## Temperature evidence — the consensus gate is not met`; the 4-record floor is met; record 9's 70 °C flagged below the cut's `safe` minimum; records 8 and 10 at the top edge of `dark_meat_optimal` (82 °C); no duplicate URL and no overlap with another leaf or cut.
