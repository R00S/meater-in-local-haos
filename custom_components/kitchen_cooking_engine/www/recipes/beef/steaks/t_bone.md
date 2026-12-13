<!-- KCE:CUT
type: cut
slug: t_bone
name: T-Bone / Porterhouse
name_sv: T-benstek
name_da: T-bone / porterhouse
category: beef
meat: cow
cut_type: Steaks
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- air_fryer
- charcoal_grill
- grill
- oven_roast
- pan_sear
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
- name: well_done
  target_c: 71
  target_f: 160
  min_c: 68
  min_f: 155
  max_c: 77
  max_f: 170
  usda_safe: true
improvement_potential: 1183
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-27
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 4
-->
# T-Bone / Porterhouse — Cut Overview

## Cut profile

The T-bone steak is defined by the T-shaped lumbar vertebra that separates two anatomically distinct muscles: the larger *striploin* (*longissimus dorsi*) on the long side of the bone, and the smaller *tenderloin* (*psoas major*) fillet on the short side. This is T-bone's defining structural characteristic — it delivers two different eating experiences in one steak, but creates a cooking challenge: the tenderloin cooks faster and dries out above 60 °C, while the strip can tolerate slightly higher temperatures. The bone itself acts as a thermal insulator, meaning meat immediately adjacent to the bone lags 3–5 °C behind the open muscle.

T-bone is cut from the short loin, anterior to the sirloin. Thickness is typically 2.5–4 cm; a *porterhouse* is cut from the same region but thicker and with a larger fillet portion. The MEATER probe is always placed in the striploin portion, away from the bone, for the most reliable temperature reading.

## Styckesprofil

T-benstek är en skiva av biffraden där ryggbiffen sitter kvar på benets ena sida och oxfilén på den andra, åtskilda av det T-formade kotbenet. Det ger två helt olika köttbitar i samma skiva: ryggbiffen är fastare och magrare och tål något högre temperatur, medan filén är mörast på djuret och torkar ut redan över 60 °C. Benet isolerar, så köttet närmast benet ligger alltid 3–5 °C efter den fria muskeln. En porterhouse skärs längre bak i biffraden och har därför större filédel; skivas biffraden med ben men utan filé kallas den i svensk styckning klubbstek eller enkelbiff. Tjockleken är oftast 2,5–4 cm, och sonden placeras alltid i ryggbiffen, bort från benet. Räkna med 4–5 °C eftervärmning.

## Research files by cooking method

- [Air Fryer](./t_bone-air_fryer.md)
- [Charcoal Grill](./t_bone-charcoal_grill.md)
- [Grill](./t_bone-grill.md)
- [Oven Roast](./t_bone-oven_roast.md)
- [Pan Sear](./t_bone-pan_sear.md)
## Improvement potential

1183

How the number was reached is written in he branch timeline, `docs/22f5f8cd174ece44c9d712fd-0.11.0.x.md`.

### Improvement priorities

1. **All five leaves are finished.** Each carries a `## Temperature consensus` table built from its own five records and a description of what the method does to a two-muscle steak, so the system credits five finished leaves (480) instead of five stubs (40). Every table probes the striploin and states what the fillet does in the same steak.
2. **Group A has no record at all, and Group C has one.** Ottolenghi's herb-oil record in `grill` is the only Group C page; no Japanese, Korean or other Group A T-bone page was read.
3. **Group D is still missing.** The Swedish name is *T-benstek* and the cut is sold in Swedish shops, but no Swedish, Danish or Polish T-bone page was found.
4. **The method survey is still open.** `cooking_methods_researched` stays 0: the five declared methods were not re-surveyed, and no page found a sixth.
5. **The Swedish rows are not counted.** Every leaf's `## Styckesprofil` states the method's band and carryover in Swedish, but none argues why the figure belongs to the method, so the Swedish description, temperature and behaviour rows (96 per leaf) are still on the table.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
