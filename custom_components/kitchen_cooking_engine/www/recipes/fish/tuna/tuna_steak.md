<!-- KCE:CUT
type: cut
slug: tuna_steak
name: Tuna Steak
name_sv: Tonfiskbiff
name_da: Tunbøf
category: fish
meat: tuna
cut_type: Tuna
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- grill
- pan_sear
doneness:
- name: rare
  target_c: 43
  target_f: 110
  min_c: 40
  min_f: 105
  max_c: 46
  max_f: 115
  usda_safe: false
- name: medium_rare
  target_c: 49
  target_f: 120
  min_c: 46
  min_f: 115
  max_c: 52
  max_f: 125
  usda_safe: false
  recommended: true
- name: medium
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
improvement_potential: unrated
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 2
-->
# Tuna Steak — Cut Overview

## Cut profile

Tuna steak — most commonly bluefin (*Thunnus thynnus*, Japanese *hon maguro*), yellowfin (*Thunnus albacares*, Hawaiian *ahi*), or bigeye (*Thunnus obesus*, *mebachi*) — is cut transversely from the cylindrical loin muscles of a large, pelagic, highly migratory fish. The flesh is deep crimson from high myoglobin content (endothermic muscle requiring sustained oxygen delivery). It is very lean and densely packed with fast-twitch white and red muscle fibres with almost no connective tissue between segments — this gives tuna its steak-like behaviour under direct heat rather than the flaking characteristic of most fish. Average steak dimensions: 2–4 cm thick, 10–15 cm diameter loin cross-section. Safe temperatures: USDA minimum for finfish is 63 °C (145 °F), but sushi-grade tuna is conventionally consumed raw; most chefs pull at 38–45 °C for rare (cold-raw centre) to 54–57 °C for medium-rare (lightly warmed centre).

## Styckesprofil

Tonfiskbiff skärs tvärs igenom de stora musklerna hos en pelagisk fisk — oftast blåfenad (*Thunnus thynnus*), gulfenig (*Thunnus albacares*, ahi) eller storögd (*Thunnus obesus*). Köttet är mörkrött, tätt och nästan benfritt, mer likt en biff i konsistens än vit fisk, och magert med lite intramuskulärt fett. I svensk fiskdisk säljs den som frysta biffar av sushikvalitet eller färsk hos fiskhandlaren, och den ska behandlas som kött: rumstempereras kort, torkas, saltas och steks hastigt på hög värme. Tonfisk är godast rare, varm rakt igenom men fortfarande röd i mitten, och blir torr och tråig om den steks genom. Sonden sätts i mitten av biffen.

## Research files by cooking method

- [Grill](./tuna_steak-grill.md)
- [Pan Sear](./tuna_steak-pan_sear.md)
## Improvement potential

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Method file `tuna_steak-grill.md` copies `tuna_steak-pan_sear.md` — rewrite `tuna_steak-grill.md`'s cut profile — it must describe what the pan sear method does to this cut, not repeat another method's prose
3. Method file `tuna_steak-grill.md` copies parent cut profile — rewrite `tuna_steak-grill.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it
4. Method file `tuna_steak-pan_sear.md` copies parent cut profile — rewrite `tuna_steak-pan_sear.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it
5. Missing Culinary Group D tradition(s) — add Culinary Group D source recipes to method leaf files — each tradition needs at least one recipe across the method files

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
