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
- oven_bake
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
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 2
rest_time_max: 5
carryover_temp_c: 2
culinary_groups: [A, B, C, D]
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

| Leaf | Records | Numeric | Non-numeric | Culinary groups | Final serving range (numeric sources only) | Status |
|------|---------|---------|-------------|-----------------|--------------------------------------------|--------|
| [Air Fryer](./beef_burger-air_fryer.md) | 6 | 6 | 0 | A, B, D | 66–72 °C (150–162 °F) | Conforms to ToR (2027-01-01); Group C open |
| [Charcoal Grill](./beef_burger-charcoal_grill.md) | 6 | 2 | 4 | A, B, C, D | 70–74 °C (158–165 °F) | Below the 3-numeric-source gate — analysis sections retained from an earlier pass; conformance marker withdrawn (2026-12-12) |
| [Grill](./beef_burger-grill.md) | 6 | 5 | 1 | A, B, C, D | 57–70 °C (135–158 °F) | Conforms to ToR (2027-01-01); one record (Argentine) carries no group |
| [Oven Bake](./beef_burger-oven_bake.md) | 4 | 3 | 1 | B, C, D | 70–75 °C (158–167 °F) | Conforms to ToR (2027-01-01); Group A open |
| [Pan Fry](./beef_burger-pan_fry.md) | 6 | 5 | 1 | A, B, C | 60–68 °C (140–154 °F) | Conforms to ToR (2026-12-17); Group D open |
| **Total** | **28** | **21** | **7** | **A, B, C, D** | — | 5 of 5 declared leaves present |

Counts read from the five leaves as they stand after the 2027-01-01 pass: **28 records**, **21 numeric sources** (records carrying an internal temperature figure), **7 non-numeric comparators**, **4 culinary groups** (A, B, C, D) and **5 leaf files**. Record-level source URLs: **18** (air fryer 3, charcoal grill 6, grill 3, oven bake 4, pan fry 2); the remaining records are book citations, and edition-verification URLs are logged in the leaves' own search logs. Every method declared in `methods:` has a leaf; `oven_broil`, `smoker` and `sous_vide` remain open — see `## Open gaps`.

## Temperature consensus

The five leaves do not share one range, and no figure is averaged here. Each leaf's range rests on its own numeric sources only, and each difference has a method-specific reason:

| Leaf | Numeric sources | Final serving range | Why the method sits where it does |
|------|-----------------|---------------------|-----------------------------------|
| Air Fryer | 6 of 6 | 66–72 °C (150–162 °F) | A short, fan-driven convection cook with only 2–3 °C of carryover, so the pull temperature is almost the serving temperature; three records target `medium`, one calls 66–68 °C well-done, one states the 71 °C / 160 °F floor outright, and the Swedish record gives 70 °C. |
| Charcoal Grill | 2 of 6 | 70–74 °C (158–165 °F) | Radiant heat from the coals sets the crust in a minute or two and the two-zone finish is used to cook the patty through; the two numeric sources are a Swedish 70 °C safety figure and a North American 165 °F, and the other four records state no figure at all. |
| Grill | 5 of 6 | 57–70 °C (135–158 °F) | The widest spread: the same few minutes that build the grate crust also carry the centre past the target, so the traditions part company most here — Wagyu treated like steak at 57–60 °C up to an Argentine burger cooked through at 65–70 °C and the Swedish record at 70 °C; the braai record states no figure. |
| Oven Bake | 3 of 4 | 70–75 °C (158–167 °F) | Gentle still-air heat cooks both faces evenly with no searing surface, so the sources all cook the mince through; the one Turkish record is non-numeric, and the three numeric sources are Swedish 70 °C, American 71 °C and Danish 75 °C. |
| Pan Fry | 5 of 6 | 60–68 °C (140–154 °F) | Solid conduction browns the whole face at once and the heavy pan holds heat evenly, so the band is the tightest of the five; four numeric sources target `medium` and one is `medium-rare / medium`. |

Across the 21 numeric sources the observed final serving range is **57–75 °C (135–167 °F)**. That range describes the corpus and is not a target: the low end is a Wagyu burger on a grill, the high end a Danish oven-baked patty taken to 75 °C (167 °F), and the two ends come from different methods rather than from one method's spread.

The cut file's `KCE:CUT` block carries one doneness level, `well_done` at 71 °C (160 °F, USDA), and the leaves do not agree with it. The air fryer leaf records the disagreement (three of its six records target `medium`, one calls 66–68 °C well-done, one states the 71 °C floor and one gives 70 °C), the grill leaf records it (no record reaches 71 °C), the pan fry leaf records it (four numeric sources target `medium` and one is `medium-rare / medium`), the charcoal leaf straddles it at 70–74 °C, and the oven-bake leaf sits at 70–75 °C. The disagreement is written down rather than smoothed: `recommended_doneness: well_done` is left unchanged because it is the safety figure the temperature model is built on, the Swedish `## Styckesprofil` states Livsmedelsverket's 70 °C for mince, and USDA's 71 °C is the frontmatter contract.

## Summary

Ground beef burger patties are cooked five ways in this tree — air fryer, charcoal grill, grill, oven bake and pan fry — and the five leaves hold 28 source records from all four culinary groups, 21 of them numeric.
The method changes the shape of the cook and the width of the disagreement rather than the fact of it: a pan or an air fryer gives an even crust and a tight band around `medium`, while a grill or a charcoal fire gives the char and smoke that make the crust worth having, at the cost of a spread that runs from a Wagyu burger treated like steak to a patty cooked right through.
Every tradition here treats ground beef as a cut to be cooked with attention to the centre rather than by the clock, and the safety floor sits above the top of the grill and pan-fry ranges and inside the air-fryer, charcoal and oven-bake ranges.
The method survey is not closed — oven/broil, smoker and sous-vide are common burger methods with real sources and no leaf yet — so `cooking_methods_researched` stays 0.

## Collection status

| Field | Value |
|-------|-------|
| Records | 28 (air_fryer 6, charcoal_grill 6, grill 6, oven_bake 4, pan_fry 6) |
| Method leaves | 5 (`air_fryer`, `charcoal_grill`, `grill`, `oven_bake`, `pan_fry`) |
| Culinary groups | A, B, C, D across the leaves; air_fryer A, B, D; charcoal_grill A, B, C, D; grill A, B, C, D; oven_bake B, C, D; pan_fry A, B, C |
| Numeric sources | 21 (air_fryer 6, charcoal_grill 2, grill 5, oven_bake 3, pan_fry 5) |
| Non-numeric comparators | 7 (charcoal_grill 4, grill 1, oven_bake 1, pan_fry 1) |
| Negative searches | logged in all five leaves |
| `cooking_methods_researched` | 0 — oven_broil, smoker and sous_vide open |
| Leaf warning marker | charcoal_grill below the 3-numeric-source gate; conformance marker withdrawn |
| Reviewer sign-off | 2027-01-01 (cut pass; see branch timeline) |

## Names for this cut in other languages — reference index

Every name below comes from a source fetched for this cut. It is the search key for the next pass, not a glossary.

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| D | Swedish | hamburgare (nötfärs) | Hemmanytt.se's "Hamburgare i ugn" mixes 1 kg nötfärs with egg, onion, garlic, breadcrumbs, salt and pepper and shapes it into 8 hamburgare (fetched 2027-01-01); Allt om Mat's "Hamburgare – recept på den perfekta burgaren" shapes 500 g högrevsfärs into hamburgare for the grill (fetched 2027-01-01) | this cut, patty for a burger |
| D | Danish | hakkebøf | Opskrifter For Alle's "Hakkebøf i ovn" divides 600 g hakket oksekød into 4 portions and shapes them into hakkebøffer about 2 cm thick (fetched 2027-01-01) | this cut |
| C | Turkish | hamburger köftesi | Arçelik's "Fırında Hamburger Köfte Tarifi" mixes 750 g dana döş kıyma with salt, pepper, mustard and pekmez and shapes hamburger köftesi for the oven (fetched 2027-01-01) | this cut |

**Evidence and caveats.** The Swedish rows come from Frida Jakobsson, "Hamburgare i ugn", Hemmanytt.se, https://www.hemmanytt.se/recept/hamburgare-i-ugn (fetched 2027-01-01) and Gunilla von Heland, "Hamburgare – recept på den perfekta burgaren", Allt om Mat / Expressen, https://alltommat.expressen.se/recept/hamburgare-recept-pa-den-perfekta-burgaren-/ (fetched 2027-01-01). The Danish row comes from Opskrifter For Alle, "Hakkebøf i ovn", https://opskrifter-for-alle.dk/hakkeboef-i-ovn (fetched 2027-01-01). The Turkish row comes from Mucize Lezzetler, "Fırında Hamburger Köfte Tarifi", Arçelik, https://www.arcelik.com.tr/blog/firinda-hamburger-kofte-tarifi (fetched 2027-01-01). Swedish and Danish sources name the formed patty as a burger or hakkebøf; Turkish hamburger köftesi names the patty itself. No source claims a different anatomical cut — this is minced beef (nötfärs, hakket oksekød, dana kıyma), so the rows are recorded as this cut rather than as named comparators.

## Open gaps

### Improvement priorities

1. **Oven/broil still has no separate leaf; oven_bake was added 2027-01-01.** `oven_bake` now has a leaf with 4 records (Swedish, American, Danish, Turkish; 3 numeric, range 70–75 °C). A separate `oven_broil` leaf is still owed: Serious Eats, "Juicy Broiled Burgers" (https://www.seriouseats.com/juicy-broiled-burgers-recipe, published 9 July 2010; fetched 2027-01-01, gives broiler steps and "center reads 130°F (54°C) … for medium-rare" but the fetched page did not return the full ingredient list) remains the lead, and a qualifying broil source with full quantities and steps is needed before the method is registered. `cooking_methods_researched` therefore stays **0**.
2. **Method sweep written down (updated 2027-01-01).** Declared and present: `air_fryer`, `charcoal_grill`, `grill`, `oven_bake`, `pan_fry` — 5 of 5 declared leaves exist. Checked and still without a leaf: `oven_broil` (lead above), `smoker` (ATK "Smoked Burgers", Morgan Bolling, 28 April 2025, and several American smoker pages were surfaced on 2027-01-01; no leaf was written in this pass), `sous_vide` (Serious Eats "Sous Vide Burgers", Anova, Bush Cooking and Sip Bite Go were surfaced; no in-language Group C/D source was fetched). No method was added on an unfetched lead.
3. **Charcoal grill leaf is below the analysis gate** — 2 numeric sources of 6, against the 3-numeric-source gate in `RECIPE_ANALYSIS_TOR.md`. Its two Group A and Group C records (Korean Bapsang, CaribbeanPot) state no internal temperature. The leaf is at the 6-record cap; a 2027-01-01 Swedish search found numeric grilled-burger recipes but none uniquely charcoal, so no seventh record was added.
4. **Group coverage is per leaf, not pooled.** Groups A, B, C and D are all present across the cut, but not in every leaf: the air fryer leaf holds A, B and D (no Group C); the charcoal leaf holds all four; the grill leaf holds A, B, C and D (its Argentine record, Mallmann, is still left without a group because the four group definitions do not name South America); the new oven-bake leaf holds B, C and D (no Group A); the pan fry leaf holds A, B and C (no Group D). The air fryer leaf's single Group A record is a Korean-*inspired* American air-fryer-cookbook page, and the charcoal leaf's Group A record (tteokgalbi) is a broiler recipe with a charcoal option.
5. **In-language searches still owed.** The air fryer leaf's Korean, Turkish and Japanese searches returned `rate_limited` on 2026-12-12 and were not completed on 2027-01-01; the pan fry leaf's Nigerian/Moroccan/Lebanese search returned a rate limit on 2026-12-09 and a 2027-01-01 follow-up fetched no qualifying Group C source. Group A and Group C coverage therefore rests on limited in-language evidence in those leaves, and no absence claim is made.
6. **Contradictions previously resolved**: the air fryer record 1 was rewritten from the fetched ATK page (350 °F / 18–21 min / 140–145 °F medium-well or 150–155 °F well-done, serves 2, 12 oz 85 % beef with a bread-and-milk panade), and the grill leaf's Jan Braai record was re-sourced from braai.com/burgundy-burger/ with the contradicted ingredients, unsupported temperatures and quotation withdrawn. No new contradiction was found in the 2027-01-01 pass.
7. **Names index — closed 2027-01-01.** `### Names for this cut in other languages — reference index` was added above with fetched Swedish, Danish and Turkish rows (Groups D and C); no name was guessed.
8. **`recommended_doneness` disagreement.** The frontmatter keeps `well_done` at 71 °C / 160 °F (USDA) while the air fryer, grill and pan fry leaves find `medium` as the broadest common use, the charcoal leaf sits at 70–74 °C and the oven-bake leaf at 70–75 °C. The disagreement is stated in `## Temperature consensus` above and in each leaf; it is not resolved here.
