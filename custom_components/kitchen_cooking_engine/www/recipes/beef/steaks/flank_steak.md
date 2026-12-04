<!-- KCE:CUT
type: cut
slug: flank_steak
name: Flank Steak
name_sv: Flankstek
name_da: Okseflanksteak
category: beef
meat: cow
cut_type: Steaks
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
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
improvement_potential: unrated
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 2
-->
# Flank Steak — Cut Overview

## Cut profile

Flank steak is a flat, thin muscle cut from the abdominal wall of the animal (the flank primal), with long, coarse muscle fibres running visibly along its length. The cut is lean, relatively tough, and has minimal intramuscular fat — it lacks the marbling of a ribeye but compensates with bold, beefy flavour. Charcoal grilling is the quintessential method for flank steak: the high, direct radiant heat from glowing embers creates a rapid, intense Maillard crust across the wide flat surface before the interior has time to overcook. Flank steak must be cooked quickly over very high heat and sliced thinly across the grain for tenderness — cooking it slowly defeats the purpose. Carryover is minimal in a thin flank steak, but because it is typically cooked over extremely high heat, the brief internal temperature rise after removal from the grill can bring the steak from medium-rare to medium if not watched carefully.

## Styckesprofil

Flankstek är en platt, avlång muskel från bukväggen, närmare bestämt från kållappen (slaksidan) vid djurets ljumske. I Sverige tas i praktiken bara flanksteken tillvara ur kållappen — resten går till färs och chark — medan andra länder skär ut till exempel bavette ur samma muskelgrupp. Det är ett magert snitt med långa, grova fibrer och tydlig nötsmak, helt utan marmorering.

Formen är jämntjock och flat, vilket gör den lätt att få jämnt tillagad och lämpad för snabb tillagning över hög värme: en het panna eller glödande kol ger Maillardyta på den stora kontaktytan innan insidan hinner gå för långt. Över medium drar de långa fibrerna ihop sig och pressar ut vätska, och då hjälper ingen vila. Skiva alltid tunt och tvärs över fibern — riktningen syns tydligt och är avgörande för mörheten. Eftervärmen är liten, omkring 2 °C, eftersom den tunna skivan snabbt tappar värme.

## Research files by cooking method

- [Charcoal Grill](./flank_steak-charcoal_grill.md)
- [Grill](./flank_steak-grill.md)
- [Oven Roast](./flank_steak-oven_roast.md)
- [Pan Fry](./flank_steak-pan_fry.md)
- [Pan Sear](./flank_steak-pan_sear.md)
- [Sous Vide](./flank_steak-sous_vide.md)
## Improvement potential

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Method file `flank_steak-charcoal_grill.md` copies parent cut profile — rewrite `flank_steak-charcoal_grill.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it
3. Missing Culinary Group D tradition(s) — add Culinary Group D source recipes to method leaf files — each tradition needs at least one recipe across the method files

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
