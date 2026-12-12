<!-- KCE:CUT
type: cut
slug: whole_duck
name: Whole Duck
name_sv: Hel anka
name_da: Hel and
category: poultry
meat: duck
cut_type: Duck
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: leg_rendered
methods:
- oven_roast
- smoker
doneness:
- name: safe
  target_c: 74
  target_f: 165
  min_c: 74
  min_f: 165
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
- name: leg_rendered
  target_c: 82
  target_f: 180
  min_c: 79
  min_f: 175
  max_c: 88
  max_f: 190
  usda_safe: true
  recommended: true
improvement_potential: 2726
cooking_methods_researched: 1
quality_assessed: 2026-04-26
rest_time_min: 10
rest_time_max: 20
carryover_temp_c: 5
-->
# Whole Duck — Cut Overview

## Cut profile

A whole duck presents a significant cooking challenge: the breast meat is best at medium-rare (135–145 °F) while the legs and thighs need higher temperatures (165–175 °F) to break down their tougher connective tissue. This conflict is resolved either by accepting slightly overcooked breast in exchange for properly done legs, or by using a low-and-slow approach that slowly renders the abundant subcutaneous fat while keeping the breast moist. The USDA minimum for whole poultry is 165 °F measured in the thigh. Whole ducks weigh 4–6 lb (1.8–2.7 kg) on average and carry far more fat than chicken — that fat must be rendered out to achieve crackling skin.

Target internal temperature: **165 °F (74 °C) in the thigh** — USDA minimum for whole poultry. Breast will be well-done at this point; accept this or use the low-and-slow method which keeps breast juicier.

## Styckesprofil

En hel anka är fetare än någon annan stekfågel i vanlig handel, och större delen av fettet ligger under skinnet och måste renderas ut för att ytan ska bli krispig. Samtidigt vill bröstet ha lägre temperatur än låren, som är sega och bindvävsrika: antingen accepterar man ett välstekt bröst, eller så tar man fågeln långsamt och lågt och låter fettet rinna av efter hand. Pricka skinnet, salta och torka ytan före rostning, och häll av fettet ur formen med jämna mellanrum. Måltemperatur i appen är 74 °C i låret och 82 °C om du vill ha benen riktigt möra. I svensk handel säljs anka oftast fryst.

## Research files by cooking method

- [Oven Roast](./whole_duck-oven_roast.md) — 3 records, no tradition labels and a temperature summary
- [Smoker](./whole_duck-smoker.md) — 1 source: Winding Creek Ranch (225 °F to 145 °F in the thigh, glazed, then 300 °F to 165 °F in the breast, rest 10–15 min). `smoker` is now registered in `methods:`

## Improvement potential

**2726** under `IMPROVEMENT_POTENTIAL_SYSTEM.md` (base 3350 for poultry): cut file 128, two leaves at
8 (neither reaches the four-source gate), 4 leaf recipes 128, 1 leaf culinary-group bonus 32 (B), 2
leaf method descriptions 64, 2 leaf temperature sections 64, cut preferred temperatures 64, safe
temperature 32, behaviour 96 (English; the Swedish profile states no degrees).

### Improvement priorities

1. `whole_duck-smoker` was a stub outside `methods:` until 2026-12-12; it is now registered and holds one source, and needs three more
2. Groups A, B and C are missing from the oven leaf and A, C and D from the smoker leaf — a Chinese tea-smoked duck is the obvious Group A target for this method
3. The oven leaf's three records carry no `Culinary Group` labels, and its `## Cut profile` still copies the parent cut

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
