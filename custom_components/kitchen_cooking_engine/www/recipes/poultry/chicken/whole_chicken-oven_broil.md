<!-- KCE:CUT_METHOD
type: cut_method
slug: whole_chicken
method: oven_broil
name: Whole Chicken × Oven Broil
category: poultry
meat: chicken
cut_type: Whole
rest_time_min: 10
rest_time_max: 20
carryover_temp_c: 5
culinary_groups: [B, D]
-->
# Whole Chicken × Oven Broil — Recipe Temperature Research

> ✅ **STATUS: CONFORMS TO RECIPE_COLLECTION_TOR.md** — revalidated 2026-12-22

## Cut profile

Oven broiling a whole chicken means cooking the bird under the oven's top broiler element or oven grill function: direct radiant heat from above instead of the moving hot air of an oven roast. The bird is butterflied (backbone cut out), spatchcocked, or split in half and laid flat, so the breast and thighs sit at one depth and finish in 30 to 60 minutes rather than an hour or more. The skin blisters and browns quickly; the cook watches the colour closely, because the fat renders and the surface can scorch before the centre is done.

**Boundary.** This leaf counts whole chickens on the bone whose main and only cooking heat is the oven broiler / oven grill: butterflied, spatchcocked, split in half, or small whole poussins laid flat on the rack or in a pan (records 1–9 are 3–4 lb chickens; record 10 is 2–3 whole poussins, a declared small-bird boundary). Excluded: recipes that use only chicken pieces (breasts, thighs, legs, quarters) — those belong to the sibling chicken cut leaves (`chicken_breast*`, `chicken_thigh*`, `chicken_leg`, `chicken_wing`); minced chicken (`ground_chicken`, `chicken_burger`); whole-bird recipes roasted in the oven and merely finished under the broiler for colour or char (tandoori roast cards, glazed poussins) — those belong to `oven_roast` or `oven_bake`; and grill, charcoal-grill, rotisserie (`whole_roast`) and salt-bake recipes.

**What this leaf holds.** Ten records on ten distinct URLs from two culinary groups: Group B ×9 (records 1–9, all American publications) and Group D ×1 (record 10, Russian). All ten were fetched and read on 2026-12-22; this is a new leaf with no HEAD records. The records fall into three shapes: the test-kitchen method that pulls the breast early at 155 °F and relies on carryover (records 2 and 3, plus record 4 at 160 °F), the 165 °F joint/thigh family (records 5 and 6), and thigh-figure or colour-judged cards (records 1, 7, 8, 9, 10). Four records print no internal temperature at all.

**The cut's bands and numeric convention.** The cut carries two bands, unchanged from HEAD: `safe` (**74–77 °C, target 74 °C / 165 °F**) and `thigh_optimal` (**77–85 °C, target 79 °C / 175 °F**, recommended for the thigh). The breast is safe at 74 °C; the thigh is the slow part. Every printed internal figure **below 74 °C** or **above 85 °C** is flagged. A *numeric source* prints a pull (or core) figure **and** a separate served or rested figure; a single pull or core figure is counted as pull/core; a water-bath figure as a bath figure; a record with neither as no figure. **Numeric sources: 0. Pull or core figures: 6 (records 1–6). Bath figures: 0. Records with no figure: 4 (records 7–10)** (0 + 6 + 0 + 4 = 10; each record counted once). No record prints a served or rested figure, so the 3-source gate of `RECIPE_ANALYSIS_TOR.md` is not met and no `## Temperature consensus` is opened. Three figures are flagged below the 74 °C floor: records 2 and 3 (breast 155 °F / 68 °C, 6 °C below) and record 4 (deepest thigh and breast 160 °F / 71 °C, 3 °C below). Record 1's thigh figure (170–175 °F / 77–79 °C) sits at the lower end of the `thigh_optimal` band; records 5 and 6 print 165 °F / 74 °C, the `safe` target.

**Overlaps.** No URL in this leaf is counted in any other leaf or cut in `www/recipes/` (tree-wide grep, 2026-12-22), and there is no duplicate URL inside this leaf. Food Network's page for Alton Brown's "Broiled, Butterflied Chicken" (2013-10-30) is the same recipe as record 4 (altonbrown.com) and is counted once; copies of records 3 and 4 on other sites are listed under examined and not used. ATK cards 9479 (record 2) and 13545 (record 3) share the same butterflied, 155 °F-pull broiling technique.

**Probe placement**: insert an instant-read thermometer into the thickest part of the breast, clear of the bone, for the `safe` band, and into the thickest part of the thigh, away from the bone, for the `thigh_optimal` band. Under a hot broiler the carryover is large: ATK pulls the breast at 155 °F so that it finishes at 165 °F during the rest, and record 4 pulls the deepest thigh and breast at 160 °F. Colour and "juices run clear" (records 5, 7, 8, 9, 10) are cues, not measurements.

## Styckesprofil

Grillning i ugnens grilläge ger direkt strålningsvärme uppifrån i stället för den varma luften i en vanlig ugn. Fågeln läggs platt, utan ryggrad eller kluven i två halvor, och ytan bryns snabbt medan köttet inuti blir klart på kortare tid än vid rostning. Eftervärmen är stor, så mät i bröstet och i låret och ta ut fågeln hellre lite tidigare än för sent.

Vänd fågeln en gång så att båda sidorna får färg, och lägg den gärna på en bädd av lök eller grönsaker som fångar skyn. Appens mål är 74 °C i bröstet och 79 °C i låret; låt fågeln vila innan du skär upp den.

## Source recipes

### 1. Broiled Butterflied Chicken with Parmesan, Lemon, and Red Pepper Flakes — America's Test Kitchen (American)
**Inspired by**: America's Test Kitchen, "Broiled Butterflied Chicken with Parmesan, Lemon, and Red Pepper Flakes", America's Test Kitchen; https://www.americastestkitchen.com/recipes/786-broiled-butterflied-chicken-with-parmesan-lemon-and-red-pepper-flakes (published on the site 2007-08-22; originally in *Cook's Illustrated* September/October 1994; fetched and read 2026-12-22). Named publication; no author byline is shown on the page. Source strength: test-kitchen recipe with full quantities, numbered steps and a printed thigh temperature.
**Tradition**: American test-kitchen cooking — a 3-pound whole chicken butterflied, rubbed under the skin with lemon zest, garlic, red pepper flakes and salt, broiled skin side up then flipped, basted with pan drippings and topped with Parmesan and bread crumbs — **Culinary Group B** (American). Cut name used by the source: one whole chicken (3 pounds), butterflied.
**Serves**: 4 · **Prep**: not stated separately · **Cook**: 1¼ hours total (broil 12–15 min, about 15 min more, 3 min topping) · **Rest**: 10–15 min, covered with foil

**Temperature guidance** (as the source states it):
- Oven rack set so the chicken is no closer than 8 inches from the heating element
- Broil skin side up until the skin is rich brown, about 12–15 minutes; turn and continue broiling until an instant-read thermometer in the thickest part of the thigh registers **170 to 175 °F**, about 15 minutes longer
- Add the cheese topping and broil until golden, about 3 minutes; rest 10–15 minutes covered with foil

**Ingredients**
- 1 teaspoon minced lemon zest from ½ lemon
- 1 large clove garlic, minced
- Salt and ground black pepper
- ¼ teaspoon hot red pepper flakes
- 1 whole chicken (3 pounds), butterflied
- 1 teaspoon vegetable oil
- 2 tablespoons grated Parmesan cheese
- 1 tablespoon dry bread crumbs

**Method**
1. Mix the lemon zest, garlic, ½ teaspoon salt and pepper in a small bowl. Loosen the skin on each leg and thigh and rub the herb mixture under the skin; loosen the breast skin and rub the remaining mixture under it.
2. Transfer the chicken to a broiler pan skin side up; brush with oil and lightly season with salt and pepper; let stand while the broiler heats. Mix the cheese and bread crumbs and set aside.
3. Adjust the oven rack so the chicken is no closer than 8 inches from the heating element. Broil until the skin is rich brown, about 12–15 minutes. Turn the chicken over and continue to broil until an instant-read thermometer inserted into the thickest part of the thigh registers 170–175 °F, about 15 minutes longer.
4. Remove from the oven, turn skin side up, brush with pan drippings and sprinkle with the cheese mixture. Return to the oven and broil until the topping turns golden brown, about 3 minutes longer.
5. Remove the chicken from the oven, cover with foil and let rest 10–15 minutes. Carve and serve.

**Probe / doneness cue**: thickest part of the thigh registers 170–175 °F / 77–79 °C; no separate rested figure is printed. Rest 10–15 minutes, covered with foil.
**Boundary note**: whole 3-pound chicken, butterflied; the oven broiler is the only heat source.
**Source strength**: named publication (no author byline shown), full quantities, numbered steps, printed thigh temperature.

---

### 2. One-Hour Broiled Chicken and Pan Sauce — Lan Lam, America's Test Kitchen (American)
**Inspired by**: Lan Lam, "One-Hour Broiled Chicken and Pan Sauce", America's Test Kitchen; https://www.americastestkitchen.com/recipes/9479-one-hour-broiled-chicken-and-pan-sauce (published 2017-01-23; fetched and read 2026-12-22). Named author (test cook) and named publication. Source strength: test-kitchen recipe with full quantities, numbered steps and a printed breast pull temperature.
**Tradition**: American test-kitchen cooking — a 4-pound whole chicken butterflied, started skin side up in a preheated broiler-safe skillet under a cold broiler, then broiled until the breast reaches 155 °F, rested and served with a thyme-garlic pan sauce — **Culinary Group B** (American). Cut name used by the source: one 4-pound whole chicken, giblets discarded.
**Serves**: 4 · **Prep**: not stated separately · **Cook**: 1 hour total (broil 25 min, then 20–30 min more) · **Rest**: 15 min, uncovered

**Temperature guidance** (as the source states it):
- Adjust oven rack 12–13 inches from the broiler element; do not preheat the broiler
- Broil 25 minutes; rotate the skillet and continue to broil until the skin is dark golden brown and the thickest part of the breast registers **155 degrees**, 20–30 minutes longer
- If the skin is dark golden brown but the breast has not reached 155 degrees, cover the chicken with foil and continue to broil; monitor the final 10 minutes
- Rest uncovered 15 minutes; the page explains that carryover cooking is larger under a broiler, so the bird is pulled at 155 instead of 160 degrees

**Ingredients**
- 1 (4-pound) whole chicken, giblets discarded
- 1½ teaspoons vegetable oil
- Kosher salt and pepper
- 4 sprigs fresh thyme
- 1 garlic clove, peeled and crushed
- Lemon wedges

**Method**
1. Adjust an oven rack 12–13 inches from the broiler element (do not preheat the broiler). Place the chicken breast side down; cut through the bones on either side of the backbone with kitchen shears; trim and discard the backbone. Flip the chicken over and press on the breastbone to flatten it. Poke holes through the skin over the whole surface, about ¾ inch apart.
2. Rub ½ teaspoon oil over the skin and sprinkle with 1 teaspoon salt and ½ teaspoon pepper. Flip and sprinkle the bone side with ½ teaspoon salt and pepper. Tie the legs together with kitchen twine and tuck the wings under the breasts.
3. Heat the remaining 1 teaspoon oil in a broiler-safe 12-inch skillet over high heat until just smoking. Place the chicken in the skillet skin side up and transfer to the oven. Turn on the broiler and broil 25 minutes. Rotate the skillet and continue to broil until the skin is dark golden brown and the thickest part of the breast registers 155 degrees, 20–30 minutes longer.
4. Transfer the chicken to a carving board and let rest, uncovered, for 15 minutes. While it rests, stir the thyme sprigs and garlic into the pan juices and let stand 10 minutes.
5. Skim the fat from the pan juices, strain the sauce, season with salt and pepper, carve the chicken and serve with the pan sauce and lemon wedges.

**Probe / doneness cue**: thickest part of the breast 155 °F / 68 °C — flagged 6 °C below the cut's 74 °C floor; no separate rested figure is printed (rest 15 minutes uncovered, carryover expected).
**Boundary note**: whole 4-pound chicken, butterflied and broiled in a skillet; the broiler is the only heat source.
**Source strength**: named author, named publication, full quantities, numbered steps, printed breast pull temperature.

---

### 3. Broiled Chicken with Gravy — Steve Dunn, America's Test Kitchen (American)
**Inspired by**: Steve Dunn, "Broiled Chicken with Gravy", America's Test Kitchen; https://www.americastestkitchen.com/recipes/13545-broiled-chicken-with-gravy (published 2020-12-06; fetched and read 2026-12-22). Named author (test cook) and named publication. Source strength: test-kitchen recipe with full quantities, numbered steps and a printed breast pull temperature.
**Tradition**: American test-kitchen cooking — a 4-pound whole chicken butterflied and broiled skin side up in a hot skillet until the breast reaches 155 °F, rested, and served with a gravy built from the backbone, giblets and a roux — **Culinary Group B** (American). Cut name used by the source: one 4-pound whole chicken, giblets and neck reserved.
**Serves**: 4 · **Prep**: not stated separately · **Cook**: 1¾ hours total (broil 25 min, then 20–30 min more, gravy made alongside) · **Rest**: 15 min, uncovered

**Temperature guidance** (as the source states it):
- Adjust oven rack 12–13 inches from the broiler element; do not heat the broiler before putting the chicken in
- Broil 25 minutes; rotate the skillet and continue to broil until the skin is dark golden brown and the thickest part of the breast registers **155 degrees**, 20–30 minutes longer
- If the skin darkens before the breast reaches 155 degrees, cover the chicken with foil and continue to broil; monitor the final 10 minutes
- Rest uncovered 15 minutes; the page explains that carryover cooking has a bigger impact under a broiler, so the bird is pulled at 155 instead of 160 degrees

**Ingredients**
- 1 (4-pound) whole chicken, giblets and neck reserved
- 1½ teaspoons vegetable oil, divided
- 1½ teaspoons kosher salt, divided
- ½ teaspoon pepper
- 4 cups chicken broth, divided
- ½ onion, chopped fine
- 1 carrot, peeled and chopped fine
- 1 celery rib, chopped fine
- 4 sprigs fresh parsley
- 2 sprigs fresh thyme
- 1 garlic clove, crushed and peeled
- ¼ cup dry white wine
- 2 tablespoons unsalted butter
- 2½ tablespoons all-purpose flour

**Method**
1. Adjust an oven rack 12–13 inches from the broiler element (do not heat the broiler). Place the chicken breast side down; cut through the bones on either side of the backbone, cut the backbone into 1-inch pieces and reserve, and trim the excess fat and skin and reserve with the backbone. Flip the chicken and press on the breastbone with the heel of your hand to flatten it. Poke holes through the skin about ¾ inch apart.
2. Rub ½ teaspoon oil over the skin and sprinkle with 1 teaspoon salt and pepper. Flip and sprinkle the bone side with the remaining ½ teaspoon salt. Flip skin side up, tie the legs with kitchen twine and tuck the wings under the breasts. Heat the remaining 1 teaspoon oil in a broiler-safe 12-inch skillet over high heat until just smoking. Place the chicken in the skillet skin side up and transfer to the oven. Turn on the broiler and broil 25 minutes. Rotate the skillet and continue to broil until the skin is dark golden brown and the thickest part of the breast registers 155 degrees, 20–30 minutes longer.
3. While the chicken broils, make the gravy: bring 1 cup broth and the reserved giblets, neck, backbone and trimmings to a simmer in a large saucepan; cook until the liquid evaporates and the trimmings sizzle, about 12 minutes, then cook until a dark fond forms, 2–4 minutes longer. Reduce the heat to medium, add the onion, carrot, celery, parsley, thyme and garlic and cook until the onion is translucent, 7–8 minutes. Stir in the wine, then the remaining 3 cups broth, and simmer until the stock is reduced by half, about 20 minutes.
4. Strain the stock. Melt the butter in the empty saucepan, add the flour and cook until deep golden brown, 5–8 minutes. Whisk in the stock, bring to a simmer and simmer until thickened, about 5 minutes.
5. Transfer the chicken to a carving board and let rest, uncovered, for 15 minutes. Spoon the fat from the skillet drippings and whisk the drippings into the gravy; season the gravy. Carve the chicken and serve with the gravy.

**Probe / doneness cue**: thickest part of the breast 155 °F / 68 °C — flagged 6 °C below the cut's 74 °C floor; no separate rested figure is printed (rest 15 minutes uncovered, carryover expected).
**Boundary note**: whole 4-pound chicken, butterflied and broiled in a skillet; the broiler is the only heat source. Shares its broiling technique and 155 °F pull with record 2, with a different author and a gravy cooked alongside.
**Source strength**: named author, named publication, full quantities, numbered steps, printed breast pull temperature.

---

### 4. Broiled Butterflied Chicken with Gremolata — Alton Brown (American)
**Inspired by**: Alton Brown, "Broiled Butterflied Chicken with Gremolata", altonbrown.com; https://altonbrown.com/recipes/broiled-butterflied-chicken (published 2020-08-07; the same recipe appears on Food Network, "Broiled, Butterflied Chicken", 2013-10-30, https://www.foodnetwork.com/recipes/alton-brown/broiled-butterflied-chicken-recipe-1951266; fetched and read 2026-12-22 at altonbrown.com). Named author and named publication. Source strength: full recipe with quantities, numbered steps and a printed internal temperature.
**Tradition**: American home cooking — a 3- to 4-pound broiler/fryer chicken butterflied, filled under the skin with a garlic-lemon-parsley gremolata, broiled skin side down on a bed of onion, carrots and celery, flipped and broiled until the deepest meat reaches 160 °F, then served with a red-wine pan jus — **Culinary Group B** (American). Cut name used by the source: one 3- to 4-pound broiler/fryer chicken.
**Serves**: 4 to 6 · **Prep**: active time 30 min · **Cook**: total time 1 hour (broil 25 min, then 15–20 min more) · **Rest**: not stated (remove to a wire rack to rest)

**Temperature guidance** (as the source states it):
- Position the oven rack 8 inches (middle rack for most ovens) from the flame/coil and turn the broiler to high
- Broil the bird skin-side down on the vegetable bed for 25 minutes
- Flip, season the skin, and return to the oven until the deepest meat of the thigh and breast reaches **160 °F**, about 15–20 minutes more

**Ingredients**
- 1½ teaspoons black peppercorns
- 3 cloves garlic, minced
- 1½ teaspoons kosher salt, divided
- 1 large lemon, zested
- 1 teaspoon chopped parsley
- ¼ cup olive oil
- 1 medium onion, quartered
- 4 large carrots, cut into 3-inch chunks
- 3 stalks celery, cut into 3-inch chunks
- 1 (3- to 4-pound) broiler/fryer chicken
- 1 cup red wine
- 1 cup chicken broth

**Method**
1. Position the oven rack 8 inches from the flame/coil and turn the broiler to high.
2. Make the gremolata: coarsely grind the peppercorns in a mortar and pestle; work in the garlic and ½ teaspoon of the salt, then the lemon zest, parsley and 2 tablespoons of the oil into a rough paste.
3. Arrange the vegetables in a heavy roasting pan to make a bed for the bird.
4. Place the chicken breast-side down, cut the ribs down both sides of the backbone and remove it; open the chicken like a book and remove the keel bone. Turn breast-side up, press down on the breast and pull the legs towards you to butterfly it. Loosen the skin at the neck and thighs, distribute the garlic mixture under the skin (saving 2 teaspoons for the jus), drizzle the skin with oil and rub it in, and oil the bone side.
5. Place the bird skin-side down on the vegetable bed, sprinkle with ½ teaspoon salt, and broil 25 minutes.
6. Carefully flip the bird, season the skin with the remaining ½ teaspoon salt, and return to the oven until the deepest meat of the thigh and breast reaches 160 °F, about 15–20 minutes more.
7. Remove the bird to a wire rack over a paper-towel-lined sheet pan to rest. On the cooktop, add the wine and broth to the roasting pan, loosen the vegetables and reduce the liquid for 2 minutes or until reduced to 1 cup; strain the jus through a gravy separator, carve, and sauce the chicken with the jus and reserved gremolata.

**Probe / doneness cue**: deepest meat of the thigh and breast 160 °F / 71 °C — flagged 3 °C below the cut's 74 °C floor; no separate rested figure and no rest time are printed.
**Boundary note**: whole 3- to 4-pound chicken, butterflied; the broiler is the only heat source. The Food Network page is the same recipe and is not counted separately.
**Source strength**: named author, named publication, full quantities, numbered steps, printed internal temperature.

---

### 5. Broiled Chicken — Judith Jones, Epicurious (American book excerpt)
**Inspired by**: Judith Jones, "Broiled Chicken", Epicurious; https://www.epicurious.com/recipes/food/views/broiled-chicken-377843 (published on Epicurious 2011-12-09; excerpted from *The Pleasures of Cooking for One*, copyright © 2009 by Judith Jones, published by Knopf; fetched and read 2026-12-22). Named author and named publication. Source strength: full recipe with quantities, numbered steps and a printed internal temperature.
**Tradition**: American home cooking — a 3-pound chicken split in half (backbone removed), with a garlic, shallot, scallion, lemon-peel, parsley and tarragon undercoating pushed under the skin, broiled skin side down among carrot, parsnip, shallots and new potatoes, then turned and broiled skin side up — **Culinary Group B** (American). Cut name used by the source: one chicken, about 3 pounds, cut out of the backbone or halved.
**Serves**: not printed (one 3-pound chicken) · **Prep**: at least 1 hour marinating · **Cook**: about 35 min total (20 min first side + about 15 min second side) · **Rest**: 5 min

**Temperature guidance** (as the source states it):
- Preheat the broiler and set the pan on a rack about 6 inches under the broiler
- Broil skin side down, basting after 5 minutes with olive oil; after 20 minutes turn the chicken and broil the other side, basting with the pan juices, about 15 minutes longer
- The chicken should be done in 35 minutes; check by pricking deeply where the thigh attaches to the breast so the juices run clear; an instant-read thermometer plunged into that area should read **about 165°**
- Rest 5 minutes before serving

**Ingredients**
- 1 chicken, about 3 pounds
- *For the herbal undercoating:* 1 garlic clove, peeled; salt; 1 shallot; 1 scallion; about 2 strips lemon peel; a small handful of fresh parsley; 2–3 tablespoons fresh tarragon leaves, or 1 teaspoon dried; 2 tablespoons olive oil; freshly ground pepper
- *Accompanying vegetables:* 1 carrot; 1 parsnip; 2 shallots, or 2 thick slices of a small onion, peeled; 2 or 3 new potatoes; olive oil; salt

**Method**
1. Rinse the chicken and pat it dry thoroughly with paper towel. Chop the garlic, sprinkle it with ½ teaspoon salt and mash to a paste with the flat side of a large knife. Chop the shallot, scallion, lemon peel, parsley and tarragon, mix with the garlic, mince all together with the olive oil and add pepper generously.
2. At least 1 hour before cooking, prepare the chicken: cut out the backbone (or cut the chicken in half through the breastbone), loosen the skin from the breast, thighs and legs, and spread equal amounts of the undercoating under the skin of both halves, pushing it down onto the legs and thighs. Rub a little oil on the non-skin side, season all over with salt and pepper and refrigerate until ready to cook.
3. Preheat the broiler.
4. Peel the carrot and parsnip and cut them in half lengthwise; cut the shallots in half and the potatoes in thirds. Spread the vegetables on a roasting pan, oil and salt lightly. Place the chicken halves skin side down in the centre, with the vegetables around, on a rack about 6 inches under the broiler. Turn the vegetables now and then and tuck under the chicken any pieces that start to char. Baste after 5 minutes with a little olive oil. After 20 minutes turn the chicken and broil the other side, basting with the pan juices, about 15 minutes longer.
5. Check that the juices run clear where the thigh attaches to the breast; an instant-read thermometer in that area should read about 165°. Rest 5 minutes before serving with the roasted vegetables and pan juices.

**Probe / doneness cue**: about 165 °F / 74 °C at the point where the thigh attaches to the breast; juices run clear; rest 5 minutes. No separate rested figure is printed.
**Boundary note**: one whole 3-pound chicken, split in half or backbone removed; the broiler is the only heat source.
**Source strength**: named author (book excerpt), named publication, full quantities, numbered steps, printed internal temperature.

---

### 6. Chef John's Broiled Chicken — John "Chef John" Mitzewich, Allrecipes (American)
**Inspired by**: John Mitzewich (Chef John), "Chef John's Broiled Chicken", Allrecipes; https://www.allrecipes.com/recipe/238923/chef-johns-broiled-chicken (published 2014-08-06, updated 2026-07-08; fetched and read 2026-12-22). Named author and named publication. Source strength: full recipe with quantities, numbered steps and a printed thigh temperature.
**Tradition**: American home cooking — a 3-pound whole chicken cut in half with the backbone removed, salted and broiled skin side down over a single layer of sliced onion, turned every 7 minutes until caramelized and cooked through, finished with lemon juice and fresh oregano — **Culinary Group B** (American). Cut name used by the source: one 3-pound whole chicken, cut in half, backbone removed.
**Serves**: 6 · **Prep**: 10 min · **Cook**: 30 min · **Total**: 40 min · **Rest**: not stated

**Temperature guidance** (as the source states it):
- Preheat the oven broiler and set an oven rack about 7–8 inches from the heat source
- Cook the chicken in the preheated oven, turning every 7 minutes, until caramelized, no longer pink at the bone and the juices run clear, about 30 minutes
- An instant-read thermometer inserted into the thickest part of the thigh, near the bone, should read **165 degrees F (74 degrees C)**
- Garnish with freshly squeezed lemon juice and fresh oregano

**Ingredients**
- 1 small onion, sliced
- 1 (3-pound) whole chicken, cut in half, backbone removed
- Salt, as needed
- Freshly squeezed lemon juice and fresh oregano, to garnish

**Method**
1. Preheat the oven broiler; set an oven rack about 7–8 inches from the heat source.
2. Spread the onion slices in a single layer on the bottom of a baking dish. Season the chicken with salt and place the halves skin side down over the onion rings.
3. Cook in the preheated oven, turning every 7 minutes, until caramelized, no longer pink at the bone and the juices run clear, about 30 minutes. An instant-read thermometer inserted into the thickest part of the thigh, near the bone, should read 165 °F (74 °C).
4. Garnish with freshly squeezed lemon juice and fresh oregano.

**Probe / doneness cue**: thickest part of the thigh, near the bone, 165 °F / 74 °C; juices run clear; no separate rested figure is printed and no rest is stated.
**Boundary note**: one whole 3-pound chicken, cut in half with the backbone removed; the broiler is the only heat source.
**Source strength**: named author, named publication, full quantities, numbered steps, printed thigh temperature.

---

### 7. Herb Broiled Chicken — Danilo Alfaro, The Spruce Eats (American)
**Inspired by**: Danilo Alfaro, "Herb Broiled Chicken" (page title "Herb Broiled Spatchcock Chicken Recipe"), The Spruce Eats; https://www.thespruceeats.com/oven-roasted-spicy-spatchcocked-chicken-3953548 (published 2009-07-13, updated 2022-12-13; fetched and read 2026-12-22). Named author and named publication. Source strength: full recipe with quantities and numbered steps; no internal temperature is printed.
**Tradition**: American home cooking — two 2½–3-pound broiler chickens halved or spatchcocked, brushed inside and out with melted butter, rubbed with fresh tarragon and parsley, broiled skin side down about 8 inches from the heat, then turned and broiled until the skin is browned and the birds are cooked through — **Culinary Group B** (American). Cut name used by the source: 2 (2½- to 3-pound) broiler chickens, halved or spatchcocked.
**Serves**: 4 · **Prep**: 10 min · **Cook**: 50 min (30 min first side + 20 min second side) · **Rest**: 5–10 min, covered with foil

**Temperature guidance** (as the source states it):
- Preheat the broiler and place the chicken halves under it, skin side down, about 8 inches away from the heat source
- Broil for 30 minutes or until the chickens are nicely browned — the page says they should be halfway cooked at this point
- Turn over and broil for another 20 minutes or until the skin is nicely browned but not burnt and the chickens are completely cooked through
- Remove from the heat, cover with foil and let rest 5–10 minutes before serving
- No internal temperature figure is printed

**Ingredients**
- 2 (2½- to 3-pound) broiler chickens, halved or spatchcocked
- 2 tablespoons unsalted butter, melted
- 1 tablespoon finely chopped fresh tarragon
- 1 tablespoon finely chopped fresh parsley
- Kosher salt, to taste
- Freshly ground black pepper, to taste

**Method**
1. Preheat the broiler.
2. Brush the inside and outside of the chicken halves with the melted butter. Rub the inside and outside with the fresh herbs, then season to taste with kosher salt and black pepper.
3. Place the chicken halves under the broiler, skin side down, about 8 inches away from the heat source (the skin faces away from the heat). Broil for 30 minutes or until the chickens are nicely browned; they should be halfway cooked at this point.
4. Turn over and broil for another 20 minutes or until the skin is nicely browned but not burnt and the chickens are completely cooked through.
5. Remove from the heat, cover with foil and let the chicken rest 5–10 minutes before serving.

**Probe / doneness cue**: no internal temperature is printed; the cues are the browned skin, the 30 + 20 minute broil and the instruction that the birds are completely cooked through; rest 5–10 minutes.
**Boundary note**: two whole 2½–3-pound broiler chickens, halved or spatchcocked; the broiler is the only heat source. The page URL slug reads "oven-roasted-spicy-spatchcocked-chicken" but the title and method are broiled.
**Source strength**: named author, named publication, full quantities and numbered steps; no printed internal temperature.

---

### 8. Herbed Broiled Chicken — James Beard, James Beard Foundation (American)
**Inspired by**: James Beard, "Herbed Broiled Chicken", James Beard Foundation; https://www.jamesbeard.org/recipes/herbed-broiled-chicken (published 2016-05-16; fetched and read 2026-12-22). Named author and named publication (James Beard Foundation recipe feature on Beard's salt-free cooking). Source strength: full recipe with quantities and numbered steps; no internal temperature or time is printed.
**Tradition**: American home cooking — two broiling chickens split in half, their skin loosened and filled with a creamed butter, scallion, garlic, mushroom, parsley and Tabasco mixture, broiled bone-side up about 6–8 inches from the heat, turned midway and basted with pan juices until done — **Culinary Group B** (American). Cut name used by the source: 2 broiling chickens, split in half.
**Serves**: 4 · **Prep**: not stated separately · **Cook**: not stated (broiled, turning midway) · **Rest**: not stated

**Temperature guidance** (as the source states it):
- Preheat the broiler; put the chicken bone-side up on a broiling pan and place it about 6–8 inches from the heat
- Broil to the degree of doneness you prefer, turning it midway in the cooking and broiling it skin-side up until done
- Watch it carefully so the skin does not burn before the chicken is cooked through; baste with pan juices while broiling
- No internal temperature and no broiler time are printed

**Ingredients**
- 2 broiling chickens, split in half
- 2/3 cup scallions, finely chopped
- 2 cloves garlic, finely chopped
- 1/2 cup mushrooms, chopped
- 2 tablespoons parsley, chopped
- Freshly ground pepper, to taste
- 1 to 2 dashes Tabasco sauce (optional)
- 6 ounces (1½ sticks) butter, or a combination of butter and margarine

**Method**
1. Preheat the broiler.
2. Combine the scallions, garlic, mushrooms, parsley, pepper and Tabasco sauce (if using) and mix well. Cream the butter and combine it with the chopped mixture.
3. Carefully slide your fingers between the skin and the flesh of the chicken to loosen the skin and create a pocket. Insert pieces of the butter mixture all over, distributing it well under the skin.
4. Put the chicken bone-side up on a broiling pan and place it about 6–8 inches from the heat. Broil to the degree of doneness you prefer, turning it midway in the cooking and broiling it skin-side up until done. Watch it carefully so the skin does not burn before the chicken is cooked through. Baste the chicken with the pan juices while broiling.

**Probe / doneness cue**: no internal temperature or time is printed; the cues are the browned skin that does not burn before the meat is cooked through and the cook's preferred degree of doneness.
**Boundary note**: two whole broiling chickens, split in half; the broiler is the only heat source.
**Source strength**: named author, named publication, full quantities and numbered steps; no printed internal temperature.

---

### 9. Broiled Chicken — John Pleshette, John Pleshette's Meal of the Week (American)
**Inspired by**: John Pleshette, "Broiled Chicken", John Pleshette's Meal of the Week; https://johnpleshettemealoftheweek.com/recipes/broiled-chicken (published 2019-09-23; fetched and read 2026-12-22). Named author (personal recipe blog) and named site. Source strength: full recipe with quantities and a step-by-step method; no internal temperature is printed.
**Tradition**: American home cooking — a 3½-pound chicken split along the backbone and flattened, marinated skin side down with garlic, red-onion rings, rosemary, lemon juice and olive oil, broiled skin side down about 30 minutes, then turned skin side up for 10 minutes and 5 minutes more with the onions on top — **Culinary Group B** (American). Cut name used by the source: 1 (3½-lb) chicken, split along the backbone and breastbone removed.
**Serves**: not printed (one 3½-pound chicken) · **Prep**: 10 min plus at least 1 hour marinating · **Cook**: about 45 min (30 + 10 + 5 min) · **Rest**: not stated

**Temperature guidance** (as the source states it):
- Preheat the broiler and set the rack at the appropriate distance from the heat; the author's own broiler is very hot, so he sets the rack at the very bottom of the oven and tells the cook to gauge the distance for their broiler
- Arrange the chicken skin side down in a large frying pan and broil for about 30 minutes or until nicely brown
- Turn the chicken skin side up, salt and pepper, and broil another 10 minutes until the skin starts to crisp; arrange the onions on top and broil another 5 minutes or until the onions brown
- No internal temperature is printed

**Ingredients**
- 1 (3½-lb) chicken
- 1 large red onion
- 4 garlic cloves
- 2 lemons
- Fresh rosemary, and parsley for garnish
- Olive oil
- Salt and pepper

**Method**
1. Split the chicken along the backbone, leaving the breast intact. Press down hard with the flat of your hands and use a small sharp knife to remove the breastbone (or have your butcher do it).
2. Lay the chicken skin side down in a bowl or large frying pan. Season with salt and pepper. Peel and roughly chop the garlic; scatter and press into the chicken. Peel and slice the onion into rings and spread over the chicken. Scatter the rosemary branches over the chicken, squeeze the juice of one lemon over it and drizzle generously with olive oil. Cover and allow to marinate for at least an hour before cooking.
3. Preheat the broiler and set the rack at the appropriate distance from the heat.
4. Arrange the chicken skin side down in a large frying pan and place in the oven; push the onions to the sides. Broil for about 30 minutes or until the chicken is nicely brown.
5. Turn the chicken skin side up, salt and pepper, and broil another 10 minutes until the skin starts to crisp. Using tongs, arrange the onions on top of the chicken and broil another 5 minutes or until the onions brown.
6. Scatter with chopped parsley and serve with lemon wedges.

**Probe / doneness cue**: no internal temperature is printed; the cues are the browned skin, the crisped skin and the 30 + 10 + 5 minute broil; no rest time is stated.
**Boundary note**: one whole 3½-pound chicken, split along the backbone and flattened; the broiler is the only heat source.
**Source strength**: named author, full quantities and numbered steps; no printed internal temperature.

---

### 10. Цыплятки-корнишоны в твороге под грилем — Елена Шурахова, Gastronom.ru (Russian)
**Inspired by**: Елена Шурахова (Elena Shurakhova), "Цыплятки-корнишоны в твороге под грилем", Gastronom.ru; https://www.gastronom.ru/recipe/22061/cyplyatki-kornishony-v-tvoroge-pod-grilem (published 2025-09-14; fetched and read 2026-12-22). Named author (site user profile) and named publication. Source strength: full recipe with quantities and a three-step method; no internal temperature is printed.
**Tradition**: Russian home cooking — 2–3 small whole poussins (цыплята-корнишоны) flattened with the backbone cut out, coated in a curd-cheese (творог), walnut, basil, dill, lemon, garlic and olive-oil marinade, and cooked on a rack under the oven grill mode (or grill with convection) with a drip tray below until the juices run clear — **Culinary Group D** (Russian). Cut name used by the source: цыплята-корнишоны (poussins/Cornish hens), 2–3 birds.
**Serves**: 1 (as printed on the page) · **Prep**: 30 min marinating · **Cook**: 1 h 30 min total; about 20 min under the grill · **Rest**: about 5 min

**Temperature guidance** (as the source states it):
- Turn the oven to grill mode (можно гриль с горячим воздухом — grill with convection is also possible); place a tray at the bottom to catch the dripping juices
- Put the poussins on the rack and cook until clear juice appears, about 20 minutes; the page notes that an ordinary chicken instead of poussins will need a longer time
- Let the meat rest about 5 minutes before serving
- No internal temperature is printed; the cue is the clear juice

**Ingredients**
- 2–3 poussins (цыплята-корнишоны)
- *For the marinade:* 200 g tvorog (curd cheese, fat content not more than 9%); 100 g walnuts; a bunch of basil; a bunch of dill; half a lemon; 1–2 garlic cloves; 3 tablespoons olive (or vegetable) oil; salt and pepper

**Method**
1. Prepare the poussins for even cooking: with a sharp knife cut out the backbone of the bird lying breast down, press it and open it like a book; cut off the outer wing tips.
2. Make the marinade: finely chop the herbs, add the tvorog mashed with a fork, the chopped walnuts, garlic pressed through a press, lemon juice and oil; season with salt and pepper. Rub the marinade over the poussins and leave for 30 minutes.
3. Turn the oven to grill mode (grill with hot air can also be used). Put a tray at the bottom to collect the dripping juices. Place the poussins on the rack and cook until clear juice appears, about 20 minutes. If you use an ordinary chicken instead of poussins, the cooking time will increase. Let the meat rest about 5 minutes before serving.

**Probe / doneness cue**: no internal temperature is printed; the cue is clear juice from the bird after about 20 minutes under the grill; rest about 5 minutes.
**Boundary note**: 2–3 whole poussins (цыплята-корнишоны, small young chickens) flattened and cooked under the oven grill — a declared small-bird boundary for this leaf. Main and only heat is the oven grill mode.
**Source strength**: named author, named publication, full quantities and a three-step method; no printed internal temperature.

---

## What makes this method special

Oven broiling is the fastest way to cook a whole chicken in the oven: butterflied or split flat, the bird sits under direct radiant heat and finishes in about 30 to 50 minutes, with far more carryover than a roast. The ten records show that the hard part is the same breast-versus-thigh gap as other whole-chicken methods, solved in four ways:

- **Pull the breast early and let carryover finish it.** ATK's two cards (records 2 and 3) start the chicken in a preheated skillet under a cold broiler, broil 25 minutes, rotate the skillet, and pull when the breast reads 155 °F, resting 15 minutes uncovered. They explain that 155 °F instead of 160 °F is chosen because carryover is larger under a broiler. Alton Brown (record 4) also broils skin-side down for 25 minutes and then until the deepest thigh and breast reach 160 °F.
- **Cook to the dark-meat figure.** ATK's earlier card (record 1) keeps the bird in a broiler pan and broils until the thickest part of the thigh registers 170–175 °F, then tops with Parmesan and crumbs for 3 minutes.
- **Cook to 165 °F at the joint or thigh.** Judith Jones (record 5) broils halves skin side down for 20 minutes and about 15 minutes on the second side, probing where the thigh meets the breast to about 165 °F; Chef John (record 6) turns the halves every 7 minutes and cooks to 165 °F in the thigh near the bone.
- **Judge by colour, skin and juices.** Records 7–10 print no internal temperature at all: the Spruce Eats herb-broiled card (record 7) uses 30 + 20 minutes and "completely cooked through"; James Beard's herbed card (record 8) says "until done" and warns not to let the skin burn; John Pleshette (record 9) uses 30 + 10 + 5 minutes and browning; the Russian poussin card (record 10) cooks about 20 minutes in oven grill mode until the juices run clear.

The gear and rack height differ in the same way. Most cards put the bird 6–13 inches from the element; ATK's 2017/2020 cards use a 12–13 inch rack and a 12-inch broiler-safe skillet so the legs start ahead of the breast, while the older ATK card floors the rack at 8 inches. The 2009 Spruce Eats card and the 2019 personal-blog card both warn that the cook must know their own broiler.

## Verified language names

- Russian: *цыплята-корнишоны* (poussins/Cornish hens — record 10 title and ingredient list), *цыплёнок* (chicken — record 10 steps), *под грилем* (under the grill — record 10 title), *творог* (curd cheese — record 10 title), *духовка* (oven — record 10 step 3). The cut's `name_sv` is `Hel kyckling` and `name_da` is `Hel kylling`.
- English: *whole chicken* (records 1–6, 9), *broiler/fryer chicken* (records 4, 7), *broiling chickens* (record 8), *broiled* / *broiler* / *broil* (records 1–9).
- No printed Swedish or Danish name for the cut appears in this leaf's counted records; Swedish *hel kyckling* is the cut's `name_sv` and is not printed on any counted page.

## Summary

Ten oven-broiled whole-chicken records on ten distinct URLs, from two culinary groups: Group B ×9 (records 1–9, all American publications — three America's Test Kitchen cards, Alton Brown, Judith Jones on Epicurious, Chef John on Allrecipes, The Spruce Eats, the James Beard Foundation and John Pleshette's blog) and Group D ×1 (record 10, Elena Shurakhova's poussins under the oven grill on Gastronom.ru). All ten are new records fetched and read on 2026-12-22; this is a new leaf with no HEAD records.

The temperature evidence is six single internal figures and four records with no figure: records 1–6 print a pull or core figure (record 1 thigh 170–175 °F / 77–79 °C; records 2 and 3 breast 155 °F / 68 °C; record 4 deepest thigh and breast 160 °F / 71 °C; records 5 and 6 165 °F / 74 °C), and records 7–10 print no internal temperature. No record prints a separate served or rested figure, so the leaf has 0 numeric sources and keeps `## Temperature evidence — the consensus gate is not met`. Three figures (records 2, 3, 4) are below the cut's 74 °C floor and are flagged; record 1's thigh figure is inside the `thigh_optimal` band; records 5 and 6 sit at the `safe` target. Groups A and C are absent from this leaf; the searches run found no qualifying Group A or C whole-bird oven-broil card.

## Temperature evidence — the consensus gate is not met

| # | Record | Group | Pull or core figure | Served or rested figure | Bath figure | Numeric source |
|---|--------|-------|---------------------|-------------------------|-------------|----------------|
| 1 | America's Test Kitchen (US publication) | B | thigh 170–175 °F / 77–79 °C in the thickest part | none printed (rest 10–15 min, covered with foil) | none | no |
| 2 | America's Test Kitchen / Lan Lam (US) | B | breast 155 °F / 68 °C — flagged 6 °C below the 74 °C floor | none printed (rest 15 min uncovered, carryover expected) | none | no |
| 3 | America's Test Kitchen / Steve Dunn (US) | B | breast 155 °F / 68 °C — flagged 6 °C below the 74 °C floor | none printed (rest 15 min uncovered, carryover expected) | none | no |
| 4 | altonbrown.com / Alton Brown (US) | B | deepest thigh and breast 160 °F / 71 °C — flagged 3 °C below the 74 °C floor | none printed (rest on a wire rack; rest time not stated) | none | no |
| 5 | Epicurious / Judith Jones (US book excerpt) | B | about 165 °F / 74 °C where the thigh attaches to the breast | none printed (rest 5 min) | none | no |
| 6 | Allrecipes / John "Chef John" Mitzewich (US) | B | thigh 165 °F / 74 °C near the bone | none printed (no rest stated) | none | no |
| 7 | The Spruce Eats / Danilo Alfaro (US) | B | none printed; cues are browning and "completely cooked through" | none printed (rest 5–10 min) | none | no |
| 8 | James Beard Foundation / James Beard (US) | B | none printed; cue is "until done", skin browned but not burnt | none printed | none | no |
| 9 | John Pleshette's Meal of the Week / John Pleshette (US) | B | none printed; cues are browning, crisped skin and time | none printed | none | no |
| 10 | Gastronom.ru / Елена Шурахова (Russian) | D | none printed; cue is clear juices and about 20 min under the grill | none printed (rest about 5 min) | none | no |

**Numeric sources: 0. Pull or core figures: 6 (records 1–6). Bath figures: 0. Records with no figure: 4 (records 7–10)** (0 + 6 + 0 + 4 = 10; each record counted once). No record prints a pull or core figure together with a separate served or rested temperature, so the 3-source gate of `RECIPE_ANALYSIS_TOR.md` is not met and no `## Temperature consensus` is opened.

**What the figures say.** Six records print one internal figure each and they fall into three families. ATK's two later cards (records 2 and 3) pull the breast at 155 °F / 68 °C and rely on the 15-minute rest to carry it to the safe target; both are flagged 6 °C below the cut's 74 °C floor. Alton Brown (record 4) pulls the deepest thigh and breast at 160 °F / 71 °C — flagged 3 °C below the floor. Judith Jones (record 5) and Chef John (record 6) print 165 °F / 74 °C, the cut's `safe` target. ATK's earlier card (record 1) prints the highest figure, 170–175 °F / 77–79 °C in the thigh, at the lower end of the cut's `thigh_optimal` band. The four colour-judged cards (records 7–10) print no internal figure. None of the figures is above the 85 °C top of the band, the figures are not averaged, and no consensus is claimed.

## Collection status and search log

- **New leaf, written 2026-12-22.** Ten records fetched and read on 2026-12-22.
- **Records:** 10 on 10 distinct URLs; tree-wide grep across `www/recipes/` on 2026-12-22 found no counted URL overlap with any other leaf or cut and no duplicate inside this leaf. Food Network's page for Alton Brown's "Broiled, Butterflied Chicken" (2013-10-30) is the same recipe as record 4 (altonbrown.com) and is counted once; copies of records 3 and 4 on other sites are listed below.
- **Temperature markers:** 0 numeric, 6 pull/core figures (records 1–6), 0 bath figures, 4 with no figure (records 7–10) = 10. Gate not met; no consensus opened. Three figures are flagged below the 74 °C floor (records 2, 3, 4); none is above 85 °C.
- **The 4-record floor is met** (10 records); the 8–10 target is met.
- **Search languages and terms (2026-12-22):** English (*broiled whole chicken recipe broiler spatchcock*, *spatchcocked chicken under broiler recipe*, *butterflied chicken broiler recipe whole chicken*, *broiled chicken halves whole chicken recipe oven broiler*, *broiled whole chicken recipe Serious Eats Martha Stewart New York Times*, *broiled whole chicken recipe oven rack broiler pan 165 degrees*, *broiled chicken recipe Epicurious Bon Appetit Saveur*); Swedish (*hel kyckling grillad i ugn*, *grillad hel kyckling ugn*); Russian (*цыпленок табака под грилем духовка рецепт*); German (*ganzes Hähnchen unter dem Grill Backofen Grillfunktion Rezept*); Greek (*κοτόπουλο στη σχάρα του φούρνου ολόκληρο συνταγή*); Turkish (*tavuk fırın ızgara bütün tarifi*); French (*poulet entier grillé au four gril recette*); Arabic/Levantine (*دجاج مسحب بالفرن تحت الشواية*, *musahab chicken recipe broiled oven whole chicken Lebanese*).
- **Negative searches / unsearched gaps:** no qualifying Group A (Chinese, Thai, Vietnamese, Japanese, Korean, Indian, Filipino, Indonesian) whole-bird oven-broil record was found in the searches run — the East and Southeast Asian whole-chicken cards found are oven roasts, poached/steamed, salt-baked, air-fried or charcoal-grilled, not broiler cooks (UK/US air-fryer and tandoori cards found were air-fried or roasted, not broiled). No qualifying Group C (Turkish, Arabic, Levantine, Egyptian, Persian, African, Caribbean) whole-bird oven-broil record was found in the searches run — the Levantine and Egyptian results were oven roasts (musakhan/farouj) or cut pieces, and Turkish oven results were roasted birds or pieces. Greek, Turkish, German, French and Swedish queries returned oven-roast cards (140–230 °C), charcoal-grill cards, air-fryer cards, or single-part recipes. Chinese-language, Japanese-language, Danish and Norwegian queries were not completed. The one Group D record is small whole poussins under the oven grill; no full-size Russian whole-chicken oven-broil card was found (Russian "цыплёнок табака" cards are pan-fried or oven-baked).
- **Examined and not used:**
  - `https://www.foodnetwork.com/recipes/alton-brown/broiled-butterflied-chicken-recipe-1951266` (Alton Brown, 2013-10-30) — same recipe as record 4; counted once at altonbrown.com. `https://www.eatlikenoone.com/alton-browns-broiled-butterflied-chicken.htm` (2021-01-11) and `http://www.beantownbaker.com/2010/05/alton-browns-broiled-butterflied.html` — copies of the same recipe; not counted.
  - `https://meatsbeetsandbubbles.com/spatchcocked-chicken-and-gravy` (2023-06-19) — copies ATK's broiled chicken with gravy (record 3); not counted.
  - `https://www.americastestkitchen.com/recipes/483-simple-broiled-chicken` (2007-08-22, chicken cut into 2 thighs, 2 drumsticks and 2 breast pieces) and `https://www.americastestkitchen.com/recipes/484-simple-broiled-chicken-breasts` — single-part chicken; boundary, not counted.
  - `https://www.allrecipes.com/recipe/218126/basic-broiled-chicken-breasts`, `.../279908/easy-broiled-chicken-breasts`, `.../279906/simple-broiled-chicken-breasts`, `.../80827/easy-garlic-broiled-chicken`, `.../19135/broiled-herb-butter-chicken`, `.../178862/broiled-chicken-breasts-with-herbs-carrots-and-red-potatoes` — single-part chicken (breasts or thighs); not counted.
  - `https://howtocookmeat.com/recipes/broiled-quartered-chicken` (2019-04-25) — chicken cut into quarters; not counted.
  - `https://www.bonappetit.com/recipe/oven-barbecued-chicken` (Claire Saffitz, 2018-08-14) — 8 bone-in thighs and/or drumsticks; not counted. `https://www.bonappetit.com/story/grill-chicken-with-your-broiler` (2022-05-27) — technique article on pieces; not counted.
  - `https://masalaandchai.com/whole-roasted-tandoori-chicken` (2023-11-20), `https://thatspicychick.com/whole-roasted-tandoori-chicken` (2021-11-21), `https://www.theloveofspice.com/how-to-make-whole-chicken-tandoori-whole-tandoori-chicken-recipe` (2020-11-20), `https://www.mamtaskitchen.com/recipe/whole-tandoori-chicken` (2003-09-10, edited 2023) — whole-bird tandoori cards roasted at 200–425 °C and broiled or charred only at the end; the main cook is roast/bake (`oven_roast`/`oven_bake` boundary), not counted.
  - `https://thetaboulibowl.wordpress.com/2019/01/15/lebanese-oven-roasted-chicken`, `https://bistrobadia.de/en/musakhan-levantine-roast-chicken` (2020-02-07), `https://addictedtotahini.com/middle-eastern-roasted-chicken` (2020-09-08), `https://cosetteskitchen.com/how-to-roast-whole-chicken` (2021-03-04), `https://littlesunnykitchen.com/musakhan` (2022-05-10), `https://urbanfarmandkitchen.com/musakhan-sumac-chicken` (2023-02-23) — oven roasts or cut pieces; not counted.
  - `https://www.abelandcole.co.uk/recipes/barbecue-spatchcock-chicken`, `https://www.abelandcole.co.uk/recipes/sizzling-spanish-spatchcock-chicken` — oven/BBQ hybrid roast-grills; not counted.
  - `https://www.epicurious.com/recipes/food/views/whole-roast-chicken-372468` (2011-12-09) — oven roast; not counted.
  - `https://vinboxen.se/recept/helgrillad-kyckling-i-ugn` (2024-08-31), `http://receptfavoriter.se/recept/grillad-kyckling.html` (2012-07-02), `https://receptfavoriter.se/recept/grillad-kyckling-i-ugn-med-oerter-och-groensaker.html` (2008-09-19), `https://www.smakaarvidnordquist.se/recept/hel-kyckling-i-ugn-spatchcock-chicken` (2025-05-23), `https://www.ica.se/recept/grillad-hel-kyckling-720548` (2016-04-27), `https://www.bjarefagel.se/recept/grillad-hel-kyckling/` (2020-07-13), `https://pernillaelmquist.se/grillad-kyckling-som-skoter-sig-sjalv` (2013-05-06), `https://www.weber.com/SE/sv/grillrecept/poultry/hel-grillad-kyckling-med-örtkryddor/weber-1999631.html` (2020-05-12) — Swedish cards are oven roasts at 180–225 °C, charcoal-grill cards, or rotisserie (Weber, rotisserie belongs to `whole_roast`); not counted.
  - `http://www.gastronom.ru/recipe/25745/cypljata-tabaka` (2026-05-14) — poussins baked on a rack at 180 °C, oven bake/roast; not counted. `https://volshebnaya-eda.ru/kollekcia-receptov/cyplenok-tabaka-v-duxovke` (2024-12-04) — flattened poussin baked under a plate and weight at 250 °C, oven-roast/press hybrid; not counted. `https://www.edimdoma.ru/retsepty/55092-bystrye-kury` (2013-06-04) — poussins baked then glazed under the grill for the last 10 minutes; broiler is only a finish, not counted. `https://www.iamcook.ru/showrecipe/36763`, `https://food.ru/recipes/262782-cyplenok-tabaka-v-aerogrile`, `https://lefood.menu/recipes/tsyplenok-tabaka-v-aerogrile/`, `http://1000.menu/cooking/106583-cyplenok-tabaka-v-aerogrile` — air-fryer recipes; not counted.
  - `https://www.netto.de/rezepte/ganzes-gegrilltes-haehnchen` — German kettle/charcoal-grill whole chickens; not counted. `https://eat.de/rezept/ganzes-haehnchen-im-backofen` (2023-06-01), `https://plany.de/rezept/ganzes-haehnchen-im-backofen` (2026-12-09), `https://julesmenu.de/ganzes-haehnchen-im-backofen/` (2025-12-08), `https://thomassixt.de/rezept/brathaehnchen` (2019-05-28), `https://instakoch.de/ganzes-haehnchen-aus-dem-backofen/` (2026-09-15), `https://gewuerze-boomers.de/blogs/rezepte/haehnchen-im-backofen` — German oven roasts at 140–230 °C; not counted.
- **Groups represented:** B ×9 (records 1–9), D ×1 (record 10); `culinary_groups: [B, D]`. Groups A and C are absent.
- **Boundary notes:** records 1–9 are whole chickens (3–4 lb) butterflied, spatchcocked or split in half, cooked with the oven broiler or oven grill as the only heat source. Record 10 is 2–3 whole poussins (young chickens) flattened and cooked under the oven grill mode — a declared small-bird boundary.
- **Overlaps:** no URL in this leaf is counted in any other leaf or cut in `www/recipes/` (tree-wide grep, 2026-12-22); no duplicate URL inside this leaf. Same-recipe copies and the Food Network URL of record 4 are listed above and counted once.
- **Uncertainty notes and limits:** record 1 has no author byline on the page (ATK publication; original magazine date 1994, web date 2007-08-22). Records 2 and 3 share the same broiling technique and 155 °F pull figure (different authors and years; the 2020 card adds gravy and names the backbone stock). Record 4's altonbrown.com page has no rest time printed, and the same recipe is dated 2020-08-07 there and 2013-10-30 on Food Network. Record 5 is a book excerpt: the book copyright is 2009 and the Epicurious page date is 2011-12-09. Record 6's page was updated 2026-07-08 (original 2014-08-06). Record 7's URL slug reads "oven-roasted-spicy-spatchcocked-chicken" while the page title and method are broiled, and it prints no internal temperature. Record 8 gives no time and no temperature ("until done"). Record 9 is a personal blog by a named author; it gives no internal temperature and no rest time. Record 10 is a site-user recipe on Gastronom.ru with a named author profile; the page prints "Порций: 1" (serves 1) and gives no internal temperature. The 155–160 °F pulls (records 2–4) are below the cut's 74 °C floor and are flagged, not corrected; the ATK cards state carryover as the reason for pulling lower. No page says that a 155–160 °F breast pull is safe without its rest.

> ✅ **CONFORMS TO TOR** — Verified 2026-12-22. Ten saved source recipes with full ingredients, quantities and numbered steps; Groups B ×9 and D ×1; 0 numeric sources, 6 pull/core figures (records 1–6), 0 bath figures and 4 records with no figure (records 7–10) = 10; three figures below the 74 °C floor flagged (records 2, 3, 4); no URL overlap in the tree; gate not met (`## Temperature evidence — the consensus gate is not met`), no consensus opened; the 4-record floor and the 8–10 target are met.
