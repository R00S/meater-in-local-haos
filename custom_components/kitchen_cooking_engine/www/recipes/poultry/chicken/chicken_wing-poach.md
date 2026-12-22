<!-- KCE:CUT_METHOD
type: cut_method
slug: chicken_wing
method: poach
name: Chicken Wing × Poach
category: poultry
meat: chicken
cut_type: Dark Meat
culinary_groups: [A, B]
rest_time_min: 2
rest_time_max: 3
carryover_temp_c: 2
-->
# Chicken Wing × Poach — Recipe Temperature Research

> ✅ **STATUS: CONFORMS TO RECIPE_COLLECTION_TOR.md** — revalidated 2026-12-22

## Cut profile

The counted cut is the chicken wing — whole wings or wings split into flats (wingettes) and drumettes, bone-in and skin-on (Swedish *kycklingvingar*; Danish *kyllingevinger*; Chinese 雞翼 / 鸡翅; Japanese 手羽先 / 手羽元). Whole chickens, legs, thighs, breasts and other cuts are not counted. The dataset for this cut is `chicken_wing`.

**What this leaf holds.** Chicken wings cooked gently submerged in water, a thin broth or a seasoned wine liquid at a bare simmer or by an off-heat steep, then cooled and served cold or at room temperature with a dipping sauce or a reduced liquid (records 1–8), or hot from the pot (record 1). Seven of the eight cards are Chinese white-cut or drunken-wing dishes (records 1–4, 6–8), and one is an Australian soy-sauce poached mid-wing card (record 5). The wing is small and sits under liquid edge to edge, so the poaching time is short: 1–3 minutes at a boil followed by 15–50 minutes off the heat (records 4, 7, 8), or 6–30 minutes at a bare simmer (records 1, 2, 3, 5, 6).

**Method boundary.** `poach` here is the wing cooked fully submerged at a bare simmer (a few bubbles, low or very low heat, lid on) or steeped off the heat in water, thin broth or wine, and served as the dish. `boil` covers a rolling boil or a 10–30 minute pot cook used as a broth, stock or par-boil; `braise` covers wings stewed in a sauce that is reduced to glaze or served as a sauce; `confit` covers wings confined in oil at a low oil temperature. The liquid in this leaf is a poaching medium and a light dressing, never a glaze.

**Numeric convention.** For this cut a numeric source states a pull (or core-check) figure and a separate served or rested temperature. A single pull or core figure without a separate rested figure is a pull/core figure, not a numeric source. A single cooking-liquid (water) figure is context and is not a meat figure. **Numeric sources: 0. Pull or core figures: 2 (records 1 and 3). Bath figures: 0. Records with no figure: 6 (records 2, 4, 5, 6, 7, 8)** (0 + 2 + 0 + 6 = 8).

**The cut's bands and what the figures say.** The cut's `safe` band is **74–77 °C, target 74 °C / 165 °F** (`usda_safe_c: 74`, `usda_safe_f: 165`) and its recommended level `dark_meat_optimal` is **74–82 °C, target 77 °C / 170 °F** (`target_c: 77`, `max_c: 82`), with a declared rest of 2–3 minutes and 2 °C carryover. Two records print a meat figure. Record 1 states 165 °F / 74 °C as a safety note in the card, and record 3 states 165 °F / 74 °C in the thickest drumette, not touching the bone — both sit on the cut's `safe` floor and target and inside the `dark_meat_optimal` band. Record 3's notes add that many cooks prefer wings at 175–185 °F (79–85 °C) for softer connective tissue; the 185 °F top is flagged as 3 °C above the 82 °C top of the `dark_meat_optimal` band. Record 6's 180 °F / 82 °C is the temperature of the poaching liquid, not the meat. The other six records give printed times (1–30 minutes at a simmer, or 3 minutes at a boil then 50 minutes off the heat), a clear-juice or chopstick cue, and an ice bath; none prints a rested or served meat temperature. The figures are not averaged.

**Probe placement.** Insert the probe into the thickest part of the drumette or flat muscle, off the bone; a probe against the bone reads low. Pull at 74 °C (165 °F) as the floor, or at 77 °C (170 °F) for the `dark_meat_optimal` target, and rest 2–3 minutes.

**Overlaps.** Records 1, 2 and 3 (`woksoflove.com/poached-chicken-wings-with-secret-dipping-sauce`, `auntieemily.com/salt-poached-chicken-wings`, `recipefairy.com/drunken-chicken-wings`) were also counted in `chicken_wing-boil.md` by this pass's `boil` researcher; at cut assembly they were removed from `boil` (8 → 5 records, renumbered) and are counted in this `poach` leaf only, because they are poached by title and by method — "poached chicken wings", "salt poached", "gently poached", "gentle simmer", "simmer gently", never a rolling boil. No other record URL in this leaf appears in any other leaf or cut in the recipe tree (tree-wide grep across `www/recipes/` on 2026-12-22).

## Styckesprofil

Kycklingvingar är små och tunna, och pochering i vatten, tunn buljong eller vin är den mildaste vägen till genomkokt kött. Vingarna sjuds försiktigt eller får stå i det varma spadet med locket på, och skinnet blir mjukt och geléartat i stället för krispigt. I Kina äts rätten kall eller svalnad med en sås av soja, vinäger, chili och vitlök.

Håll spadet precis under kokpunkten så att skinnet inte spricker, och lägg vingarna i isvatten efteråt om de ska serveras kalla. Mät i den tjockaste delen av vingbenet, borta från benet, och låt vingarna vila en kort stund före servering.

## Source recipes

### 1. Poached Chicken Wings with Secret Dipping Sauce (Bai Shui Zhu Ji Chi) — Lin, Woks of Love (Chinese, Sichuan)

**Inspired by**: Lin, "Poached Chicken Wings with Secret Dipping Sauce (Bai Shui Zhu Ji Chi)", Woks of Love; https://woksoflove.com/poached-chicken-wings-with-secret-dipping-sauce (published 2025-12-23; fetched 2026-12-22). Named author (Lin, a chef born and raised in Sichuan, Woks of Love). Source strength: full ingredients with quantities, numbered steps and a printed internal temperature.
**Tradition**: Sichuan *bai shui zhu ji chi* ("white water boiled chicken wings") — wings scored and gently poached with scallion, ginger and Shaoxing wine, served hot or cooled with a vinaigrette-style dip of light soy, Chinkiang vinegar, chili oil, Sichuan peppercorn oil, garlic, cilantro and fresh chilies — **Culinary Group A**.
**Cut name used**: 6 whole chicken wings (about 500 g, or 12 flats/drumettes).
**Serves**: 3 · **Prep**: 10 min · **Cook**: 20 min · **Rest**: none printed (serve hot or slightly cooled)
**Temperature guidance**:
- Poaching: gentle simmer, low/medium-low heat, covered, 15–20 minutes; do not let the water boil violently, as this tears the skin
- Internal: "Ensure the internal temperature reaches **165°F (74°C)**" (card and safety note)
- Visual cue: skin gelatinous, a chopstick pokes through the thickest part with no pink liquid

**Ingredients**
- 6 whole chicken wings (about 500 g), or 12 flats/drumettes
- 1 stalk scallion, cut into sections, for the poaching water
- 1 inch ginger, sliced
- 1 tbsp Shaoxing wine
- 1 tsp salt, for the water
- Water, enough to cover the wings
- For the dipping sauce: 1 stalk scallion, finely chopped; 5 cloves garlic, minced; 1 small bunch cilantro, finely chopped; 2 fresh Thai chilies, finely chopped (optional); 1 tsp ginger, minced; 5 tbsp light soy sauce; 1 tbsp Sichuan peppercorn oil; 1.5 tbsp Chinese chili oil; 1.5 tbsp Chinkiang vinegar

**Method**
1. Finely chop the scallion, cilantro, garlic, ginger and chilies for the sauce; set aside in a serving bowl.
2. Wash the wings and make 2–3 diagonal shallow cuts on one or both sides of each wing.
3. Fill a pot with enough water to submerge the wings; bring to a boil, then add the scallion sections, ginger, Shaoxing wine and salt.
4. Lower the heat to low/medium-low, add the wings, cover and simmer gently for 15–20 minutes.
5. Mix the soy sauce, Chinkiang vinegar, chili oil and Sichuan peppercorn oil into the chopped aromatics.
6. When the wings reach 165 °F / 74 °C, remove them from the water and serve with the dipping sauce.

### 2. Salt Poached Chicken Wings 鹽水雞翼 — Emily, Auntie Emily's Kitchen (Chinese, Cantonese)

**Inspired by**: Emily, "Salt Poached Chicken Wings 鹽水雞翼", Auntie Emily's Kitchen; https://auntieemily.com/salt-poached-chicken-wings (published 2022-05-14; fetched 2026-12-22). Named author (Emily, Auntie Emily's Kitchen, Vancouver). Source strength: full ingredients with quantities, numbered steps for both a cold and a warm version, no printed internal temperature.
**Tradition**: Cantonese salt-poached wings (*yim sui gai yik*), a home-style cold dish traced on the page to Hakka salted chicken and a Chaozhou brine version, served with the set brine as a jelly — **Culinary Group A**.
**Cut name used**: 900 g chicken wings.
**Serves**: 4 · **Prep**: 10 min · **Cook**: 15 min (+ about 2 h chilling) · **Rest**: about 2 h in the brine for the cold version
**Temperature guidance**:
- No internal temperature printed
- Cold al dente version: 20 min at a simmering boil (after the brine simmers 20 min), then an ice bath
- Warm version: 3 min after the water reboils, ice bath, then 15 min in the brine with the heat off and the pot covered for 1 hour

**Ingredients**
- 900 g chicken wings
- 1 tsp white peppercorns; 1 tsp Sichuan peppercorns; 1 star anise (optional)
- 6 slices ginger; 3 stalks green onions, tied in a knot; 1 large shallot, halved
- 2 tbsp Shaoxing wine; 3 tbsp salt; 1 tsp chicken broth powder; ½ tsp sugar
- 1.5 L water
- 2 tsp salt for soaking the wings; 2 cups ice for the ice bath

**Method (cold al dente wings)**
1. Soak the wings in water with 2 tsp salt for 30 minutes, rinse well and drain.
2. Put the peppercorns, star anise, ginger, green onions and shallot in a pot with 1.5 L water, the 3 tbsp salt, Shaoxing wine, broth powder and sugar; boil, then simmer 20 minutes to make the brine.
3. Bring the brine back to a boil, add the wings, and when it reboils turn the heat down to a simmering boil; cook 20 minutes. Keep the liquid.
4. Plunge the wings into an ice bath until cooled, then drain and dry.
5. Strain the cooled brine over the wings in a container so each wing is coated in a thin layer; chill until the brine sets (about 2 hours) and serve.
6. Warm version: boil the wings 3 minutes after the water reboils, ice-bath them, then simmer 15 minutes in a fresh 1.5 L brine and leave the covered pot off the heat for 1 hour.

### 3. Drunken Chicken Wings (Shaoxing Wine Poached Wings) — Laura Ritterman, Recipefairy (Chinese dish, US publication)

**Inspired by**: Laura Ritterman, "Drunken Chicken Wings (Shaoxing Wine Poached Wings)", Recipefairy; https://recipefairy.com/drunken-chicken-wings/ (published 2022-07-10, updated 2026-10-19; fetched 2026-12-22). Named author (Laura Ritterman, MSc Nutrition, professional chef). Source strength: full ingredients with quantities, numbered steps and a printed internal temperature.
**Tradition**: Chinese drunken chicken (*zui ji*), an eastern Chinese, Shaoxing–Shanghai cold dish, here made with wings and simmered directly in the seasoned Shaoxing broth — **Culinary Group A** (declared dish-tradition call on a US publication).
**Cut name used**: 2 lb chicken wings, split into flats and drumettes, tips removed.
**Serves**: 4 · **Prep**: 10 min · **Cook**: 25 min · **Rest/chill**: at least 2 h, or overnight, in the broth
**Temperature guidance**:
- Simmer gently, covered, 20 minutes; skim the foam and never boil hard
- Internal: at least **165 °F (74 °C)** in the thickest drumette, not touching the bone; reheat to 165 °F (74 °C) if served hot
- Notes: "Many cooks prefer wings at 175°F to 185°F, where the connective tissue is softer" — the 185 °F / 85 °C top is flagged 3 °C above the cut's 82 °C band top
- Rest: cool in the broth 30 minutes, then refrigerate within 2 hours

**Ingredients**
- 2 lb chicken wings, split into flats and drumettes, tips removed
- 1½ cups Shaoxing rice wine (or dry sherry; alcohol-free: 1½ cups low-sodium chicken broth + 1½ tbsp rice vinegar + 1½ tsp sugar)
- 2½ cups water, or enough to just cover the wings
- ½ chicken bouillon cube
- 1 inch fresh ginger, peeled and sliced
- 1 lemongrass stalk, trimmed, bruised and cut into 3 pieces
- 2 green onions, whites and greens separated
- 1 tbsp soy sauce
- 1 star anise pod
- ¼ tsp salt, to taste
- To serve: 4 cups steamed white rice

**Method**
1. Pat the wings dry and arrange them in a single layer in a large pot; add the wine, enough water to cover, the ginger, lemongrass, green onion whites, bouillon, soy sauce and star anise.
2. Bring to a boil over high heat and skim off any foam.
3. Reduce the heat to low, cover and simmer gently for 20 minutes, until the thickest drumette reads at least 165 °F (74 °C).
4. Take the pot off the heat and let the wings cool in the broth for 30 minutes; taste and add salt if needed.
5. Refrigerate the wings in the broth for at least 2 hours or overnight; serve cold with some of the strained broth and the sliced green onion greens, or reheat in the broth to 165 °F (74 °C).

### 4. Chilled Poached Chicken Wing in Sichuan Style — DayDayCook (Hong Kong publication; Sichuan dish)

**Inspired by**: DayDayCook, "Chilled Poached Chicken Wing in Sichuan Style", DayDayCook; https://www.daydaycook.com/en/recipe/chilled-poached-chicken-wing-in-sichuan-style (no publication date printed on the page; fetched 2026-12-22). Publication-as-author (Hong Kong recipe and recipe-video publication). Source strength: full ingredients with quantities and six numbered steps; no printed internal temperature.
**Tradition**: Sichuan-style chilled poached wings dressed with a garlic, chili and black-vinegar sauce — **Culinary Group A** (Sichuan dish on a Hong Kong publication).
**Cut name used**: 12 chicken wings.
**Serves**: not printed · **Cook**: 15–30 min hand time (5 min on the heat + 15 min off the heat) · **Rest**: ice water
**Temperature guidance**:
- No internal temperature printed
- Medium heat 5 minutes after the water returns to a boil, then heat off, lid on, 15 minutes
- Ice water until cold

**Ingredients**
- 12 chicken wings; salt
- 4 slices ginger; 1 tsp Sichuan pepper; 3 star anise; 1 strip green onion; cilantro
- Sauce: 3 garlic cloves, minced; 2 red bird chilies, chopped; 3 tbsp oil; 3 tbsp soy sauce; 1 tbsp chili oil; 2 tsp sugar; 2 tsp balsamic vinegar; 1 tsp grated ginger; 1 tsp Sichuan peppercorn powder

**Method**
1. Cut the green onion into sections, mince the garlic, chop the chilies and cilantro; rinse and dry the wings and marinate them with salt for 10 minutes.
2. Bring water to a boil, add the ginger, green onion, Sichuan pepper, star anise and wings; cook on medium heat for 5 minutes, then remove from the heat, cover and let stand 15 minutes.
3. Transfer the wings to ice water to cool; drain.
4. Heat the oil over medium heat, take it off the heat and mix it with the ground Sichuan pepper and garlic.
5. Add the light soy sauce, chili oil, black vinegar, sugar, red chilies and grated ginger; mix well.
6. Pour the sauce over the wings, scatter with cilantro and serve.

### 5. Soy sauce chicken wings with cured eggs — Adam Liaw (Australian; Chinese dish)

**Inspired by**: Adam Liaw, "Soy sauce chicken wings with cured eggs", adamliaw.com; https://adamliaw.com/recipe/soy-sauce-chicken-wings-with-cured-eggs (no publication date printed on the page; fetched 2026-12-22). Named author (Adam Liaw, Australian cook, writer and television presenter). Source strength: full ingredients with quantities, numbered steps, no printed internal temperature.
**Tradition**: Cantonese soy sauce chicken (*si yau gai*) poached very gently in a soy, sugar and spice master stock, here made with mid-wings and served with eggs cured in the same liquid — **Culinary Group B** (Australian author's site; declared Chinese dish-tradition call).
**Cut name used**: 2 kg chicken mid-wings.
**Serves**: not printed (with 8 eggs) · **Cook**: 30 min · **Rest**: 15 min in the liquid off the heat
**Temperature guidance**:
- No internal temperature printed
- Simmer on very low heat for 30 minutes; turn off the heat and cool in the liquid for a further 15 minutes

**Ingredients**
- 1½ cups soy sauce; 1½ cups dark soy sauce
- 1 brown onion, halved, skin on; 1 thumb-sized knob ginger, thickly sliced
- 2 star anise; 2 cinnamon sticks; 2 pieces black cardamom; 1 tbsp fennel seeds
- 1 cup caster sugar; 1 litre water
- 2 kg chicken mid-wings
- 8 eggs; 2 thick spring onions; chilli sauce, to serve (optional)

**Method**
1. Put all the ingredients except the eggs and chicken in a very large pot with 1 litre of water; bring to the boil, stirring to dissolve the sugar, then remove 2 cups of the liquid to a bowl and cool.
2. Boil the eggs for 6 minutes 30 seconds, cool them in iced water, then cure them in the reserved liquid in a press-seal bag in the fridge for up to two days (or soak while the chicken cooks).
3. Bring the poaching liquid back to a rolling boil, add the wings, and simmer on very low heat for 30 minutes; turn off the heat and let the chicken cool in the liquid for a further 15 minutes.
4. Ladle 2–3 cups of the poaching liquid into a saucepan and reduce it by half, uncovered (about 15 minutes).
5. Julienne the spring onions and curl them in iced water.
6. Serve the wings with the halved eggs, a drizzle of the reduced liquid, the spring onion and chilli sauce.

### 6. Shaoxing drunken chicken wings — Simon Fan, Soy, Rice, Fire (Chinese)

**Inspired by**: Simon Fan, "Shaoxing drunken chicken wings", Soy, Rice, Fire; https://soyricefire.com/2015/08/16/shaoxing-drunken-chicken-wings (published 2015-08-16, last updated 2021-07-13; fetched 2026-12-22). Named author (Simon Fan, Soy, Rice, Fire). Source strength: full ingredients with quantities and five numbered steps; prints the poaching-liquid temperature and a clear-juice cue, no meat figure.
**Tradition**: Zhejiang–Shaoxing drunken chicken (*zui ji*) cold dish with an aged Shaoxing wine and fish-sauce flavoring broth — **Culinary Group A**.
**Cut name used**: 1 lb (450 g) organic chicken wings.
**Serves**: 2 · **Cook**: about 6 min · **Rest**: overnight in the fridge
**Temperature guidance**:
- No meat temperature printed
- Poaching liquid held at about 180 °F (82 °C), a bare simmer with only occasional bubbles
- Doneness cue: the juice runs clear when a thin knife is inserted, about 6 minutes
- Note: 180 °F / 82 °C is a water figure, not a meat figure

**Ingredients**
- 1 lb (450 g) organic chicken wings
- 1 small bunch scallions, cut in half crosswise; 1 inch (2.5 cm) ginger, sliced
- 3 bay leaves; 1 tbsp Sichuan peppercorns
- Flavoring broth: 1 cup (240 ml) reserved poaching liquid; ⅓ cup (80 ml) aged Shaoxing wine; 4 tbsp fish sauce; 2 tsp sugar; 1 inch (2.5 cm) ginger, thinly sliced; freshly ground white pepper

**Method**
1. Put the wings, scallions and ginger in a pot and add enough water (about 2 cups) to cover; add the bay leaves and Sichuan peppercorns in a spice bag. Bring to a gentle boil, reduce to a bare simmer (about 180 °F / 82 °C) and poach until the juice runs clear, about 6 minutes.
2. Transfer the wings to a bowl and cover; let cool.
3. Strain the poaching liquid and reserve 1 cup.
4. Combine the reserved liquid, wine, fish sauce, sugar, ginger and white pepper; bring to a boil and pour into a heatproof container; when cool, add the wings.
5. Cover and refrigerate overnight; serve chilled with some of the flavoring broth.

### 7. Drunken Chicken in Shaoxing Wine — Taste Hong Kong (Hong Kong publication)

**Inspired by**: Taste Hong Kong, "Drunken Chicken in Shaoxing Wine", tastehongkong.com; https://tastehongkong.com/drunken-chicken-in-shaoxing-wine (published 2011-05-09; fetched 2026-12-22). Publication-as-author (Taste Hong Kong blog). Source strength: full ingredients with quantities and stepped method; no printed internal temperature.
**Tradition**: Shanghainese–Zhejiang *Hua Diao* drunken chicken (花雕醉雞) made with wings, blanched and rested off the heat, then chilled in a Shaoxing wine, stock and fish-sauce liquid — **Culinary Group A**.
**Cut name used**: 8 medium sized chicken wings.
**Serves**: not printed · **Rest**: overnight in the fridge
**Temperature guidance**:
- No internal temperature printed
- Bring to the boil, boil covered 1 minute, turn off the heat and leave the covered pot 30 minutes

**Ingredients**
- 8 medium sized chicken wings
- 1 tsp wolfberries (goji berries), steeped 5 min and drained
- ⅓ cup Shaoxing wine; 1 cup chicken stock; ¼ cup fish sauce; ¼ tsp sugar; ½ tsp salt
- 1 tsp salt, for marinating the wings
- 2 cups ice water plus ice
- For poaching: 2 sprigs spring onions; 3–4 slices ginger; 1.5 litres water

**Method**
1. Thaw, wash and dry the wings; marinate with 1 tsp salt for about 30 minutes.
2. Simmer the stock, fish sauce, sugar, salt and wolfberries until dissolved; remove from the heat, cool, add the wine and mix.
3. Crush the ginger and spring onions and add to 1.5 litres water; bring to the boil.
4. Add the wings, cover, and when the water boils up again turn the flame to the lowest and boil 1 minute more; turn off the heat and, without opening the lid, let the wings sit in the hot water for 30 minutes.
5. Submerge the wings in iced water until cool, then drain dry.
6. Put the wings in a jar, cover completely with the cooled wine sauce and chill overnight before serving.

### 8. Chinese Drunken Chicken 醉雞 — Ellen L., The Hong Kong Cookery (Hong Kong)

**Inspired by**: Ellen L., "Chinese Drunken Chicken 醉雞", The Hong Kong Cookery; https://www.thehongkongcookery.com/2014/06/chinese-drunken-chicken-wings.html (published 2014-06-09; fetched 2026-12-22). Named author (Ellen L., The Hong Kong Cookery). Source strength: full ingredients with quantities and stepped method; no printed internal temperature.
**Tradition**: Zhejiang–Shanghai drunken chicken wings marinated in Shao Hsing rice wine with ginger and spring onion — **Culinary Group A**.
**Cut name used**: 10 chicken wings (the recipe also allows half a whole chicken; the wings version is counted).
**Serves**: not printed · **Cook**: 1 hour (3 min boil + 50 min steep) · **Rest**: 1–2 days in the fridge
**Temperature guidance**:
- No internal temperature printed
- Boil 3 minutes, then turn off the heat, cover and steep 50 minutes
- Ice water until completely cooled

**Ingredients**
- 10 chicken wings (or half a whole chicken)
- 8 slices ginger; 3 spring onion stalks, cut to 3-inch lengths
- 2 cups Shao Hsing rice wine (1/2 cup for poaching, 1 cup for the marinade, 1/2 cup added at the end)
- 1 tbsp salt; ½ tbsp rock sugar; 1 tbsp Himalayan sugar (or other sugar); salt to taste

**Method**
1. Bring enough water to cover the chicken to a boil; add the spring onion and ginger, then ½ cup of the wine, the salt and the chicken.
2. Boil 3 minutes, turn off the heat, cover and steep 50 minutes.
3. Plunge the wings into iced water until completely cooled; drain dry and reserve the cooking stock.
4. Heat 1 cup of the reserved stock with 1 cup of wine and both sugars until the sugar melts; season with salt and cool completely.
5. Cut the wings at the joints (and chop each section in half); put them in a shallow non-reactive dish, pour over the cooled marinade and add the remaining ½ cup wine so the wings are covered.
6. Cover and marinate in the refrigerator for one to two days; serve cold in the marinade.

## Temperature evidence — the consensus gate is not met

| # | Record | Group | Pull or core figure | Served or rested figure | Numeric source |
|---|--------|-------|---------------------|-------------------------|----------------|
| 1 | Woks of Love / Lin (Chinese, Sichuan) | A | 165 °F / 74 °C safety note in the card | none printed (serve hot or slightly cooled) | no |
| 2 | Auntie Emily's Kitchen / Emily (Chinese, Cantonese) | A | none printed; 20 min simmering boil, then ice bath | none | no |
| 3 | Recipefairy / Laura Ritterman (Chinese dish, US publication) | A | 165 °F / 74 °C at the thickest drumette; notes prefer 175–185 °F / 79–85 °C, top flagged 3 °C above the band | none printed (served cold from the broth) | no |
| 4 | DayDayCook (Hong Kong publication; Sichuan dish) | A | none printed; 5 min at medium heat, then 15 min off heat covered | none | no |
| 5 | Adam Liaw (Australian; Chinese dish call) | B | none printed; 30 min very low simmer, then 15 min off heat in the liquid | none | no |
| 6 | Soy, Rice, Fire / Simon Fan (Chinese) | A | none printed for the meat (poaching liquid 180 °F / 82 °C, not meat); about 6 min bare simmer, juice runs clear | none | no |
| 7 | Taste Hong Kong (Hong Kong publication) | A | none printed; 1 min at a boil, then 30 min off heat under a lid | none | no |
| 8 | The Hong Kong Cookery / Ellen L. (Hong Kong) | A | none printed; 3 min boil, then 50 min off heat covered | none | no |

**Numeric sources: 0. Pull or core figures: 2 (records 1 and 3). Bath figures: 0. Records with no figure: 6 (records 2, 4, 5, 6, 7, 8)** (0 + 2 + 0 + 6 = 8; each record counted once). No record prints a pull figure with a separate served or rested temperature, so the 3-source gate of `RECIPE_ANALYSIS_TOR.md` is not met and this leaf keeps `## Temperature evidence — the consensus gate is not met` with no `## Temperature consensus`. The two meat figures both give 165 °F / 74 °C — the cut's `safe` target and the floor of the `dark_meat_optimal` band; record 3's preferred 175–185 °F / 79–85 °C range reaches 3 °C above the 82 °C band top and is flagged. Six records print no meat figure and rely on a short simmer or steep, a clear-juice or chopstick cue, and an ice bath. The figures are not averaged.

## What makes this method special

Poaching a chicken wing is the gentlest way to cook the cut. The wings sit fully under water, a thin broth or a wine liquid that never rolls, so the skin stays intact and gelatinous instead of crisping, and the meat stays moist right to the bone. The wing is thin, so the cook is short: a bare simmer of 6–30 minutes (records 1, 2, 3, 5, 6) or a brief boil followed by a long off-heat steep with the lid on — 1 minute then 30 minutes (record 7), 3 minutes then 50 minutes (record 8), 3 minutes then 1 hour (the warm version in record 2), or 5 minutes then 15 minutes (record 4).

The traditions split into two families. White-cut style wings are poached plain with ginger, scallion and wine and served with a separate dipping sauce: a vinaigrette of soy, Chinkiang vinegar, chili oil and Sichuan peppercorn oil (record 1), the set brine jelly (record 2) or a garlic-chili soy dressing (record 4). Drunken wings are poached and then steeped in a Shaoxing wine broth — in the pot with the legs of lemongrass (record 3), in a stock, fish-sauce and wine liquid (records 6, 7) or in a sweet wine marinade (record 8); they are served cold. The Australian card (record 5) uses a soy-sauce master stock, the same gentle-poach logic as Cantonese soy sauce chicken, and reduces some of the liquid for serving. The thin wing bones and the ice bath matter here: every cold record plunges the wings into iced water so the skin stays taut and the meat firm.

The temperature evidence is thin: two records print 165 °F / 74 °C (records 1 and 3) and none prints a rested or served figure, so no leaf consensus is opened. The cut's `dark_meat_optimal` band tops out at 82 °C, and record 3's preference range crosses that top; the other six cards rely on printed time and a clear-juice or chopstick cue.

## Summary

Eight fetched source recipes for poached chicken wings: Group A ×7 (Sichuan white-water wings in record 1, Cantonese salt-poached wings in record 2, Sichuan-style chilled wings in record 4, and drunken Shaoxing wings in records 3, 6, 7 and 8) and Group B ×1 (Adam Liaw's Australian soy-sauce wings with cured eggs, record 5). Groups C and D are absent. Two records print a meat figure, both 165 °F / 74 °C (records 1, 3); six print none; 0 numeric sources, 2 pull/core figures, 0 bath figures, 6 no figure = 8. The consensus gate is not met and no `## Temperature consensus` is opened. The 4-record floor is met.

## Verified language names

- Chinese: 白水煮鸡翅 / *bai shui zhu ji chi* ("white water boiled chicken wings", record 1 title); 鹽水雞翼 / *yim sui gai yik* (salt-poached chicken wings, record 2 title and text); 醉雞 / 醉鸡 / *zui ji* (drunken chicken, records 3, 7 and 8 titles and text); 花雕醉雞 / *Hua Diao* wine chicken (record 7 text); 雞翼 / 鸡翅 (chicken wing, record 1 text).
- English: chicken wings, whole chicken wings, flats and drumettes, mid-wings, poached chicken wings, drunken chicken (records 1, 3, 5, 6, 8).
- Swedish: the cut's `name_sv` is `Kycklingvinge`; no printed Swedish name for the cut appears in this leaf (no Swedish card was counted).
- Japanese: no printed Japanese name appears in this leaf. No printed Russian, Turkish, Korean, Vietnamese or Thai name appears in this leaf.

## Collection status and search log

- **New 2026-12-22.** No earlier `poach` leaf existed for `chicken_wing`; this leaf was built from scratch. All eight records were fetched and read on 2026-12-22.
- **Records:** 8 saved records on 8 distinct URLs. Tree-wide grep across `www/recipes/` on 2026-12-22: records 1, 2 and 3 were also counted in `chicken_wing-boil.md` by this pass's boil researcher; at assembly they were removed from `boil` (8 → 5 records, renumbered) and are counted here only. No other overlap with any leaf or cut. Headings 1–8; each record has a URL, fetch date (2026-12-22), tradition, group A–D, ingredients with quantities, numbered steps and a temperature note.
- **Culinary groups:** A ×7 (records 1, 2, 3, 4, 6, 7, 8), B ×1 (record 5); `culinary_groups: [A, B]`. Record 3 is a Chinese dish on a US publication (declared dish-tradition call); record 5 is an Australian author's site with a declared Chinese dish-tradition call, counted Group B on the author/publication; record 4 is a Hong Kong publication's Sichuan dish, counted Group A.
- **Temperature markers:** 0 numeric, 2 pull/core figures (records 1 and 3), 0 bath figures, 6 with no figure (records 2, 4, 5, 6, 7, 8) = 8. Gate not met; no consensus opened. Record 3's preferred 185 °F top is flagged; record 6's 180 °F / 82 °C is a poaching-liquid figure, not meat.
- **The 4-record floor is met** (8 records).
- **Search languages and terms (2026-12-22):** English (*poached chicken wings recipe white cut soy sauce quantities*, *poached chicken wings 165*, *drunk chicken wings zui ji recipe 醉鸡翼*, *"poached chicken wings" recipe 165*); Swedish (*kokta kycklingvingar recept pocherad kycklingvinge*, *pocherad kycklingvinge recept*, *kycklingvingar sjuda recept*); Chinese (*白切鸡翅 做法*, *醉鸡翼*); Russian (*куриные крылья отварные рецепт*, *куриные крылья рецепт отварить соевый соус белый перец*); Turkish (*tavuk kanat haşlama tarifi sote soğan*, *tavuk kanat haşlama tencerede tarifi soğan defne*, *"kanat haşlama" tarifi*); Korean and Japanese were not searched.
- **Negative searches / unsearched gaps:** no Group C or D poached-wing card was found. Turkish searches returned a pressure-cooker *kanat haşlama* card (`klasiktatlar.com/duduklude-pratik-kanat-haslama-21832.html`), whole-chicken or drumstick *tavuk haşlama* cards (`kevserinmutfagi.com`, `ekulis.com`) and sauced or baked wings (`yemek.com`, `lezzet.com.tr`), none a pot-poached wing dish. The Swedish searches returned poached chicken breast (`ica.se`) and boneless thigh fillet (`bakstunden.se`) cards plus oven wings, no poached wing card. Russian searches returned baked, fried or jarred wings; one boiled-wing lead is listed below. Japanese and Korean poached-wing searches were not run (time).
- **Examined and not used:**
  - `iamcook.ru/showrecipe/40913` — Сибирячка, "Вареные куриные крылья" (Russian, 2025-10-14; 700 g wings simmered at medium heat 30–45 min in soy, garlic, chili, bay leaf and honey) — a `boil` lead (medium-heat boil served as a dish), not counted here and not counted in `chicken_wing-boil.md` this pass.
  - `cook1cook.com/en/recipe/8860` — Karen Ling, "Soy Sauce Poached Chicken Wings" (community-submitted card on an aggregator; braises the wings in a brand-name soy sauce marinade, 15 wings; no date or figure; weak author verification) — lead.
  - `offthespork.blogspot.com/2008/12/soy-sauce-chicken-wings.html` — anonymous blog adaptation of a book; "about 2 kilos of wings" and pot ingredients, steps only partly printed — lead.
  - `houseandgarden.co.uk/recipe/white-cut-poached-chicken` and `souperdiaries.com/chinese-poached-chicken` — whole-chicken white-cut cards, wrong cut.
  - `redhousespice.com/drunken-chicken` (chicken legs; `charwok.com/drunken-chicken` is a copy), `seriouseats.com/drunken-chicken` (breasts or leg/thighs) — wrong cut.
  - `whereismyspoon.co/boiled-chicken-wings` — already counted in `chicken_wing-boil.md` (record 2); not counted here.
  - `tasteofhome`, `yemek.com/tarif/sulu-kanat` (sauced stewed wings, `braise`), `yemek.com/tarif/soslu-kanat` (marinated baked), `marcwiner.com` (soy-fried Turkish translation) — wrong method.
- **Uncertainty notes and limits:** records 4 and 5 print no publication date on the page; records 7 and 8 are publication-as-author blogs. Records 2, 4, 5, 6, 7 and 8 print no meat internal temperature; records 2, 7 and 8 use a short boil followed by a long covered off-heat steep as the poaching step. Record 2's cold and warm instructions are summarised and the cold version is the one counted. Record 6 gives the poaching-liquid temperature only. Record 3's 185 °F preference top is flagged; it is guidance for texture, not the recipe's endpoint. Record 5 counts 2 kg of wings with 8 eggs; the page gives no serving count. The three overlapping URLs with `chicken_wing-boil.md` were removed from `boil` at cut assembly (8 → 5 records, renumbered) and are counted in this `poach` leaf only.

> ✅ **CONFORMS TO TOR** — Verified 2026-12-22. Eight saved source recipes with full ingredients, numbered steps and honest temperature markers; Groups A ×7, B ×1; 0 numeric sources, 2 pull or core figures (165 °F / 74 °C), 0 bath figures and 6 records with no figure; `## Temperature evidence — the consensus gate is not met`; no consensus opened; search log with negative searches and limits.
