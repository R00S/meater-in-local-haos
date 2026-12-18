<!-- KCE:CUT
type: cut
slug: salmon_steak
name: Salmon Steak
name_sv: Laxbiff
name_da: Laksebøf
category: fish
meat: salmonids
cut_type: Salmonids
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium
methods:
- air_fryer
- grill
- oven_bake
- oven_broil
- pan_fry
- pan_sear
- poach
- smoker
- sous_vide
- steam
doneness:
- name: medium_rare
  target_c: 49
  target_f: 120
  min_c: 46
  min_f: 115
  max_c: 52
  max_f: 125
  usda_safe: false
- name: medium
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
  recommended: true
- name: well_done
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 66
  max_f: 150
  usda_safe: true
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-27
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 3
culinary_groups: []
-->
# Salmon Steak — Cut Overview

## Cut profile

A salmon steak is a cross-cut through the whole fish, perpendicular to the spine. The
resulting shape is a roughly horseshoe cross-section: the thickest back-flesh section sits
above and around the central backbone, while two belly-flap lobes curve inward below. Skin
is present on all outer edges. Unlike a fillet (side-cut), a salmon steak retains the
central spine bone plus the curved rib bones, which conduct heat toward the interior —
slightly accelerating cooking around the bone compared to the true centre.

The back-flesh section contains the same layered myotome (muscle segment) and myocommata
(connective tissue) structure as a fillet; the cooking temperature targets are identical.
The belly flaps are substantially thinner and will overcook relative to the back section if
the steak is laid flat; experienced cooks either fold and secure the flaps inward or accept
that the flaps will cook to well-done while the back-flesh reaches culinary preferred temperature.

**Temperature targets**:
- **USDA safe minimum**: 63 °C / 145 °F (fully opaque, flaky)
- **Medium** (culinary preferred, recommended): **54 °C / 130 °F** — warm, just-opaque, moist centre
- **Medium-rare**: 49 °C / 120 °F — slightly translucent, jewel-red centre (not USDA safe)

**Probe placement**: Insert from the outer edge of the back-flesh (the thickest section), aiming
toward the geometric centre of the cross-section. Keep the tip at least 1 cm from the central
spine bone, which conducts heat and will give a lagging reading. Never insert from the belly-flap
side — too thin.

**Traditions and groups**: the cross-cut steak is most strongly named in Northern European and
Western European cooking (*laxkotlett*, *darne de saumon*). This pass found Group A records in
Japanese pan frying and Cantonese steaming, Group B records across American, Canadian, British,
French and Greek sources, and Group D records in Swedish air frying, grilling,
oven baking and pan searing. No Group C (Turkish, Middle Eastern, African, Caribbean) cross-cut
salmon steak recipe was found: the Turkish pages checked use fillet portions (*somon fileto*) or
generic thick slices rather than bone-in steaks. The fillet has largely displaced the steak in
those traditions.

## Styckesprofil

En laxbiff är ett tvärsnitt genom hela fisken, vinkelrätt mot ryggraden: ryggköttet runt det centrala benet, magliskorna under och skinnet runt hela kanten. Till skillnad från en filé behåller biffen ryggradsbenet och de böjda revbenen, som leder värme inåt, så köttet närmast benet blir färdigt något före mitten. Magliskorna är tunnare och blir lätt genomstekta medan ryggköttet fortfarande är saftigt — vik in dem och fäst med kökssnöre om du vill ha jämn tillagning. Laxbiffen steks eller grillas som en biff och är klar när köttet lättar i flagor och benet släpper. Sonden sticks in från ryggköttets ytterkant mot tvärsnittets mitt, minst en centimeter från benet.

## Research files by cooking method

| Leaf | Records | Numeric | Non-numeric | Culinary groups | Pull/serving range (numeric sources only) | Status |
|------|---------|---------|-------------|-----------------|--------------------------------------------|--------|
| [Air Fryer](./salmon_steak-air_fryer.md) | 1 | 1 | 0 | D | 54 °C / 130 °F pull | partial research; below the 4-record gate |
| [Grill](./salmon_steak-grill.md) | 6 | 5 | 1 | B, D | 110–145 °F pull (5 sources) | partial research; Groups A and C open |
| [Oven Bake](./salmon_steak-oven_bake.md) | 4 | 1 | 3 | B, D | ≈ 60 °C / 140 °F in 1 source | partial research; Groups A and C open |
| [Oven Broil](./salmon_steak-oven_broil.md) | 1 | 0 | 1 | B | None stated | partial research; below the 4-record gate |
| [Pan Fry](./salmon_steak-pan_fry.md) | 1 | 0 | 1 | A | None stated | partial research; below the 4-record gate |
| [Pan Sear](./salmon_steak-pan_sear.md) | 4 | 0 | 4 | B, D | None stated | partial research; Groups A and C open |
| [Poach](./salmon_steak-poach.md) | 1 | 1 | 0 | B | 125–130 °F pull | partial research; below the 4-record gate |
| [Smoker](./salmon_steak-smoker.md) | 1 | 0 | 1 | B | None stated | partial research; below the 4-record gate |
| [Sous Vide](./salmon_steak-sous_vide.md) | 1 | 1 | 0 | B | Bath 122–131 °F; no core endpoint | partial research; below the 4-record gate |
| [Steam](./salmon_steak-steam.md) | 2 | 0 | 2 | A, B | None stated | partial research; below the 4-record gate |
| **Total** | **22** | **9** | **13** | **A, B, D** | — | 10 of 10 declared leaves present |

Counts read from the ten leaf files after the 2026-12-18 pass: **22 records** (grill 6, oven_bake 4, pan_sear 4, steam 2, and air_fryer, oven_broil, pan_fry, poach, smoker and sous_vide with 1 each), **9 numeric sources** and **13 non-numeric comparators**. The pass added one Swedish record to the grill leaf, seven new method leaves (`air_fryer`, `oven_broil`, `pan_fry`, `poach`, `smoker`, `sous_vide`, `steam`) with nine fetched records in total, and filled `culinary_groups`, method boundaries, search logs, limits and markers on every leaf. Earlier records are accepted as written and were not re-fetched.

## Temperature consensus

The numeric pull and bath targets in the cut belong to different methods: **54 °C** air fryer (Airfryer Receptbok, pull in the thickest part next to the bone); **≈ 60 °C / 140 °F** oven bake (CuisineAZ FAQ); **110–145 °F** grill (five sources: America's Test Kitchen 125 °F, Serious Eats 110–125 °F, The Perfect Tide 145 °F, Napoleon 125–145 °F, The Spruce Eats plank 145 °F); **125–130 °F** poach (America's Test Kitchen, thermometer halfway through a medallion); and **122–131 °F** sous-vide bath (Grace Like Rain Blog, preferred 122 °F, firmer at 131 °F). The remaining 13 records give no internal temperature. The grill leaf still splits between test kitchens at 110–125 °F and consumer pages at 125–145 °F; the new Swedish grill record gives only 2–3 minutes per side. These figures are not averaged: each method targets its own texture, and several leaves are below the collection gate.

## Summary

Salmon steak is cooked ten ways in this tree — air fry, grill, oven bake, oven broil, pan fry, pan sear, poach, smoke, sous vide and steam — and the ten leaves hold **22 source records** across Groups A, B and D. The 2026-12-18 pass added a Swedish grilled laxkotlett (Köket.se) to the grill leaf and created seven new partial leaves from fetched sources: Swedish air-fryer laxkotletter with a 54 °C target (Airfryer Receptbok), a Greek broiled salmon steak (Christina Jolam / Weekday Pescatarian), a Japanese flour-coated pan-fried サーモンステーキ using tube-cut steak (長谷川佳子 / Orange Page), classic poached salmon steaks with a 125–130 °F target (America's Test Kitchen), a British hot-smoked salmon steak (The Wild Boar / The Great Inns of Britain), sous-vide salmon steaks at a 122–131 °F bath (Jennifer Smith / Grace Like Rain Blog), and two steamed salmon steaks, Cantonese black bean (Warden / RecipeLand) and US almondine (FishEx). Nine records state an internal or bath temperature; thirteen do not. Group C is absent from every leaf, and several leaves remain below the four-record gate.

## Collection status

| Item | Value |
|---|---|
| Records | 22 across ten leaves (grill 6, oven_bake 4, pan_sear 4, steam 2; six leaves with 1 each) |
| Method leaves | 10 files, all registered in `methods:` |
| Culinary groups | A, B, D across the leaves; cut own recipes `[]`; Group C absent |
| Numeric sources | 9 (air_fryer 54 °C; grill 110–145 °F; oven_bake ≈ 60 °C; poach 125–130 °F; sous_vide bath 122–131 °F) |
| Non-numeric comparators | 13 |
| Reviewer sign-off | signed off 2026-12-18 (0 items) |

`cooking_methods_researched` is **0**: the 2026-12-18 pass opened the method survey and registered seven new methods from fetched sources, but six common methods (boil, braise, oven roast, pressure cooker, sauté and simmer) were not searched to a conclusion and several new leaves are below the four-record gate.

### Names for this cut in other languages — reference index

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| A | Japanese | サーモンステーキ (sāmon sutēki) | salmon steak; Orange Page uses 生鮭の切り身（ステーキ用の筒切りのもの）, fresh salmon tube-cut for steak | this cut |
| A | Japanese | 筒切り (tsutsugiri) | tube-cut piece, named in Orange Page's ingredient line as the steak cut | this cut |
| B | French | darne de saumon | salmon steak, cross-cut piece in CuisineAZ's papillote and citronnée recipes | this cut |
| B | English | salmon steak | cross-cut through the spine, with bones (Weekday Pescatarian and other English-language records) | this cut |
| D | Swedish | laxkotlett (laxkotletter) | cross-cut of whole salmon with backbone and skin around the edge (Airfryer Receptbok, Köket.se, ICA records) | this cut |

The index is built only from names that appear in the fetched sources or in the cut's own Swedish profile; no definition beyond what those sources show is claimed.

## Method survey

`cooking_methods_researched: 0` records that the survey is still open. The 2026-12-18 pass reviewed the fish-cut method list and searched for air fryer, oven broil, pan fry, poach, smoker, sous vide and steam; each returned a qualifying fetched recipe and was registered as a new leaf. The new records are: one air-fryer steak (Swedish, 54 °C), one Greek broil, one Japanese flour-coated pan-fry, one poached steak (125–130 °F), one British hot-smoked steak, one sous-vide steak (122–131 °F bath) and two steamed steaks (Cantonese black bean and US almondine). No qualifying cross-cut steak recipe was found for boil, braise, oven roast, pressure cooker, sauté or simmer in the searches checked; slow-cooker leads were fillet-only or incomplete. Those six methods remain open and must be searched to a conclusion before `cooking_methods_researched` can be set to 1.

## Open gaps

1. **Group C is absent from every leaf.** No Turkish, Middle Eastern, African or Caribbean cross-cut salmon steak recipe was found; the Turkish pages checked use fillet portions or generic thick slices. This is a persistent finding across passes and is stated in the cut profile.
2. **Groups A and B are uneven:** Group A appears only in pan_fry (Japanese) and steam (Cantonese); Group B appears in grill, oven_bake, oven_broil, pan_sear, poach, smoker, sous_vide and steam; Group D appears in air_fryer, grill, oven_bake and pan_sear. Group A is open in grill, oven_bake, oven_broil, pan_sear, poach, smoker and sous_vide; Group C is open everywhere; Group D is open in oven_broil, pan_fry, poach, smoker, sous_vide and steam.
3. **Below the four-record gate:** air_fryer, oven_broil, pan_fry, poach, smoker and sous_vide each hold 1 record; steam holds 2. Grill (6), oven_bake (4) and pan_sear (4) meet the count gate but still lack groups.
4. **Numeric endpoints:** only 9 of 22 records give an internal or bath temperature (air_fryer 54 °C; grill 110–145 °F; oven_bake ≈ 60 °C; poach 125–130 °F; sous_vide bath 122–131 °F). The 13 other records state no internal temperature. The grill leaf's 110–145 °F spread remains unresolved and the cut's 54 °C sits between its two schools.
5. **Method survey open:** `cooking_methods_researched` stays 0; boil, braise, oven roast, pressure cooker, sauté and simmer were not searched to a conclusion. Slow-cooker leads were fillet-only.
6. **Earlier records and source details:** earlier records were accepted as written and not re-fetched; visible Tradition/Group fields and fetch-date notes were added to oven_bake and pan_sear records from their existing text, with the fetch date recorded as not recorded in the earlier pass. Orange Page gives two conflicting butter amounts (1 tbsp in the ingredient list, 3 tbsp in the method); both are recorded. The smoker source has no named human author and no internal temperature; the poach source's byline is blank though America's Test Kitchen is the named publication.
