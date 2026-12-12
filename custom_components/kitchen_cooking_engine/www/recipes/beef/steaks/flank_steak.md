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
improvement_potential: 1007
cooking_methods_researched: 0 # Still 0: the method survey for this cut has not been done. Set to '1' only after the enum-wide survey is complete.
quality_assessed: 2026-12-12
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
- [Grill](./flank_steak-grill.md) — six records: five cookbook reconstructions flagged for verification and one fetched Swedish page (Hank's True BBQ, 54–56 °C ceiling, Group D)
- [Oven Roast](./flank_steak-oven_roast.md)
- [Pan Fry](./flank_steak-pan_fry.md)
- [Pan Sear](./flank_steak-pan_sear.md)
- [Sous Vide](./flank_steak-sous_vide.md)
## Improvement potential

1007

How the number was reached is written in the branch timeline, `docs/22f5f8cd174ece44c9d712fd-0.11.0.x.md`.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Method file `flank_steak-charcoal_grill.md` copies parent cut profile — rewrite `flank_steak-charcoal_grill.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it
3. **Integrity work, highest value (recorded 2026-12-12):** `flank_steak-grill.md` rows 1–5 are cookbook reconstructions with invented probe steps and unverified pull figures. Each needs a fetched page or a replacement. Row 6 (Hank's True BBQ, Sweden) was added on 2026-12-12 and is the leaf's first verified source and its first Culinary Group D record.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
