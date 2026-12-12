<!-- KCE:CUT
type: cut
slug: trout
name: Trout Fillet
name_sv: Forell
name_da: Ørredfilet
category: fish
meat: white_fish
cut_type: White Fish
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium
methods:
- grill
- oven_roast
- pan_sear
- smoker
doneness:
- name: medium_rare
  target_c: 49
  target_f: 120
  min_c: 46
  min_f: 115
  max_c: 52
  max_f: 125
  usda_safe: false
- name: medium
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
  recommended: true
- name: well_done
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 66
  max_f: 150
  usda_safe: true
improvement_potential: 1990
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-05-31
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 2
-->
# Trout Fillet — Cut Overview

## Cut profile

Rainbow trout (*Oncorhynchus mykiss*) and brown trout (*Salmo trutta*, Swedish: forell,
Norwegian: ørret, German: Forelle, Italian: trota) are among the most widely cooked fresh-
water fish in Northern Europe and North America. The flesh is delicate, flaky, and mildly
flavoured with a slightly nutty quality; colour ranges from white to orange-pink depending
on diet. Trout fillets are typically thin (1–2 cm), which means they cook very quickly in a
pan — 3–5 minutes per side at medium-high heat. The skin crisps beautifully in butter or
olive oil. The key risk is overcooking: lean, thin trout flesh dries out rapidly past 65 °C.
Internal doneness is the same as for other finfish: 60–63 °C (140–145 °F, USDA minimum)
for fully cooked flesh that is just opaque. The MEATER probe must be inserted from the
thickest edge (lateral insertion) in thin fillets, or through the shoulder of a whole fish.

## Styckesprofil

Forell är den odlade regnbågsforellen (*Oncorhynchus mykiss*), den vanligaste forellen i svensk fiskdisk, medan den vilda släktingen i havet heter öring (*Salmo trutta*) — samma familj, olika fisk. Köttet är milt, ljust rosa till vitt och finflagigt, med en frisk sötvattensmak som klarar både smör och citron. Forellen säljs hel och rensad eller som filé med skinn, och den är tacksam att steka och grilla eftersom den är lagom fet. Pannstekning av filé: skinnsidan ned i het panna med smör i några minuter, vänd och låt eftervärmen göra resten — den är klar när köttet lättar i flagor och skinnet är krispigt. Sonden sätts i den tjockaste delen bakom huvudet på hel fisk, i filéns mitt om den är filéad.

## Research files by cooking method

- [Grill](./trout-grill.md) — 4 sources: LECKER and Grillfürst (German, 160–200 °C, 10–25 min, 65 °C core), BURNHARD (German, sear then indirect at 150 °C to 55–60 °C) and Blick (Swiss, 10 min a side, 65–70 °C). Group B only
- [Oven Roast](./trout-oven_roast.md) — 4 sources: Thomas Sixt (German, 220 °C, 25–35 min by weight, the eye test), LECKER (German, parchment at 200 °C, 25–30 min), Cuisine Actuelle (French, 150 °C, 30 min on a wine and onion bed) and Migusto / Migros (Swiss, 220 °C, about 15 min). Group B only; no page states an internal temperature
- [Pan Sear](./trout-pan_sear.md)
- [Smoker](./trout-smoker.md)

## Improvement potential

**1990** under `IMPROVEMENT_POTENTIAL_SYSTEM.md` (base 3350 for fish): cut file 128, four leaves 384,
17 leaf records 432 (the pan sear leaf's fifth record counts 16 at the fish threshold), leaf
culinary-group bonuses 64 (Group B in the new grill and oven roast leaves; the pan sear and smoker
leaves name no group), four leaf method descriptions 128, four leaf temperature sections 128, cut
preferred temperatures 64, safe temperature 32, behaviour 0.

### Improvement priorities

1. Groups A, C and D are absent from both new leaves; German-language grill and oven recipes were what
   the collection found, and no Swedish, Finnish or East Asian trout recipe was fetched
2. The pan sear leaf still copies the parent cut profile, so its description is not method-specific
3. The oven roast leaf states no internal temperature at all — its four sources use the eye and the
   clock — and the 49 °C `medium_rare` and 54 °C `medium` bands rest on USDA and general practice
4. `cooking_methods_researched` stays 0: this pass filled the two owed leaves and confirmed the four
   declared methods, but no full survey of trout methods has been written down

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
