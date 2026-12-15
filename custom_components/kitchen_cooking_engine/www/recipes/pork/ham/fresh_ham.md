<!-- KCE:CUT
type: cut
slug: fresh_ham
name: Fresh Ham
name_sv: Färsk skinka
name_da: Skinkesteg
category: pork
meat: pig
cut_type: Ham
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- oven_roast
- smoker
doneness:
- name: medium
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 66
  max_f: 150
  usda_safe: true
- name: well_done
  target_c: 71
  target_f: 160
  min_c: 68
  min_f: 155
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
improvement_potential: 2271
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 15
rest_time_max: 30
carryover_temp_c: 5
-->
# Fresh Ham — Cut Overview

## Cut profile

A fresh (uncured, unsmoked) ham is the entire hind leg of a pig — bone-in, skin-on, with the femur and aitchbone running through the centre and a thick layer of subcutaneous fat under the rind. It is distinct from cured or smoked ham: the muscle has its full natural moisture, the rind is supple rather than salted-firm, and the fat has not been altered by brine. The meat is dense and collagen-rich, so it needs either a long, moderate oven cook or a low smoker to render the fat and soften the connective tissue without drying the outside.

The two leaves give two temperature families. Oven records run 425–475 °F (218–246 °C) briefly, then 300–350 °F (149–177 °C) or 140 °C; two US recipes pull at **140–145 °F (60–63 °C)** and let carryover reach **150 °F (66 °C)**, one pulls at **150 °F (66 °C)**, the Norwegian roast pulls at **65 °C (149 °F)** before a 200 °C crisping stage, and the Cuban pernil goes to **160 °F (71 °C)** to fall apart. At **60–63 °C** the centre is rosy and juicy; at **66 °C** after rest it is firm and sliceable; at **71–77 °C** it is well done and falling apart. Smoker records run 220–250 °F (104–121 °C) and pull between **145 and 165 °F (63–74 °C)**, with two US barbecue sources pushing to **160–190 °F (71–88 °C)** for pulled ham. Carryover is 4–6 °C in a 4–6 kg leg; rest 15–45 minutes loosely tented before carving. Probe the thickest part away from the bone.

## Styckesprofil

Färsk skinka är grisens hela bakben, orimmad, med ben, svål och fettkappa kvar. Den är saftigare och mildare än den rimmade skinkan och används till stora stekar som ska skivas eller ätas kall. Fettkappan skyddar köttet under den långa tiden i ugn eller rökare, och svålen blir krispig om den ritsas och saltas. Sond i den tjockaste delen borta från benet, och lång vila före skärning. I ugnen tar källorna ut steken vid 60–63 °C eller 65 °C och låter eftervärmen gå mot 66 °C; den kubanska pernilen går till 71 °C. I rökaren ligger slutpunkten mellan 63 och 74 °C, och för rivet kött 71–77 °C eller ända upp till 88 °C. Vid 60–63 °C är mitten rosa och saftig; vid 66 °C efter vila är den fast och skärbar; vid 71–74 °C har fibern blivit mör, och vid 77–88 °C faller köttet isär.
## Research files by cooking method

- [Oven Roast](./fresh_ham-oven_roast.md) — 4 fetched sources (Cuban, US ×2, Norwegian); covers Groups B, C and D; ✅ four-record floor, Group A missing
- [Smoker](./fresh_ham-smoker.md) — 4 fetched sources (US ×4); ⚠️ count met, Group B only; carries the 63 °C sliceable vs 71–88 °C pulled split

## Improvement potential

Improvement potential measured **2271** on 2026-12-15 under the current potential scale. The cut has two finished method leaves — oven roast and smoker — with **8 source records** across **4 culinary-group placements** (oven B/C/D, smoker B). Both leaves meet the four-record floor. The gaps are the missing Culinary Group A tradition, the US-only smoker leaf, and the still-unresearched slow-cooker/grill/braise methods that keep `cooking_methods_researched` at 0.

### Improvement priorities

1. Culinary Group A: add an Asian or Middle Eastern fresh-ham recipe (for example a Chinese braised or roasted ham leg, or a Filipino/Indian whole-leg preparation) to either leaf; the oven leaf covers B/C/D and the cut needs A to close the tradition set.
2. Distinct-tradition depth on the smoker leaf: one non-US barbecue record (Canadian, UK, Caribbean or Scandinavian) would close the open distinct-tradition gate.
3. Survey remaining methods — slow cooker, grill/rotisserie and braise — and either add leaves or record them as searched-negative; then set `cooking_methods_researched: 1`.
4. Oven leaf: one Group A record and a documented crackling/carryover note for boneless roasts (Matprat) would strengthen the cut-form discussion.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
