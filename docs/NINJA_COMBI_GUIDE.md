# Ninja Combi SFP700EU / SFP700UK Cooking Guide

This guide covers the **12-function EU/UK Ninja Combi**. The machine facts come from the Ninja Combi manuals and are recorded with sources in [research/APPLIANCE_DATA_ninja_combi.md](../research/APPLIANCE_DATA_ninja_combi.md).

## The 12 functions

### Combi Cooker side

1. **Combi Meals** (150-240°C, up to 60 minutes)
   - Combi Cooker Pan at Level 1 with the base and water.
   - Bake Tray at Level 2 with protein and crispy vegetables.
   - The timer starts after steam builds.

2. **Combi Crisp** (150-240°C, 1-45 minutes)
   - Put water in the Combi Cooker Pan at Level 1.
   - Put food on the Bake Tray at Level 2, or on the Crisper Tray in the pan.
   - Do not open the door while steam builds. The timer starts when steam is up.

3. **Combi Bake** (105-210°C)
   - Put water in the Combi Cooker Pan: 1/2 cup for 15 minutes or less, 1 cup above 15 minutes unless the recipe says otherwise.
   - Put food on the Crisper Tray or a baking accessory.
   - Steam builds for about 20 minutes before the timer starts. Do not open the door while steam builds.

4. **Steam**
   - Put water in the Combi Cooker Pan at Level 1. Put the Crisper Tray in the pan and food on top.
   - There is no temperature setting. Time is 1 minute to 1 hour 15 minutes.
   - The unit preheats to a boil; the timer starts when preheating completes.

5. **Rice/Pasta**
   - Put liquid and rice or pasta in the Combi Cooker Pan at Level 1.
   - Select RICE or PASTA. There is no temperature setting.

6. **Prove** (20-35°C in 5°C steps; 15 minutes to 4 hours in 5-minute steps)
   - Put the Crisper Tray in the Combi Cooker Pan at Level 1. Put the dough on top.

### Air Fry / Hob side

7. **Grill**
   - Use the Bake Tray at Level 2. Temperature is adjustable; the manual does not print the range.

8. **Air Fry** (150-240°C)
   - Put the Crisper Tray in the Combi Cooker Pan at Level 1.
   - Add 5 minutes to the suggested cook time for preheat.
   - Open the door to toss with silicone-tipped tongs.

9. **Bake** (120-210°C, up to 4 hours)
   - The unit preheats for 3 minutes before the timer starts.
   - Use the level and accessory in the recipe or manual guide.

10. **Reheat**
    - Temperature and time are adjustable.
    - The UK booklet uses the wording "Cook & Crisp tray in the bottom of the pot". The exact accessory name is not clear; normally this is the Combi Cooker Pan at Level 1.

11. **Slow Cook** (Hi/Lo; LO 6-12 hours, HI 4-12 hours)
    - Use the Combi Cooker Pan only at Level 1, with no Crisper Tray.
    - Add food and liquid; never use empty.
    - Always keep the door closed. Temperature in °C is not printed.

12. **Sear/Sauté** (Lo1 to Hi5; no time setting)
    - Use the Combi Cooker Pan only at Level 1.
    - Keep the door open at all times.
    - Preheat 2-5 minutes. Auto off after 1 hour on 4/Hi5 or 4 hours on Lo1-3.

SFP701 models in the US add Sous Vide, Pizza and Toast, and use the names Broil and Proof. They do not have Reheat.

## Levels and accessories

There are only two levels:

- **Level 1** - Combi Cooker Pan, bottom. Water goes in this pan.
- **Level 2** - Bake Tray, top.

There is no Level 3, no drip tray and no separate water tank.

Included accessories: Combi Cooker Pan, Crisper Tray (US name: Crisper Plate), Bake Tray.

## How it cooks

- Steam comes from water in the Combi Cooker Pan, not from a tank.
- Combi modes show progress bars while steam builds. The countdown starts after steam is up.
- Browning comes from rapid cyclonic air.
- Arrange food in one even layer with no overlap. Shake or turn halfway through if needed.
- Steam releases through the air socket vent. Do not block the side or rear vent while the lid is closed.
- Keep at least 15 cm free above and on all sides. Do not use under cabinets.
- Keep the door closed, except for Sear/Sauté (door open at all times). Slow Cook must stay closed.

## Using a temperature probe

The manuals do not list a probe or state MEATER compatibility. An external probe can still be used as a separate thermometer. The KCE probe path reads its own probe entity and does not change the oven controls.

## Recipes in KCE

`ninja_combi_data.py` has 32 built-in recipes (IDs 1001-1032) and 5 converted recipes (IDs 2001-2005). The 32 recipes were checked on 2027-01-02 against the UK Inspiration Guide (2024) and the official EU recipe book (2024).

- Each recipe has a `verified` flag and a `source` field.
- `verified=True` means the mode, time, temperature and key steps match a Ninja source. Ingredient quantities can be adapted.
- `verified=False` recipes are not official Ninja recipes. Their note starts with `UNVERIFIED`. Check them before use.
- The 5 converted recipes (IDs 2001-2005) are still unverified legacy adaptations.

## Sources

- UK SFP700 Series Instruction booklet, `SFP700UK_Series_IB_MP_240301_Mv1` (2024)
- UK Inspiration Guide `SFP700UK_IG_QSG_MP_240321_Mv1` (2024)
- Official EU SFP700EU recipe book (2024)
- US SFP700 Series Inspiration Guide, `docs/SFP700Series_IG_QSG_REV_Mv4.pdf` (2023)
- EU SFP700EU panel photo and SharkNinja EU product pages
- Full source list: [research/APPLIANCE_DATA_ninja_combi.md](../research/APPLIANCE_DATA_ninja_combi.md)
