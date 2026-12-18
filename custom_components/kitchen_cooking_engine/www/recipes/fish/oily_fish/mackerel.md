<!-- KCE:CUT
type: cut
slug: mackerel
name: Mackerel
name_sv: Makrill
name_da: Makrel
category: fish
meat: oily_fish
cut_type: Oily Fish
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- air_fryer
- boil
- braise
- grill
- oven_bake
- oven_broil
- oven_roast
- pan_fry
- pan_sear
- poach
- pressure_cooker
- saute
- simmer
- smoker
- sous_vide
- steam
doneness:
# 2026-10-24: the `medium` option (57 °C) was retired — no fetched mackerel source cooks the
# fish below full doneness; the measured endpoints in the collection are 52 °C (a single
# below-floor outlier, oven bake) and 62–64 °C (smoker), with the 63 °C safe floor kept as target.
- name: well_done
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 68
  max_f: 154
  usda_safe: true
  recommended: true
cooking_methods_researched: 1 # Supported-method inventory reviewed 2026-12-18: all 16 enum methods have registered leaves; slow_cooker is a documented negative leaf (not in methods:); charcoal_grill is a grill fuel/setup variant leaf (not in methods:).
quality_assessed: 2026-12-12
rest_time_min: 2
rest_time_max: 5
carryover_temp_c: 2
culinary_groups: []
-->
# Mackerel — Cut Overview

## Cut profile

Atlantic mackerel (Scomber scombrus) is a medium-sized, highly oily pelagic fish found throughout the North Atlantic. It is typically used as whole butterflied fillets (two connected fillets from one fish, skin on) or as individual skin-on fillets. The fat content is among the highest of common market fish (up to 20 g/100 g at peak autumn season), making it exceptionally well-suited to dry heat: grilling and pan-frying. The high fat content renders visibly on a hot grill or pan and self-bastes the flesh. The natural oils also make mackerel a prime candidate for Japanese salt-grilling (shioyaki) and for Moroccan–spiced oven preparations. It must be cooked on the day of purchase for best quality. Sources from all culinary groups (Nordic grill, Japanese shioyaki, Moroccan chermoula) converge on full doneness — opaque throughout, flaking at the bone. Probe placement is in the thickest part of the fillet, parallel to the spine.

## Styckesprofil

Makrill (*Scomber scombrus*) är en slank, stimlevande fisk med blågrön rygg och silverrandig sida, och med upp till 20 g fett per 100 g på hösten är den en av de fetaste fiskarna i disken. I Sverige säljs den hel, som filé med skinn eller som fjärilsfilé, och den ska helst vara fångad samma dag — makrillens fett härsknar snabbt och histaminbildningen gör gammal makrill oätlig. Fettet gör den idealisk för torr värme: skinnet krispar och bastar köttet inifrån på grillen eller i pannan, och fisken blir klar på minuter. Koka, ånga eller ugnsbaka den också, men kort — den är klar när köttet lättar i tydliga flagor och skinnet släpper. Sonden sätts i den tjockaste delen bakom huvudet, fri från ryggraden.

## Research files by cooking method

| Leaf | Records | Numeric | Non-numeric | Culinary groups | Pull/serving range (numeric sources only) | Status |
|------|---------|---------|-------------|-----------------|--------------------------------------------|--------|
| [Air Fryer](./mackerel-air_fryer.md) | 4 | 1 | 3 | A, B, C | 63 °C / 145 °F stated in 1 source | conforms to ToR |
| [Boil](./mackerel-boil.md) | 4 | 0 | 4 | A, B, D | None stated | partial research |
| [Braise](./mackerel-braise.md) | 5 | 0 | 5 | A, B | None stated | partial research; Korean ×2 |
| [Grill](./mackerel-grill.md) | 5 | 0 | 5 | A, B, C | None stated | conforms to ToR; one flagged Spanish-mackerel lead |
| [Oven Bake](./mackerel-oven_bake.md) | 4 | 1 | 3 | A, B, C, D | 52 °C stated in 1 source (below safe floor) | conforms to ToR |
| [Oven Broil](./mackerel-oven_broil.md) | 4 | 0 | 4 | A, B | None stated | partial research; two US records |
| [Oven Roast](./mackerel-oven_roast.md) | 4 | 0 | 4 | B, C | None stated | partial research |
| [Pan Fry](./mackerel-pan_fry.md) | 5 | 0 | 5 | A, B, C, D | None stated | conforms to ToR; one salted-mackerel record |
| [Pan Sear](./mackerel-pan_sear.md) | 4 | 0 | 4 | A, B | None stated | partial research; one Spanish mackerel |
| [Poach](./mackerel-poach.md) | 6 | 0 | 6 | A, B, D | None stated | partial research |
| [Pressure Cooker](./mackerel-pressure_cooker.md) | 4 | 0 | 4 | A, B | None stated | partial research |
| [Sauté](./mackerel-saute.md) | 2 | 0 | 2 | B | None stated | partial research; below gate |
| [Simmer](./mackerel-simmer.md) | 4 | 0 | 4 | A, B, D | None stated | partial research |
| [Smoker](./mackerel-smoker.md) | 3 | 2 | 1 | B, D | 62–64 °C core / 63 °C stated in 2 sources | partial research; below gate |
| [Sous Vide](./mackerel-sous_vide.md) | 4 | 0 | 4 | B, D | Bath 50 °C / 122 °F stated; no core endpoint | partial research |
| [Steam](./mackerel-steam.md) | 4 | 0 | 4 | A, B | None stated | partial research |
| [Charcoal Grill](./mackerel-charcoal_grill.md) | 2 (variant copies) | 0 | 2 | B, C | None stated | variant leaf; not in `methods:` |
| [Slow Cooker](./mackerel-slow_cooker.md) | 0 | 0 | 0 | — | None stated | negative search; not in `methods:` |
| **Total** | **68** | **4** | **64** | **A, B, C, D** | — | 16 registered leaves present; 2 extra leaves documented as variant and negative |

Counts read from all leaf files after the 2026-12-18 pass: **66 full records** across the 16 registered leaves, plus 2 variant copies in the unregistered charcoal_grill leaf (68 records including those duplicates; slow_cooker has 0). **4 numeric sources** state an internal target (air_fryer 63 °C; oven_bake 52 °C; smoker 63 °C and 62–64 °C); **64 non-numeric** state no internal temperature. The pass added 13 fetched records (all fetched 2026-12-18) and filled `culinary_groups`, method boundaries, search logs, limits and markers on every leaf. Earlier records are accepted as written and were not re-fetched.

## Temperature consensus

| Method leaf | Stated internal endpoint(s) | Count treated as numeric |
|---|---|---|
| Air Fryer | 63 °C / 145 °F (Cooking With Claudy) | 1 |
| Oven Bake | 52 °C (Allt om Mat, Sweden) | 1 |
| Smoker | 63 °C held 30 min (Taste of Artisan); 62–64 °C core preferred (TBS Grillshop, Denmark) | 2 |
| All other leaves | None stated; time, texture and colour cues only | 0 |

Across the whole cut the observed internal range is **52–64 °C**. The 52 °C Swedish oven-bake point is
below the 63 °C safe floor (and was already recorded as such); the smoker sources land on the
63 °C floor and 62–64 °C. This does **not** revive the retired `medium` doneness option: the 52 °C
figure remains a single below-floor outlier, and no second corroborating sub-63 °C source was found
in this pass. The frontmatter `well_done` target stays 63 °C. Numeric oven/fryer/smoker settings
(200 °C, 400 °F, 75–100 °C, etc.) are appliance settings, not internal endpoints, and are kept in
their leaf tables only. Nothing is averaged or inferred.

## Summary

Mackerel is cooked sixteen registered ways in this tree — air fry, boil, braise, grill, oven bake,
oven broil, oven roast, pan fry, pan sear, poach, pressure cook, sauté, simmer, smoke, sous vide
and steam — and the 16 registered leaves hold 66 source records across all four culinary groups (plus 2 charcoal-grill variant copies). The 2026-12-18
pass added 13 fetched recipes (Swedish boiled and poached, Chinese braised, Russian and Italian
simmered, Danish hot-smoked, Vietnamese and British steamed, French and Japanese pan-seared,
Japanese salted-mackerel pan-fried, Greek
broiled, US sautéed) and filled every leaf with `culinary_groups`, method boundaries, search logs,
limits and markers. Only four records across three leaves state an internal target (52 °C, 62–64 °C
and 63 °C); the rest rely on time and visual cues. Groups A–D appear across the cut, but several
leaves remain partial or below the four-record floor.

## Collection status

| Item | Value |
|---|---|
| Records | 66 in the 16 registered leaves (plus 2 variant duplicates in charcoal_grill; slow_cooker 0; 68 including duplicates) |
| Method leaves | 18 files: 16 registered in `methods:` plus `charcoal_grill` (variant) and `slow_cooker` (negative) |
| Culinary groups | A, B, C, D across the leaves; cut own recipes `[]` |
| Numeric sources | 4 (air_fryer 63 °C; oven_bake 52 °C; smoker 63 °C and 62–64 °C) |
| Non-numeric records | 64 |
| Reviewer sign-off | signed off 2026-12-18 (0 items) |

`cooking_methods_researched` stays **1**: all 16 enum methods in `methods:` have a registered leaf and the 2026-12-18 survey reviewed the list. It does not mean each leaf is complete: several are partial or below the gate. `slow_cooker` remains a documented negative outside `methods:`; `charcoal_grill` remains a charcoal fuel/setup variant outside `methods:` and duplicates grill records 1 and 5.

### Names for this cut in other languages — reference index

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| A | Japanese | saba / さば | mackerel used in grilled, simmered and pan-seared recipes | this cut |
| A | Korean | godeungeo (고등어) | mackerel used in grill, braise and pressure-cooker recipes | this cut |
| A | Chinese | 马鲛鱼 (mǎjiāoyú) | Spanish mackerel used in red-braised and steamed recipes; species noted | named comparator |
| A | Vietnamese | cá thu | mackerel used in braised and grilled recipes | this cut |
| B | French | maquereau | mackerel fillets and whole fish | this cut |
| B | Italian | sgombro | mackerel in pan, braise and sous-vide recipes | this cut |
| B | Spanish | caballa | Atlantic mackerel in grilled and pan-seared recipes | this cut |
| C | Turkish | uskumru | mackerel in pan-fry and oven-bake recipes | this cut |
| D | Swedish | makrill | mackerel in pan-fry, oven-bake, boiled and poached recipes | this cut |
| D | Danish | makrel | mackerel in smoker and sous-vide recipes | this cut |
| D | Russian | скумбрия | mackerel in simmered and stewed recipes | this cut |

The index is built only from names that appear in the fetched leaf sources; no definition beyond what those sources show is claimed.

## Method survey

`cooking_methods_researched: 1` records that the 16-method enum list has been reviewed and every method has a leaf. The 2026-12-18 pass found real fetched recipes for boil, braise, oven broil, pan sear, poach, sauté, simmer, smoker and steam where records were thin, and confirmed that `slow_cooker` has no direct credible recipe (the Russell Hobbs lead slow-cooks only the sauce while grilling the fish) and that `charcoal_grill` is a fuel/setup variant of `grill`, not an independent method. No new enum method was added or removed.

## Open gaps

1. **Below the four-record gate:** `smoker` (3 records) and `saute` (2 records); `slow_cooker` has 0 records and stays a documented negative. `charcoal_grill` holds 2 duplicate variant records and is not registered.
2. **Tradition duplicates in partial leaves:** `braise` has Korean ×2; `oven_broil` has two US records; `poach` has three Group B national traditions but no Group C. `steam` has three Group A traditions plus one Group B.
3. **Missing groups:** Group C is open in boil, braise, oven_broil, oven_roast, pan_sear, poach, pressure_cooker, saute, simmer, smoker, sous_vide and steam; Group D is open in air_fryer, boil, braise, grill, oven_broil, oven_roast, pan_sear, poach, pressure_cooker, saute, simmer and steam; Group A is open in oven_roast, saute, smoker, sous_vide and charcoal_grill among the non-empty leaves; several leaves have only one or two groups.
4. **Numeric endpoints:** only 4 of the 66 registered records state an internal target (air_fryer 63 °C; oven_bake 52 °C; smoker 63 °C and 62–64 °C). The 52 °C Swedish bake is below the 63 °C safe floor and remains an outlier; no second corroborating sub-63 °C source was found.
5. **Species and cut flags:** several sources use Spanish mackerel (*Scomberomorus*) or salted mackerel (*shio-saba*) or do not name the species; each record flags this.
6. **Earlier records:** accepted as written and not re-fetched.

## Language notes for the 2026-12-18 pass

- **English:** searched for mackerel methods, recipes and broiled/grilled preparations; accepted US, British, Greek and Vietnamese sources; rejected paywalled NYT recipes with incomplete method text, Marmiton user-submitted recipes and pages without quantities.
- **Swedish:** searched `inkokt makrill`, `varmrökt makrill`, `kokt makrill`; accepted Mannerström and Miljöfiskbilen; rejected brand-blog smoked recipes and pages with pre-smoked fish only.
- **Danish:** searched `varmrøget makrel`; accepted TBS Grillshop / Brian Lind Busch; rejected Bradley Smoker brand pages and duplicate Danish pages.
- **Russian:** searched `скумбрия тушеная` and `скумбрия вареная`; accepted Food.ru stewed mackerel; rejected hot-smoke pages for smoker (Group D duplicate or no quantities).
- **Chinese:** searched `红烧鲭鱼`, `红烧马鲛鱼`, `清蒸马鲛鱼`; accepted 鹿呦呦美食 red-braised Spanish mackerel; rejected generic braised-fish pages for other species.
- **Japanese:** searched `さば ソテー` and `さば フライパン 塩焼き`; accepted Sudachi Recipes frying-pan variation (pan sear) and Rakuten Recipe salted-mackerel sauté (moved to pan fry); rejected instructor pages with unquantified ingredients.
- **French:** searched `maquereau poêlé`, `maquereau sauté`; accepted Popotes & Cocottes pan-seared fillet; rejected Marmiton user recipe and Guérard recipe with incomplete sauce reference.
- **Turkish:** searched `uskumru` recipes; no new qualifying primary in this pass (existing Yemek.com and Yemekte Balık Var records remain).
- **Italian:** searched `sgombro in padella`; accepted GialloZafferano covered tomato-sauce recipe for simmer; rejected duplicate Italian braise records.
