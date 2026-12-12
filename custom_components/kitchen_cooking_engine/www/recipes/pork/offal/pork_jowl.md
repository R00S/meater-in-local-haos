<!-- KCE:CUT
type: cut
slug: pork_jowl
name: Pork Jowl / Guanciale
name_sv: Griskind
name_da: Guanciale / svinekæbe
category: pork
meat: pig
cut_type: Other / Offal
usda_safe_c: 71
usda_safe_f: 160
recommended_doneness: pulled
methods:
- braise
- oven_roast
- pan_fry
doneness:
- name: pulled
  target_c: 93
  target_f: 200
  min_c: 88
  min_f: 190
  max_c: 96
  max_f: 205
  usda_safe: true
  recommended: true
improvement_potential: 2199
cooking_methods_researched: 3
quality_assessed: 2026-04-27
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 3
-->
# Pork Jowl / Guanciale — Cut Overview

## Cut profile

Pork jowl is the cheek and jaw area of the pig, encompassing both the buccinator (the same muscle as `cheek`/`pork_cheek`) and the surrounding subcutaneous fat and skin. It is most commonly prepared in one of two ways: (1) **cured as guanciale** — salt-cured and dried for 3–4 weeks, the classic Italian cured-meat preparation used in pasta all'amatriciana and carbonara; or (2) **braised or slow-cooked fresh** — the uncured jowl, which is almost entirely composed of fat and skin with some intercostal muscle, makes an extraordinarily rich braise or oven-roast when cooked to 88–96 °C / 190–205 °F.

**Anatomy and structure**: the jowl is loosely defined in different butchery traditions. In American BBQ, "pork jowl" typically refers to the entire facial fat plate — a large, flat, heavily fatty slab (400–800 g) used for smoking or braising. In Italian tradition, guanciale is a smaller cured lobe. In Korean and Chinese cooking, pork jowl (항정살 / 猪颈肉) refers specifically to the neck-jowl muscle, a more lean, firm muscle grilled at high heat. The fat-to-lean ratio in uncured fresh jowl is very high compared to belly.

**Temperature target (braised/slow-cooked)**: the `pulled` doneness target (88–96 °C, target 93 °C) is correct. At this temperature the collagen has fully converted to gelatin and the subcutaneous fat has rendered, producing the characteristic silky-unctuous texture. Below 82 °C the fat remains waxy and the skin does not soften.

**Temperature target (grilled — Korean style)**: when the neck-jowl muscle is grilled as individual portions, the target is well-done at 71 °C / 160 °F as the USDA requires for pork.

**Probe placement (braise)**: insert from one end of the jowl, tip at the geometric centre of the thickest meat (not into a fat pocket). In a braise vessel with multiple pieces, insert into the largest. For flat BBQ-style slabs, insert horizontally from the side.

## Styckesprofil

Griskind är grisens kind- och käkparti med svål och underhudsfett kvar, och det är av den italienska traditionen saltar och torkar *guanciale*. Färsk griskind består mest av fett och svål med inslag av tuggmuskel och blir osannolikt rik och mjuk av långsam tillagning; i svensk butik säljs den ofta rimmad, och då är den redan saltad och behöver bara kokas eller bräseras mör. För färsk griskind krävs lång tid så att fettet renderar och svålen mjuknar — avbryts tillagningen för tidigt är fettet vaxartat och svålen seg. Skuren i tunna skivor och grillad över glöden är den färdig när fettet smält och kanterna fått färg.

## Research files by cooking method

- [Braise](./pork_jowl-braise.md) — 3 sources, Groups A, B, C and D
- [Oven Roast](./pork_jowl-oven_roast.md) — 4 sources, Groups A, B, C
- [Pan Fry](./pork_jowl-pan_fry.md) — 4 sources, Groups A, B

## Improvement potential

**2199** — base for meat is 3455. The number falls as the file gains data, so a lower number means less is left
to add. It is not a quality mark.

What the file already holds: three method files, two at the gate, eleven records, nine culinary-group instances —
the widest coverage in the offal chapter — three method descriptions, three temperature discussions, cut
temperatures and the safe temperature.

Jowl is now the best-covered offal cut in the tree for culinary groups: the braise leaf alone has A, B, C and D,
and the two new leaves add a Thai roast and a Korean fry. That was the cut file's first priority for three passes
and it is closed.

The weakness is the numbers. Only one record in the two new leaves states an internal temperature — 160 °F for a
whole roasted jowl — and none of the pans does. The cut recommends 93 °C for pulling, and nothing here evidences
it: the pages test by skin colour and by the meat giving way.

### Improvement priorities

1. `doneness_unsupported` — the `pulled` 93 °C band has no record behind it. A page that probes a whole jowl to
   190–205 °F would close it.
2. `pork_jowl-braise.md` — one record owed for the gate.
3. `pan_fry` pull figure — only one of four records probes, and it gives 145 °F, which is the current whole-pork
   figure and well below the cut's 71 °C.
4. Group D absent from the two new leaves — the braise leaf has it, the roast and fry leaves do not.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*

## Data state and gaps

<!-- ledger-state: leaves=3 sources=11 silent=0 silent_leaves=0 methods=braise,oven_roast,pan_fry -->

State on 2026-12-12: three leaves, eleven records, three traditions represented, one number in the whole cut.

| gap | status | evidence | effort | yield |
|---|---|---|---|---|
| `doneness_unsupported` | open | 93 °C recommended; highest recorded figure is 160 °F / 71 °C | M | a probing page for a whole jowl |
| `leaf_below_gate:braise` | open | three records | S | one more braise record |
| `numbers_absent` | open | seven of eleven records state no temperature | M | any page that probes jowl |