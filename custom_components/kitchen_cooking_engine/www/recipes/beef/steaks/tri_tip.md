<!-- KCE:CUT
type: cut
slug: tri_tip
name: Tri-Tip
name_sv: Rostlock med kappa
name_da: Tri-tip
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
- pan_sear
- smoker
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
improvement_potential: 2263
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-12-12
rest_time_min: 10
rest_time_max: 15
carryover_temp_c: 5
-->
# Tri-Tip — Cut Overview

## Cut profile

Tri-tip is a boneless triangular roast from the bottom sirloin, at the hip where the loin meets the round, just ahead of the flank. It is one muscle — the *tensor fasciae latae*, IMPS 185C untrimmed — and each animal has two. A whole untrimmed roast runs 2½–4 lb (about 1.1–1.8 kg) and trims to 1½–2½ lb; the flat of the triangle is covered by a fat cap and the opposite side by a thin silver skin that never renders and must be removed. Because the muscle works enough to build deep beef flavour but is still lean, it cooks like a thick steak and comes off the fire in under an hour, and it dries out if pushed past medium.

Two shape facts decide how it is cooked and served. The heel is at least twice as thick as the point, so the heel finishes medium-rare while the point runs closer to medium — that spread is a property of the cut, not a fault. And the grain changes direction near the middle: the fibres run one way through the heel and fan out towards the point, so a roast sliced straight across is half cut with the grain and chews tough. Cut it in two where the grain turns and slice each half against its own grain.

The cut is the centre of Santa Maria barbecue on the Californian Central Coast: salt, pepper and garlic, a red oak fire, and a two-zone setup that sears over direct heat before finishing indirect, with the tapered end parked towards the cooler side. Red oak is the traditional wood; hickory and mesquite are alternatives.

Target internal temperatures (grill):
- Medium-rare: **pull at 52–57 °C (126–135 °F)**, resting 3–5 °C higher

## Styckesprofil

Rostlock med kappa, i USA känt som *tri-tip*, är en triangelformad muskel som sitter högt uppe på bakdelen, under biffraden. Köttet är ganska magert med en tydlig fettkappa på utsidan — behåll kappan under tillagningen, annars torkar det lätt ut — och det är mörare och smakrikare än övrigt bakdelskött, men utan entrecôtens marmorering. Fibern löper i två riktningar med ett byte mitt på biten, så den måste skivas tvärs över fibern, i två riktningar. I Kalifornien är den centrum i Santa Maria-grillningen, och i svensk handel blandas den ofta ihop med picanha, som dock skärs från rumpsteken. Vikten är 400 g–1,5 kg och medium-rare ligger vid 54–57 °C.

## Research files by cooking method

- [Charcoal Grill](./tri_tip-charcoal_grill.md)
- [Grill](./tri_tip-grill.md) — 4 sources after 2026-12-12, one per group B/D/C tradition plus the Californian original
- [Oven Roast](./tri_tip-oven_roast.md)
- [Pan Sear](./tri_tip-pan_sear.md)
- [Smoker](./tri_tip-smoker.md)
- [Sous Vide](./tri_tip-sous_vide.md)
## Improvement potential

2263

Improvement potential measured 2026-12-12 under `IMPROVEMENT_POTENTIAL_SYSTEM.md`, base 3455 (meat), threshold 8. One of the six leaves meets the 4–6-source gate (`grill`, four sources after the 2026-12-12 pass and the only leaf with a temperature consensus section); the other five count as unfinished at three sources each. Leaf recipe rows total 19, leaf culinary-group instances 3 (the leaves' own tradition labels are mostly author names without a country, so only the verifiable ones are counted — Danish in three leaves, German and Californian/US in `grill`), no leaf carries a method description, and only `grill` carries a numeric temperature discussion. The cut file holds no recipes of its own. The improvement potential stays high because five leaves sit one source short of the gate and five of six leaves have no method description at all — remedies that need one fetched source and one paragraph each rather than new research directions.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. ~~Cut profile lacks anatomy~~ — **done 2026-12-12**: the profile now names the bottom-sirloin position, the *tensor fasciae latae* (IMPS 185C), the trimmed and untrimmed weight ranges, the fat cap and silver skin, the heel-to-point thickness spread and the grain change, from bbqtritip.com's cut page
3. Method file `tri_tip-charcoal_grill.md` copies parent cut profile — rewrite `tri_tip-charcoal_grill.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it
4. Missing Culinary Group A tradition(s) — add Culinary Group A source recipes to method leaf files — each tradition needs at least one recipe across the method files
5. `oven_roast`, `pan_sear`, `smoker` and `sous_vide` hold three sources each and still need one or two more to reach the 4–6-source gate; `charcoal_grill` sits at three as well

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
