# main (0.11.11.x)

## Goal

Run one cut-file cycle on the next-oldest waiting cut (`roasted_sweet_potato`) and bump the version to `0.11.11`.

## Session start

### Output 1 - Culinary group definitions (verbatim from `RECIPE_COLLECTION_TOR.md`)

|-----------|---------|
| **Culinary Group A** | South Asian, Southeast Asian, East Asian, Mongolian (e.g. Japanese, Chinese, Korean, Thai, Vietnamese, Bengali, Ceylon, Indian, Indonesian, Filipino) |
| **Culinary Group B** | North American, Western/Southern/Central European, Australasian (e.g. American, British, French, German, Italian, Spanish, Australian, Greek) |
| **Culinary Group C** | African, Caribbean (with African diaspora influence), Arabic, Levant, Persian/Iranian, non-western Pacific Islands (e.g. Nigerian, Ethiopian, Moroccan, Egyptian, Lebanese, Caribbean, Creole, Turkish) |
| **Culinary Group D** | Scandinavian, Baltic, Slavic, Estern europe, Russia, Ukraine, Caucasus region, Kazakstan, Siberia, Sami, Inuit (e.g. Swedish, Norwegian, Danish, Finnish, Icelandic, Russian, Polish, Georgian, Latvian, Lithuanian, Estonian, Sami, Inuit) |

### Output 2 - Analysis gate rule (verbatim from `RECIPE_ANALYSIS_TOR.md`)

> Analysis begins only after the collection phase (4–6 fully saved source recipes per leaf) is complete. Drawing conclusions from a leaf with incomplete source recipes produces invalid data.

### Output 3 - Source integrity rule (verbatim from `SOURCE_SURVEY.md`)

> The rule in this project is: **do not write content you cannot cite to a real URL or a real published book**. Training-data recall of "what a recipe roughly contains" is not an acceptable source. Use web_fetch to verify you can actually read the content.

### Output 4 - My understanding of this file

My primary task is to improve the cut files that have waited longest since their last update, oldest first by `scripts/oldest_cuts.py`, with real fetched sources: research cooking methods across culinary traditions, create and improve the cut-method leaf files (four is a floor, not a target), and update the cut file summary, counts, groups and open gaps. This is not a race: quality comes before speed, a small improvement counts, hard files are not abandoned, and I use as much time and as many checks as the data needs. After the requested cut is complete and committed I run CHORES.md, which bumps the version, updates the branch timeline and updates the user guide.

## 2026-12-29

- Buffy: Created this file for 0.11.11. Moved `docs/main-0.11.8.x.md` untouched to `docs/old-branch-timelines/main-0.11.8.x.md`.
- Buffy: Selected roasted_sweet_potato as the next cut in the queue (`scripts/oldest_cuts.py`, oldest last-update 2026-12-16, tie broken by path). The cut has three leaves (`air_fryer`, `oven_bake`, `oven_roast`) and `cooking_methods_researched: 1`; open gaps name the Group B only air-fryer leaf, missing temperature consensus tables, and the oven-bake profile. Web tools (`web_search`, `read_url`) were down; curl against real site pages used instead.
- Top agent: the subagent tool was not available in this session, so the Planner analysis was written directly to `/tmp/roasted_sweet_potato-plan.md`, the Researcher edits were applied by the Top agent, and no independent Reviewer round ran. Relay mode recorded here.
- Researcher (relay, Top agent applied): fetched real pages with `curl` (site pages, site search pages and sitemaps). Added one Korean air-fryer record (10000recipe, Group A), one Danish oven-bake record (Valdemarsro, Group D), one Italian and one Turkish oven-roast record (GialloZafferano Group B, Yemek.com Group C), opened the Temperature consensus tables in `oven_bake` and `oven_roast` over their 4 numeric book records each, and registered and wrote a new `pressure_cooker` leaf on four fetched recipes (Japanese Delish Kitchen, Korean 10000recipe, US Well Plated, Indian Veggie Delight; Groups A and B). Added `culinary_groups` to the cut and all leaves, a 7-row language index, Summary, Collection status and open gaps. `cooking_methods_researched` set to 0 because the sweep is open.
- Top agent (close): roasted_sweet_potato cut cycle completed and recounted. 21 records across 4 leaves (air_fryer 6, oven_bake 5, oven_roast 6, pressure_cooker 4). Numeric sources 8, all book citations (oven_bake 4, oven_roast 4); air_fryer and pressure_cooker 0 numeric. Culinary groups: cut [A, B, C, D]; air_fryer [A, B]; oven_bake [A, B, C, D]; oven_roast [A, B, C, D]; pressure_cooker [A, B]. 7 language-index rows with fetched URLs. Temporary plan deleted. Swedish profile check: 0 errors, 5 pre-existing warnings. Version bumped to 0.11.11. User guide version and changelog updated; no GUI help anchor heading changed. Test run: 253 passed, 1460 subtests passed.

| Measure | Before | After |
|---|---|---|
| roasted_sweet_potato records | 13 | 21 |
| roasted_sweet_potato leaves | 3 | 4 |
| roasted_sweet_potato numeric sources | 8 book | 8 book |
| roasted_sweet_potato leaves with temperature consensus | 0 | 2 |
| roasted_sweet_potato language index rows | 0 | 7 |
| roasted_sweet_potato new record URLs | 0 | 6 |
| roasted_sweet_potato culinary_groups field | none | cut [A, B, C, D]; air_fryer [A, B]; oven_bake [A, B, C, D]; oven_roast [A, B, C, D]; pressure_cooker [A, B] |
| Reviewer rounds | 0 | 0 (subagent tool unavailable; relay mode recorded) |


## 2026-12-30

- Orchestrator (Buffy): Brought the roasted_sweet_potato work onto current main as 0.11.11 from saved branch wip/kce-local-2026-12-30. Left out the 0.11.8 timeline rename and research/APPLIANCE_DATA_ninja_combi.md because they already exist upstream, and did not restore the old 0.11.9 version lines. Version bumped to 0.11.11. Result: pass.

## 2026-12-31

## Session start

### Output 1 - Culinary group definitions (verbatim from `RECIPE_COLLECTION_TOR.md`)

|-----------|---------|
| **Culinary Group A** | South Asian, Southeast Asian, East Asian, Mongolian (e.g. Japanese, Chinese, Korean, Thai, Vietnamese, Bengali, Ceylon, Indian, Indonesian, Filipino) |
| **Culinary Group B** | North American, Western/Southern/Central European, Australasian (e.g. American, British, French, German, Italian, Spanish, Australian, Greek) |
| **Culinary Group C** | African, Caribbean (with African diaspora influence), Arabic, Levant, Persian/Iranian, non-western Pacific Islands (e.g. Nigerian, Ethiopian, Moroccan, Egyptian, Lebanese, Caribbean, Creole, Turkish) |
| **Culinary Group D** | Scandinavian, Baltic, Slavic, Estern europe, Russia, Ukraine, Caucasus region, Kazakstan, Siberia, Sami, Inuit (e.g. Swedish, Norwegian, Danish, Finnish, Icelandic, Russian, Polish, Georgian, Latvian, Lithuanian, Estonian, Sami, Inuit) |

### Output 2 - Analysis gate rule (verbatim from `RECIPE_ANALYSIS_TOR.md`)

> Analysis begins only after the collection phase (4–6 fully saved source recipes per leaf) is complete. Drawing conclusions from a leaf with incomplete source recipes produces invalid data.

### Output 3 - Source integrity rule (verbatim from `SOURCE_SURVEY.md`)

> The rule in this project is: **do not write content you cannot cite to a real URL or a real published book**. Training-data recall of "what a recipe roughly contains" is not an acceptable source. Use web_fetch to verify you can actually read the content.

### Output 4 - My understanding of this file

My primary task is to improve the cut files that have waited longest since their last update, oldest first by `scripts/oldest_cuts.py`, with real fetched sources: research cooking methods across culinary traditions, create and improve the cut-method leaf files (four is a floor, not a target), and update the cut file summary, counts, groups and open gaps. This is not a race: quality comes before speed, a small improvement counts, hard files are not abandoned, and I use as much time and as many checks as the data needs. After the requested cut is complete and committed I run CHORES.md only when the user asks for it. In this stint the user asked for no version bump.

- Orchestrator (Buffy): Selected acorn_squash as the oldest-waiting cut (scripts/oldest_cuts.py, 2026-12-16, tie broken by path). Normal mode: fresh Planner wrote /tmp/acorn_squash-plan.md (4 tasks); fresh Researcher edited the cut, both oven leaves and created the air_fryer leaf; fresh Reviewer round 1 withheld on 1 small mechanical item (uncited Japanese name in the language index), Top agent fixed it, fresh Reviewer round 2 signed off with 0 items. Temporary plan deleted.
- Researcher: added fetched records - Xiachufang (China, Group A) and Facet i Kuchnia (Poland, Group D) to oven_bake; Borough Market (UK, Group B) to oven_roast; new air_fryer leaf with 5 fetched records (ATK, Vegan Punks, TheCookful, Simply Air Fryer, Food Network Kitchen, Group B). Added culinary_groups to cut and all leaves, language index (6 rows, fetched URLs), Summary, Collection status, open gaps, consensus tables over 4 numeric book citations in each oven leaf, air_fryer registered in methods:, cooking_methods_researched stays 0 (sweep open). No version bump (user request).
- Recount: 16 records across 3 leaves (air_fryer 5, oven_bake 6, oven_roast 5). Numeric sources 8, all book citations (oven_bake 4, oven_roast 4); air_fryer 0 numeric. Culinary groups: cut [A, B, C, D]; air_fryer [B]; oven_bake [A, B, C, D]; oven_roast [A, B, C, D]. 6 language-index rows. Swedish profile check: 0 errors, 5 pre-existing warnings. Tests: 253 passed, 1460 subtests passed.

| Measure | Before | After |
|---|---|---|
| acorn_squash records | 8 | 16 |
| acorn_squash leaves | 2 | 3 |
| acorn_squash numeric sources | 8 book | 8 book |
| acorn_squash leaves with temperature consensus | 0 | 2 |
| acorn_squash language index rows | 0 | 6 |
| acorn_squash new fetched record URLs | 0 | 8 |
| acorn_squash culinary_groups field | none | cut [A, B, C, D]; air_fryer [B]; oven_bake [A, B, C, D]; oven_roast [A, B, C, D] |
| Reviewer rounds | 0 | 2 (round 1 withheld on 1 small mechanical item, round 2 sign-off) |

## 2026-12-31 (butternut_squash)

## Session start

### Output 1 - Culinary group definitions (verbatim from `RECIPE_COLLECTION_TOR.md`)

|-----------|---------|
| **Culinary Group A** | South Asian, Southeast Asian, East Asian, Mongolian (e.g. Japanese, Chinese, Korean, Thai, Vietnamese, Bengali, Ceylon, Indian, Indonesian, Filipino) |
| **Culinary Group B** | North American, Western/Southern/Central European, Australasian (e.g. American, British, French, German, Italian, Spanish, Australian, Greek) |
| **Culinary Group C** | African, Caribbean (with African diaspora influence), Arabic, Levant, Persian/Iranian, non-western Pacific Islands (e.g. Nigerian, Ethiopian, Moroccan, Egyptian, Lebanese, Caribbean, Creole, Turkish) |
| **Culinary Group D** | Scandinavian, Baltic, Slavic, Estern europe, Russia, Ukraine, Caucasus region, Kazakstan, Siberia, Sami, Inuit (e.g. Swedish, Norwegian, Danish, Finnish, Icelandic, Russian, Polish, Georgian, Latvian, Lithuanian, Estonian, Sami, Inuit) |

### Output 2 - Analysis gate rule (verbatim from `RECIPE_ANALYSIS_TOR.md`)

> Analysis begins only after the collection phase (4–6 fully saved source recipes per leaf) is complete. Drawing conclusions from a leaf with incomplete source recipes produces invalid data.

### Output 3 - Source integrity rule (verbatim from `SOURCE_SURVEY.md`)

> The rule in this project is: **do not write content you cannot cite to a real URL or a real published book**. Training-data recall of "what a recipe roughly contains" is not an acceptable source. Use web_fetch to verify you can actually read the content.

### Output 4 - My understanding of this file

My primary task is to improve the cut files that have waited longest since their last update, oldest first by `scripts/oldest_cuts.py`, with real fetched sources: research cooking methods across culinary traditions, create and improve the cut-method leaf files (four is a floor, not a target), and update the cut file summary, counts, groups and open gaps. This is not a race: quality comes before speed, a small improvement counts, hard files are not abandoned, and I use as much time and as many checks as the data needs. After the requested cut is complete and committed I run CHORES.md only when the user asks for it. In this stint the user asked for no version bump.

- Orchestrator (Buffy): Selected butternut_squash as the oldest-waiting cut (scripts/oldest_cuts.py, 2026-12-16, tie broken by path). Normal mode: fresh Planner wrote /tmp/butternut_squash-plan.md (5 tasks); fresh Researcher edited the cut, three leaves and created the air_fryer leaf; fresh Reviewer signed off with 0 items. Temporary plan deleted.
- Researcher: added fetched Group D oven-roast records - Kockums Jernverk (Sweden) and Facet i Kuchnia (Poland) - and new air_fryer leaf with 5 fetched records (ATK, The Kitchn, Crumb Top Baking, Simply Made Eats, Bites with Bri; Group B). Added culinary_groups to cut and all leaves, 3-row language index (fetched URLs), Research files status table, Summary, Collection status, open gaps, consensus tables over 4 numeric book citations in oven_roast, pressure_cooker and steam. Registered air_fryer in methods:; cooking_methods_researched set to 0 (sweep open). No version bump (user request).
- Recount: 19 records across 4 leaves (air_fryer 5, oven_roast 6, pressure_cooker 4, steam 4). Numeric sources 12, all book citations (oven_roast 4, pressure_cooker 4, steam 4); air_fryer 0 numeric. Culinary groups: cut [A, B, C, D]; air_fryer [B]; oven_roast [A, B, C, D]; pressure_cooker [A, B, C]; steam [A, B]. 3 language-index rows. Swedish profile check: 0 errors, 5 pre-existing warnings. Tests: 253 passed, 1460 subtests passed.

| Measure | Before | After |
|---|---|---|
| butternut_squash records | 12 | 19 |
| butternut_squash leaves | 3 | 4 |
| butternut_squash numeric sources | 12 book | 12 book |
| butternut_squash leaves with temperature consensus | 0 | 3 |
| butternut_squash language index rows | 0 | 3 |
| butternut_squash new fetched record URLs | 0 | 7 |
| butternut_squash culinary_groups field | none | cut [A, B, C, D]; air_fryer [B]; oven_roast [A, B, C, D]; pressure_cooker [A, B, C]; steam [A, B] |
| Reviewer rounds | 0 | 1 (sign-off) |

## 2026-12-31 (spaghetti_squash)

## Session start

### Output 1 - Culinary group definitions (verbatim from `RECIPE_COLLECTION_TOR.md`)

|-----------|---------|
| **Culinary Group A** | South Asian, Southeast Asian, East Asian, Mongolian (e.g. Japanese, Chinese, Korean, Thai, Vietnamese, Bengali, Ceylon, Indian, Indonesian, Filipino) |
| **Culinary Group B** | North American, Western/Southern/Central European, Australasian (e.g. American, British, French, German, Italian, Spanish, Australian, Greek) |
| **Culinary Group C** | African, Caribbean (with African diaspora influence), Arabic, Levant, Persian/Iranian, non-western Pacific Islands (e.g. Nigerian, Ethiopian, Moroccan, Egyptian, Lebanese, Caribbean, Creole, Turkish) |
| **Culinary Group D** | Scandinavian, Baltic, Slavic, Estern europe, Russia, Ukraine, Caucasus region, Kazakstan, Siberia, Sami, Inuit (e.g. Swedish, Norwegian, Danish, Finnish, Icelandic, Russian, Polish, Georgian, Latvian, Lithuanian, Estonian, Sami, Inuit) |

### Output 2 - Analysis gate rule (verbatim from `RECIPE_ANALYSIS_TOR.md`)

> Analysis begins only after the collection phase (4–6 fully saved source recipes per leaf) is complete. Drawing conclusions from a leaf with incomplete source recipes produces invalid data.

### Output 3 - Source integrity rule (verbatim from `SOURCE_SURVEY.md`)

> The rule in this project is: **do not write content you cannot cite to a real URL or a real published book**. Training-data recall of "what a recipe roughly contains" is not an acceptable source. Use web_fetch to verify you can actually read the content.

### Output 4 - My understanding of this file

My primary task is to improve the cut files that have waited longest since their last update, oldest first by `scripts/oldest_cuts.py`, with real fetched sources: research cooking methods across culinary traditions, create and improve the cut-method leaf files (four is a floor, not a target), and update the cut file summary, counts, groups and open gaps. This is not a race: quality comes before speed, a small improvement counts, hard files are not abandoned, and I use as much time and as many checks as the data needs. After the requested cut is complete and committed I run CHORES.md only when the user asks for it. In this stint the user asked for no version bump.

- Orchestrator (Buffy): Selected spaghetti_squash as the oldest-waiting cut (scripts/oldest_cuts.py, 2026-12-16, tie broken by path). Normal mode: fresh Planner wrote /tmp/spaghetti_squash-plan.md (4 tasks); fresh Researcher edited the cut, both oven leaves and created the air_fryer leaf; fresh Reviewer round 1 withheld on 2 small mechanical items (mismatched Japanese quote in oven_bake record 5, false Facet i Kuchnia clause in oven_roast search log), Top agent fixed both, fresh Reviewer round 2 signed off with 0 items. Temporary plan deleted.
- Researcher: added fetched Group A and Group D records - Organic Recipe (Japan) and Ekoladan (Sweden) to oven_bake; Tabechoku/HuffPost Japan and CANAL+ KUCHNIA (Poland) to oven_roast - and a new air_fryer leaf with 5 fetched records (The Kitchn, Cadry's Kitchen, Simply Air Fryer, Cotter Crunch, The Big Man's World; Group B). Added culinary_groups to cut and all leaves, 4-row language index (fetched URLs), Research files status table, Summary, Collection status, open gaps, consensus tables over 4 numeric book citations in oven_bake and oven_roast. Registered air_fryer in methods:; cooking_methods_researched set to 0 (sweep open). No version bump (user request).
- Recount: 17 records across 3 leaves (air_fryer 5, oven_bake 6, oven_roast 6). Numeric sources 8, all book citations (oven_bake 4, oven_roast 4); air_fryer 0 numeric. Culinary groups: cut [A, B, C, D]; air_fryer [B]; oven_bake [A, B, C, D]; oven_roast [A, B, C, D]. 4 language-index rows. Swedish profile check: 0 errors, 5 pre-existing warnings. Tests: 253 passed, 1460 subtests passed.

| Measure | Before | After |
|---|---|---|
| spaghetti_squash records | 8 | 17 |
| spaghetti_squash leaves | 2 | 3 |
| spaghetti_squash numeric sources | 8 book | 8 book |
| spaghetti_squash leaves with temperature consensus | 0 | 2 |
| spaghetti_squash language index rows | 0 | 4 |
| spaghetti_squash new fetched record URLs | 0 | 9 |
| spaghetti_squash culinary_groups field | none | cut [A, B, C, D]; air_fryer [B]; oven_bake [A, B, C, D]; oven_roast [A, B, C, D] |
| Reviewer rounds | 0 | 2 (round 1 withheld on 2 small mechanical items, round 2 sign-off) |

## 2026-12-31 (zucchini)

## Session start

### Output 1 - Culinary group definitions (verbatim from `RECIPE_COLLECTION_TOR.md`)

|-----------|---------|
| **Culinary Group A** | South Asian, Southeast Asian, East Asian, Mongolian (e.g. Japanese, Chinese, Korean, Thai, Vietnamese, Bengali, Ceylon, Indian, Indonesian, Filipino) |
| **Culinary Group B** | North American, Western/Southern/Central European, Australasian (e.g. American, British, French, German, Italian, Spanish, Australian, Greek) |
| **Culinary Group C** | African, Caribbean (with African diaspora influence), Arabic, Levant, Persian/Iranian, non-western Pacific Islands (e.g. Nigerian, Ethiopian, Moroccan, Egyptian, Lebanese, Caribbean, Creole, Turkish) |
| **Culinary Group D** | Scandinavian, Baltic, Slavic, Estern europe, Russia, Ukraine, Caucasus region, Kazakstan, Siberia, Sami, Inuit (e.g. Swedish, Norwegian, Danish, Finnish, Icelandic, Russian, Polish, Georgian, Latvian, Lithuanian, Estonian, Sami, Inuit) |

### Output 2 - Analysis gate rule (verbatim from `RECIPE_ANALYSIS_TOR.md`)

> Analysis begins only after the collection phase (4–6 fully saved source recipes per leaf) is complete. Drawing conclusions from a leaf with incomplete source recipes produces invalid data.

### Output 3 - Source integrity rule (verbatim from `SOURCE_SURVEY.md`)

> The rule in this project is: **do not write content you cannot cite to a real URL or a real published book**. Training-data recall of "what a recipe roughly contains" is not an acceptable source. Use web_fetch to verify you can actually read the content.

### Output 4 - My understanding of this file

My primary task is to improve the cut files that have waited longest since their last update, oldest first by `scripts/oldest_cuts.py`, with real fetched sources: research cooking methods across culinary traditions, create and improve the cut-method leaf files (four is a floor, not a target), and update the cut file summary, counts, groups and open gaps. This is not a race: quality comes before speed, a small improvement counts, hard files are not abandoned, and I use as much time and as many checks as the data needs. After the requested cut is complete and committed I run CHORES.md only when the user asks for it. In this stint the user asked for no version bump.
- Orchestrator (Buffy): Selected zucchini as the oldest-waiting cut (scripts/oldest_cuts.py, 2026-12-16, tie broken by path). Normal mode: fresh Planner wrote /tmp/zucchini-plan.md (5 tasks); fresh Researcher edited the cut and its four leaves; fresh Reviewer round 1 signed off with 0 items. Temporary plan deleted.
- Researcher: added fetched Group D (Sweden) and Group C (Turkey) records to each leaf (air_fryer, grill, oven_roast, saute), 8 new records in total. Added culinary_groups [A, B, C, D] to the cut and all four leaves, opened Temperature consensus in all four leaves over the 4 numeric book citations each (82-85 °C, all book citations), added a 2-row language index (Swedish, Turkish with fetched URLs), Research files status table, Summary, Collection status and open gaps. No new leaf was created; cooking_methods_researched set to 0 because the method sweep is open. No version bump (user request).
- Recount: 24 records across 4 leaves (6 each). Numeric sources 16, all book citations (4 per leaf); 8 fetched records added 2026-12-31 (2 per leaf) state no internal temperature. Culinary groups: cut [A, B, C, D]; all four leaves [A, B, C, D]. 2 language-index rows. Swedish profile check: 0 errors, 5 pre-existing warnings. Tests: 253 passed, 1460 subtests passed.

| Measure | Before | After |
|---|---|---|
| zucchini records | 16 | 24 |
| zucchini leaves | 4 | 4 |
| zucchini numeric sources | 16 book | 16 book |
| zucchini leaves with temperature consensus | 0 | 4 |
| zucchini language index rows | 0 | 2 |
| zucchini new fetched record URLs | 0 | 8 |
| zucchini culinary_groups field | none | cut [A, B, C, D]; air_fryer [A, B, C, D]; grill [A, B, C, D]; oven_roast [A, B, C, D]; saute [A, B, C, D] |
| Reviewer rounds | 0 | 1 (sign-off, 0 items) |

## 2027-01-01 (roasted_tomatoes)

## Session start

### Output 1 - Culinary group definitions (verbatim from `RECIPE_COLLECTION_TOR.md`)

|-----------|---------|
| **Culinary Group A** | South Asian, Southeast Asian, East Asian, Mongolian (e.g. Japanese, Chinese, Korean, Thai, Vietnamese, Bengali, Ceylon, Indian, Indonesian, Filipino) |
| **Culinary Group B** | North American, Western/Southern/Central European, Australasian (e.g. American, British, French, German, Italian, Spanish, Australian, Greek) |
| **Culinary Group C** | African, Caribbean (with African diaspora influence), Arabic, Levant, Persian/Iranian, non-western Pacific Islands (e.g. Nigerian, Ethiopian, Moroccan, Egyptian, Lebanese, Caribbean, Creole, Turkish) |
| **Culinary Group D** | Scandinavian, Baltic, Slavic, Estern europe, Russia, Ukraine, Caucasus region, Kazakstan, Siberia, Sami, Inuit (e.g. Swedish, Norwegian, Danish, Finnish, Icelandic, Russian, Polish, Georgian, Latvian, Lithuanian, Estonian, Sami, Inuit) |

### Output 2 - Analysis gate rule (verbatim from `RECIPE_ANALYSIS_TOR.md`)

> Analysis begins only after the collection phase (4–6 fully saved source recipes per leaf) is complete. Drawing conclusions from a leaf with incomplete source recipes produces invalid data.

### Output 3 - Source integrity rule (verbatim from `SOURCE_SURVEY.md`)

> The rule in this project is: **do not write content you cannot cite to a real URL or a real published book**. Training-data recall of "what a recipe roughly contains" is not an acceptable source. Use web_fetch to verify you can actually read the content.

### Output 4 - My understanding of this file

My primary task is to improve the cut files that have waited longest since their last update, oldest first by `scripts/oldest_cuts.py`, with real fetched sources: research cooking methods across culinary traditions, create and improve the cut-method leaf files (four is a floor, not a target), and update the cut file summary, counts, groups and open gaps. This is not a race: quality comes before speed, a small improvement counts, hard files are not abandoned, and I use as much time and as many checks as the data needs. After the requested cut is complete and committed I run CHORES.md only when the user asks for it. In this stint the user asked for no version bump.

- Orchestrator (Buffy): Selected roasted_tomatoes as the oldest-waiting cut (scripts/oldest_cuts.py, 2026-12-16, tie broken by path). Normal mode: fresh Planner wrote /tmp/roasted_tomatoes-plan.md (6 tasks); fresh Researcher edited the cut and its five leaves; fresh Reviewer round 1 withheld on 3 small mechanical items (profile count wording in grill and pan_fry, Tree position path in air_fryer), fixed by the Top agent; fresh Reviewer round 2 signed off with 0 items. Temporary plan deleted.
- Researcher: added 7 fetched records (air_fryer 1 Swedish Group D; grill 1 Swedish Group D; oven_broil 1 Russian Group D and 1 Turkish Group C; oven_roast 1 Swedish Group D and 1 Indian Group A; pan_fry 1 Swedish Group D). Added culinary_groups to the cut and all five leaves, set cooking_methods_researched to 0 (sweep open), added a 3-row language index (Swedish, Russian, Turkish with fetched URLs), Research files status table, Summary, Collection status and rewritten Open gaps. Opened Temperature consensus in air_fryer (84-95 °C) and oven_roast (86-96 °C) over 4 book citations each; grill, oven_broil and pan_fry state 0 numeric sources. No new leaf was created; no version bump (user request).
- Recount: 29 records across 5 leaves (air_fryer 5, grill 6, oven_broil 6, oven_roast 6, pan_fry 6). Numeric sources 8, all book citations (4 per leaf in air_fryer and oven_roast); 7 fetched records added 2027-01-01 state no internal temperature. Culinary groups: cut [A, B, C, D]; air_fryer [A, B, C, D]; grill [B, D]; oven_broil [B, C, D]; oven_roast [A, B, C, D]; pan_fry [B, C, D]. 3 language-index rows. Swedish profile check: 0 errors, 5 pre-existing warnings. Tests: 253 passed, 1460 subtests passed.

| Measure | Before | After |
|---|---|---|
| roasted_tomatoes records | 22 | 29 |
| roasted_tomatoes leaves | 5 | 5 |
| roasted_tomatoes numeric sources | 8 book | 8 book |
| roasted_tomatoes leaves with Temperature consensus section | 1 | 5 (2 with a numeric range, 3 state 0 numeric) |
| roasted_tomatoes language index rows | 0 | 3 |
| roasted_tomatoes new fetched record URLs | 0 | 7 |
| roasted_tomatoes culinary_groups field | none | cut [A, B, C, D]; air_fryer [A, B, C, D]; grill [B, D]; oven_broil [B, C, D]; oven_roast [A, B, C, D]; pan_fry [B, C, D] |
| Reviewer rounds | 0 | 2 (round 1 withheld on 3 small mechanical items, round 2 sign-off) |

## 2027-01-01 (beef_shank)

## Session start

### Output 1 - Culinary group definitions (verbatim from `RECIPE_COLLECTION_TOR.md`)

|-----------|---------|
| **Culinary Group A** | South Asian, Southeast Asian, East Asian, Mongolian (e.g. Japanese, Chinese, Korean, Thai, Vietnamese, Bengali, Ceylon, Indian, Indonesian, Filipino) |
| **Culinary Group B** | North American, Western/Southern/Central European, Australasian (e.g. American, British, French, German, Italian, Spanish, Australian, Greek) |
| **Culinary Group C** | African, Caribbean (with African diaspora influence), Arabic, Levant, Persian/Iranian, non-western Pacific Islands (e.g. Nigerian, Ethiopian, Moroccan, Egyptian, Lebanese, Caribbean, Creole, Turkish) |
| **Culinary Group D** | Scandinavian, Baltic, Slavic, Estern europe, Russia, Ukraine, Caucasus region, Kazakstan, Siberia, Sami, Inuit (e.g. Swedish, Norwegian, Danish, Finnish, Icelandic, Russian, Polish, Georgian, Latvian, Lithuanian, Estonian, Sami, Inuit) |

### Output 2 - Analysis gate rule (verbatim from `RECIPE_ANALYSIS_TOR.md`)

> Analysis begins only after the collection phase (4–6 fully saved source recipes per leaf) is complete. Drawing conclusions from a leaf with incomplete source recipes produces invalid data.

### Output 3 - Source integrity rule (verbatim from `SOURCE_SURVEY.md`)

> The rule in this project is: **do not write content you cannot cite to a real URL or a real published book**. Training-data recall of "what a recipe roughly contains" is not an acceptable source. Use web_fetch to verify you can actually read the content.

### Output 4 - My understanding of this file

My primary task is to improve the cut files that have waited longest since their last update, oldest first by `scripts/oldest_cuts.py`, with real fetched sources: research cooking methods across culinary traditions, create and improve the cut-method leaf files (four is a floor, not a target), and update the cut file summary, counts, groups and open gaps. This is not a race: quality comes before speed, a small improvement counts, hard files are not abandoned, and I use as much time and as many checks as the data needs. After the requested cut is complete and committed I run CHORES.md only when the user asks for it. In this stint the user asked for one cut and no version bump.

- Orchestrator (Buffy): Selected beef_shank as the oldest-waiting cut (scripts/oldest_cuts.py, 2026-12-17, tie broken by path). Normal mode: fresh Planner wrote /tmp/beef_shank-plan.md (7 tasks); fresh Researcher edited the cut and its leaves; fresh Reviewer round 1 withheld on 4 small mechanical items (2 stale record counts in boil and sous_vide, 2 uncited names in the cut names index: gîte and Hesse); Top agent fixed the counts, a fresh Researcher removed the uncited names; fresh Reviewer round 2 signed off with 0 items. Temporary plan deleted.
- Researcher: added 1 fetched steam record (Hong Kong Cantonese, 韋太 / Irene Chan, etnet 經濟通, 陳皮雲耳蒸牛腱, 300 g beef shank, steam 7 min over high heat, no internal temperature). Added the Names for this cut in other languages reference index to the cut (11 rows, groups A–D, fetched URLs) with evidence prose. Added 2027-01-01 negative-search logs to braise, slow_cooker, pressure_cooker, sous_vide, boil and steam; no additional records, groups or numeric figures were added. cooking_methods_researched stays 0; no new leaf; no version bump (user request).
- Recount: 40 records across 6 leaves (braise 7, slow_cooker 7, pressure_cooker 10, sous_vide 6, boil 7, steam 3). Numeric sources unchanged: braise 5 pull figures, slow_cooker 6, pressure_cooker 1, sous_vide 6 bath targets, boil 0, steam 0. Culinary groups: cut []; braise, slow_cooker, pressure_cooker, boil [A, B, C, D]; sous_vide [A, B, D]; steam [A]. 11 language-index rows. Swedish profile check: 0 errors, 5 pre-existing warnings. Tests: 253 passed, 1460 subtests passed.

| Measure | Before | After |
|---|---|---|
| beef_shank records | 39 | 40 |
| beef_shank leaves | 6 | 6 |
| beef_shank numeric sources | 18 (5 braise, 6 slow_cooker, 1 pressure_cooker, 6 sous_vide) | 18 (unchanged) |
| beef_shank language index rows | 0 | 11 |
| beef_shank new fetched record URLs | 0 | 1 |
| beef_shank culinary_groups field | cut [] | cut []; leaves unchanged ([A, B, C, D], [A, B, C, D], [A, B, C, D], [A, B, D], [A, B, C, D], [A]) |
| beef_shank leaves with 2027-01-01 negative-search logs | 0 | 6 |
| Reviewer rounds | 0 | 2 (round 1 withheld on 4 small mechanical items, round 2 sign-off) |

## 2027-01-01 (brisket)

## Session start

### Output 1 - Culinary group definitions (verbatim from `RECIPE_COLLECTION_TOR.md`)

|-----------|---------|
| **Culinary Group A** | South Asian, Southeast Asian, East Asian, Mongolian (e.g. Japanese, Chinese, Korean, Thai, Vietnamese, Bengali, Ceylon, Indian, Indonesian, Filipino) |
| **Culinary Group B** | North American, Western/Southern/Central European, Australasian (e.g. American, British, French, German, Italian, Spanish, Australian, Greek) |
| **Culinary Group C** | African, Caribbean (with African diaspora influence), Arabic, Levant, Persian/Iranian, non-western Pacific Islands (e.g. Nigerian, Ethiopian, Moroccan, Egyptian, Lebanese, Caribbean, Creole, Turkish) |
| **Culinary Group D** | Scandinavian, Baltic, Slavic, Estern europe, Russia, Ukraine, Caucasus region, Kazakstan, Siberia, Sami, Inuit (e.g. Swedish, Norwegian, Danish, Finnish, Icelandic, Russian, Polish, Georgian, Latvian, Lithuanian, Estonian, Sami, Inuit) |

### Output 2 - Analysis gate rule (verbatim from `RECIPE_ANALYSIS_TOR.md`)

> Analysis begins only after the collection phase (4–6 fully saved source recipes per leaf) is complete. Drawing conclusions from a leaf with incomplete source recipes produces invalid data.

### Output 3 - Source integrity rule (verbatim from `SOURCE_SURVEY.md`)

> The rule in this project is: **do not write content you cannot cite to a real URL or a real published book**. Training-data recall of "what a recipe roughly contains" is not an acceptable source. Use web_fetch to verify you can actually read the content.

### Output 4 - My understanding of this file

My primary task is to improve the cut files that have waited longest since their last update, oldest first by `scripts/oldest_cuts.py`, with real fetched sources: research cooking methods across culinary traditions, create and improve the cut-method leaf files (four is a floor, not a target), and update the cut file summary, counts, groups and open gaps. This is not a race: quality comes before speed, a small improvement counts, hard files are not abandoned, and I use as much time and as many checks as the data needs. After the requested cut is complete and committed I run CHORES.md only when the user asks for it. In this stint the user asked for one cut and no version bump.

- Orchestrator (Buffy): Selected brisket as the oldest-waiting cut (scripts/oldest_cuts.py, 2026-12-17, tie broken by path). Normal mode: fresh Planner wrote /tmp/brisket-plan.md (5 tasks); fresh Researcher edited the cut and its leaves and created 3 new leaves; fresh Reviewer round 1 withheld on 7 small mechanical items (record total 38 vs 42, "four leaves" vs seven, stale braise counts, "Three/Tre" non-probing records vs seven, oven_roast summary wording, unsupportable "first" claim in sous_vide, false "none sears" line in pressure_cooker); Top agent fixed all 7; fresh Reviewer round 2 signed off with 0 items. Temporary plan deleted.
- Researcher: added braise record 10 (Chef Gianluca, Zafferano and Co, Italian Group B, oven braise at 325 °F / 165 °C with 200 °F / 93 °C pull) so the braise three-numeric gate is met and its consensus table is opened; added oven_roast record 7 (America's Test Kitchen, Southern Italian Style, 500 °F to 250 °F at 130 °F, ends at 175 °F; same test kitchen as record 1, doubt recorded); surveyed and registered pressure_cooker, sous_vide and boil and wrote 3 new leaves (4 Group B records each for pressure_cooker and sous_vide, 4 Group D Swedish records for boil); added 5 language-index rows (Japanese, German, French, Italian, Russian); logged 2027-01-01 negative searches in slow_cooker (numeric outside Group B not found) and the new leaves; set cooking_methods_researched to 0 (air_fryer, grill, pan_fry, steam, oven_broil, oven_bake not confirmed). No version bump (user request).
- Recount: 42 records across 7 leaves (oven_roast 7, braise 10, slow_cooker 8, smoker 5, pressure_cooker 4, sous_vide 4, boil 4). Numeric sources 23 (oven_roast 6, braise 3, slow_cooker 3, smoker 5, pressure_cooker 2, sous_vide 4 bath targets, boil 0). Culinary groups: cut []; oven_roast, braise, slow_cooker, smoker [A, B, C, D]; pressure_cooker, sous_vide [B]; boil [D]. 11 language-index rows. Swedish profile check: 0 errors, 5 pre-existing warnings. Tests: 253 passed, 1460 subtests passed.

| Measure | Before | After |
|---|---|---|
| brisket records | 28 | 42 |
| brisket leaves | 4 | 7 |
| brisket numeric sources | 15 (oven_roast 5, braise 2, slow_cooker 3, smoker 5) | 23 (oven_roast 6, braise 3, slow_cooker 3, smoker 5, pressure_cooker 2, sous_vide 4 bath targets, boil 0) |
| brisket leaves with temperature consensus | 2 | 3 (braise opened; pressure_cooker and boil stay below gate) |
| brisket language index rows | 6 | 11 |
| brisket new fetched record URLs | 0 | 14 (1 braise, 1 oven_roast, 4 pressure_cooker, 4 sous_vide, 4 boil) |
| brisket culinary_groups field | cut [] | cut []; leaves oven_roast/braise/slow_cooker/smoker [A, B, C, D], pressure_cooker/sous_vide [B], boil [D] |
| brisket cooking_methods_researched | 1 (stale) | 0 (sweep open) |
| Reviewer rounds | 0 | 2 (round 1 withheld on 7 small mechanical items, round 2 sign-off) |

## 2027-01-01 (chuck_roast)

## Session start

### Output 1 - Culinary group definitions (verbatim from `RECIPE_COLLECTION_TOR.md`)

|-----------|---------|
| **Culinary Group A** | South Asian, Southeast Asian, East Asian, Mongolian (e.g. Japanese, Chinese, Korean, Thai, Vietnamese, Bengali, Ceylon, Indian, Indonesian, Filipino) |
| **Culinary Group B** | North American, Western/Southern/Central European, Australasian (e.g. American, British, French, German, Italian, Spanish, Australian, Greek) |
| **Culinary Group C** | African, Caribbean (with African diaspora influence), Arabic, Levant, Persian/Iranian, non-western Pacific Islands (e.g. Nigerian, Ethiopian, Moroccan, Egyptian, Lebanese, Caribbean, Creole, Turkish) |
| **Culinary Group D** | Scandinavian, Baltic, Slavic, Estern europe, Russia, Ukraine, Caucasus region, Kazakstan, Siberia, Sami, Inuit (e.g. Swedish, Norwegian, Danish, Finnish, Icelandic, Russian, Polish, Georgian, Latvian, Lithuanian, Estonian, Sami, Inuit) |

### Output 2 - Analysis gate rule (verbatim from `RECIPE_ANALYSIS_TOR.md`)

> Analysis begins only after the collection phase (4–6 fully saved source recipes per leaf) is complete. Drawing conclusions from a leaf with incomplete source recipes produces invalid data.

### Output 3 - Source integrity rule (verbatim from `SOURCE_SURVEY.md`)

> The rule in this project is: **do not write content you cannot cite to a real URL or a real published book**. Training-data recall of "what a recipe roughly contains" is not an acceptable source. Use web_fetch to verify you can actually read the content.

### Output 4 - My understanding of this file

My primary task is to improve the cut files that have waited longest since their last update, oldest first by `scripts/oldest_cuts.py`, with real fetched sources: research cooking methods across culinary traditions, create and improve the cut-method leaf files (four is a floor, not a target), and update the cut file summary, counts, groups and open gaps. This is not a race: quality comes before speed, a small improvement counts, hard files are not abandoned, and I use as much time and as many checks as the data needs. After the requested cut is complete and committed I run CHORES.md only when the user asks for it. In this stint the user asked for one cut and no version bump.
- Orchestrator (Buffy): Selected chuck_roast as the oldest-waiting cut (`scripts/oldest_cuts.py`, 2026-12-17, tie broken by path). Normal mode: fresh Planner wrote `/tmp/chuck_roast-plan.md` (6 tasks); fresh Researcher edited the cut and its four leaves and created three new leaves; fresh Reviewer round 1 withheld on 8 items (2 research, 6 small mechanical); Top agent fixed 6 mechanical items, fresh Researcher fixed 2 research items; fresh Reviewer round 2 signed off with 0 items. Temporary plan deleted.
- Researcher: added fetched Group C (borrowed, Noovo Moi) record to braise and Group A (Lettuce Club, Japanese) record to oven_roast; logged 2027-01-01 negative searches in slow_cooker and smoker; registered pressure_cooker, sous_vide and boil in `methods:` and wrote three new leaves (pressure_cooker 4 Group B records, 0 numeric; sous_vide 4 Group B records, 4 numeric bath targets; boil 5 records, Groups B and D, 1 numeric at 75 °C). No steam leaf (no qualifying source). Added 2 language-index rows (Japanese, French). `cooking_methods_researched` stays 0.
- Recount: 44 records across 7 leaves (braise 8, oven_roast 9, slow_cooker 8, smoker 6, pressure_cooker 4, sous_vide 4, boil 5). Numeric 22 (braise 5, oven_roast 4, slow_cooker 3, smoker 5, pressure_cooker 0, sous_vide 4 bath targets, boil 1). Culinary groups: cut []; braise [A, B, C, D], oven_roast [A, B, C, D], slow_cooker [A, B, C, D], smoker [A, B, D], pressure_cooker [B], sous_vide [B], boil [B, D]. 15 new fetched record URLs. Swedish profile check: 0 errors, 5 pre-existing warnings. Tests: 253 passed, 1460 subtests passed.

| Measure | Before | After |
|---|---|---|
| chuck_roast records | 29 | 44 |
| chuck_roast leaves | 4 | 7 |
| chuck_roast numeric sources | 17 (braise 5, oven_roast 4, slow_cooker 3, smoker 5) | 22 (braise 5, oven_roast 4, slow_cooker 3, smoker 5, pressure_cooker 0, sous_vide 4 bath targets, boil 1) |
| chuck_roast leaves with temperature consensus | 4 | 5 (sous_vide opened; pressure_cooker and boil stay below gate) |
| chuck_roast language index rows | 4 | 6 |
| chuck_roast new fetched record URLs | 0 | 15 (braise 1, oven_roast 1, pressure_cooker 4, sous_vide 4, boil 5) |
| chuck_roast culinary_groups field | cut [] | cut []; leaves braise/oven_roast/slow_cooker [A, B, C, D], smoker [A, B, D], pressure_cooker/sous_vide [B], boil [B, D] |
| chuck_roast cooking_methods_researched | 0 | 0 (sweep open) |
| Reviewer rounds | 0 | 2 (round 1 withheld on 8 items, round 2 sign-off) |

## 2027-01-01 (short_ribs)

## Session start

### Output 1 - Culinary group definitions (verbatim from `RECIPE_COLLECTION_TOR.md`)

|-----------|---------|
| **Culinary Group A** | South Asian, Southeast Asian, East Asian, Mongolian (e.g. Japanese, Chinese, Korean, Thai, Vietnamese, Bengali, Ceylon, Indian, Indonesian, Filipino) |
| **Culinary Group B** | North American, Western/Southern/Central European, Australasian (e.g. American, British, French, German, Italian, Spanish, Australian, Greek) |
| **Culinary Group C** | African, Caribbean (with African diaspora influence), Arabic, Levant, Persian/Iranian, non-western Pacific Islands (e.g. Nigerian, Ethiopian, Moroccan, Egyptian, Lebanese, Caribbean, Creole, Turkish) |
| **Culinary Group D** | Scandinavian, Baltic, Slavic, Estern europe, Russia, Ukraine, Caucasus region, Kazakstan, Siberia, Sami, Inuit (e.g. Swedish, Norwegian, Danish, Finnish, Icelandic, Russian, Polish, Georgian, Latvian, Lithuanian, Estonian, Sami, Inuit) |

### Output 2 - Analysis gate rule (verbatim from `RECIPE_ANALYSIS_TOR.md`)

> Analysis begins only after the collection phase (4–6 fully saved source recipes per leaf) is complete. Drawing conclusions from a leaf with incomplete source recipes produces invalid data.

### Output 3 - Source integrity rule (verbatim from `SOURCE_SURVEY.md`)

> The rule in this project is: **do not write content you cannot cite to a real URL or a real published book**. Training-data recall of "what a recipe roughly contains" is not an acceptable source. Use web_fetch to verify you can actually read the content.

### Output 4 - My understanding of this file

My primary task is to improve the cut files that have waited longest since their last update, oldest first by `scripts/oldest_cuts.py`, with real fetched sources: research cooking methods across culinary traditions, create and improve the cut-method leaf files (four is a floor, not a target), and update the cut file summary, counts, groups and open gaps. This is not a race: quality comes before speed, a small improvement counts, hard files are not abandoned, and I use as much time and as many checks as the data needs. After the requested cut is complete and committed I run CHORES.md only when the user asks for it. In this stint the user asked for one small cut and no version bump.
- Orchestrator (Buffy): Selected short_ribs as the oldest-waiting cut (`scripts/oldest_cuts.py`, 2026-12-17, tie broken by path). Small pass: one new leaf from the cut's own open gaps and lead, then Reviewer rounds.
- Reviewer (round 1): signed off with 0 items after opening all five new sources live. Fresh Reviewer round 2 not needed.
- Recount: 52 records across 10 leaves (braise 6, oven_roast 6, oven_broil 4, slow_cooker 5, smoker 6, pressure_cooker 6, sous_vide 5, grill 5, pan_fry 4, air_fryer 5). Numeric 19 (braise 5, oven_roast 3, smoker 4, grill 3, air_fryer 4). Culinary groups: cut []; braise, grill, oven_roast, slow_cooker, smoker, pressure_cooker, sous_vide [A, B, C, D]; oven_broil [A, B, C]; pan_fry [A, B]; air_fryer [A, B]. 5 new fetched record URLs (all 2027-01-01). Swedish profile check: 0 errors, 5 pre-existing warnings. Tests: 253 passed, 1460 subtests passed.

| Measure | Before | After |
|---|---|---|
| short_ribs records | 47 | 52 |
| short_ribs leaves | 9 | 10 |
| short_ribs numeric sources | 15 (braise 5, oven_roast 3, smoker 4, grill 3) | 19 (adds air_fryer 4) |
| short_ribs language index rows | 9 | 9 (unchanged) |
| short_ribs new fetched record URLs | 0 | 5 (air_fryer 5) |
| short_ribs culinary_groups field | cut [] | cut []; adds air_fryer [A, B], other leaves unchanged |
| short_ribs cooking_methods_researched | 0 | 0 (sweep open) |
| Reviewer rounds | 0 | 1 (round 1 sign-off, 0 items) |

## 2027-01-02 (ground_beef)

## Session start

### Output 1 - Culinary group definitions (verbatim from `RECIPE_COLLECTION_TOR.md`)

|-----------|---------|
| **Culinary Group A** | South Asian, Southeast Asian, East Asian, Mongolian (e.g. Japanese, Chinese, Korean, Thai, Vietnamese, Bengali, Ceylon, Indian, Indonesian, Filipino) |
| **Culinary Group B** | North American, Western/Southern/Central European, Australasian (e.g. American, British, French, German, Italian, Spanish, Australian, Greek) |
| **Culinary Group C** | African, Caribbean (with African diaspora influence), Arabic, Levant, Persian/Iranian, non-western Pacific Islands (e.g. Nigerian, Ethiopian, Moroccan, Egyptian, Lebanese, Caribbean, Creole, Turkish) |
| **Culinary Group D** | Scandinavian, Baltic, Slavic, Estern europe, Russia, Ukraine, Caucasus region, Kazakstan, Siberia, Sami, Inuit (e.g. Swedish, Norwegian, Danish, Finnish, Icelandic, Russian, Polish, Georgian, Latvian, Lithuanian, Estonian, Sami, Inuit) |

### Output 2 - Analysis gate rule (verbatim from `RECIPE_ANALYSIS_TOR.md`)

> Analysis begins only after the collection phase (4–6 fully saved source recipes per leaf) is complete. Drawing conclusions from a leaf with incomplete source recipes produces invalid data.

### Output 3 - Source integrity rule (verbatim from `SOURCE_SURVEY.md`)

> The rule in this project is: **do not write content you cannot cite to a real URL or a real published book**. Training-data recall of "what a recipe roughly contains" is not an acceptable source. Use web_fetch to verify you can actually read the content.

### Output 4 - My understanding of this file

My primary task is to improve the cut files that have waited longest since their last update, oldest first by `scripts/oldest_cuts.py`, with real fetched sources: research cooking methods across culinary traditions, create and improve the cut-method leaf files (four is a floor, not a target), and update the cut file summary, counts, groups and open gaps. This is not a race: quality comes before speed, a small improvement counts, hard files are not abandoned, and I use as much time and as many checks as the data needs. After the requested cut is complete I close it and leave it uncommitted as the user asked; CHORES.md is not part of this request (no version bump). In this stint the user asked for one cut.

- Orchestrator (Buffy): Selected ground_beef as the oldest-waiting cut (scripts/oldest_cuts.py, 2026-12-17, tie broken by path). Normal mode: fresh Planner wrote /tmp/ground_beef-plan.md (7 tasks); fresh Researcher added 3 records and searched the 5 open method leads; fresh Reviewer round 1 withheld on 7 items (4 research: method-lead outcome, missing air_fryer/braise/grill in-language search logs; 3 mechanical: record totals 35/9, smoker prose counts, language index), round 2 withheld on 2 mechanical items (Collection status wording, Persian language-index row), Top agent fixed all 5 mechanical items, round 3 signed off with 0 items. Temporary plan deleted.
- Researcher: added oven_bake record 5 (Qashang, Chili to Choc, Pakistani oven-baked seekh kebab, Group A, non-numeric), pan_fry record 7 (Hami Sharafi, Persian kotlet, Group C, numeric 75 °C / 165 °F as printed), smoker record 6 (吉川愛歩, Sotorecipe, Japanese smoked hamburg, Group A, non-numeric); searched broil, sous_vide, pressure_cooker, deep_fry and steam leads and logged the exact searches and ToR reason each has no leaf (fewer than 4 distinct-tradition qualifying recipes); added 2027-01-02 Korean/Chinese/Persian/Nigerian air-fryer, Arabic/Persian/African braise, and Ukrainian/Baltic/Persian/Arabic/Nigerian/Caribbean grill negative searches; added Japanese 牛ひき肉 to the language index. No new leaf, methods unchanged, cooking_methods_researched stays 0. No version bump (user request).
- Recount: 35 records across 6 leaves (air_fryer 5, braise 6, grill 6, oven_bake 5, pan_fry 7, smoker 6). Numeric sources 26 (air_fryer 4, braise 5, grill 4, oven_bake 3, pan_fry 5, smoker 5); non-numeric 9. Culinary groups: cut [A, B, C, D]; air_fryer, braise, grill, oven_bake, pan_fry [A, B, C, D]; smoker [A, B, D]. 3 new fetched record URLs (all 2027-01-02). Language index rows: 11. Swedish profile check: 0 errors, 5 pre-existing warnings. Working tree left uncommitted per user request.

| Measure | Before | After |
|---|---|---|
| ground_beef records | 32 | 35 |
| ground_beef leaves | 6 | 6 |
| ground_beef numeric sources | 25 | 26 |
| ground_beef non-numeric comparators | 7 | 9 |
| ground_beef culinary_groups field | cut [A, B, C, D] | cut [A, B, C, D]; smoker [A, B, D], other leaves unchanged |
| ground_beef language index rows | 10 | 11 |
| ground_beef new fetched record URLs | 0 | 3 (oven_bake 1, pan_fry 1, smoker 1) |
| ground_beef cooking_methods_researched | 0 | 0 (sweep open; 5 leads searched, each under the 4-tradition gate) |
| Reviewer rounds | 0 | 3 (round 1 withheld 7 items, round 2 withheld 2 mechanical items, round 3 sign-off 0 items) |

## 2027-01-02 (meatloaf)

## Session start

### Output 1 - Culinary group definitions (verbatim from `RECIPE_COLLECTION_TOR.md`)

|-----------|---------|
| **Culinary Group A** | South Asian, Southeast Asian, East Asian, Mongolian (e.g. Japanese, Chinese, Korean, Thai, Vietnamese, Bengali, Ceylon, Indian, Indonesian, Filipino) |
| **Culinary Group B** | North American, Western/Southern/Central European, Australasian (e.g. American, British, French, German, Italian, Spanish, Australian, Greek) |
| **Culinary Group C** | African, Caribbean (with African diaspora influence), Arabic, Levant, Persian/Iranian, non-western Pacific Islands (e.g. Nigerian, Ethiopian, Moroccan, Egyptian, Lebanese, Caribbean, Creole, Turkish) |
| **Culinary Group D** | Scandinavian, Baltic, Slavic, Estern europe, Russia, Ukraine, Caucasus region, Kazakstan, Siberia, Sami, Inuit (e.g. Swedish, Norwegian, Danish, Finnish, Icelandic, Russian, Polish, Georgian, Latvian, Lithuanian, Estonian, Sami, Inuit) |

### Output 2 - Analysis gate rule (verbatim from `RECIPE_ANALYSIS_TOR.md`)

> Analysis begins only after the collection phase (4–6 fully saved source recipes per leaf) is complete. Drawing conclusions from a leaf with incomplete source recipes produces invalid data.

### Output 3 - Source integrity rule (verbatim from `SOURCE_SURVEY.md`)

> The rule in this project is: **do not write content you cannot cite to a real URL or a real published book**. Training-data recall of "what a recipe roughly contains" is not an acceptable source. Use web_fetch to verify you can actually read the content.

### Output 4 - My understanding of this file

My primary task is to improve the cut files that have waited longest since their last update, oldest first by `scripts/oldest_cuts.py`, with real fetched sources: research cooking methods across culinary traditions, create and improve the cut-method leaf files (four is a floor, not a target), and update the cut file summary, counts, groups and open gaps. This is not a race: quality comes before speed, a small improvement counts, hard files are not abandoned, and I use as much time and as many checks as the data needs. After the requested cut is complete I close it and leave it uncommitted as the user asked; CHORES.md is not part of this request (no version bump). In this stint the user asked for one cut.

- Orchestrator (Buffy): Selected meatloaf as the oldest-waiting cut (scripts/oldest_cuts.py, 2026-12-17, tie broken by path). Normal mode: fresh Planner wrote /tmp/meatloaf-plan.md (5 tasks). Run started 2027-01-02.
- Orchestrator (Buffy), 2027-01-02 pass: Normal mode for the Planner (wrote /tmp/meatloaf-plan.md, 5 tasks); role subagent tools were unavailable for the Researcher and Reviewer, so the Top agent did the plan research directly and no independent Reviewer round ran. A self-check by the Top agent found 0 issues. Temporary plan deleted.
- Orchestrator (Buffy), 2027-01-02 review: This earlier sentence is superseded as history. Rounds 1 and 2 of the review ran in separate fresh Reviewer chats today: round 1 was WITHHELD with 2 small mechanical items (`research/2027-01-02-meatloaf-cut-review.md`) and round 2 signed off with PASS, 0 items, both round 1 items closed (`research/2027-01-02-meatloaf-cut-review-2.md`).
- Researcher work done in Top agent: closed the steam method lead by registering `steam` in `methods:` and writing `meatloaf-steam.md` (5 fetched records: Filipino Panlasang Pinoy and Saveur, Chinese A Dash of Soy, Vietnamese Diversivore, Indonesian ResepKoki; Groups A only; 4 numeric all at 71 °C / 160 °F, 1 non-numeric). Added oven_roast record 7 (ICA Swedish köttfärslimpa, Group D, numeric 72 °C). Logged 2027-01-02 negative searches in air_fryer, oven_roast, slow_cooker and smoker; searched sous_vide, pressure_cooker, grill and braise leads, each below the four-distinct-tradition gate. Added 3 language-index rows (Chinese, Vietnamese, Indonesian). `cooking_methods_researched` stays 0.
- Recount: 30 records across 5 leaves (air_fryer 7, oven_roast 7, slow_cooker 6, smoker 5, steam 5). Numeric 27 (air_fryer 7, oven_roast 6, slow_cooker 5, smoker 5, steam 4); non-numeric 3. Culinary groups: cut [A, B, C, D]; air_fryer/slow_cooker [A, B], oven_roast [A, B, C, D], smoker [B], steam [A]. New fetched record URLs: 6 (oven_roast 1, steam 5). Language index rows: 13. Swedish profile check: 0 errors (5 pre-existing warnings). Tests: 253 passed, 1460 subtests passed. Working tree left uncommitted per user request.

| Measure | Before | After |
|---|---|---|
| meatloaf records | 24 | 30 |
| meatloaf leaves | 4 | 5 |
| meatloaf numeric sources | 22 | 27 |
| meatloaf non-numeric comparators | 2 | 3 |
| meatloaf culinary_groups field | cut [] | cut [A, B, C, D]; steam [A] |
| meatloaf language index rows | 10 | 13 |
| meatloaf new fetched record URLs | 0 | 6 (oven_roast 1, steam 5) |
| meatloaf cooking_methods_researched | 0 | 0 (sweep open; steam leaf closed, four leads below gate) |
| Reviewer rounds | 0 | 2 (round 1 by a fresh Reviewer chat: WITHHELD on 2 small mechanical items, research/2027-01-02-meatloaf-cut-review.md; round 2 by a separate fresh Reviewer chat: PASS, 0 items, both round 1 items closed, research/2027-01-02-meatloaf-cut-review-2.md, 2027-01-02) |
