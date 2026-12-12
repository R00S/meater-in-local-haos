<!-- KCE:CUT
type: cut
slug: roasted_tomatoes
name: Roasted Tomatoes
name_sv: Rostade tomater
name_da: Bagte tomater
category: vegetables
meat: tomatoes
cut_type: Tomatoes
methods:
- air_fryer
- oven_broil
- oven_roast
- grill
- pan_fry
doneness:
- name: tender
  target_c: 95
  target_f: 203
  min_c: 90
  min_f: 195
  max_c: 100
  max_f: 212
  usda_safe: true
  recommended: true
- name: caramelized
  target_c: 160
  target_f: 320
  min_c: 150
  min_f: 300
  max_c: 175
  max_f: 350
  usda_safe: true
improvement_potential: 1394
cooking_methods_researched: 5
quality_assessed: 2026-10-27
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 1
-->
# Roasted Tomatoes — Cut Overview

## Cut profile

Tomatoes (*Solanum lycopersicum*) in the air fryer roast in 8–15 minutes depending on size and target: cherry tomatoes burst and caramelise in 8–10 minutes at 200 °C; halved plum tomatoes take 12–15 minutes to collapse and blister. The circulating air dehydrates the surface faster than a conventional oven, producing crisper, slightly wrinkled edges with concentrated sweetness. Air-fried tomatoes are particularly useful as fast toppings for pasta, pizza, bruschetta, or eggs. Pull temperature for burst cherry tomatoes (serving as-is) is 82–88 °C (180–190 °F); for halved plum tomatoes intended as a sauce base, 88–95 °C (190–203 °F). A MEATER probe is most practical in a larger tomato; for cherry tomatoes, rely on appearance (bursting, blistered) and time, or insert in the largest specimen. Carryover is negligible.

**Anatomy, and why it decides the method.** A tomato is a berry: a thin, waxy outer skin over a thick
pericarp wall (the "meat"), with two to five seed chambers — locules — filled with gel and seeds in the
middle, and a watery core running from stem to blossom end. Three consequences follow. The skin is only
slightly permeable, so any enclosed heat turns the water inside into steam and the half balloons and splits
before the pericarp has time to concentrate; that is why air frying and broiling, which drive water off the
cut face fast, work better than a sealed oven. The locule gel is 90 % water and collapses long before the
pericarp is tender, which is why a tomato can look collapsed and still taste raw. And the pericarp is the
only part with structure worth measuring — the probe target whenever one is used — while the gel around it
is thermally irrelevant.

## Styckesprofil

Rostade tomater är en beredning av tomater, och i svensk handel är det oftast kvisttomater, plommontomater eller körsbärstomater som gäller — svenskodlade frilandstomater från Gotland och Öland finns på sensommaren, resten av året importeras de, mest från Holland och Spanien. Tomaten består till runt 94 % av vatten och är rik på glutamat, vilket är förklaringen till att den smakar så mycket mer när vattnet drivits bort: ugnsrostning koncentrerar både sötma och umami. I svenskt kök hamnar de på bröd, i pasta, i ugnsplåten med fetaost och oliver och som tillbehör till grillat. I airfryer går det snabbt — körsbärstomater spricker och karamelliserar på 8–10 minuter vid 200 °C, halverade plommontomater tar 12–15 minuter.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Air fryer | [roasted_tomatoes-air_fryer.md](./roasted_tomatoes-air_fryer.md) | ✅ 4 records, 3 traditions |
| Grill | [roasted_tomatoes-grill.md](./roasted_tomatoes-grill.md) | ✅ 5 records, Group B |
| Oven broil | [roasted_tomatoes-oven_broil.md](./roasted_tomatoes-oven_broil.md) | ⚠️ 4 records, no internal temperature |
| Oven roast | [roasted_tomatoes-oven_roast.md](./roasted_tomatoes-oven_roast.md) | ✅ 4 records (Mexican, Italian, Levantine) |
| Pan fry | [roasted_tomatoes-pan_fry.md](./roasted_tomatoes-pan_fry.md) | ✅ 5 records, Groups B and C |

## Improvement potential

**1394** — base for vegetables is 3282. The number falls as the file gains data, so a lower number means less is
left to add. It is not a quality mark.

What the file already holds: five method files, all at the gate, twenty-two records, five culinary-group
instances, five method descriptions and five temperature discussions, cut temperatures and the safe temperature.
No behaviour row: no profile reasons across a degree figure.

Every declared method now has a leaf at the gate, and the two owed ones are as different as the method allows:
grilling is a four-to-ten-minute affair with a blistered face as the only test, and pan-frying is either a
twenty-minute water-driving exercise or a breaded two-minutes-a-side fry.

The gap the cut file already carried is unchanged and now bigger: the two new leaves add nine records and not one
of them states an internal temperature. Twenty-two records across five leaves, and the only numbers in the file
are oven and air-fryer settings.

### Improvement priorities

1. `no_internal_temperatures` — nine new records, zero probe figures. Every tomato page tests by look. A
   restaurant or test-kitchen page that probes a tomato would be the single most valuable find for this cut.
2. `inherited_doneness` — the hub's `tender` 95 °C and `caramelized` 160 °C are still unsupported by any of the
   twenty-two records.
3. `group_D_absent` — no Swedish or Russian record in any leaf, and the searches for one have now failed twice.
4. `oven_broil` — still the only leaf with no numbers at all.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*

## Data state and gaps

<!-- ledger-state: leaves=5 sources=22 silent=0 silent_leaves=0 methods=air_fryer,grill,oven_broil,oven_roast,pan_fry -->

State on 2026-12-12: five leaves, twenty-two records, no record anywhere that states an internal temperature.

| gap | status | evidence | effort | yield |
|---|---|---|---|---|
| `no_internal_temperatures` | open | 0 of 22 records probe the fruit | L | a probing source would change the whole cut |
| `inherited_doneness` | open | 95 °C and 160 °C are coding values with no source | M | decide in `cooking_data.py` |
| `group_D_absent` | searched-negative twice | Swedish and Russian searches found no distinct technique | — | none found |
| `groups_unlabelled` (air fryer, oven roast) | open | those leaves name no `Culinary Group` | S | relabel from the pages |