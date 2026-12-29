# main (0.11.6.x)

## Goal

Run one cut-file cycle on the oldest-waiting cut (roasted_carrots) and bump the version to `0.11.6`. Close one record gap on roasted_beets `boil` (3 records, below the 4-record floor) before the cut work.

## Session start

### Output 1 — Culinary group definitions (verbatim from `RECIPE_COLLECTION_TOR.md`)

|-----------|---------|
| **Culinary Group A** | South Asian, Southeast Asian, East Asian, Mongolian (e.g. Japanese, Chinese, Korean, Thai, Vietnamese, Bengali, Ceylon, Indian, Indonesian, Filipino) |
| **Culinary Group B** | North American, Western/Southern/Central European, Australasian (e.g. American, British, French, German, Italian, Spanish, Australian, Greek) |
| **Culinary Group C** | African, Caribbean (with African diaspora influence), Arabic, Levant, Persian/Iranian, non-western Pacific Islands (e.g. Nigerian, Ethiopian, Moroccan, Egyptian, Lebanese, Caribbean, Creole, Turkish) |
| **Culinary Group D** | Scandinavian, Baltic, Slavic, Estern europe, Russia, Ukraine, Caucasus region, Kazakstan, Siberia, Sami, Inuit (e.g. Swedish, Norwegian, Danish, Finnish, Icelandic, Russian, Polish, Georgian, Latvian, Lithuanian, Estonian, Sami, Inuit) |

### Output 2 — Analysis gate rule (verbatim from `RECIPE_ANALYSIS_TOR.md`)

> Analysis begins only after the collection phase (4–6 fully saved source recipes per leaf) is complete. Drawing conclusions from a leaf with incomplete source recipes produces invalid data.

### Output 3 — Source integrity rule (verbatim from `SOURCE_SURVEY.md`)

> The rule in this project is: **do not write content you cannot cite to a real URL or a real published book**. Training-data recall of "what a recipe roughly contains" is not an acceptable source. Use web_fetch to verify you can actually read the content.

### Output 4 — My understanding of this file

My primary task is to improve the cut files that have waited longest since their last update, oldest first by `scripts/oldest_cuts.py`, with real fetched sources: research cooking methods across culinary traditions, create and improve the cut-method leaf files (four is a floor, not a target), and update the cut file summary, counts, groups and open gaps. This is not a race: quality comes before speed, a small improvement counts, hard files are not abandoned, and I use as much time and as many checks as the data needs. After the requested cut is complete and committed I run CHORES.md, which bumps the version, updates the branch timeline and updates the user guide.

## 2026-12-29

- Buffy: Created this file for 0.11.6. Moved `docs/main-0.11.5.x.md` untouched to `docs/old-branch-timelines/main-0.11.5.x.md`. Result: pass.
- Buffy: Direct user task before the cut cycle: close the roasted_beets `boil` record gap (3 records, below the 4-record floor). Added one fetched record from Delish Kitchen, ビーツのマリネ (Japanese, Group A), fetched 2026-12-29 by curl (HTTP 200; web tools `web_search` and `read_url` were down). Survivors: 4 boil records, groups A, C, D, 0 numeric. Reviewer round 1 withheld on 3 small mechanical fixes (stale "below floor" sentence, "three" to "four" records, "all 3 boil" to "all 4 boil"); Top agent applied them and a fresh Reviewer round 2 signed off with 0 items. Cut now has 10 records. Result: pass.
- Buffy: Selected roasted_carrots as the next cut in the queue (`scripts/oldest_cuts.py`, oldest last-update 2026-12-16, tie broken by path). The cut already had six leaves and `cooking_methods_researched: 1`; the plan found a missing `## Summary` and status block, a false A-D coverage sentence for `simmer`, and missing numeric temperature evidence in five leaves.
- Top agent (close): roasted_carrots cut cycle completed. Planner plan with 7 tasks; Researcher added one fetched Japanese Delish Kitchen simmer record (Group A, `https://delishkitchen.tv/recipes/198342474576429414`, HTTP 200 by curl while web tools were down; published 2018-05-31, updated 2026-08-31), added the cut `## Summary` and `## Collection status`, corrected the simmer coverage sentence, and logged dated negative temperature searches in `oven_roast`, `air_fryer`, `saute`, `grill` and `steam`; Group C simmer stayed open after Turkish and Moroccan searches. Reviewer round 1 withheld on 2 small mechanical fixes (record 5 missing labelled fields, Collection status row incomplete); Top agent applied them and a fresh Reviewer round 2 signed off with 0 items. Recount: 33 records across 6 leaves (oven_roast 6, air_fryer 6, saute 4, grill 5, simmer 5, steam 7), groups cut [A, B, C, D], simmer [A, B, D], numeric sources 2 (grill 1, steam 1); 1 new URL plus 33 record sources. Temporary plans deleted. Swedish profile check: 0 errors, 5 pre-existing warnings. Version bumped to 0.11.6. User guide version and changelog updated; no GUI help anchor heading changed. Result: pass. Tests: 253 passed (1460 subtests).

| Measure | Before | After |
|---|---|---|
| roasted_carrots records | 32 | 33 |
| roasted_carrots simmer records | 4 | 5 |
| roasted_carrots leaves | 6 | 6 |
| roasted_carrots numeric sources | 2 | 2 |
| roasted_carrots new URLs | 0 | 1 |
| roasted_beets records | 9 | 10 |
| roasted_beets boil records | 3 | 4 |
| roasted_beets boil groups | C, D | A, C, D |
| Reviewer notes after close | 0 | 0 |
