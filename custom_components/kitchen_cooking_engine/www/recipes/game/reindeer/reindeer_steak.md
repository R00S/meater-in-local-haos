<!-- KCE:CUT
type: cut
slug: reindeer_steak
name: Reindeer Steak
name_sv: Renbiff
name_da: Rensdyrbøf
category: game
meat: reindeer
cut_type: Reindeer
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- grill
- oven_roast
- pan_sear
- smoker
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
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-12-19
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 3
culinary_groups: [B, D]
-->
# Reindeer Steak — Cut Overview

## Cut profile

Reindeer (*Rangifer tarandus*) is the traditional game meat of Sápmi (Lapland), northern Finland, Norway, and Sweden. The fillet (renfilé) and backstrap (sadel) are the premium steak cuts — structurally equivalent to the beef tenderloin and striploin respectively, cut from the *psoas major* and *longissimus dorsi*. Reindeer meat is very lean, deep red, and has a delicate sweet-earthy flavour milder than moose or red deer. Because of its leanness it cooks faster than beef of equivalent thickness and has a narrow safe window: medium-rare (55–57 °C / 131–135 °F) is the Nordic standard. Above 65 °C the meat becomes dry and tough.

## Styckesprofil

Renbiff är en skiva av renfilén eller av sadelryggen, de två snitt som lämpar sig för snabb stekning — filén är mörast, sadeln något grövre men smakrikare. Köttet är mycket magert och djupt rött rakt igenom, så det går inte att bedöma på färgen: sonden är avgörande. Pannstek i smör på hög värme, 3–4 minuter per sida, och vila kort på varm tallrik. Dra biffen vid 54 °C, räkna med omkring 3 °C eftervärmning, och servera den inte genomstekt — då blir fibrerna torra och tråiga.

## Summary

Reindeer steak is the lean fillet or backstrap slice, cooked by **four declared methods across four leaves and 19 recipe records**: **12** records state a numeric temperature and **7** give none. **Grill** (6 records, Groups B and D; 4 numeric) pulls at **52–60 °C**, with the three Nordic records at 52–54 °C and the continental American guide at 54–60 °C; two Group B records state no figure. **Oven roast** (6 records, Groups B and D; 4 numeric) finishes a seared fillet in the oven and pulls at **48–65 °C**, with low ovens of 120–150 °C for a whole fillet and short 150–204 °C finishes for small pieces. **Pan sear** (6 records, Groups B and D; 4 numeric) pulls at **52–60 °C**, with a Norwegian chef stating 45–50 °C as the rested target and no pull figure. **Smoker** (1 record, Group D, 0 numeric) is a cold-smoked tenderloin leaf below the 4–6-record floor with no consensus. `cooking_methods_researched` is 0 because the smoker leaf is below the floor and Groups A and C are absent. Groups B and D are present on the cut.

## Temperature consensus

Every numeric leaf states its own range and never averages the disagreement; the smoker leaf claims none:

| Method | Published internal figures | How the methods compare |
|--------|----------------------------|-------------------------|
| Grill | 4 numeric: **52 °C** (Swedish); **52–54 °C** (Danish); **52–54 °C** (Finnish); **54–60 °C** (American); two Group B records state none | Leaf consensus at **52–60 °C** pull; Nordic cluster 52–54 °C, American 54–60 °C on a lower grate; not averaged |
| Oven roast | 4 numeric: **50–55 °C** medium-, **55–60 °C** medium, **60–65 °C** medium+ (Finnish, 150 °C oven); **48 °C** (Finnish, 120 °C oven); **55 °C** (Finnish, oven temperature not stated); **54–57 °C** (American, 204 °C oven); two records state none | Leaf consensus at **48–65 °C** pull; low ovens with a probe for a whole fillet, short hot finishes for small pieces; not averaged |
| Pan sear | 4 numeric: **52 °C** (Swedish, sear then 125 °C oven); **60 °C** (Swedish, sear then 100 °C oven); **52–55 °C** (Finnish); **54 °C** (American); two records state none, one giving **45–50 °C** rested | Leaf consensus at **52–60 °C** pull; the 60 °C record is a sear-then-oven inside round; the 45–50 °C rested figure is a comparator outside the numeric range |
| Smoker | 0 numeric | One cold-smoke record below the floor; no consensus claimed |

Across the cut the numeric hot-cook figures run from **48 °C** (Finnish oven roast at 120 °C) to **65 °C** (Finnish oven-roast medium-plus). The cut's `recommended_doneness` of `medium_rare` (54 °C target, 52–57 °C) sits inside all three hot-method numeric ranges, and the default is left unchanged. The disagreement between the Nordic cluster at 52–54 °C and the American ranges up to 60 °C is stated per leaf, never averaged.

## Research files by cooking method

| Method | Leaf | Records | Numeric records | Groups | Gate status |
|--------|------|---------|-----------------|--------|-------------|
| Grill | [grill](./reindeer_steak-grill.md) | 6 (Sweden, Denmark, Finland, US, French-Canadian, Alaskan) | 4 (52 °C; 52–54 °C; 52–54 °C; 54–60 °C) | B, D | count met; consensus written (52–60 °C pull); Groups A and C absent; two non-numeric records |
| Oven roast | [oven_roast](./reindeer_steak-oven_roast.md) | 6 (Finland ×3, Norway, British publication of Swedish recipe, US) | 4 (50–65 °C bands; 48 °C; 55 °C; 54–57 °C) | B, D | count met; consensus written (48–65 °C pull); Groups A and C absent; two non-numeric records |
| Pan sear | [pan_sear](./reindeer_steak-pan_sear.md) | 6 (Sweden ×2, Finland ×2, US, Norway) | 4 (52 °C; 60 °C; 52–55 °C; 54 °C) | B, D | count met; consensus written (52–60 °C pull); Groups A and C absent; two non-numeric records |
| Smoker | [smoker](./reindeer_steak-smoker.md) | 1 (Finland) | 0 | D | ⚠️ partial: below the 4–6-record floor; Group D only; cold smoking, no internal temperature; consensus closed |

Collection status: **19 records across 4 leaves**. Records that state a temperature: **12** (grill 4, oven roast 4, pan sear 4); non-numeric records: **7** (grill 2, oven roast 2, pan sear 2, smoker 1). A 2026-12-19 pass added 11 records: two to grill (Martin Gagné, French-Canadian, Group B; Chef Alan Tsuchiyama / University of Alaska Fairbanks, Alaskan/Pacific Rim, Group B), two to pan sear (Chef Alan Tsuchiyama / University of Alaska Fairbanks & Kapi'olani Community College, American, Group B; Visit Norway / Gunnar Jensen, Norwegian, Group D), and seven across two new method-sweep leaves — oven roast (6) and smoker (1). The sweep registered `oven_roast` and `smoker` in `methods:`. `cooking_methods_researched` is 0 because the smoker leaf is below the 4–6-record floor and Groups A and C are absent.

| Item | Value |
|---|---|
| Reviewer sign-off | signed off 2026-12-19 (0 items) |

## Names for this cut in other languages — reference index

| Group | Language / region | Name | What the source says it is | Status |
|-------|-------------------|------|----------------------------|--------|
| B | English (Canada, US) | caribou medallions / reindeer tenderloin | the Quebec record's *médaillons de caribou* and the US records' reindeer tenderloin steaks | this cut in North American sources |
| D | Swedish | renfilé / renryggsfilé / renbiff / ren stekdetaljer / innanlår | reindeer fillet, backstrap fillet, steak, stewing/roasting cuts and inside round, named in the Swedish records | this cut |
| D | Danish | rensdyr (backstrap steaks) | reindeer backstrap steaks in the Danish grill record *Grillet rensdyr* | this cut |
| D | Finnish | poropihvi / poronlihapihvi / poron ulkofilee | Finnish reindeer steak, reindeer meat steak and reindeer outer fillet, named in the Finnish records | this cut |
| D | Norwegian | reinsdyrbiff / reinsdyr tenderloin | Norwegian reindeer steak (*reinsdyrbiff*) and reindeer tenderloin, named in the Norwegian records | this cut |

**Evidence and caveats.** Each name comes from a source fetched in the leaves of this cut: *renfilé*, *renryggsfilé*, *renbiff*, *ren stekdetaljer* and *innanlår* (Köket.se records), *rensdyr* (Madensverden.dk), *poropihvi* (Kotikokki.net), *poronlihapihvi* (Kotikokki.net), *poron ulkofilee* (Anna.fi and Yhteishyvä), *reinsdyrbiff* (Godt.no) and *reinsdyr* tenderloin (Visit Norway). The French-Canadian record uses *médaillons de caribou*. No Japanese, Chinese or other Group A name and no Group C name for this cut was found in a fetched source in this pass.

## Open gaps

| Area | State | Open gap |
|---|---|---|
| Grill | 6 records (Sweden, Denmark, Finland, US, French-Canadian, Alaskan; Groups B, D), 4 numeric, consensus 52–60 °C pull | Group A and C absent (searched in Swedish, Norwegian, Finnish, German, French, Japanese, Chinese and Arabic, no qualifying source); both new Group B records state no temperature; no final serving temperature in most records |
| Oven roast | 6 records (Finland ×3, Norway, British publication of Swedish recipe, US; Groups B, D), 4 numeric, consensus 48–65 °C pull | Group A and C absent (searched in Finnish, Norwegian, Swedish and English, no qualifying source); two non-numeric records cook by time only; no final serving temperature stated |
| Pan sear | 6 records (Sweden ×2, Finland ×2, US, Norway; Groups B, D), 4 numeric, consensus 52–60 °C pull | Group A and C absent (searched in English, German, Norwegian, Swedish, Finnish, Japanese and Chinese, no qualifying source; Japanese and Chinese searches returned venison); records 1–2 are sear-then-oven and record 2 uses inside round, kept from an earlier pass; two non-numeric comparators, one giving 45–50 °C rested |
| Smoker | 1 record (Finland; Group D only), 0 numeric | Below the 4–6-record floor; Groups A, B and C absent; the single record is a cold-smoke cure of tenderloin with no internal temperature; no written hot-smoked reindeer steak recipe found; no leaf consensus |
| Cut | 4 leaves, 19 records, Groups B, D | `cooking_methods_researched` stays 0 because the smoker leaf is below the floor and Groups A and C are absent from the cut; the cut file has no recipes of its own; no qualifying source found for sous vide, braise, air fryer or slow cooker in the method sweep |
