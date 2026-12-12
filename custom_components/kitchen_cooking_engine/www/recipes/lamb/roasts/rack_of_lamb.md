<!-- KCE:CUT
type: cut
slug: rack_of_lamb
name: Rack of Lamb
name_sv: Lammracks
name_da: Lammecarré
category: lamb
meat: lamb
cut_type: Roasts
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- grill
- oven_roast
doneness:
- name: rare
  target_c: 49
  target_f: 120
  min_c: 46
  min_f: 115
  max_c: 52
  max_f: 125
  usda_safe: false
- name: medium_rare
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
  recommended: true
- name: medium
  target_c: 60
  target_f: 140
  min_c: 57
  min_f: 135
  max_c: 63
  max_f: 145
  usda_safe: false
- name: medium_well
  target_c: 66
  target_f: 150
  min_c: 63
  min_f: 145
  max_c: 68
  max_f: 155
  usda_safe: true
improvement_potential: 2591
cooking_methods_researched: 1
quality_assessed: 2026-04-29
rest_time_min: 10
rest_time_max: 15
carryover_temp_c: 5
-->
# Rack of Lamb — Cut Overview

## Cut profile

Rack of lamb (the rib section with 7–8 French-trimmed rib bones) is one of the most prestigious and visually dramatic roasting cuts in European and North American cooking. A Frenched rack of lamb, coated in a herb crust (persillade or Dijon-breadcrumb), seared in a pan, then roasted in a hot oven 20–25 minutes, is a classic dinner-party centrepiece.

Because the meat is from the loin and has very little connective tissue, rack of lamb must be treated like a premium steak and never overcooked.

Target internal temperature: **52–57 °C (126–135 °F)** for medium-rare (the universal preference). Pull at 50–52 °C.

## Styckesprofil

Lammracks är halva lammsadeln i bit eller skivad: en kotlettrad med långa ben, tagen från främre delen av kotlettraden, och det mest prestigefyllda snittet på lammet. Benen lämnas extra långa och rensas så att de kan användas som handtag när man äter, och på svenska menyer syns ibland det engelska namnet frenched rack. En bit väger cirka 400 gram och räcker till två personer; två racks kan bindas ihop till en lammkrona. Bryn ytan i het panna och avsluta i ugn, och mät i kotlettradens muskel borta från benet: medium-rare ger rosa kärna, medium en fastare.

## Research files by cooking method

- [Grill](./rack_of_lamb-grill.md) — 4 sources: America's Test Kitchen (charcoal, two banks of coals, 120 °F medium-rare, 15 minutes tented), Mia Kouppa (Greek, 3 minutes a side then 15 minutes indirect to 125–130 °F), Foolproof Living (450 °F, a pull-and-serve table) and Serious Eats (Moroccan spice and herb crust, 130 °F, 10 minutes uncovered). Groups B and C
- [Oven Roast](./rack_of_lamb-oven_roast.md)

## Improvement potential

**2591** under `IMPROVEMENT_POTENTIAL_SYSTEM.md` (base 3455 for meat): cut file 128, two leaves at
192 (both carry four records and pass the four-source gate), 8 leaf records 256, leaf culinary-group
bonuses 64 (Group B and Group C in the new grill leaf; the oven roast leaf names no group), two leaf
method descriptions 64, two leaf temperature sections 64, cut preferred temperatures 64, safe
temperature 32, behaviour 0 (the profile gives one 52–57 °C target and a lower pull, not behaviour at
two temperatures).

### Improvement priorities

1. The oven roast leaf carries no `Culinary Group` label on its records and its cut profile is a copy of the parent's — it needs rewriting with method-specific analysis and labelled records
2. Groups A and D are missing from both leaves; a Swedish or Danish grill recipe and an Indian rack would each open a group
3. The new grill leaf records a real disagreement the cut file hides: the American test kitchen pulls at 120 °F and the Moroccan and Greek pages at 130 °F, and the cut file's `medium_rare` at 54 °C sits at the top of that range
4. `cooking_methods_researched: 1` was already set and this pass found no third method the tree lacks for a rack; the gaps here are groups and leaf quality, not missing methods

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
