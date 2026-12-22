<!-- KCE:CUT_METHOD
type: cut_method
slug: chicken_thigh_bone_in
method: poach
name: Chicken Thigh (Bone-in) × Poach
category: poultry
meat: chicken
cut_type: Dark Meat
culinary_groups: [A, B, C, D]
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 3
-->
# Chicken Thigh (Bone-in) × Poach — Recipe Temperature Research

> ✅ **STATUS: CONFORMS TO RECIPE_COLLECTION_TOR.md** — revalidated 2026-12-22

## Cut profile

The counted cut is the bone-in chicken thigh — the upper leg with the femur in place, sold in Sweden as *kycklinglår med ben* (the cut's `name_sv`), in Turkey as chicken *but* (bone-in pieces), and in China and Southeast Asia as bone-in chicken thighs for white-cut, *kou shui ji* and Hainanese chicken rice. The boneless thigh is the separate sibling cut `chicken_thigh`; cards that print boneless thighs without a bone-in option are counted here only as declared boundaries. Poaching is the gentlest wet-heat method for the bone-in thigh: the pieces sit under water, thin broth or seasoned stock held at a bare simmer (or finished off the heat in the covered pot), so the meat stays juicy, the skin stays smooth, and the bone gives flavour to the liquid, which is often kept as broth.

**Method boundary.** `poach` here is the bone-in thigh cooked fully submerged in water or a thin broth at a bare simmer — very little surface agitation, a gentle "just shimmers" heat, an off-heat rest and often an ice-water bath — and served with the broth, a separate sauce or a dressing. The sibling `chicken_thigh_bone_in-boil.md` leaf holds the full-flavoured broth boils (US how-tos that start from a rolling boil and simmer hard, and the Turkish *terbiyeli tavuk haşlama* cards cooked in a rolling boil or a pressure cooker); the Turkish card counted here (record 8) is the one that prints the rule *su kaynamaz* ("the water does not boil") and holds the pot at a bare shimmer. `simmer` and `braise` are thighs finished in a sauce; `steam` is vapour only; `sous_vide` is a sealed bath. Declared boundaries: record 3's thighs are deboned before cooking but the bones are retained and cooked in the pot (the meat is cooked on its bone as far as the card allows); record 4's recipe card is boneless, and the author's explicit statement that "skin-on, bone-in chicken thighs" can be used is counted as technique guidance only; record 7 is poached first and finished 5–10 minutes under a hot broiler to crisp the skin (declared against `oven_broil`); record 8's cut name is *but* with a whole-chicken alternative and the bone state of the pieces is not printed (declared against `chicken_thigh`, which holds boneless thighs); record 2 is poached then stir-fried, and only the poaching stage is counted; record 6 cooks the rice in the poaching broth in a separate rice cooker (one-pot poach, no shared pot with the rice). Every one of the eight record URLs was checked with grep across `www/recipes/` on 2026-12-22: the four old URLs stand only in this leaf, the four new URLs stand nowhere else in the tree, and no URL is repeated inside the leaf.

**What this leaf holds.** Eight records from all four culinary groups: Group A ×4 (the three old Asian-diaspora records — a Hainanese-style poach, a Thai twice-cooked gai kem and a Singaporean/Taiwanese-inspired scallion-ginger poach — and a new Hainanese chicken and rice card), Group B ×2 (the old American poached-chicken-thighs technique card and a new American lemon-and-white-wine poached thigh with small potatoes), Group C ×1 (a new Turkish *tavuk haşlama* technique card that insists the water never boils) and Group D ×1 (a new Swedish chef's Sichuan *kou shui ji*-style poached thigh, *Munvattnande kyckling*). The 4-record floor is met. Groups C and D are thin at one record each and the negative searches are logged below.

**Numeric convention.** For this cut a numeric source states a pull (or core-check) figure and a separate served or rested temperature. A single pull or core figure without a separate rested figure is a pull/core figure, not a numeric source. **Numeric sources: 0. Pull or core figures: 2 (records 4 and 6). Bath figures: 0. Records with no figure: 6 (records 1, 2, 3, 5, 7, 8)** (0 + 2 + 0 + 6 = 8). No record prints a pull figure with a separate served or rested figure, so the 3-source gate of `RECIPE_ANALYSIS_TOR.md` is not met and this leaf keeps `## Temperature evidence — the consensus gate is not met` with no `## Temperature consensus`.

**The cut's bands and what the figures say.** The cut's `safe` band is **74–77 °C, target 74 °C / 165 °F** (`usda_safe_c: 74`, `usda_safe_f: 165`) and its recommended level `dark_meat_optimal` is **74–85 °C, target 79 °C / 175 °F** (`target_c: 79`, `max_c: 85`), with a declared rest of 5–10 minutes and 3 °C carryover. Two records print a meat figure. Record 4 (Laura Fuentes) states an internal temperature of **175 °F**, which is exactly the `dark_meat_optimal` target (79 °C), for the boneless card she says can also be made with bone-in skin-on thighs. Record 6 (smellylunchbox) tells the cook to check that the thighs "should reach 160F–165F"; **160 °F (about 71 °C) sits 3 °C below the 74 °C floor and is flagged**, while 165 °F sits on the floor — the lower figure is the author's "slightly pink by the bone is ready" instruction, recorded as printed and not averaged. Two further figures are not meat endpoints and are recorded as such: record 2 (Hot Thai Kitchen) gives a **poaching-water temperature of 175–185 °F (80–85 °C)** — the medium, not the meat — and record 8 (Gonca) quotes the Turkish Ministry of Agriculture's catering hygiene guide, **"minimum 3 minutes at 80 °C" or "minimum 10 minutes at 70 °C"** for mass catering, and states that no numeric home figure is given (the 70 °C lower bound is flagged below the 74 °C floor; the 80 °C figure is inside the band). Record 5 prints oil temperatures of 130 and 170 grader for its chilli oil only. Records 1, 2, 3, 5 and 7 print no meat temperature; their cues are time, residual heat, an ice-water bath and clear juices.

**Probe placement**: insert the probe into the thickest part of the thigh muscle, parallel to the bone and at least 1 cm away from it; a probe against the bone reads false-low because the bone heats slower than the meat. Pull at 74 °C (165 °F) as the floor, or at 77–85 °C for the collagen-softened dark-meat texture of the `dark_meat_optimal` band (target 79 °C), and rest 5–10 minutes.

**Carried records and overlaps.** The four old HEAD records (Umami Days, Hot Thai Kitchen, Tiffy Cooks, Laura Fuentes) and their URLs are kept under the trust rule. The URL of record 3 is also named in the sibling `chicken_thigh-poach.md` only as examined bone-in guidance (not counted there); no URL overlap exists. The sibling `chicken_thigh_bone_in-boil.md` names the Turkish *gonca.com* card among examined pages, but it is not counted there and its URL stands in no other leaf; the fetched page prints a named author (Gonca Kaplan) and a full recipe, so it is counted here as record 8.

## Styckesprofil

Pochering sjuder köttet försiktigt i vätska. För den här detaljen betyder det att benet håller igen värmen och skinnet ska bli krispigt, och metoden ställer därför krav på att värmen hålls jämn och att ytan inte bränns innan mitten är klar.

Håll vätskan under kokpunkten så att köttet blir mört utan att tråda sig. Mät i den tjockaste delen och låt köttet vila före servering.

## Source recipes

### 1. Poached Chicken Hainanese-Style — Connie Veneracion, Umami Days (Filipino author; Hainanese dish)

**Inspired by**: Connie Veneracion, "Poached Chicken Hainanese-Style", Umami Days; https://cooking.umamidays.com/poached-chicken-hainanese-style/ (published 31 July 2023 per search metadata; old record kept under the trust rule, fetched 2026-10-24). Named author (Connie Veneracion, home cook and writer, Umami Days). Source strength: full ingredients with quantities, numbered steps and a printed method note.
**Tradition**: Hainanese-style poached chicken cooked in a Filipino kitchen — bone-in chicken thighs rubbed with rock salt, ginger and scallion, poached in a bone-broth and Shaoxing-wine liquid at "very little surface agitation", rested 10 minutes off the heat and brushed with sesame oil — **Culinary Group A** (Hainanese dish call on a Filipino author's site; declared).
**Cut name used**: 3 large bone-in chicken thighs with the back portion attached.
**Serves**: 3 · **Prep**: 10 min · **Cook**: 30 min · **Rest**: 10 min

**Ingredients**
- 3 large bone-in chicken thighs with back portion attached; 3 tbsp rock salt; 2 tbsp chopped ginger; 2 tbsp chopped scallions
- 4 cups chicken bone broth; 1/4 cup Shao xing rice wine; 1 two-inch knob ginger; 4–5 garlic cloves; 6 scallion stalks; salt to taste
- 1 tbsp sesame seed oil; cooked rice; 1 head broccoli; 1 cucumber

**Method**
1. Rub chicken with rock salt, chopped ginger and scallions; rinse and drain.
2. Put broth, rice wine, sliced ginger, garlic and scallions in a deep pan. Bring to a boil and boil uncovered 5 minutes; season to taste.
3. Submerge thighs. When the liquid returns to a boil, reduce heat until there is very little surface agitation; cover and poach 10 minutes.
4. Turn off heat and leave covered another 10 minutes in residual heat.
5. Remove chicken, brush skin with sesame oil and rest 10 minutes. Reheat liquid and cook broccoli in it 5 minutes; serve with rice and cucumber.

**What the source publishes about temperature**: no internal temperature is printed. The cues are 10 minutes poaching at very little surface agitation plus 10 minutes off the heat in the covered pan. The author explicitly says, "It's poach, not simmer." **Pull or core figure: none. Served or rested figure: none. Not numeric. No figure.**
**Boundary note**: bone-in thighs with the back portion attached — the bone-in cut.

---

### 2. Thai Grandma's Twice Cooked Chicken (Gai Kem) — Pailin Chongchitnant, Hot Thai Kitchen (Thai)

**Inspired by**: Pailin Chongchitnant, "Thai Grandma's Twice Cooked Chicken", Hot Thai Kitchen; https://hot-thai-kitchen.com/gai-kem-v2/ (old record kept under the trust rule, fetched 2026-10-24). Named author (Pailin Chongchitnant, chef and cookbook author). Source strength: full ingredients with quantities and numbered steps for the poach and the stir-fry.
**Tradition**: Thai-Chinese family *gai kem* — bone-in chicken thighs (and one small breast) poached in a garlic, ginger and lemongrass water held at a very gentle 175–185 °F, cooled and torn, then stir-fried with palm sugar, soy and black pepper — **Culinary Group A** (Thai).
**Cut name used**: 4 bone-in chicken thighs, 1 small breast (670 g total weight).
**Serves**: not stated · **Prep**: not stated · **Cook**: about 20–30 min poaching · **Rest**: cooling to room temperature, time not stated

**Ingredients**
- Poaching: 4 bone-in chicken thighs; 1 small breast (670 g total); 3 garlic cloves; 8 ginger slices; lemongrass tops if available; 1/2 tsp salt
- Stir-fry: 6 garlic cloves; 4 ginger slices; 1 tbsp + 1 tsp chopped palm sugar; 1 1/2–2 tbsp soy sauce; salt as needed; a dash black soy sauce; 1/4 tsp black pepper; optional chopped cilantro
- Optional sauce: 2 tbsp chopped ginger; 2 garlic cloves; 2 Thai chilies; 2 tbsp chopped cilantro stems; 2 tbsp soy sauce; 2 tbsp lime juice; 1/2 tsp sugar

**Method**
1. For the optional dipping sauce, pound ginger, garlic, chilies and cilantro stems; mix with soy sauce, lime juice and sugar.
2. Put chicken, ginger, garlic and optional lemongrass in a pot; cover with cold water and stir in salt.
3. Heat to a very gentle simmer with steam and only a few gentle bubbles; do not boil. The author states the poaching-water temperature **175–185 °F (80–85 °C)**.
4. Poach about 20–30 minutes, remove and cool; tear into bite-size pieces.
5. Stir-fry garlic and ginger, add palm sugar, then chicken, sauces and pepper. Toss until liquid is absorbed and the chicken caramelizes; serve with rice.

**What the source publishes about temperature**: the published 175–185 °F (80–85 °C) is the **poaching-water temperature**, not an internal chicken temperature. **Pull or core figure: none (poaching water 80–85 °C, at the top of `dark_meat_optimal`). Served or rested figure: none. Not numeric. No figure.**
**Boundary note**: the card covers the poaching stage, not a poached-only dish — the chicken is finished in a stir-fry (declared against `stir_fry`); only the poach is counted.

---

### 3. Scallion Ginger Poached Chicken (With Soup!) — Tiffy Cooks (Singaporean/Taiwanese-inspired)

**Inspired by**: Tiffy, "Scallion Ginger Poached Chicken (With Soup!)", Tiffy Cooks; https://tiffycooks.com/scallion-ginger-poached-chicken-with-soup/ (old record kept under the trust rule, fetched 2026-10-24). Named author (Tiffy, Tiffy Cooks). Source strength: full ingredients with quantities and numbered steps.
**Tradition**: Singaporean/Taiwanese-inspired home poach — skin-on thighs deboned with the bones kept and layered skin-side up over their bones with scallion, garlic, ginger and white pepper in hot chicken stock, gently simmered until tender, brushed with sesame oil and served with a ginger-scallion oil and a *kai dong* sauce — **Culinary Group A** (Singaporean/Taiwanese dish tradition; declared).
**Cut name used**: 8 chicken thighs skin-on, deboned but keep the bones! (deboned in the kitchen with the bones cooked in the pot — declared boundary).
**Serves**: 4 · **Prep**: not stated · **Cook**: 20 min total (12–15 min poaching plus optional 10–15 min broth simmer after chicken removal) · **Rest**: not stated

**Ingredients**
- 8 skin-on chicken thighs, deboned but bones retained; bones from thighs
- 3 green onions; 5 garlic cloves; 3 slices fresh ginger; 1/4 tsp white pepper; 1.5 tbsp soy sauce; 5 cups hot chicken stock (1.2 L); 1 tsp sesame oil for brushing
- Ginger-scallion oil: 3 green-onion stalks; 1 tbsp grated ginger; 1/4 tsp salt; 2 tbsp neutral oil
- Kai dong sauce: 1 1/2 tbsp Four Season Scallion Sauce; 1 tbsp Golden Shallot Oil; 1 1/2 tbsp chicken stock

**Method**
1. Debone the thighs, retaining the bones. Put bones in a pot and layer thighs skin-side up; add green onion, garlic, ginger, white pepper and soy sauce.
2. Add hot chicken stock. Bring to a gentle simmer, not a rapid boil, and cook 12–15 minutes until tender and cooked through.
3. Remove thighs and brush with sesame oil. Optionally continue simmering bones 10–15 minutes for broth.
4. Pour heated neutral oil over chopped green onion, ginger and salt to make the ginger-scallion oil. Mix the kai dong sauce with stock.
5. Slice chicken and serve with the sauces; broth may be used as soup.

**What the source publishes about temperature**: no internal temperature is printed. The cue is 12–15 minutes at a gentle simmer and "tender and cooked through." **Pull or core figure: none. Served or rested figure: none. Not numeric. No figure.**
**Boundary note**: the thighs are deboned before cooking, but the bones are kept and cooked with the meat in the pot; counted as the bone-in method and declared against `chicken_thigh` (boneless thigh) and against the sibling `chicken_thigh-poach.md`, which names this URL only as examined bone-in guidance.

---

### 4. Perfectly Poached Chicken Thighs — Laura Fuentes (American)

**Inspired by**: Laura Fuentes, "Perfectly Poached Chicken Thighs", Laura Fuentes; https://www.laurafuentes.com/poached-chicken-thighs/ (published 8 June 2023 per search metadata; old record kept under the trust rule, fetched 2026-10-24). Named author (Laura Fuentes, cookbook author and site founder). Source strength: full ingredient list, numbered steps and a printed internal temperature.
**Tradition**: American home technique — chicken thighs covered with cold water, seasoned with salt, peppercorns and thyme, brought to a low boil, then left covered off the heat for 12–15 minutes and rested 5 minutes before slicing or shredding — **Culinary Group B** (American).
**Cut name used**: 1–1.5 lb chicken thighs; the recipe card specifies boneless, skinless, and the author explicitly says the method can use "skin-on, bone-in chicken thighs" (technique guidance only — declared boundary).
**Serves**: 4 · **Prep**: 2 min · **Cook**: 25 min card time (12–15 min after heating the water, according to the directions) · **Rest**: 5 min

**Ingredients**
- 1–1.5 lb chicken thighs (recipe card specifies boneless, skinless; author says bone-in skin-on works)
- 4 cups cold water; 1 tsp salt; 2 tsp peppercorns; 1 tsp dried thyme, optional; chosen herbs/spices

**Method**
1. Place thighs in a pot and cover with cold water by 2 inches; season with salt, peppercorns and optional thyme/herbs.
2. Bring water and chicken to a low boil; flip chicken pieces.
3. Cover, turn off heat and leave in hot water 12–15 minutes. The page says the internal temperature should reach **175°F**.
4. Remove chicken and rest 5 minutes before slicing or shredding.

**What the source publishes about temperature**: the author states an internal temperature of **175 °F**. No rested temperature is printed. **Pull or core figure: 175 °F / 79 °C. Served or rested figure: none. Not numeric.** The figure is exactly the cut's `dark_meat_optimal` target (79 °C / 175 °F).
**Boundary note**: the recipe card itself is boneless skinless thighs; the source is counted on the author's explicit statement that skin-on, bone-in thighs can be used, as technique guidance — declared against `chicken_thigh` (boneless thigh).

---

### 5. Munvattnande kyckling (Mouthwatering Chicken, *Kou Shui Ji*) — Jimmy Guo, Köket.se (Swedish; Sichuan dish)

**Inspired by**: Jimmy Guo, "Munvattnande kyckling", Köket.se (TV4 Nyhetsmorgon); https://www.koket.se/munvattnande-kyckling (no date printed on the page; fetched and read 2026-12-22). Named author (Jimmy Guo, chef, profile linked on Köket.se; from Nyhetsmorgon). Source strength: full quantities for 4 portions, including the chilli oil, the poached chicken, the vinaigrette and the garnish; the page is rated 4.8 from 6 votes.
**Tradition**: Swedish chef's version of the Sichuan cold dish *kou shui ji* — bone-in skin-on chicken thighs (*kycklinglår*, 500 g) gently poached with scallion, ginger, Sichuan pepper, flaked salt and turmeric until just shimmering, chilled in ice water, deboned and sliced 1 cm thick, plated skin-side up and dressed with a black-vinegar vinaigrette and a house chilli oil — **Culinary Group D** (Swedish chef and Swedish publication; Sichuan dish call, declared).
**Cut name used**: 4 kycklinglår, med skinn och ben [500 g] (4 chicken thighs with skin and bone).
**Serves**: 4 · **Prep**: not printed · **Cook**: 30 min poaching + about 15 min chilli oil · **Rest**: cool in ice water (no time printed)

**Ingredients**
- Chilli oil: 1 tbsp fennel seed; 1 tbsp coriander seed; 1 tbsp Sichuan pepper; 2 star anise; 1 cinnamon stick; 2 cloves garlic, crushed; 5 cm fresh ginger, sliced; 3 dl rapeseed oil; 1 dl chilli flakes (Korean or Chinese)
- Poached chicken: 4 chicken thighs, skin and bone on [500 g]; 2 scallions; 5 cm fresh ginger, sliced; 1 tbsp Sichuan pepper; 1 tbsp flaked salt; 1 pinch ground turmeric
- Vinaigrette: 2 tbsp Chinkiang vinegar; 1 tbsp light soy sauce; 1 tbsp sesame oil; 1 tsp caster sugar; 1 clove garlic, grated; 1 pinch MSG; 4–6 tbsp chilli oil
- To serve: fresh coriander, chopped; sesame seeds

**Method**
1. Chilli oil: put the fennel seed, coriander seed, Sichuan pepper, star anise, cinnamon, garlic and ginger in a saucepan and warm the oil over medium-low heat to 130 °C; hold at that temperature about 15 minutes until the spices are toasted and the garlic golden.
2. Meanwhile put the chilli flakes in a heatproof bowl and set a sieve over it. Heat the spiced oil to 170 °C and pour it through the sieve over the flakes; let it bubble up and stir.
3. Poached chicken: put all the ingredients in a saucepan and add water to cover the chicken. Bring to the boil, then lower the heat until it is just simmering (*precis sjuder*); skim the broth and let the chicken simmer under a lid for 30 minutes.
4. Put the chicken in ice water so it cools without the skin drying out. Pull out the bones and cut into 1 cm thin slices. Plate on a deep dish, skin-side up.
5. Vinaigrette: stir all the ingredients together and taste — a balance of heat, acidity, salt and sweetness.
6. To serve: pour the vinaigrette over the chicken and top with more chilli oil if wanted; garnish with coriander and sesame seeds.

**What the source publishes about temperature**: no meat temperature is printed; the cues are 30 minutes at a just-shimmering simmer under a lid, the ice-water cooling step, and slicing the meat off the bone. The only printed figures are oil temperatures, **130 °C** and **170 °C**, for the chilli oil (not a meat or water figure). **Pull or core figure: none. Served or rested figure: none. Not numeric. No figure.**
**Boundary note**: bone-in skin-on thighs (*kycklinglår*), the bone-in cut; the chilli oil is a separate condiment made on the stove.

---

### 6. Easy Hainan Chicken & Rice — Susanna, smellylunchbox (Chinese-American; Hainanese dish)

**Inspired by**: Susanna, "easy Hainan chicken & rice", smellylunchbox; https://smellylunchbox.com/hainan-chicken-rice (published 15 November 2020, updated 14 January 2024; fetched and read 2026-12-22). Named author by first name only (Susanna, the site's founder; About page says she grew up with Chinese and Asian home cooking) — declared as a limit. Source strength: full recipe card with quantities for 3 servings and step-by-step instructions with photographs.
**Tradition**: Hainanese chicken rice with bone-in thighs cooked by residual heat — skin-on, bone-in thighs boiled one minute in chicken broth with scallion and ginger, then left 25 minutes in the covered pot off the heat, chilled in ice water, deboned and sliced, served with rice cooked in the poaching broth and three sauces (ginger-scallion oil, soy-broth, sambal) — **Culinary Group A** (Hainanese chicken rice, card `Cuisine: Chinese`; Chinese-American author — dish call, declared).
**Cut name used**: 3 chicken thighs skin and bone attached.
**Serves**: 3 · **Prep**: 15 min · **Cook**: 45 min · **Total**: 1 h

**Ingredients**
- Chicken and broth: 3 chicken thighs, skin and bone attached; 2 quarts good quality low-sodium chicken broth (or homemade); 4–5 slices ginger; 3–4 stalks scallions; salt to taste; white pepper to taste; chicken bouillon to taste, optional; cucumbers; sesame oil
- Rice: 1 cup uncooked jasmine rice; 1 1/4 cups of the chicken broth; 2 tbsp shallot, minced; 2 tbsp garlic, minced; 1 tbsp ginger, minced; fat trimmings from the chicken thighs
- Sauces: 1 tbsp ginger, minced; 1 tbsp garlic, minced; 1 tbsp scallions, chopped; 3 tbsp neutral oil (avocado, vegetable); salt to taste; soy sauce; sambal and/or sriracha

**Method**
1. Bring the chicken thighs to room temperature, 20–30 minutes. Heat the chicken broth to a boil in a pot with a tight-fitting lid, with the scallions cut in 3-inch pieces and the ginger slices; let it boil 1 minute.
2. Scrub the thighs with salt, rinse and pat dry; trim the hanging fat and save it for the rice. Add the thighs to the boiling broth, cover, turn off the heat and set a timer for 25 minutes (residual-heat cooking).
3. Remove the thighs and check the internal temperature — it "should reach 160F–165F" if you have a thermometer; otherwise slit the meat near the bone: slightly pink by the bone is ready, red or too pink means return to the hot broth for a few minutes.
4. Immediately submerge the thighs in a bowl of ice water for at least 10 minutes.
5. Rice: render the trimmed fat in a cold pan on low heat, add the shallot, garlic and ginger and cook 2–3 minutes; mix in the washed jasmine rice, transfer to a rice cooker and cook with 1 1/4 cups of the poaching broth.
6. Sauces: pour hot neutral oil (heated 2–3 minutes) over the minced ginger, garlic and scallion with a pinch of salt; mix soy sauce with an equal part of broth; mix sambal or sriracha with broth.
7. Season the remaining broth with salt, white pepper and optional bouillon; take the thighs from the ice bath, cut around the bone to remove it, brush the skin with sesame oil and slice across where the bone was; serve with the rice, cucumber, broth and sauces.

**What the source publishes about temperature**: "check the internal temperature (should reach 160F-165F)" with the note that slightly pink meat by the bone is ready. **Pull or core figure: 160–165 °F / 71–74 °C. Served or rested figure: none. Not numeric.** The lower bound, 160 °F (about 71 °C), sits 3 °C below the cut's 74 °C floor and is flagged; 165 °F sits on the floor. Rendered as printed and not averaged.
**Boundary note**: bone-in skin-on thighs, deboned after cooking — the bone-in cut; the rice cooks in the poaching broth in a separate rice cooker (declared against `simmer`).

---

### 7. Lemony-Poached Chicken Thighs with Small Potatoes — Lynley Jones, Adventure Kitchen (American)

**Inspired by**: Lynley Jones, "Lemony-Poached Chicken Thighs with Small Potatoes", Adventure Kitchen; https://www.adventurekitchen.com/recipes/2017/2/10/lemony-poached-chicken-thighs-with-small-potatoes (published 24 February 2017; fetched and read 2026-12-22 from the page HTML via curl after the reader tool was rate-limited). Named author (Lynley Jones, founder of Adventure Kitchen, a spice shop in Montclair, New Jersey). Source strength: full quantities for 4–6 servings and eight numbered steps (the page numbers them 1–7, then 9, then 8 — recorded as printed).
**Tradition**: American home cooking in a French style — bone-in, skin-on chicken thighs poached skin-side up with leek, garlic, cremini mushrooms, parsley, sage, bay, black peppercorns, a large quantity of chicken broth and dry white wine (or French vermouth) at a gentle simmer for 35 minutes with the lid askew; the skin is then crisped under the broiler and the poaching broth is finished with cream, lemon juice and small potatoes — **Culinary Group B** (American).
**Cut name used**: 6 bone-in, skin-on chicken thighs.
**Serves**: 4–6 · **Prep**: not printed · **Cook**: 35 min poach + 15–20 min potatoes + 5–10 min broil · **Rest**: on a plate while the potatoes cook

**Ingredients**
- 6 bone-in, skin-on chicken thighs
- 4 ounces cremini mushrooms, stems intact (about 8 medium mushrooms)
- 1 leek, white and tender green parts, roughly chopped and washed
- 6–8 garlic cloves, peeled and smashed
- About 10 sprigs of parsley, plus more to garnish
- 2–3 small sprigs of fresh sage (or 1–2 teaspoons dried sage), plus more to garnish
- 3 bay leaves
- 1/4 teaspoon black peppercorns
- 1/2 teaspoon coarse salt
- 6 cups (2 quarts) lightly salted chicken broth
- 2 cups dry white wine or French vermouth
- 1 pound very small potatoes, about 1 inch in diameter, rinsed
- 2 tablespoons heavy cream
- 2 tablespoons lemon juice

**Method**
1. Place the chicken thighs in the bottom of a heavy pot such as a Dutch oven, skin-side up; straighten the skins so they neatly cover the meat, folding any excess under each thigh.
2. Twist or pull the mushroom stems from the caps; roughly chop the stems and add them to the chicken, reserving the caps. Add all the remaining ingredients except the potatoes.
3. With the lid askew, bring everything to a simmer over medium-high heat, then turn the heat to medium-low to maintain a gentle simmer. Simmer with the lid askew for 35 minutes.
4. Use tongs to remove the chicken pieces and rest them on a large plate. Add the whole potatoes to the pot and simmer 15–20 minutes, until easily pierced with a fork.
5. Turn the heat off and remove the large solids from the broth, keeping the potatoes. Pour the broth into a degreasing pitcher and let the fat rise.
6. Preheat the broiler to high. Transfer the chicken thighs to a foil-lined sheet pan, reserving the juices on the plate and adding them to the broth. Broil the thighs until the skin is lightly browned and crisped, about 5–10 minutes, shifting and briefly turning them.
7. Skim the fat from the broth and return it to the pot with the reserved juices; bring to a boil, add the diced mushroom caps and simmer 10 minutes.
8. (The page prints this step after step 9.) When the chicken is browned, add it to the pot with the reserved potatoes, gently turning to coat with the sauce; garnish with sage or parsley and serve.
9. (The page's step 9.) Taste the broth and add salt if needed; take off the heat and stir in the heavy cream and lemon juice.

**What the source publishes about temperature**: no internal temperature is printed. The cues are 35 minutes at a gentle simmer with the lid askew, a 15–20 minute potato simmer, and 5–10 minutes under a hot broiler to crisp the skin. **Pull or core figure: none. Served or rested figure: none. Not numeric. No figure.**
**Boundary note**: the poach is the main cook, but the thighs are finished 5–10 minutes under a hot broiler for the skin (declared against `oven_broil`); bone-in skin-on thighs — the bone-in cut.

---

### 8. Tavuk Haşlama Tarifi: Lifli Et ve Berrak Suyu — Gonca Kaplan, GONCA (Turkish)

**Inspired by**: Gonca Kaplan, "Tavuk Haşlama Tarifi: Lifli Et ve Berrak Suyu", GONCA; https://www.gonca.com/yemek-tarifleri/tavuk-haslama-tarifi (published 30 October 2026, updated 3 November 2026; fetched and read 2026-12-22). Named author (Gonca Kaplan, GONCA). Source strength: full ingredients with quantities for 4 servings and eight numbered steps on technique; the page is a technique feature and prints no calorie table (stated on the page).
**Tradition**: Turkish *tavuk haşlama* (boiled/poached chicken) held at a bare shimmer — chicken *but* (thigh pieces) started in cold water with onion, carrot, celery, peppercorns and bay, heated only until single bubbles break the surface, simmered 45 minutes with the lid ajar, salted in the last 15 minutes, rested 15 minutes in the water off the heat and then pulled into fibres — **Culinary Group C** (Turkish).
**Cut name used**: 1 whole chicken (about 1.5 kg) or 4 *but* (thigh pieces) — Turkish *but* is the thigh; the whole-chicken alternative implies bone-in pieces, and the bone state of the pieces themselves is not printed (declared against `chicken_thigh`, boneless thigh).
**Serves**: 4 · **Prep**: 10 min · **Cook**: 60 min printed (thighs 45 min in the steps) · **Rest**: 15 min in the water off the heat

**Ingredients**
- 1 whole chicken (about 1.5 kg) or 4 *but* (chicken thighs)
- 2.5 litres cold water
- 1 onion (skin on, halved)
- 1 carrot, cut in large chunks
- 1 celery stalk or a small piece of celeriac
- 5–6 black peppercorns
- 1 bay leaf
- 1 tsp salt (added in the last 15 minutes)

**Method**
1. Rinse the chicken under cold running water without splashing; put it in a pot and cover with the cold water.
2. Heat uncovered over medium heat. When the first bubbles appear, turn the heat to its lowest setting: the rule of the page is *su kaynamaz* ("the water does not boil") — a gentle tremor with single bubbles breaking the surface, not a rolling boil.
3. Skim the grey foam with a slotted spoon. When the foam stops, add the onion, carrot, celery, peppercorns and bay leaf.
4. Cover with the lid ajar and cook over low heat: the thighs 45 minutes (a whole chicken 60 minutes).
5. Add the salt in the last 15 minutes (salting from the start makes the broth too salty and the meat dry).
6. Stick a skewer into the thickest part of the thigh: the juice must run clear, not pink; if pink, cook 10 minutes more.
7. Turn off the heat and leave the chicken in the water 15 minutes to rest. Lift out, pull the meat into fibres by hand, and strain the broth.
8. Cool the broth and spoon off the fat that sets on the surface; the broth keeps 3–4 days refrigerated and 6 months frozen.

**What the source publishes about temperature**: the recipe's own doneness check is clear juice at the thickest part and meat that separates from the bone; no numeric home endpoint is printed. The page quotes the Turkish Ministry of Agriculture and professional bodies' mass-catering hygiene guide verbatim — the centre must be **"minimum 3 minutes at 80 °C"** or **"minimum 10 minutes at 70 °C"** — and explicitly states that this guide is written for catering, not home kitchens. **Pull or core figure: none for the recipe's own endpoint (quoted catering criterion 70–80 °C; the 70 °C lower bound is flagged 4 °C below the cut's 74 °C floor). Served or rested figure: none. Not numeric. No meat figure printed for the recipe itself.**
**Boundary note**: Turkish *haşlama* held below a boil is counted as `poach` (the page's own rule is that the water does not boil); the Turkish *haşlama* cards cooked in a rolling boil or a pressure cooker are counted in `chicken_thigh_bone_in-boil.md`, and no URL is shared. The 4 *but* bone state is unstated — declared against `chicken_thigh` (boneless).

---

## Temperature evidence — the consensus gate is not met

| # | Record | Group | Pull or core figure | Served or rested figure | Numeric source |
|---|--------|-------|---------------------|-------------------------|----------------|
| 1 | Umami Days / Connie Veneracion (Hainanese dish call) | A | none printed; 10 min poach + 10 min off heat | none | no |
| 2 | Hot Thai Kitchen / Pailin Chongchitnant (Thai) | A | none printed (poaching water 175–185 °F / 80–85 °C, not meat) | none | no |
| 3 | Tiffy Cooks / Tiffy (Singaporean/Taiwanese-inspired) | A | none printed; 12–15 min gentle simmer | none | no |
| 4 | Laura Fuentes (American) | B | 175 °F / 79 °C — the `dark_meat_optimal` target (guidance for bone-in skin-on) | none (rest 5 min, no figure) | no |
| 5 | Köket.se / Jimmy Guo (Swedish, Sichuan dish) | D | none printed; 30 min at a just-shimmering simmer; oil 130 °C and 170 °C only | none | no |
| 6 | smellylunchbox / Susanna (Chinese-American, Hainanese dish) | A | 160–165 °F / 71–74 °C — 160 °F flagged 3 °C below the 74 °C floor | none (ice bath 10 min, no figure) | no |
| 7 | Adventure Kitchen / Lynley Jones (American) | B | none printed; 35 min gentle simmer + 5–10 min broil finish | none | no |
| 8 | GONCA / Gonca Kaplan (Turkish) | C | none for the recipe's endpoint (quoted catering criterion 70–80 °C; 70 °C flagged below the floor) | none (rest 15 min in the water, no figure) | no |

**Numeric sources: 0. Pull or core figures: 2 (records 4 and 6). Bath figures: 0. Records with no figure: 6 (records 1, 2, 3, 5, 7, 8)** (0 + 2 + 0 + 6 = 8). No record prints a pull figure with a separate served or rested figure, so the 3-source gate of `RECIPE_ANALYSIS_TOR.md` is not met and this leaf keeps `## Temperature evidence — the consensus gate is not met` with no `## Temperature consensus`. Record 4's 175 °F / 79 °C is the cut's `dark_meat_optimal` target; record 6's range runs from 160 °F (about 71 °C, 3 °C below the 74 °C floor, flagged) to 165 °F on the floor; record 2's 80–85 °C is a poaching-water temperature and record 8's 70–80 °C is a quoted catering criterion (70 °C flagged), not meat endpoints. The figures are not averaged.

## What makes this method special

Poaching a bone-in chicken thigh is the gentlest way to cook the cut. The pieces sit completely under water or a thin broth that never rolls, so there is no hot surface to brown the skin or drive moisture out before the centre is done; the bone keeps the meat warm and gives the liquid body, and the skin stays smooth instead of crisping. Every record in this leaf uses the same core rhythm: a short time at a low simmer (10 minutes in record 1, 12–15 minutes in record 3, 20–30 minutes in record 2, 25 minutes off the heat in record 6, 30 minutes in record 5, 35 minutes in record 7, 45 minutes in record 8), a rest off the heat with the lid on or in the pot (10 minutes in record 1, 15 minutes in record 8, 25 minutes in record 6), and, in the Asian cards, an ice-water bath that stops the cooking and firms the skin (records 3, 5 and 6).

The traditions differ in what happens next. The Chinese and Southeast Asian cards use the poached thigh cold or at room temperature: brushed with sesame oil and dipped in a garlic-soy sauce (record 1), torn and finished in a Thai stir-fry (record 2), served with a ginger-scallion oil and a shallot-soy sauce (record 3), sliced and dressed with a black-vinegar vinaigrette and Sichuan chilli oil (record 5), or sliced over rice with three sauces (record 6). The Turkish card (record 8) treats the poached thigh as a home dinner: the meat is pulled into fibres, served with its clear broth and used in salads, börek or over rice, with the water kept at a bare shimmer because a rolling boil clouds the broth and shreds the fibres. The American cards (records 4 and 7) are more like a Western poached dinner: cold-water cover, off-heat finish and a 5-minute rest in record 4; a large white-wine and broth poach with leek, garlic, mushrooms and herbs, finished under the broiler and served with small potatoes and a cream-and-lemon sauce in record 7. Record 5's Swedish chef pairs the Sichuan poach with a homemade chilli oil and a Chinkiang vinaigrette.

The temperature evidence is thin: only two records print a meat figure (175 °F in record 4, 160–165 °F in record 6), and neither gives a rested figure, so no leaf consensus is opened. The cut's `dark_meat_optimal` band is wide (74–85 °C, target 79 °C), and record 4's 175 °F sits exactly on the target; record 6's 160 °F lower bound is flagged because it sits below the 74 °C floor, and record 2's poaching-water temperature (80–85 °C) and record 8's quoted catering criterion (70–80 °C) are context, not meat endpoints.

## Summary

Eight fetched source recipes for the poached bone-in chicken thigh, from all four culinary groups: Group A ×4 (the Hainanese-style poach in record 1, Thai *gai kem* in record 2, the Singaporean/Taiwanese-inspired scallion-ginger poach in record 3 and the Hainanese chicken and rice in record 6), Group B ×2 (the American poached-thighs technique card in record 4 and the lemon-white-wine poached thighs with small potatoes in record 7), Group C ×1 (the Turkish *tavuk haşlama* held below a boil, record 8) and Group D ×1 (the Swedish chef's Sichuan *munvattnande kyckling*, record 5). Four old HEAD records are kept under the trust rule and four new records were fetched and read on 2026-12-22, lifting the old 4-record leaf to eight and its two-group coverage to all four. **Numeric sources 0; pull or core figures 2 (records 4 and 6); bath figures 0; six records with no figure.** The consensus gate is not met and no `## Temperature consensus` is opened. Declared boundaries: record 3's deboned thighs with bones retained, record 4's boneless card with explicit bone-in guidance, record 7's broiler finish, record 8's unstated bone state and below-boil *haşlama*, record 2's stir-fry finish and record 6's rice cooked in the poaching broth.

## Verified language names

- Swedish: *kycklinglår med ben* (cut's `name_sv` is `Kycklinglår med ben`), *kycklinglår* (record 5: "4 kycklinglår, med skinn och ben"), *pocherad* / *pochera*, *sjuda* (record 5: "precis sjuder").
- Turkish: *tavuk haşlama*, *haşlama*, *but* (chicken thigh piece — record 8: "4 adet but"), *su kaynamaz* (the water does not boil — record 8).
- Thai: *gai kem* (record 2 title, "Thai Grandma's Twice Cooked Chicken") — rendered in the title as Gai Kem.
- Chinese: *kou shui ji* / 口水鸡 (mouth-watering chicken — record 5, *Munvattnande kyckling*, the Chinese dish it follows), *munvattnande kyckling* (the Swedish title).
- Hainanese / Southeast Asian: *Hainanese chicken rice* (records 1, 6), *kai dong sauce* (record 3 ingredient), *scallion ginger* (record 3 title).
- English: *bone-in, skin-on chicken thighs*, *chicken thighs skin and bone attached* (records 4, 6, 7).

## Collection status and search log

- **Assigned method:** `poach` for `chicken_thigh_bone_in` (bone-in thigh, skin-on or skinless; boneless thighs declared against `chicken_thigh`). One researcher per leaf; only this leaf was written.
- **Records:** 8 saved recipes on 8 distinct tree-unique URLs (tree-wide grep across `www/recipes/` on 2026-12-22; no overlap with `chicken_thigh_bone_in-*` sibling leaves, `chicken_thigh-poach.md`, `chicken_leg-poach.md` or any other cut; record 3's URL is named only in `chicken_thigh-poach.md` as examined bone-in guidance). Headings 1–8; every `**Inspired by**` line carries a URL and fetch date 2026-10-24 (old records) or 2026-12-22 (new records); every record has one `**Tradition**` with a `**Culinary Group X**` label, ingredients with quantities and numbered steps. No URL is repeated inside the leaf.
- **Rebuilt 2026-12-22** in the current format from the old HEAD leaf: the old `## Method distinction and endpoint` section and old `## Summary` were replaced; the old `## Cut profile` was rewritten; the old four records were kept with their URLs and text under the trust rule and gained `**Tradition**`, `**Cut name used**` and the temperature evidence lines; the HEAD `## Styckesprofil` is kept verbatim.
- **Culinary groups:** A ×4 (records 1, 2, 3, 6), B ×2 (records 4, 7), C ×1 (record 8), D ×1 (record 5); `culinary_groups: [A, B, C, D]`. Dish-tradition calls on English-language or other sites are declared in the records: records 1, 3 and 6 (Hainanese and Singaporean/Taiwanese dishes on Filipino, Singaporean/Vancouver and Chinese-American sites), record 5 (Sichuan dish on a Swedish site).
- **Temperature markers:** 0 numeric, 2 pull or core figures (record 4: 175 °F / 79 °C; record 6: 160–165 °F, lower bound flagged), 0 bath figures, 6 records with no figure = 8. No consensus opened.
- **The 4-record floor is met** (8 records; 4 old + 4 new).
- **Search languages and terms (2026-12-22):** English (*poached bone-in chicken thighs recipe white wine broth internal temperature*, *poached chicken thighs bone-in skin-on*, *poached bone-in chicken thighs hainanese*, *poached bone-in chicken thigh potato lemon*); Swedish (*pocherad kyckling kycklinglår med ben recept*, *sjuda kycklinglår med ben recept*, *pocherad kyckling lår med ben recept sjud*); Danish/Norwegian (*pocheret kyllingelår opskrift*, *kyllingelår kogt opskrift*, *pocheret kylling lår*); Turkish (*tavuk but haşlama tarifi*, *tavuk but haşlama tarifi kemikli but*, *kemikli tavuk but haşlama tarifi terbiyeli*); Russian (*отварные куриные бедра рецепт пошаговый температура*, *отварная курица куриные бедра рецепт*, *отварить куриные бедра рецепт пошагово*); German (*Hühnerschenkel pochieren Rezept*); Polish (*udka z kurczaka gotowane w bulionie przepis*); Chinese (*白切鸡 鸡腿 做法 步骤 姜葱 配料*, *海南鸡饭 鸡腿 带骨 做法 步骤*, *口水鸡 鸡腿 带骨 做法 步骤*); French (*cuisses de poulet pochées recette bouillon*).
- **Negative searches:** no Danish, Norwegian, Polish or Russian poached bone-in thigh recipe with a named author, quantities and numbered steps was found. The Danish *madensverden.dk* "Pocheret kylling" and the Swedish Kronfågel "Pocherad Bosarpkyckling" are whole chickens; the Swedish ICA "Pocherad kyckling med örter" and *bakstunden.se* "Koka kycklinglårfilé" are chicken breast or boneless thigh fillet (the latter also has no named author); the Russian hits (*recepty.mobi*, *infoeda.com*, *ovkuse.ru*, *grandkulinar.ru*) are generic how-tos or steam recipes without a named author for a poached bone-in thigh card. No Group C poached bone-in thigh card beyond the Turkish *haşlama* was found: the Turkish cards found were either counted here (record 8), already in `chicken_thigh_bone_in-boil.md` (Lezzet) or pressure-cooker cards (Kevser'in Mutfağı), and no Arabic, Persian, Levantine or North African poached thigh card was found. No Japanese or Korean poached bone-in thigh card with a named author and full quantities was found. No British, French, Italian or German named-author poached bone-in thigh card with quantities was found. No source in any language printed a pull-and-rest pair (0 numeric).
- **Examined and not used:**
  - *iamobsessed.substack.com/p/poached-chicken* — Sarah Gavigan's OBSESSED post, a Japanese *tori no mizutaki* framework with bone-in thighs and a bare-simmer instruction; the author says it is not an exact recipe (kept from the old cut as a method-discovery lead, not counted).
  - *haochi.uk/zh/recipes/kou-shui-chicken/* — "口水鸡" with 带骨鸡腿 (bone-in chicken thighs), 15 min simmer + 10 min off heat, and a printed 74 °C at the thickest part avoiding the bone (published 14 August 2026); no named author on the page and the layout is a template recipe site — held as a lead, not counted.
  - *tinytestkitchen.com/2010/10/white-wine-poached-chicken-thighs* — "White Wine-Poached Chicken Thighs", 4 bone-in skin-on thighs, mirepoix, white wine, stock and bouquet garni; no named author printed, and the site files it under "Braises" with a browning step first (braise boundary) — held as a lead.
  - *recepty.mobi* "Сколько варить куриные бёдра", *infoeda.com* "Как и сколько варить куриные бёдра" — Russian boil how-tos, no named author; generic technique, not counted.
  - *kevserinmutfagi.com/terbiyeli-tavuk-haslama-tarifi.html* and *tavuk-haslama-tarifi.html* — Turkish, cooked in a pressure cooker (*düdüklü tencere*); `pressure_cooker` leads (already logged in `chicken_thigh_bone_in-boil.md`).
  - *lezzet.com.tr/.../lokanta-usulu-terbiyeli-tavuk-haslama-tarifi* — Turkish, 800 g bone-in *tavuk but*, boiled 30 min; already counted as a record in `chicken_thigh_bone_in-boil.md` (record 7) — not counted here (no duplicate URL).
  - *mutfaksirlari.com/lokanta-usulu-tavuk-haslama.html* and *tavuk-haslama.html* — Turkish, browned first or no named author; `braise`/`boil` leads (already logged in `chicken_thigh_bone_in-boil.md`).
  - *soyricefire.com/2012/07/15/white-cut-chicken* — 4 organic chicken thighs, bare simmer at about 180 °F (82 °C) cooking-liquid temperature; the URL already stands in `chicken_leg-poach.md`, so not counted here.
  - *kristineskitchenblog.com/poached-chicken* — bone-in breasts or thighs mentioned in the notes, but the recipe card is a whole/breast poach — mixed-cut how-to, lead (already named in `chicken_thigh-poach.md`).
  - *goodlifeeats.com/how-to-poach-chicken-whole-breasts-or-thighs*, *redtablemeats.com/.../how-do-you-poach-chicken-thighs*, *chefsknowhow.com/how-to-poach-bone-in-chicken-thighs-a-step-by-step-guide*, *mamachickenrecipes.com/poached-chicken-thighs-recipe* — no verified named-author full card (mixed-cut how-to, first-name-only butcher guide, anonymous how-to, template page); leads (several already named in `chicken_thigh-poach.md`).
  - *eatingwell.com/recipe/251393/best-poached-chicken* — bone-in skin-on chicken breast; *madensverden.dk/pocheret-kylling* and *kronfagel.se/.../pocherad-bosarpkyckling* — whole chicken; *ica.se/recept/pocherad-kyckling-med-orter-725864* and *bakstunden.se/recept/koka-kycklinglarfile* — chicken breast and boneless thigh fillet; wrong cut form (also no named author for bakstunden.se).
  - *elsaskantin.se/blog/pocherad-kyckling-recept.html* — Swedish blog, generic poaching article with 65–70 °C figures (below the floor) and no weighed recipe card; lead.
  - *iamcook.ru/showrecipe/23281* and *ovkuse.ru/recipes/73117488* — Russian steamed thighs (`steam` method), not poached.
- **Boundary notes:** records 1, 5, 6, 7 and the bone-in part of record 2 are bone-in thighs (the bone-in cut); record 3 is deboned with the bones retained and cooked in the pot — declared boundary; record 4 is a boneless card counted only on the author's explicit bone-in guidance — declared boundary; record 7 is poached then broiled 5–10 minutes (declared against `oven_broil`); record 8's *but* bone state is unstated and its below-boil *haşlama* is counted as poach (declared against `boil` and `chicken_thigh`); record 6 cooks the rice in the poaching broth in a separate rice cooker (declared against `simmer`); record 2 finishes the chicken in a stir-fry after the poach (only the poach is counted, declared against `stir_fry`); record 5's chilli oil is a separate condiment.
- **Verification limits:** old records 1–4 were not re-fetched (trust rule; their pages were read 2026-10-24). New records were fetched and read on 2026-12-22; record 7's reader request was rate-limited and its HTML was read via curl the same day. Record 1 prints no serving count in the old notes beyond 3 thighs; record 2's quantities for the stir-fry are optional/for the finish; record 3 prints no prep or rest time; record 4's card is boneless (guidance only for bone-in); record 5 prints no date and no prep time; record 6's author is first-name only, its card prints no metric equivalents, and its 160–165 °F range is flagged at the lower bound; record 7 prints no prep time, no internal temperature, and its step numbering runs 1–7, 9, 8 as printed; record 8 prints no date for the recipe other than the publication and update dates shown, no weight for the 4 *but*, and its only numeric criterion is the quoted catering guide, not the recipe's own endpoint.

> ✅ **CONFORMS TO TOR** — Verified 2026-12-22. Eight saved source recipes on eight distinct tree-unique URLs with full ingredients, quantities, numbered steps and honest temperature markers; Groups A ×4, B ×2, C ×1, D ×1; 0 numeric sources, 2 pull or core figures (record 4: 175 °F / 79 °C; record 6: 160–165 °F, 160 °F flagged 3 °C below the floor), 0 bath figures and 6 records with no figure; `## Temperature evidence — the consensus gate is not met`, no consensus opened; Styckesprofil kept verbatim from HEAD; `rest_time_min: 5`, `rest_time_max: 10`, `carryover_temp_c: 3`; headings = Inspired by = Tradition = evidence rows = 8; declared boundaries: deboned-with-bones-retained (record 3), boneless card with bone-in guidance (record 4), broiler finish (record 7), unstated *but* bone state and below-boil *haşlama* (record 8), stir-fry finish (record 2), rice in poaching broth (record 6); no duplicate URLs inside the leaf or across the tree.
