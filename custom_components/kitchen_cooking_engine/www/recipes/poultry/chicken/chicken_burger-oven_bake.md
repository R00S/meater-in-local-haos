<!-- KCE:CUT_METHOD
type: cut_method
slug: chicken_burger
method: oven_bake
name: Chicken Burger × Oven Bake
category: poultry
meat: ground_poultry
cut_type: Ground
rest_time_min: 2
rest_time_max: 5
carryover_temp_c: 2
-->
# Chicken Burger × Oven Bake — Recipe Temperature Research

> **Partial leaf.** One verified source. The method is real and is published for this cut, but the leaf
> does not yet meet the 4–6 source gate in `RECIPE_COLLECTION_TOR.md`, and nothing below should be read
> as settled.

## Tree position

| Field | Value |
|-------|-------|
| Category | `poultry` |
| Cut type folder | `chicken/` |
| Cut slug | `chicken_burger` |
| Method slug | `oven_bake` |
| File | `chicken_burger-oven_bake.md` |
| Full path | `custom_components/kitchen_cooking_engine/www/recipes/poultry/chicken/chicken_burger-oven_bake.md` |

## Cut profile

Baking a chicken burger means putting the patty on parchment in a static or fan oven at 180–200 °C,
where it is heated by air on all sides at once and by contact with the tray underneath. For this cut the
trade is different from every other method in the tree: nothing browns the top, because the air in a
domestic oven does not reach the temperature a pan or a grill does, and nothing holds the moisture in,
because there is no lid. What the oven does give is evenness — the patty is the same temperature top and
bottom, so a thick patty cooks through without the crust burning first, which is exactly the failure the
pan and the air fryer both have. The consequence is that the crust has to be accepted as pale, or bought
with a higher oven temperature, oil brushed on the surface, or a few minutes under the grill at the end.
Binder and fat content matter even more here than on the stove, because the oven's dry air will take
everything the mixture cannot hold. Carryover is small on a 1.5 cm patty, about 2 °C, but the tray keeps
the underside warm, so it is the one method where a short rest does not cost the crust.

## Styckesprofil

Kycklingburgare i ugn läggs på bakplåtspapper och får varm luft runt om, vilket ger en jämn genomstekning
men en blek yta — ugnen når inte den temperatur som en panna eller ett galler ger. För att få färg penslas
biffarna med olja, gräddas i den övre delen av ugnen eller avslutas några minuter under grill-elementet.
Bindemedlet betyder mer här än på spisen, eftersom den torra luften tar allt som smeten inte kan hålla
kvar, och en mager färs blir torr fort. Mät i mitten av den tjockaste biffen, från sidan, och låt den vila
några minuter på plåten — eftervärmen är liten men undersidan håller värmen kvar.

## Source recipes

### 1. Yemek.com — Fırında Tavuk Köftesi (Turkish)
**Inspired by**: Yemek.com, "Yağ Çekme Derdi Yok: Fırında Tavuk Köftesi" (recipe by the Yemek.com editorial team); https://yemek.com/tarif/firinda-tavuk-koftesi (fetched 2026-12-05, HTTP 200)
**Serves**: 4 · **Prep**: 15 min (+15–20 min chilling) · **Cook**: 20 min · **Rest**: not stated

*Turkish oven-baked chicken köfte: whole breast minced in a food processor with onion, garlic and breadcrumbs, shaped and baked on parchment at 180 °C for 20 minutes. The source's own advice is that the oven must not exceed 180 °C or the köfte dry out.*

**Ingredients**
- 2 chicken breasts, cut into pieces
- 1 egg
- 1 onion
- 1 garlic clove
- 2 heaped tbsp dried breadcrumbs (*galeta unu*)
- 1 dessertspoon dried thyme
- 1 dessertspoon tomato paste (*salça*)
- 2 tsp salt
- 1 tsp black pepper
- 1 dessertspoon mild red pepper flakes

**Method**
1. Put the onion and garlic in a food processor and blitz them fine, then add the chopped chicken breasts.
2. Add the egg and the breadcrumbs and process again.
3. Add the spices, the tomato paste and the salt and process once more.
4. Turn the mixture into a bowl, knead it briefly by hand and shape it into köfte. If you have time, rest the mixture in the fridge 15–20 minutes before shaping.
5. Bake on a tray lined with baking parchment at 180 °C for 20 minutes — the source gives an air fryer as its alternative, turned once.
6. Probe the centre of the thickest köfte from the side before the tray comes out. **Pull temperature: not stated by source** — the source's cue is 20 minutes at 180 °C, with the warning not to exceed 180 °C.
7. Serve with any sauce you like.

*Final serving temperature: **not stated by source**.*

---

## Temperature evidence — no consensus possible

This leaf holds **one source recipe from one culinary group** (C Turkey). Both gates are unmet: it is far
below the 4–6 source floor, and the single source states no internal temperature, so
`## Temperature consensus` cannot be opened.

| Source | Tradition (group) | Stated core temperature | Setting | Endpoint cue instead |
|--------|-------------------|------------------------|---------|----------------------|
| Yemek.com | Turkish (C) | none | 180 °C, 20 min, parchment | 20 minutes, and "do not exceed 180 °C" |

What the source does establish is the method's shape: a moderate oven (180 °C), a bound mixture, a flat
patty on parchment, and a warning that higher heat dries the cut out — the same insight the other
leaves reach from the other direction, that this cut has no fat to spare.

## What makes this method special

An oven heats the patty by air on every face at once, without the contact heat a pan provides and without
the fast surface airflow an air fryer adds. For a lean, wet, bound mince that is the gentlest of the dry
methods: the temperature gradient through the patty is small, so a thick patty can reach its safety
endpoint without the outside being overcooked first. The cost is browning. Maillard browning needs a dry
surface above roughly 140 °C, and a 180 °C oven with a moist patty in it produces a surface that stays
near the wet-bulb temperature for the first ten minutes; the result is pale, slightly leathery, and
entirely dependent on the oil brushed on before baking or the grill element at the end. Nothing in the
oven bastes the meat, so the fat in the mixture and the water the binder holds are the whole moisture
budget.

## Summary

Baking is the even, hands-off way to cook a chicken burger: the patty cooks through without burning and
without a pan to watch, and the tray takes a whole batch at once. It suits a bound mixture of thigh or
breast mince and a cook who wants browning from the grill element rather than the oven air, and it suits
the cut badly when the mixture is lean and unprotected, because dry heat takes the moisture the cut has
least of. The cook gains evenness and batch size and gives up crust.

## Collection status and search log

- **Created 2026-12-05** on discovering a published oven-baked recipe for this cut; the method was not in
  the cut file's `methods:` list before this pass and was registered in the same change.
- **Searched in-language.** Turkish (`fırında tavuk köftesi`, `tavuk kıyması fırın`), Swedish
  (`kycklingburgare i ugn`, `kycklingfärs i ugn`), English (`baked ground chicken patties`).
- **Fetched and read in full (HTTP 200, 2026-12-05)**: yemek.com.
- **Examined and not used**: Mad for Madelskere's Danish air-fryer *kyllingefrikadeller* (its page offers an
  oven variant but gives no oven temperature or time, so it is not a recipe for this method); the Swedish
  *kycklingburgare* pages found in this pass are pan or grill recipes.
- **Culinary groups represented**: C (Turkish) only.
- **Numeric sources**: 0.
- **This leaf still needs**: three more sources from three other traditions, at least three of them
  numeric; a Swedish or Danish oven-baked ground-chicken patty would fill the Group D row, and a US or UK
  baked patty the Group B row.

> ⚠️ **PARTIAL RESEARCH — 1 of 4–6 sources, no numeric source, consensus gate not met.** Verified 2026-12-05.
