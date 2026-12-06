<!-- KCE:CUT
type: cut
slug: beef_burger
name: Beef Burger / Ground Beef Patty
name_sv: Nötburgare
name_da: Hakkebøf
category: beef
meat: cow
cut_type: Ground
usda_safe_c: 71
usda_safe_f: 160
recommended_doneness: well_done
methods:
- air_fryer
- charcoal_grill
- grill
- pan_fry
doneness:
- name: well_done
  target_c: 71
  target_f: 160
  min_c: 71
  min_f: 160
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
improvement_potential: unrated
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 2
rest_time_max: 5
carryover_temp_c: 2
-->
# Beef Burger / Ground Beef Patty — Cut Overview

## Cut profile

Ground beef burgers are formed patties of minced beef, most commonly from a blend of chuck (for flavour) and sirloin or brisket (for binding), with fat content typically 15–25 % by weight. Unlike whole-muscle cuts, a burger patty has no internal connective tissue structure — the grind has already disrupted muscle fibres — so the cooking challenge is heat penetration through the patty's cross-section rather than collagen conversion. The direct-heat grill creates a fierce Maillard crust on both flat faces, which is the primary flavour mechanism; the fat content keeps the interior moist even at higher internal temperatures. Carryover in a burger patty is minimal — the thin geometry dissipates heat quickly once removed from the grill — but genuine carryover occurs in thicker restaurant-style patties, making the pull-from-grill moment slightly earlier than the final target.

## Styckesprofil

Nötburgare görs på nötfärs, i svensk butik oftast malen på högrev för smakens skull och blandad med ryggbiff eller bringa för bindningens; fetthalten ligger typiskt på 15–25 %. Till skillnad från en hel muskel har en burgare ingen inre bindvävsstruktur — malningen har redan brutit fibrerna — så det som styr tillagningen är värmegenomträngningen i den tunna formen, inte kollagenomvandling. Direkt värme ger Maillard-bryning på båda plansidorna, och det är där smaken bildas; fettet håller insidan saftig även vid högre innertemperatur. Eftervärmningen är liten i en tunn biff men märkbar i tjocka restaurangburgare, så där tas den av värmen några grader före målet. Nötfärs ska alltid tillagas helt genomstekt — Livsmedelsverket anger 70 °C i kärnan.


## Swedish safety temperature — Livsmedelsverket

Livsmedelsverket: "För att vara genomstekt ska köttfärs ha nått 70 graders
innertemperatur" — the colour of the meat is not a safe guide
([köttfärs](https://www.livsmedelsverket.se/matvanor-halsa--miljo/matsvinn/svinnkoll/kottfars)).
The frontmatter keeps USDA's 71 °C because the temperature model is built on it;
the Swedish `## Styckesprofil` states the Swedish 70 °C, as a Swedish cook will
follow Livsmedelsverket rather than USDA.

## Research files by cooking method

- [Air Fryer](./beef_burger-air_fryer.md)
- [Grill](./beef_burger-grill.md)
- [Pan Fry](./beef_burger-pan_fry.md)
## Improvement potential

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Missing method leaf file — create `beef_burger-charcoal_grill.md` with 4–6 diverse source recipes, a method-specific cut profile, and pull temperatures from sources
3. Method file `beef_burger-grill.md` copies parent cut profile — rewrite `beef_burger-grill.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it
4. Missing Culinary Group D tradition(s) — add Culinary Group D source recipes to method leaf files — each tradition needs at least one recipe across the method files

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
