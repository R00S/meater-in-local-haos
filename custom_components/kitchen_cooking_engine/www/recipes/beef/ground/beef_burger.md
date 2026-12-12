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
improvement_potential: 1983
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
- [Charcoal Grill](./beef_burger-charcoal_grill.md) — 4 sources: America's Test Kitchen (one even bed of coals, 2½ minutes then 2–3 minutes by doneness name), Napoleon (two-zone at 400 °F+, indirect to 165 °F), ICA (Swedish; direct then indirect to 70 °C) and Make It Like a Man (one minute a side with the lid on, then indirect). Groups B and D. The leaf records that only two of the four state a temperature
- [Grill](./beef_burger-grill.md)
- [Pan Fry](./beef_burger-pan_fry.md)

## Improvement potential

**1983** under `IMPROVEMENT_POTENTIAL_SYSTEM.md` (base 3455 for meat): cut file 128, four leaves at 384
(all four carry four or five records and pass the four-source gate), 18 leaf records 576, leaf
culinary-group bonuses 64 (Group B and Group D in the new charcoal leaf; the three older leaves name
no group), four leaf method descriptions 128, three leaf temperature sections 96 (the air fryer leaf has
none), cut preferred temperatures 64, safe temperature 32, behaviour 0 (neither profile reasons across
two temperatures; the English profile names none and the Swedish one states only the 70 °C safety
figure).

### Improvement priorities

1. The records in the air fryer, grill and pan fry leaves carry no `Culinary Group` label, so 14 of the 18 leaf records still count zero groups — each needs a tradition named from a fetched page, not inferred from the chef's name
2. The air fryer leaf has no temperature section; the grill leaf's consensus table mixes published figures with figures no page states
3. Groups A and C are missing from all four leaves; the new charcoal leaf adds Group D and states that all four of its sources cook the burger through
4. `cooking_methods_researched` is still 0 — this pass confirmed charcoal grilling and found no fifth method the tree lacks, but a full survey of burger methods has not been written down here

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
