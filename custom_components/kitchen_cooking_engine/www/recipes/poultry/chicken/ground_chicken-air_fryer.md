<!-- KCE:CUT_METHOD
type: cut_method
slug: ground_chicken
method: air_fryer
name: Ground Chicken × Air Fryer
category: poultry
meat: ground_poultry
cut_type: Ground
culinary_groups: [A, B]
rest_time_min: 2
rest_time_max: 3
carryover_temp_c: 2
-->
# Ground Chicken × Air Fryer — Recipe Temperature Research

> ✅ **STATUS: CONFORMS TO RECIPE_COLLECTION_TOR.md** — revalidated 2026-12-22

## Cut profile

Air-frying ground chicken uses the basket as a small, high-velocity convection oven. The fan drives hot, dry air over the mince, so the surface browns and the loose crumbles stay juicy without a skillet of oil. Because ground poultry is mixed through, every part of the mass must reach the target: there is no pink window and no carryover credit, so the probe goes into the centre of the thickest part and the tray or loaf is stirred or turned so the outside of the mass does not brown before the middle is cooked.

**Boundary.** The counted cut is **ground/minced chicken** (*kycklingfärs*): loose crumbles, a formed loaf, loose glazed mince, and mince-filled dishes air-fried as the finished dish (stuffed peppers, a scored mince slab cut into logs, filled samosas and puff pastry). The sibling cut `chicken_burger` owns minced chicken shaped into a patty or a plain ball; cards for air-fryer patties, burgers, meatballs, frikadeller, kotletter and kofta were seen this pass and logged as examined-and-not-used. The cut's HEAD records in `braise`, `grill` and `pan_fry` include patties and meatballs; they are kept under the trust rule. In records 6, 9 and 10 the mince filling is cooked on the hob and the air fryer cooks the wrapped pastry; in records 7 and 8 the mince cooks raw in the basket (stuffed peppers, scored slab).

**Overlaps.** No URL in this leaf is counted in any other leaf or cut in `www/recipes/` (tree-wide grep on 2026-12-22); all ten records were fetched and read on 2026-12-22.

**Temperature target and numeric convention.** The cut's single band, unchanged from HEAD, is `safe` (**74–77 °C, target 74 °C / 165 °F**; `usda_safe_c: 74`, `usda_safe_f: 165`). A *numeric source* prints a pull or core figure **and** a separate served or rested figure; a single internal figure is counted as pull/core; a sous-vide bath is a bath figure; a record with neither is counted as no figure. Every figure below 74 °C or above 77 °C is flagged. No record in this leaf prints a separate served or rested figure, so the leaf has 0 numeric sources and keeps `## Temperature evidence — the consensus gate is not met`.

**Probe placement**: insert the probe into the centre of the thickest part of the mince mass, loaf or filling, away from the basket wall or the parchment; for a loaf or a scored slab check the centre, not the crust. Pull at 74 °C (165 °F); figures above 77 °C are flagged.

## Styckesprofil

Air fryer ger snabb, jämn värme med hög lufthastighet. För kycklingfärs betyder det att färsen bryns och får färg på ytan samtidigt som den håller sig saftig, och att hela massan måste nå måltemperaturen eftersom färs är blandad rakt igenom. Lägg färsen i ett tunt lager eller i en form med bakplåtspapper och rör om en gång under tillagningen så att den bryns jämnt.

Formar du färsen till en limpa, till fyllda grönsaker eller till inbakade fickor tar ytan färg snabbt i den heta luften. Lägg ett bakplåtspapper i korgen och håll koll på ytan mot slutet. Mät i mitten av den tjockaste delen med en termometer och låt vila några minuter före servering.

## Source recipes

### 1. Air Fryer Ground Chicken (crumbles) — Laurie Fleming, Fork To Spoon (American)
**Inspired by**: Laurie Fleming, "How to Cook Ground Chicken in the Air Fryer (Juicy, 15 Min)", Fork To Spoon; https://forktospoon.com/how-to-cook-ground-chicken-in-air-fryer (fetched 2026-12-22; published 2023-07-18).
**Tradition**: American everyday air-fryer ground chicken, cooked as loose crumbles in a pan or liner and seasoned with salt, pepper, garlic powder and smoked paprika — **Culinary Group B**.
**Serves**: 4 · **Prep**: 5 min · **Cook**: 12 min (10–12 min for crumbles) · **Rest**: 2–3 min

**Temperature guidance**:
- Air fryer: 350 °F (177 °C), preheat 3–5 min
- Crumbles: 10–12 min at 350 °F, break up and stir at 5 minutes; patties 12–15 min, meatballs 10–12 min (both belong to the sibling `chicken_burger` cut)
- Internal target: 165 °F (74 °C) in the centre, measured with an instant-read thermometer; "go by a thermometer, not the color"

**Ingredients**
- 1 pound ground chicken (93% lean recommended)
- 1 teaspoon olive oil
- ½ teaspoon kosher salt
- ¼ teaspoon black pepper
- ½ teaspoon garlic powder (optional)
- ½ teaspoon smoked paprika (optional)

**Method**
1. Preheat the air fryer to 350 °F for 3–5 minutes.
2. Mix the ground chicken with the olive oil, salt, pepper, garlic powder and smoked paprika until just combined.
3. Press the mince into an air-fryer-safe pan or silicone liner so loose bits do not fall through the basket.
4. Air fry for 5–6 minutes, then break up the crumbles with a spatula.
5. Cook 5–8 minutes more, until the centre reaches 165 °F (74 °C).
6. Let rest 2–3 minutes and serve.

**Doneness cue**: 165 °F (74 °C) in the centre; colour alone is not a reliable sign. The page gives times for patties and meatballs too; only the crumble form is counted here.

### 2. Air Fryer Chicken Meatloaf — Valerie Skinner, Thyme & Joy (American)
**Inspired by**: Valerie Skinner, "Air Fryer Chicken Meatloaf", Thyme & Joy; https://thymeandjoy.com/air-fryer-chicken-meatloaf (fetched 2026-12-22; published 2022-10-17, updated 2024-03-26).
**Tradition**: American comfort-food meatloaf made with ground chicken, breadcrumbs, egg, Worcestershire sauce and a ketchup–brown-sugar glaze, "baked" in the air fryer — **Culinary Group B**.
**Serves**: 4 · **Prep**: 10 min · **Cook**: 20 min (timer set to 30 min; glaze at 15 min) · **Rest**: 5 min (card) / 5–10 min (text)

**Temperature guidance**:
- Air fryer: 350 °F, preheat 3–5 min; cook on parchment 30 minutes, brushing the glaze at the 15-minute mark
- Internal target: 165 °F (74 °C) when the meatloaf is cooked; use a kitchen thermometer
- Oven alternative: about 45 min at 350 °F

**Ingredients**
- 1 pound ground chicken (85 % meat / 15 % fat)
- 1 cup breadcrumbs, plain or seasoned
- ¼ cup minced onion
- 2 teaspoons minced garlic
- 1 tablespoon Worcestershire sauce (or steak sauce)
- 1 egg
- 1 teaspoon salt
- ½ teaspoon black pepper
- Glaze: ¼ cup ketchup, ¼ cup brown sugar, 1 tablespoon Worcestershire sauce (or steak sauce)

**Method**
1. Program the air fryer to 350 °F and let it preheat 3–5 minutes.
2. Mix the ground chicken, breadcrumbs, onion, garlic, Worcestershire sauce, egg, salt and pepper in a bowl without overworking, then form the mixture into a loaf shape by hand.
3. Place the raw loaf on a piece of parchment paper in the preheated basket and set the timer for 30 minutes.
4. Whisk the glaze ingredients; at the 15-minute mark brush the glaze over the top of the loaf.
5. Continue cooking for the remaining 15 minutes, or until the loaf reaches an internal temperature of 165 °F (74 °C).
6. Remove and let stand 5 minutes (the text says 5–10 minutes) before slicing.

**Doneness cue**: internal temperature 165 °F (74 °C). The loaf is uncovered; a loose foil tent may be added if the top browns too fast.

### 3. Air Fryer Chicken Meatloaf — Kate, Simply Low Cal (American)
**Inspired by**: Kate, "Air Fryer Chicken Meatloaf", Simply Low Cal; https://www.simplylowcal.com/air-fryer-chicken-meatloaf (fetched 2026-12-22; published 2026-01-02).
**Tradition**: American low-calorie meatloaf made from ground chicken breast, panko, egg and a ketchup–BBQ glaze, air-fried flat on parchment — **Culinary Group B**.
**Serves**: 4 · **Prep**: 10 min · **Cook**: 22 min · **Rest**: 5–10 min

**Temperature guidance**:
- Air fryer: 350 °F; 18–20 min, then glaze and 2–3 min more
- Internal target: 165 °F (74 °C) "or until the chicken is cooked through to 165F"
- Oven alternative: 375 °F, 20 min + glaze + 20 min, until 165 °F

**Ingredients**
- 1 pound ground chicken breast (or 98–99 % lean ground turkey)
- 1 small onion, very finely diced
- 2 cloves garlic, grated or finely minced
- ¼ cup plain panko breadcrumbs
- 1 egg
- 2 tablespoons finely diced parsley leaves
- 2 tablespoons ketchup
- 1 tablespoon Worcestershire sauce
- 1 teaspoon Italian seasoning
- 1 teaspoon salt
- ½ teaspoon ground black pepper
- Glaze: 1 tablespoon ketchup, 1 tablespoon BBQ sauce, 1 tablespoon brown sugar, 1 teaspoon apple cider vinegar

**Method**
1. Combine all the meatloaf ingredients in a bowl and mix well.
2. Preheat the air fryer to 350 °F.
3. Shape the mixture into a flat meatloaf on parchment paper lining the air fryer basket or tray.
4. Air fry at 350 °F for 18–20 minutes, or until almost cooked through; tent loosely with foil if it browns too quickly.
5. Combine the glaze ingredients; brush the glaze over the meatloaf and return it to the air fryer for 2–3 minutes, until the chicken is cooked through to 165 °F (74 °C).
6. Let cool 5–10 minutes, then slice and serve.

**Doneness cue**: 165 °F (74 °C) after the glazing step.

### 4. Air Fryer Chicken Mince Meatloaf — Rachel, Rachel's Recipe Pantry (British)
**Inspired by**: Rachel, "Air Fryer Chicken Mince Meatloaf (So Easy!)", Rachel's Recipe Pantry; https://rachelsrecipepantry.com/air-fryer-chicken-mince-meatloaf (fetched 2026-12-22; published 2025-01-21, updated 2025-07-04).
**Tradition**: British air-fryer chicken mince meatloaf, gluten-free, baked in a lined 1 lb loaf tin with egg and cornflour and seasoned with tarragon and paprika — **Culinary Group B**.
**Serves**: 4 · **Prep**: 10 min · **Cook**: 32 min · **Rest**: 5 min

**Temperature guidance**:
- Air fryer: 180 °C / 350 °F for about 32 minutes
- Internal target: at least 74 °C / 165 °F in the middle, checked with a meat thermometer
- Reheating leftovers: until it reaches an internal temperature of 165 °F (74 °C)

**Ingredients**
- 500 g chicken mince (ground chicken)
- 2 large eggs (or 3 medium)
- 3 tablespoons corn flour
- 1 teaspoon ground black pepper
- 1 onion, chopped
- 1 teaspoon salt
- 1 teaspoon tarragon
- 1 teaspoon paprika

**Method**
1. Fully line a 1 lb loaf tin. Fry the onion in a little oil on medium heat until softened and set aside.
2. In a bowl add the rest of the ingredients, then the onions; mix by hand and transfer to the loaf tin. Level the top with the back of a tablespoon and place in the air fryer.
3. Set the air fryer to 180 °C / 350 °F and cook for about 32 minutes. Check with a meat thermometer in the middle: it should be at least 74 °C / 165 °F.
4. Let it stand for 5 minutes before removing from the tin; slice and serve.

**Doneness cue**: at least 74 °C / 165 °F in the middle.

### 5. Air Fryer Honey Sriracha Fried Chicken Mince — Nathan Anthony, Cherrypick (British)
**Inspired by**: Nathan Anthony, "Air Fryer Honey Sriracha Fried Chicken Mince", Cherrypick; https://www.cherrypick.co/recipes/honey-sriracha-fried-chicken-mince (fetched 2026-12-22; published 2026-04-08).
**Tradition**: British air-fryer batch-cook mince: loose chicken mince browned in the tray, then glazed with honey, sriracha and soy sauce and crisped, served with rice and peas — **Culinary Group B**.
**Serves**: 4 · **Prep**: 10 min · **Cook**: 25 min total · **Rest**: none

**Temperature guidance**:
- Air fryer: 200 °C, preheat 3–5 min; 3–4 min, then 7–8 min after glazing
- Internal target: none printed; the page's cue is "golden, cooked through, and starting to crisp up"

**Ingredients**
- 500 g chicken mince, broken up (British 6 % fat mince named)
- 1 teaspoon olive oil
- 1 garlic clove, crushed
- 2 tablespoons runny honey
- 3 tablespoons sriracha
- 1 tablespoon soy sauce
- 1 teaspoon sesame oil
- 6 spring onions, finely sliced
- To serve: 440 g rice and 200 g peas or green vegetables

**Method**
1. Preheat the air fryer to 200 °C for 3–5 minutes. Put the olive oil, chicken mince and garlic on the air fryer tray and mix well so the garlic is evenly distributed.
2. Cook the mince for 3–4 minutes to start browning. Remove the tray, let it cool 2–3 minutes, then stir in the honey, sriracha and soy sauce.
3. Return the tray to the air fryer and cook for 7–8 minutes, stirring or shaking halfway, until the chicken is golden, cooked through and starting to crisp.
4. Stir in the sesame oil and spring onions; serve on its own or with rice and vegetables.

**Doneness cue**: golden, cooked through and crisping; no internal temperature is printed.

### 6. Ground Chicken Air-Fried Southwest Egg Rolls — Victoria Cook, Victoria Cook's Fork Full of Flavor (American)
**Inspired by**: Victoria Cook, "Ground Chicken Air-Fried Southwest Egg Rolls", Victoria Cook's Fork Full of Flavor; https://www.victoriacook.com/southwest-egg-rolls (fetched 2026-12-22; published 2025-03-20).
**Tradition**: American southwest-style egg rolls: ground chicken sautéed with cumin, chili powder and garlic, mixed with black beans, corn, cabbage, spinach and cheese, rolled in wrappers and air-fried — **Culinary Group B**.
**Serves**: 30 egg rolls · **Prep**: 30 min · **Cook**: 13 min · **Rest**: none

**Temperature guidance**:
- Air fryer: 380 °F, about 7 minutes then turn, 6–7 minutes more, depending on the fryer and desired crispiness
- Internal target: none printed; the filling is sautéed "until cooked" before rolling
- Oven comparison tested by the author: 375 °F, 11 min + turn + 5 min

**Ingredients**
- 1 lb ground chicken
- 2 teaspoons avocado or olive oil
- ½–1 jalapeño, seeded and finely chopped
- 3–4 cloves garlic, minced
- 1½ teaspoons cumin
- 1½ teaspoons chili powder
- ½ teaspoon garlic salt
- ¼–½ head red cabbage, finely sliced
- 2¼ cups baby spinach, chopped
- ½ red onion, diced
- 1 red pepper, diced
- 1 bunch cilantro, chopped and divided
- 15.5 oz can black beans, drained and rinsed
- 10 oz sweet corn
- 2 cups shredded cheese
- 2 packages egg roll wrappers
- Salt and pepper; cooking spray; water for sealing

**Method**
1. Heat a large pan with 2 teaspoons oil; add the garlic and jalapeño and sauté 1–2 minutes.
2. Add the ground chicken with half the garlic salt, cumin and chili powder; sauté until cooked, drain if needed and set aside.
3. Dice the red pepper and onion and chop the cabbage, spinach and cilantro; mix the vegetables with the remaining spices, then add the beans, corn, cheese and the cooked chicken and mix well.
4. Spray the air-fryer basket. Lay an egg roll wrapper as a diamond, add a couple of generous tablespoons of filling, fold the bottom point up, moisten the sides with water, fold the sides in and roll up; seal the tip with water. Repeat.
5. Line the egg rolls in the air-fryer pan without crowding. Cook at 380 °F for about 7 minutes, turn, and cook 6–7 minutes more.
6. Serve hot with salsa, sour cream and cilantro.

**Doneness cue**: crisp golden wrapper and a filling that was fully cooked in the pan; no internal temperature is printed.

### 7. Healthy Thai Chicken Stuffed Peppers (Air Fryer Recipe) — Sho, Hungry for Thai (Thai)
**Inspired by**: Sho, "Healthy Thai Chicken Stuffed Peppers (Air Fryer Recipe)", Hungry for Thai; https://hungryforthai.com/healthy-thai-chicken-stuffed-peppers-air-fryer-recipe (fetched 2026-12-22; published 2024-02-15, page updated 2025-04-22).
**Tradition**: Thai-inspired stuffed sweet peppers: raw ground chicken mixed with garlic, coriander, oyster sauce and light soy sauce, packed into halved peppers and air-fried, glazed with teriyaki — **Culinary Group A** (Thai dish call on a Thai recipe blog).
**Serves**: 3 · **Prep**: 15 min · **Cook**: 20 min · **Rest**: none

**Temperature guidance**:
- Air fryer: 356 °F (180 °C); 10 minutes, brush with teriyaki, then 10 minutes more
- Internal target: none printed; the page's cues are "10 minutes per round in the air fryer is usually perfect" and the baked alternative "until the filling is fully cooked"

**Ingredients**
- 400 g sweet peppers (or bell peppers), halved and seeded
- 425 g ground chicken
- ¼ cup (60 g) minced carrot
- 1 teaspoon (5 g) minced garlic
- 1 teaspoon (2 g) pepper powder
- 10 g chopped coriander (about 2 tablespoons)
- 2 tablespoons (30 ml) oyster sauce
- 2 tablespoons (30 ml) light soy sauce
- 2 tablespoons (30 ml) teriyaki sauce, for brushing

**Method**
1. Mix the ground chicken, garlic, black pepper, oyster sauce, soy sauce, minced carrot and chopped coriander in a bowl and set aside.
2. Wash and dry the peppers, cut them in half and remove the seeds.
3. Spoon the chicken mixture into each pepper (or pipe it with a piping bag), packing it tightly and smoothing the top.
4. Preheat the air fryer to 356 °F (180 °C). Place the stuffed peppers inside with space between them and air fry for 10 minutes.
5. Brush the peppers with teriyaki sauce; return to the air fryer and cook for another 10 minutes at 356 °F (180 °C).
6. Let cool slightly and serve.

**Doneness cue**: no internal temperature printed; the filling must be fully cooked (the page's oven alternative bakes 25–30 minutes at 375 °F "until the filling is fully cooked").

### 8. Air Fryer Chicken Seekh Kebab (scored mince slab) — Rachna Parmar, Rachna Cooks (Indian)
**Inspired by**: Rachna Parmar, "Air Fryer Chicken Seekh Kebab", Rachna Cooks; https://rachnacooks.com/air-fryer-chicken-seekh-kebab (fetched 2026-12-22; published 2025-08-13).
**Tradition**: Indian seekh kebab spice mix (onion, green chilli, ginger–garlic, cilantro, garam masala, chaat masala, Kashmiri chilli, chickpea flour) cooked as a 1-inch mince slab in a parchment dish and cut into logs after air-frying — **Culinary Group A**.
**Serves**: 11 skewers · **Prep**: 5 min · **Cook**: 18 min (14–16 min in the basket) · **Rest**: 30 min in the fridge if the mince is warm

**Temperature guidance**:
- Air fryer: 180 °C / 360 °F, preheat 3 minutes; 14–16 minutes
- Internal target: none printed; the cue is "till they are golden brown and cooked through"

**Ingredients**
- 500 g chicken mince (or 1 lb)
- 1 onion, finely chopped
- 2 green chillies, finely chopped
- 1½ tablespoons ginger–garlic, minced
- 2 tablespoons cilantro, chopped
- 1 teaspoon garam masala
- 1 teaspoon chaat masala (optional)
- ½ teaspoon pepper
- 1 teaspoon Kashmiri red chilli powder or paprika
- 2 tablespoons chickpea flour (besan), optional
- Salt to taste
- 1 tablespoon oil, for brushing

**Method**
1. Mix the chicken mince, onion, green chillies, ginger–garlic and cilantro in a bowl.
2. Add the chickpea flour, salt, pepper and spices and mix thoroughly by hand. Chill 30 minutes if the mixture is hard to handle.
3. Spread the seasoned mince in a 1-inch-thick layer in a shallow parchment-lined dish and score it vertically and horizontally.
4. Preheat the air fryer to 180 °C / 360 °F for 3 minutes; place the dish in the basket.
5. Air fry 14–16 minutes, brushing with oil at 4–5 minutes, until golden brown and cooked through.
6. Separate into logs and serve with mint chutney, lemon wedges and onion slices.

**Doneness cue**: golden brown and cooked through; no internal temperature is printed.

### 9. Air Fryer Keema Samosas — Anadi Misra, Cooking With Anadi (Indian)
**Inspired by**: Anadi Misra, "Air Fryer Keema Samosas", Cooking With Anadi; https://www.cookingwithanadi.com/recipes/air-fryer-keema-samosas (fetched 2026-12-22; published 2021-10-22).
**Tradition**: North Indian keema samosa: spiced minced chicken with carrots, peas and onions in a homemade maida–ajwain–ghee pastry, air-fried instead of deep-fried — **Culinary Group A**.
**Serves**: 4 samosas · **Prep**: 15 min · **Cook**: 32 min · **Rest**: 40 min dough rest; 1 hr 27 min total

**Temperature guidance**:
- Air fryer: 350 °F (177 °C); 20 minutes, turn, then 10–12 minutes more
- Internal target: none printed; the filling is cooked in the pan until "no longer pink" before filling; the air-fryer cue is golden brown and crisp
- The author's deep-fried samosa recipe is a separate card and is not counted here

**Ingredients**
- Dough: 1 cup (125 g) maida / all-purpose flour; 1 pinch ajwain; water as needed; 2–3 tablespoons (30 ml) ghee
- Filling: 1 tablespoon ghee; 1 pinch hing; 1 teaspoon cumin seeds; ½ cup (65 g) carrots, diced ⅓ inch; ½ cup (80 g) onions, chopped; 2 cloves garlic, minced; 1 inch (2.5 cm) piece ginger, grated; 8 oz (227 g) minced chicken; ½ teaspoon Kashmiri red chilli powder; 1 teaspoon ground coriander; ½ teaspoon garam masala; ¼ teaspoon turmeric; ½ cup (75 g) frozen peas; ¼ cup green onions, chopped; salt to taste

**Method**
1. Filling: heat ghee in a pan on medium heat, add cumin seeds and hing and sauté until reddish brown.
2. Add the ginger, garlic, carrots and onions and sauté until the vegetables start to turn brown, stirring so they do not burn.
3. Add the minced chicken and break down the large pieces.
4. Add the chilli powder, ground coriander, garam masala and turmeric; keep breaking up the mince.
5. When the chicken is no longer pink, add the peas, green onions and salt; splash in water if dry, then cool the filling completely.
6. Dough: mix the flour, ajwain and ghee until crumbly, add water to knead a smooth dough, cover with a damp cloth and rest 30–40 minutes.
7. Fill: place 2–3 tablespoons of keema in a cone of rolled dough, fold the edges with an overlapping seam and seal with water; brush the samosas with ghee.
8. Air fry in a single layer at 350 °F for 20 minutes, brush with more ghee after 10–12 minutes, turn and cook 10–12 minutes more, until golden brown and crisp.

**Doneness cue**: filling cooked until no longer pink in the pan; pastry golden brown and crisp after about 32 minutes in the air fryer.

### 10. Chicken Keema Puff Pastry (air-fryer method) — Molly Kumar, Easy Cooking with Molly (Indian)
**Inspired by**: Molly Kumar, "Chicken Keema Puff Pastry Recipe (Oven & Air-Fryer Method)", Easy Cooking with Molly; https://www.easycookingwithmolly.com/2021/09/chicken-keema-puff-pastry (fetched 2026-12-22; published 2021-09-17).
**Tradition**: Indian bakery-style keema puff: spiced ground chicken with onion, capsicum and curry powder between two squares of puff pastry, cooked in the air fryer — **Culinary Group A**.
**Serves**: 9 puffs · **Prep**: 15 min · **Cook**: 20 min (about 10 min per air-fryer batch) · **Rest**: none

**Temperature guidance**:
- Air fryer: preheat at 330 °F (166 °C) for 3 minutes; air fry 10 minutes per batch of 2–4 puffs
- Internal target: none printed; the filling is simmered until cooked on the hob and the air-fryer cue is golden-crisp pastry

**Ingredients**
- 1 packet puff pastry sheets (2 sheets)
- 1 cup chicken keema (ground chicken)
- 1 large onion, chopped
- 1 large capsicum (bell pepper), chopped
- ¼ cup mixed nuts, chopped (optional)
- 2 tablespoons light chili sauce (optional)
- 2 tablespoons olive oil, to cook the filling
- 1 egg, whisked, to seal and glaze
- Spices: 1 tablespoon curry powder, 1 teaspoon salt, 1 teaspoon chili powder

**Method**
1. Heat a non-stick pan, add the oil, then the onion and sauté until golden (about 2 minutes).
2. Add the chicken keema, spices and salt, sauté, cover and simmer on low heat until cooked (about 2 minutes), then open and sauté.
3. Add the capsicum, chili sauce and nuts (if using) and sauté 2–3 minutes; turn off the heat and cool completely.
4. Cut the thawed puff pastry into squares; place 1½ tablespoons of filling in the centre of one square, top with a second square, press and seal the sides and crimp with a fork. Poke a few holes on top and brush with whisked egg.
5. Air fryer: preheat at 330 °F for 3 minutes, line the basket with foil or parchment, place 2–4 uncooked puffs (not touching) and air fry for 10 minutes. Repeat for the rest.
6. Serve hot with ketchup or chutney.

**Doneness cue**: golden, crisp pastry and a filling simmered until cooked; no internal temperature is printed.

## Temperature evidence — the consensus gate is not met

| # | Record | Group | Pull or core figure | Served or rested figure | Numeric source |
|---|--------|-------|---------------------|-------------------------|----------------|
| 1 | Fork To Spoon / Laurie Fleming (American) | B | 165 °F / 74 °C in the centre | none printed (rest 2–3 min) | no |
| 2 | Thyme & Joy / Valerie Skinner (American) | B | 165 °F / 74 °C internal | none printed (stand 5–10 min) | no |
| 3 | Simply Low Cal / Kate (American) | B | 165 °F / 74 °C cooked through | none printed (cool 5–10 min) | no |
| 4 | Rachel's Recipe Pantry / Rachel (British) | B | at least 74 °C / 165 °F in the middle | none printed (stand 5 min) | no |
| 5 | Cherrypick / Nathan Anthony (British) | B | none printed; cue: golden, cooked through, starting to crisp | none | no |
| 6 | Victoria Cook (American) | B | none printed; filling sautéed until cooked in the pan, wrapper air-fried crisp | none | no |
| 7 | Hungry for Thai / Sho (Thai) | A | none printed; cue: filling fully cooked after two 10-minute rounds | none | no |
| 8 | Rachna Cooks / Rachna Parmar (Indian) | A | none printed; cue: golden brown and cooked through | none | no |
| 9 | Cooking With Anadi / Anadi Misra (Indian) | A | none printed; filling cooked until no longer pink in the pan, pastry golden and crisp | none | no |
| 10 | Easy Cooking with Molly / Molly Kumar (Indian) | A | none printed; filling simmered until cooked, pastry golden and crisp | none | no |

**Numeric sources: 0. Pull or core figures: 4 (records 1, 2, 3, 4). Bath figures: 0. Records with no figure: 6 (records 5, 6, 7, 8, 9, 10).** (0 + 4 + 0 + 6 = 10; each record counted once.) No record prints a pull figure with a separate served or rested figure, so the 3-source gate of `RECIPE_ANALYSIS_TOR.md` is not met and no `## Temperature consensus` is opened. The four figures all sit at the cut's `safe` floor and target (165 °F / 74 °C, record 4 as "at least 74 °C"); no record prints a figure below 74 °C or above 77 °C, so nothing is flagged. Air-fryer settings across the ten records range from 180 °C to 200 °C (roughly 330–400 °F), with one low puff-pastry setting at 330 °F (record 10) and the hottest at 400 °F (record 5). Six records print no meat temperature and rely on time, colour and texture cues; in records 6, 9 and 10 the mince is fully cooked in a pan before the air-fryer step, so the air-fryer temperature is a pastry control, not a meat endpoint. The figures are not averaged.

## What makes this method special

Air-frying ground chicken is a dry-heat bake in a small forced-convection chamber. The ten records fall into three shapes. **Loose mince**: records 1 and 5 spread the crumble or mince in a pan, liner or tray and stir once or twice, so the circulating air browns the outside while the middle cooks; record 5 then glazes with honey, sriracha and soy for a sticky, crisped batch-cook mince. **Loaf and slab**: records 2, 3, 4 and 8 press the seasoned mince into a loaf or a 1-inch scored slab; the air fryer forms a browned crust on the outside and keeps the lean interior moist, and all four rest 2–10 minutes before slicing or cutting. **Mince as a filling**: records 7 and 8 cook raw mince in the basket inside a pepper or scored slab, while records 6, 9 and 10 cook the keema or chicken–spice filling on the hob and use the air fryer to crisp pastry around it.

Because ground poultry is mixed through, the leaf's numeric evidence is thin: only records 1–4 print an internal figure, all at 165 °F / 74 °C. The other six rely on the filling being fully cooked in the pan before the air-fryer step or on golden-brown, cooked-through cues at 14–20 minutes. The one clear safety practice the pages share is a preheat (3–5 minutes at 330–350 °F, 3–5 minutes at 200 °C in record 5) and a check at the centre: the loaf cards instruct a thermometer check in the middle, and record 1 states that colour alone is not a reliable sign of doneness.

## Summary

Ten air-fryer records for ground chicken from two culinary groups: six Group B (four American — Fork To Spoon, Thyme & Joy, Simply Low Cal and Victoria Cook — and two British — Rachel's Recipe Pantry and Cherrypick) and four Group A (one Thai, Hungry for Thai, and three Indian — Rachna Cooks, Cooking With Anadi and Easy Cooking with Molly). Four records (1–4) print an internal figure, all 165 °F / 74 °C or "at least 74 °C", and six print none, so the leaf has 0 numeric sources, 4 pull/core figures, 0 bath figures and 6 records with no figure. No figure is flagged. Two records are loose mince (1, 5), three are loaves (2, 3, 4), record 8 is a scored mince slab cut into logs, and five are mince-filled or mince-cooked-in-the-basket dishes (6, 7, 8, 9, 10); no patty or plain meatball is counted here (they belong to `chicken_burger`). Groups C and D are absent.

## Verified language names

- English: *ground chicken* (records 1, 2, 3, 4, 6, 7), *ground chicken breast* (record 3), *chicken mince* (records 4, 5, 6, 7, 8), *minced chicken* (records 7, 8, 9), *chicken keema* / *keema* (records 9, 10).
- Swedish: the cut's `name_sv` is `Kycklingfärs`; no printed Swedish name appears in this leaf's counted records.
- Danish: the cut's `name_da` is `Hakket kyllingekød`; no printed Danish name appears in this leaf's counted records.
- No printed Chinese, Japanese, Korean, Turkish, Russian, Polish, Arabic or Hindi name for the cut appears in this leaf's counted records.

## Collection status and search log

- **New leaf, 2026-12-22.** Ten records fetched and read on 2026-12-22; no HEAD records existed for `air_fryer`.
- **Records:** 10 on 10 distinct URLs; tree-wide grep across `www/recipes/` on 2026-12-22 found no counted overlap with another leaf or cut and no duplicate inside the leaf. Headings 1–10; each record has a URL, fetch date, author or publication, tradition, group A–D, ingredients with quantities, numbered steps and a temperature or doneness note.
- **Temperature markers:** 0 numeric, 4 pull/core figures (records 1, 2, 3, 4), 0 bath, 6 with no figure (records 5–10) = 10. Gate not met; no consensus opened. No figure below 74 °C or above 77 °C. Records 6, 9 and 10 cook the mince in a pan before the air-fryer pastry step.
- **The 4-record floor is met** (10 records); Groups A ×4, B ×6.
- **Search languages and terms (2026-12-22):** English (*air fryer ground chicken recipe*, *air fryer minced chicken loose*, *air fryer chicken keema recipe 165°F*, *air fryer chicken meatloaf recipe 165*, *air fryer chicken stuffed peppers ground chicken*); Swedish (*kycklingfärs airfryer recept*, *"kycklingfärs" airfryer recept*); Danish (*kyllingefars airfryer opskrift*); Russian (*куриный фарш в аэрогриле рецепт*); Turkish (*air fryer chicken mince Turkish kıyma recipe*); Nigerian/African queries (*air fryer minced chicken Nigerian chicken keema recipe*, *air fryer chicken mince Nigerian Caribbean recipe ground chicken*).
- **Negative searches / unsearched gaps:** no Group C (African, Caribbean, Turkish, Middle Eastern) air-fryer ground-chicken dish was found — the queries returned non-air-fryer keema curries, whole-piece shawarma or patty cards. No Group D dish was found: Swedish and Danish queries returned patties and meatballs (*kycklingburgare*, *kyllingefrikadeller*, *frikadeller*), and the Russian query returned *котлеты в аэрогриле* patties; all are shaped patties or balls and belong to the sibling `chicken_burger` cut. No Chinese, Japanese, Korean or Thai-language air-fryer minced-chicken card came up beyond the Thai stuffed-pepper record 7. Polish, Norwegian and Finnish queries were not run and are unsearched gaps, not proven negatives.
- **Examined and not used:**
  - `https://airfryerkogebogen.dk/en/chicken-meatballs-in-the-air-fryer` — Morten Jensen, Danish air-fryer chicken meatballs (180 °C 15–20 min, core 75 °C); meatballs belong to `chicken_burger`, not counted here.
  - `https://www.enhimmelskmundfuld.dk/kyllingefrikadeller-airfryer` — Danish kyllingefrikadeller (no named author; 16 frikadeller, 180 °C); balls, and no author shown.
  - `https://airfryer-receptbok.se/kycklingburgare-i-airfryer` — Swedish kycklingburgare (patties, 13 min, 70 °C at the centre); patties belong to `chicken_burger`, and the 70 °C figure sits 4 °C below the cut floor.
  - `https://www.iamcook.ru/showrecipe/33543` — Светлана, *Куриные котлеты в аэрогриле* (Russian patties, breaded, air-fryer); patties belong to `chicken_burger`.
  - `https://www.simplylowcal.com/air-fryer-chicken-meatloaf`-related `https://www.simplylowcal.com/thai-inspired-lettuce-wraps/` — a skillet ground-chicken lettuce wrap, not an air-fryer card, not counted.
  - `https://airfryerchickenrecipes.com/air-fryer-ground-chicken` — air-fryer ground chicken crumbles (400 °F 5 + 3 min); no named author or publication shown, so not counted.
  - `https://blogs.meatigo.com/chicken-recipes/crispy-chicken-keema-samosa-recipe-air-fryer` — Meatigo (Prasuma) brand blog, keema samosa (74 °C at the thickest part printed); brand blog with no named human author, a 450 g product-led card, not counted.
  - `https://mateorecipes.blog/air-fryer-chicken-samosas` — mateorecipes.blog; no named author, AI-style template site, not counted.
  - `https://happietrio.com/chicken-keema-samosa` — Sharmila Kingsly, Indian chicken keema samosa (180 °C 12 min); a valid card held as a lead — the leaf already counts two keema-pastry cards (records 9 and 10) and one samosa card would repeat the same dish shape.
  - `https://loveonaplate.net/air-fryer-egg-rolls` — Lara Brooks, air-fryer chicken egg rolls (1 lb ground chicken, 12 wrappers); a valid look-alike held as a lead alongside record 6.
  - `https://www.coles.com.au/recipes-inspiration/recipes/air-fryer-chicken-samosas` — Coles / Patak's, chicken mince samosas; retailer-brand card without a named human author and the pastry system is Patak's, not counted.
  - `https://fitfoodiefinds.com/air-fryer-mediterranean-chicken-bites` (Emily Richter) and `https://forkliftkitchen.com/air-fryer-chicken-kofta` and `https://www.fooddolls.com/easy-chicken-kofta` — air-fryer ground-chicken bites and kofta; shaped balls/logs belong to `chicken_burger`, not counted.
  - `https://www.easycookingwithmolly.com/2025/03/air-fryer-keema-samosa` — Molly Kumar's second keema-samosa card built on leftover keema; same author and same dish shape as record 10, not counted twice.
  - `https://taste.co.za`, `https://www.theloveofspice.com/chicken-keema-masala`, `https://cloveandcumin.com/chicken-keema`, `https://halaal.recipes/recipes/details/8779/chicken-keema-mince` — keema recipes cooked on the hob, not air-fryer cards, not counted.
- **Uncertainty notes and limits:** records 3 and 4 are bylined by first name only ("Kate", "Rachel") with a named blog; the leaf accepts named blogs with a first-name byline as publication, and declares it here. Record 5 is a recipe on the Cherrypick platform (author Nathan Anthony, UK) with Sainsbury's product links and no printed meat temperature. Record 7's page shows a publish date of 2024-02-15 and an update of 2025-04-22; the air-fryer time is 20 minutes in two 10-minute rounds with no probe figure. Record 8 is titled seekh kebab but explicitly cooks the mince as a scored 1-inch slab, not logs; the boundary against `chicken_burger` (shaped mince) is declared in the Cut profile. Records 6, 9 and 10 cook the mince filling fully in a pan before the air-fryer step, so they carry the air-fryer method for the assembled dish, not for the meat endpoint. Records 1–4 do not say that a rested temperature was measured; the rests are printed times only.

> ✅ **CONFORMS TO TOR** — Verified 2026-12-22. Ten saved source recipes with full ingredients, numbered steps and honest temperature markers; Groups A ×4, B ×6; 0 numeric sources, 4 pull/core figures, 0 bath figures and 6 records with no figure; no figure outside the 74–77 °C band; gate not met, no consensus opened; no URL overlap in the tree.
