<!-- KCE:CUT
type: cut
slug: sirloin_steak
name: Sirloin Steak
name_sv: Ryggbiff
name_da: Bøf af tykstegsfilet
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
improvement_potential: 319
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 3
-->
# Sirloin Steak — Cut Overview

## Cut profile

The sirloin steak is cut from the sirloin primal, which sits between the short loin (where the NY strip originates) and the round. Top sirloin is the most common steak cut from this primal — it is a firm, relatively lean steak with a bold beefy flavour from the greater muscle activity of this region of the carcass. Compared to the NY strip, top sirloin has less marbling and a slightly coarser grain, making it less forgiving of overcooking; compared to the round, it is noticeably more tender. Pan searing suits sirloin well because the high heat compensates for the reduced marbling by creating a flavourful crust — the Maillard reaction is the primary flavour contribution to a seared top sirloin. The cap muscle (*picanha* region of the sirloin cap) is sometimes separated and considered a distinct cut; this leaf concerns the main top sirloin steak. Carryover is 4–5 °C.

## Styckesprofil

Ryggbiffen är den långa ryggmuskeln (*longissimus dorsi*) som sitter mellan entrecôten och rostbiffen, på utsidan av ryggraden. Det som i amerikansk styckning kallas *sirloin* är den bakre delen av samma muskel, ovanför filén, medan *strip loin* är den främre delen — svensk handel säljer hela stycket som biffrad eller utskuren biff. Jämfört med entrecôten är ryggbiffen fastare och betydligt magrare, med grövre fiber och sparsamt insprängt fett, vilket gör den mindre förlåtande för överkokning men klart mörare än bakdelsköttet. Fibrerna löper snett genom biten, så både stek och skivor ska skäras tvärs över dem. Vid stekning blir den brynta ytan det viktigaste smaktillskottet eftersom det intramuskulära fettet är så sparsamt, och köttet bör inte tillagas förbi medium. Räkna med 3–5 °C eftervärmning.

## Research files by cooking method

- [Air Fryer](./sirloin_steak-air_fryer.md)
- [Charcoal Grill](./sirloin_steak-charcoal_grill.md)
- [Grill](./sirloin_steak-grill.md)
- [Oven Roast](./sirloin_steak-oven_roast.md)
- [Pan Fry](./sirloin_steak-pan_fry.md)
- [Pan Sear](./sirloin_steak-pan_sear.md)
- [Sous Vide](./sirloin_steak-sous_vide.md)
## Improvement potential

319

How the number was reached is written in the branch timeline, `docs/22f5f8cd174ece44c9d712fd-0.11.0.x.md`.

### Improvement priorities

1. **All seven leaves are finished.** Each carries a `## Temperature consensus` table and a method description, so the system credits seven finished leaves (672) where the last pass credited seven stubs (56). `oven_roast` is the widest leaf in the cut, because ICA prints a four-step scale rather than one figure.
2. **Group D has one page and it argues the other way.** ICA's *Ryggbiff i ugn* (125 °C, 50–54/55–57/58–65/70 °C, 10 minutes in parchment) is in `oven_roast`. It sears first and finishes low, the reverse of the rest of that leaf, and its consensus section now says which order each record uses.
3. **The method survey is still open.** `cooking_methods_researched` stays 0: the seven declared methods were not re-surveyed in this pass, and no page found one the list is missing.
4. **The Swedish rows are not counted yet.** Every leaf's `## Styckesprofil` states the method's own band and the carryover it gives, but none of them argues why that figure belongs to the method, and no leaf has a Swedish consensus table. That is 96 per leaf — description, temperature and behaviour — still on the table.

### Notes

- The `oven_roast` leaf's profile says the low oven is used first; with ICA's record in it the leaf now holds both orders. Its consensus section, when written, has to say which order each record uses.
- Records 1–5 of every leaf are book citations without a URL.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
