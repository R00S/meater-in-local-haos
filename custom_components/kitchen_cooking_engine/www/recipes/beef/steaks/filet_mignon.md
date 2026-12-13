<!-- KCE:CUT
type: cut
slug: filet_mignon
name: Filet Mignon / Tenderloin Steak
name_sv: Oxfilé
name_da: Oksemørbradbøf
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
- pan_fry
- pan_sear
- sous_vide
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
improvement_potential: 479
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 4
-->
# Filet Mignon / Tenderloin Steak — Cut Overview

## Cut profile

Filet mignon is cut from the narrow end (small end) of the beef tenderloin — the psoas major muscle, which runs alongside the spine and does virtually no work during the animal's life. It is the most tender cut in the carcass, with almost no intramuscular fat (marbling) or connective tissue, making it both delicate and vulnerable to drying out. The air fryer circulates very hot air around the steak at high velocity, creating convection browning on the exterior while cooking the interior — the result is a decent Maillard crust without the smoke of a grill or the fat-pooling effect of a skillet. Because filet mignon is exceptionally lean, the air fryer's hot-air convection is forgiving compared to direct-contact methods. Carryover is minimal but present — the small, round geometry of a filet mignon dissipates heat quickly after removal from the enclosed air fryer basket.

## Styckesprofil

Oxfilé är den möraste detaljen på nötkreaturet och sitter på insidan av ryggraden; muskeln (psoas major) arbetar i stort sett inte alls under djurets liv. En hel oxfilé delas i tre delar: huvudet (den tjocka änden med något grövre fibrer), mittpartiet som kallas chateaubriand och den smala svansen. Filet mignon skärs från den smala änden eller från huvudet och säljs som tunna skivor eller medaljonger — i svensk butik ofta bara märkt oxfilé.

Filén har varken marmorering eller nämnvärd bindväv, vilket ger en nästan smörig mörhet men också gör den känslig: över medium torkar fibrerna ut snabbt och smaken blir platt. I luftfryer cirkulerar het luft kring den lilla medaljongen och ger en hygglig yta utan rök, men eftersom det inte finns något fett som bastar blir ytan mattare än vid stekning i panna. Den lilla, runda formen håller dåligt kvar värme, så eftervärmningen är måttlig men ska räknas in; sonden hör hemma i medaljongens mitt.

## Research files by cooking method

| Method | Leaf file | Records | Groups |
|--------|-----------|---------|--------|
| air_fryer | [filet_mignon-air_fryer.md](filet_mignon-air_fryer.md) | 5 | A, B |
| charcoal_grill | [filet_mignon-charcoal_grill.md](filet_mignon-charcoal_grill.md) | 5 | A, B, C |
| grill | [filet_mignon-grill.md](filet_mignon-grill.md) | 5 | A, B |
| oven_roast | [filet_mignon-oven_roast.md](filet_mignon-oven_roast.md) | 5 | A, B |
| pan_fry | [filet_mignon-pan_fry.md](filet_mignon-pan_fry.md) | 7 | A, B, D |
| pan_sear | [filet_mignon-pan_sear.md](filet_mignon-pan_sear.md) | 5 | A, B |
| sous_vide | [filet_mignon-sous_vide.md](filet_mignon-sous_vide.md) | 5 | A, B |

## Improvement potential

479

How the number was reached is written in the branch timeline, `docs/22f5f8cd174ece44c9d712fd-0.11.0.x.md`.

### Improvement priorities

1. **Every leaf rests on book citations, not URLs.** Rows 1–5 of each of the seven leaves name a book and a site home page, and none was fetched in this pass. Prior verification stands under the rules, but a fetched page per row is the largest honest gain left in this cut.
2. Group D now has two records, both Swedish and both in `pan_fry` (ICA, Svenskt Kött). The other six leaves are still A and B only, and the pan-fry leaf carries the whole Group D row for the cut.
3. `cooking_methods_researched` stays 0: the seven methods were not re-surveyed this pass, so whether the cut has a method the tree does not list is still open.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
