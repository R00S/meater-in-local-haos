# Ninja Combi Integration - Quick Reference

Quick reference for the EU/UK **12-function** Ninja Combi SFP700EU / SFP700UK in the Kitchen Cooking Engine.

## Documentation

| Document | Description |
|----------|-------------|
| [NINJA_COMBI_GUIDE.md](NINJA_COMBI_GUIDE.md) | Cooking guide, 12 functions, levels, sources |
| [research/APPLIANCE_DATA_ninja_combi.md](../research/APPLIANCE_DATA_ninja_combi.md) | Fact sheet with manual page sources |
| [examples/ninja_combi_simple_demo.py](examples/ninja_combi_simple_demo.py) | Demo script |

## Functions

**Combi Cooker side:**
- **Combi Meals** - base + water in pan Level 1, protein on Bake Tray Level 2
- **Combi Crisp** - water in pan Level 1, food on Bake Tray Level 2 or Crisper Tray in pan
- **Combi Bake** - water in pan, food on Crisper Tray or baking accessory
- **Steam** - water in Combi Cooker Pan Level 1, Crisper Tray in pan; no temperature setting
- **Rice/Pasta** - liquid and rice or pasta in Combi Cooker Pan Level 1; automatic
- **Prove** - 20-35°C; Crisper Tray in Combi Cooker Pan Level 1

**Air Fry / Hob side:**
- **Grill** - Bake Tray Level 2
- **Air Fry** - Crisper Tray in Combi Cooker Pan Level 1; add 5 minutes for preheat
- **Bake** - 120-210°C; preheats 3 minutes
- **Reheat** - temperature and time adjustable
- **Slow Cook** - Combi Cooker Pan Level 1 only; Hi/Lo; door closed at all times
- **Sear/Sauté** - Combi Cooker Pan Level 1 only; Lo1 to Hi5; door open at all times

## Levels and water

- **Level 1** - Combi Cooker Pan, bottom.
- **Level 2** - Bake Tray, top.
- No Level 3, no drip tray, no separate water tank.
- Water goes in the Combi Cooker Pan.
- Accessory names: Combi Cooker Pan, Crisper Tray, Bake Tray.

## Recipes in KCE

- 32 built-in recipes (IDs 1001-1032) plus 5 converted recipes (IDs 2001-2005).
- Each recipe has a `verified` flag and a `source` field.
- 21 recipes were checked and fixed against the UK Inspiration Guide and the EU recipe book. 11 recipes are not official Ninja recipes and are marked `UNVERIFIED`.
- The 5 converted recipes (IDs 2001-2005) are still unverified legacy adaptations.
- The recipe data uses the 12 EU/UK functions and Level 1 / Level 2 only.

## Example usage

```python
from custom_components.kitchen_cooking_engine import ninja_combi_helper as nch
from custom_components.kitchen_cooking_engine.ninja_combi_data import NinjaCombiMode

chicken_recipes = nch.search_recipes("chicken")
easy = nch.get_beginner_friendly_recipes()
recipe = nch.get_ninja_combi_recipe_by_id(1001)
print(nch.print_recipe(recipe))

needs_water = nch.needs_water_in_pan(NinjaCombiMode.COMBI_CRISP)
```

## Key points

1. Steam functions use water in the Combi Cooker Pan.
2. The timer starts only after steam builds or preheat completes.
3. Keep the door closed, except for Sear/Sauté (door open at all times).
4. Slow Cook must stay closed.
5. The manuals do not list a probe or state MEATER compatibility. An external probe can be used as a separate thermometer.

## Learn more

```bash
python3 docs/examples/ninja_combi_simple_demo.py
```

- [Cooking guide](NINJA_COMBI_GUIDE.md)
- [Source facts](../research/APPLIANCE_DATA_ninja_combi.md)
- [Recipe data](../custom_components/kitchen_cooking_engine/ninja_combi_data.py)
