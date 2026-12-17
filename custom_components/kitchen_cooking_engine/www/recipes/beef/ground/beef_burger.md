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
| [Air Fryer](./beef_burger-air_fryer.md) | 5 | 5 | 0 | A, B | 66–72 °C (150–162 °F) | Conforms to ToR (2026-12-12); Group C and Group D open |
| [Charcoal Grill](./beef_burger-charcoal_grill.md) | 6 | 2 | 4 | A, B, C, D | 70–74 °C (158–165 °F) | Below the 3-numeric-source gate — analysis sections retained from an earlier pass; conformance marker withdrawn (2026-12-12) |
| [Grill](./beef_burger-grill.md) | 5 | 4 | 1 | A, B, C | 57–70 °C (135–158 °F) | Conforms to ToR (2026-12-12); one record (Argentine) carries no group |
| [Pan Fry](./beef_burger-pan_fry.md) | 6 | 5 | 1 | A, B, C | 60–68 °C (140–154 °F) | Conforms to ToR (2026-12-17); Group D open |
| **Total** | **22** | **16** | **6** | **A, B, C, D** | — | 4 of 4 declared leaves present |

Counts read from the four leaves as they stand after the 2026-12-12 pass: **22 records**, **16 numeric sources** (records carrying an internal temperature figure), **6 non-numeric comparators**, **4 culinary groups** (A, B, C, D) and **4 leaf files**. Record-level source URLs: **12** (air fryer 2, charcoal grill 6, grill 2, pan fry 2); the remaining records are book citations, and edition-verification URLs are logged in the leaves' own search logs. Every method declared in `methods:` has a leaf; no fifth method has a leaf yet — see `## Open gaps`.

## Temperature consensus

The four leaves do not share one range, and no figure is averaged here. Each leaf's range rests on its own numeric sources only, and each difference has a method-specific reason:

| Leaf | Numeric sources | Final serving range | Why the method sits where it does |
|------|-----------------|---------------------|-----------------------------------|
| Air Fryer | 5 of 5 | 66–72 °C (150–162 °F) | A short, fan-driven convection cook with only 2–3 °C of carryover, so the pull temperature is almost the serving temperature; three records target `medium`, one calls 66–68 °C well-done, and the fifth states the 71 °C / 160 °F floor outright. |
| Charcoal Grill | 2 of 6 | 70–74 °C (158–165 °F) | Radiant heat from the coals sets the crust in a minute or two and the two-zone finish is used to cook the patty through; the two numeric sources are a Swedish 70 °C safety figure and a North American 165 °F, and the other four records state no figure at all. |
| Grill | 4 of 5 | 57–70 °C (135–158 °F) | The widest spread: the same few minutes that build the grate crust also carry the centre past the target, so the traditions part company most here — Wagyu treated like steak at 57–60 °C up to an Argentine burger cooked through at 65–70 °C; the braai record states no figure. |
| Pan Fry | 5 of 6 | 60–68 °C (140–154 °F) | Solid conduction browns the whole face at once and the heavy pan holds heat evenly, so the band is the tightest of the four; four numeric sources target `medium` and one is `medium-rare / medium`. |

Across the 16 numeric sources the observed final serving range is **57–74 °C (135–165 °F)**. That range describes the corpus and is not a target: the low end is a Wagyu burger on a grill, the high end a charcoal-grilled patty taken to 165 °F, and the two ends come from different methods rather than from one method's spread.

The cut file's `KCE:CUT` block carries one doneness level, `well_done` at 71 °C (160 °F, USDA), and the leaves do not agree with it. The air fryer leaf records the disagreement (three of its five records target `medium`, one calls 66–68 °C well-done, and one states the 71 °C floor), the grill leaf records it (no record reaches 71 °C), the pan fry leaf records it (four numeric sources target `medium` and one is `medium-rare / medium`), and the charcoal leaf straddles it at 70–74 °C. The disagreement is written down rather than smoothed: `recommended_doneness: well_done` is left unchanged because it is the safety figure the temperature model is built on, the Swedish `## Styckesprofil` states Livsmedelsverket's 70 °C for mince, and USDA's 71 °C is the frontmatter contract.

## Summary

Ground beef burger patties are cooked four ways in this tree — air fryer, charcoal grill, grill and pan fry — and the four leaves hold 22 source records from all four culinary groups, 16 of them numeric.
The method changes the shape of the cook and the width of the disagreement rather than the fact of it: a pan or an air fryer gives an even crust and a tight band around `medium`, while a grill or a charcoal fire gives the char and smoke that make the crust worth having, at the cost of a spread that runs from a Wagyu burger treated like steak to a patty cooked right through.
Every tradition here treats ground beef as a cut to be cooked with attention to the centre rather than by the clock, and the safety floor sits above the top of the grill and pan-fry ranges and inside the air-fryer and charcoal ranges.
The method survey is not closed — oven/broil is a common burger method with real sources and no leaf yet — so `cooking_methods_researched` stays 0.

## Collection status

| Field | Value |
|-------|-------|
| Records | 22 (air_fryer 5, charcoal_grill 6, grill 5, pan_fry 6) |
| Method leaves | 4 (`air_fryer`, `charcoal_grill`, `grill`, `pan_fry`) |
| Culinary groups | A, B, C, D across the leaves; air_fryer A, B; charcoal_grill A, B, C, D; grill A, B, C; pan_fry A, B, C |
| Numeric sources | 16 (air_fryer 5, charcoal_grill 2, grill 4, pan_fry 5) |
| Non-numeric comparators | 6 (charcoal_grill 4, grill 1, pan_fry 1) |
| Negative searches | logged in all four leaves |
| `cooking_methods_researched` | 0 — oven/broil lead recorded, no leaf yet |
| Leaf warning marker | charcoal_grill below the 3-numeric-source gate; conformance marker withdrawn |
| Reviewer sign-off | 2026-12-17 (round 7, 0 items) |

## Open gaps

### Improvement priorities

1. **Oven/broil has no leaf.** The method sweep for this cut (2026-12-12) found a common burger method the tree does not carry: oven-broiled and oven-baked beef burger patties. A search for `oven baked beef burger patty recipe internal temperature 160°F` returned named-publication recipes with quantities, numbered steps and internal figures — Serious Eats, "Juicy Broiled Burgers" (https://www.seriouseats.com/juicy-broiled-burgers-recipe, published 9 July 2010; the fetched excerpt gave the method steps and "center reads 130°F (54°C) … for medium-rare", but no ingredient list or byline could be read in this pass), plus Taste of Home, The Spruce Eats, Well Plated and Simply Whisked oven-baked burgers at 160 °F. No leaf was created in this pass because this reply covers the cut file only; the next Researcher should fetch a qualifying oven/broil source in full, add `oven_broil` (or `oven_bake`) to `methods:` and write its leaf. `cooking_methods_researched` therefore stays **0**.
2. **Method sweep written down (2026-12-12).** Declared and present: `air_fryer`, `charcoal_grill`, `grill`, `pan_fry` — 4 of 4 leaves exist. Checked and not yet evidenced by a fetched qualifying source: `oven_broil` / `oven_bake` (lead above), `smoker` (no search completed in this pass), `sous_vide` (no search completed in this pass). No method was added to `methods:` on the strength of an unfetched lead.
3. **Charcoal grill leaf is below the analysis gate** — 2 numeric sources of 6, against the 3-numeric-source gate in `RECIPE_ANALYSIS_TOR.md`. Its two Group A and Group C records (Korean Bapsang, CaribbeanPot) state no internal temperature.
4. **Group coverage is per leaf, not pooled.** Groups A, B, C and D are all present across the cut, but not in every leaf: the air fryer leaf holds only A and B (no Group C, no Group D); the pan fry leaf holds A, B and C (no Group D); the grill leaf holds A, B and C, with its Argentine record (Mallmann) left without a group because the four group definitions do not name South America; the charcoal leaf holds all four. The air fryer leaf's single Group A record is a Korean-*inspired* American air-fryer-cookbook page, and the charcoal leaf's Group A record (tteokgalbi) is a broiler recipe with a charcoal option.
5. **In-language searches still owed.** The air fryer leaf's Korean, Turkish and Japanese searches returned `rate_limited` on 2026-12-12, and the pan fry leaf's Nigerian/Moroccan/Lebanese search returned a rate limit on 2026-12-09. Group A and Group C coverage therefore rests on English-language pages in those leaves, and no absence claim is made.
6. **Contradictions resolved in this pass**: the air fryer record 1 was rewritten from the fetched ATK page (350 °F / 18–21 min / 140–145 °F medium-well or 150–155 °F well-done, serves 2, 12 oz 85 % beef with a bread-and-milk panade), and the grill leaf's Jan Braai record was re-sourced from braai.com/burgundy-burger/ with the contradicted ingredients, unsupported temperatures and quotation withdrawn.
7. **Names index missing.** This cut file has no `### Names for this cut in other languages — reference index` section required by `RECIPE_COLLECTION_TOR.md`; only `name_sv: Nötburgare` and `name_da: Hakkebøf` in the frontmatter are recorded. No name was added in this pass because no lookup was fetched.
8. **`recommended_doneness` disagreement.** The frontmatter keeps `well_done` at 71 °C / 160 °F (USDA) while the air fryer, grill and pan fry leaves all find `medium` as the broadest common use and the charcoal leaf sits at 70–74 °C. The disagreement is stated in `## Temperature consensus` above and in each leaf; it is not resolved here.
