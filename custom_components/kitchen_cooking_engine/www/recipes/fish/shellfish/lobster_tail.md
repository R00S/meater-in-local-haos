<!-- KCE:CUT
type: cut
slug: lobster_tail
name: Lobster Tail
name_sv: Hummersvans
name_da: Hummerhale
category: fish
meat: shellfish
cut_type: Shellfish
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- grill
- oven_roast
doneness:
- name: tender
  target_c: 57
  target_f: 135
  min_c: 54
  min_f: 130
  max_c: 60
  max_f: 140
  usda_safe: false
- name: well_done
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 66
  max_f: 150
  usda_safe: true
  recommended: true
improvement_potential: 2230
cooking_methods_researched: 1
quality_assessed: 2026-04-29
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 2
-->
# Lobster Tail — Cut Overview

## Cut profile

Lobster tail is the tail segment of a lobster (*Homarus americanus* — American/Maine lobster; *Homarus gammarus* — European/Breton lobster; or *Panulirus argus* — Caribbean spiny lobster) separated from the body and claws. The edible flesh is the large tail muscle (*pleopod* and *telson* musculature), which is firm, white-to-pale-pink, sweet, and rich in natural glutamates. The segmented exoskeleton (shell) is a built-in heat shield that protects the flesh from overcooking and acts as a flavour-retaining vessel. Standard tail dimensions for cooking: 170–280 g (6–10 oz) spiny lobster tails, 3–5 cm thick at the broadest cross-section. Overcooking is the primary risk — muscle proteins tighten sharply above 62 °C; the pull window for moist, sweet meat is 58–62 °C. USDA minimum for lobster is 63 °C (145 °F).

## Styckesprofil

Hummersvans är svansen från en hummer — amerikansk (*Homarus americanus*), europeisk (*Homarus gammarus*) eller karibisk spinhummer (*Panulirus argus*) — skild från kropp och klor. Det ätbara är den stora svansmuskeln: fast, vit till blekrosa, söt och rik på naturliga glutamater. Det segmenterade skalet skyddar köttet mot värmen och fungerar som ett eget kärl, vilket är skälet till att svansen tål mer än krabbkött. Vanliga storlekar är 170–280 g med 3–5 cm över den bredaste delen. Överkokning är den stora risken: proteinerna drar ihop sig kraftigt och köttet blir segt och torrt, så ta svansen av värmen när köttet precis blivit fast och ogenomskinligt och låt eftervärmen göra resten.

## Research files by cooking method

- [Grill](./lobster_tail-grill.md)
- [Oven Roast](./lobster_tail-oven_roast.md)
## Improvement potential

2230

How the number was reached is written in he branch timeline, `docs/22f5f8cd174ece44c9d712fd-0.11.0.x.md`.

### Improvement priorities

1. **Both leaves are finished.** `grill` and `oven_roast` now carry a `## Temperature consensus` table and a method description, so the system credits two finished leaves (192) instead of two stubs (16).
2. **The two leaves disagree, and the grill table says so.** The oven records all print 55–58 °C pulled and 57–60 °C served; the grill records print 58–60 °C pulled and 60–65 °C served, which is above the 63 °C line the cut profile calls rubbery. Both are recorded; the profile is the narrower reading.
3. **Group C is still missing.** Turkish *ızgara ıstakoz* and other Group C lobster traditions were searched again in earlier passes without an accessible page, and nothing was found this pass. Group A is one record (Nobu, `grill`), Group D one (Nordström, `oven_roast`).
4. **The method survey is closed for now.** `cooking_methods_researched` is 1: grill and oven roast are the two methods the sources support, and no third turned up.
5. **The Swedish rows are not counted.** The `## Styckesprofil` of both leaves states the band, but neither argues it in Swedish, so 96 per leaf remains.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
