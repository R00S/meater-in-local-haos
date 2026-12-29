# main (0.11.8.x)

## Goal

Run one cut-file cycle on the next-oldest waiting cut (roasted_potatoes) and bump the version to `0.11.8`.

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

- Buffy: Created this file for 0.11.8. Moved `docs/main-0.11.7.x.md` untouched to `docs/old-branch-timelines/main-0.11.7.x.md`.
- Buffy: Selected roasted_potatoes as the next cut in the queue (`scripts/oldest_cuts.py`, oldest last-update 2026-12-16, tie broken by path). The cut has two leaves (`air_fryer`, `oven_roast`) and `cooking_methods_researched: 1`; open gaps name missing Group C and D and missing temperature consensus tables. Web tools (`web_search`, `read_url`) were down; curl against real site pages used instead.
- Top agent: the subagent tool (`freebuff_projects_subagent`) was not available inside the first agent, so fresh Planner, Researcher and Reviewer subagents could not be started there. The Planner analysis was written directly to `/tmp/roasted_potatoes-plan.md`, the Researcher edits were applied by the Top agent, and no independent Reviewer round ran in that step. A fresh Reviewer round was then run by the Top agent with `spawn_agents` (see below).
- Researcher: fetched real pages with `curl` (site pages, site search pages and sitemaps). Added one Danish air-fryer record (Kartofler i airfryer, Group D), one Turkish oven-roast record (Fırında Patates, Group C) and one Danish oven-roast record (Kartoffelbåde, Group D), opened the oven-roast Temperature consensus over its 3 existing numeric records, and fixed the stale oven leaf path. Added a new boil leaf on four fetched recipes (Swedish Köket.se, Turkish Yemek.com, Italian GialloZafferano, British BBC Good Food; Groups B, C, D) and registered boil in `methods:`. Added `culinary_groups` to the cut and all leaves, Summary, Collection status, open gaps and a 6-row language index.
- Top agent: searches in Danish, Greek, Turkish, Italian, French and English found no qualifying Group A or C air-fryer potato recipe; the steam sweep has two French candidates (Marmiton, 750g) but not a four-tradition set, and pressure_cooker has Italian and Turkish candidates fetched. `cooking_methods_researched` stays 0 with steam, pressure_cooker and grill open.
- Reviewer round 1: withheld on 2 small mechanical fixes in `roasted_potatoes-oven_roast.md` (duplicate horizontal rule between records 5 and 6) and `roasted_potatoes-air_fryer.md` (prose said three cards change temperature, table shows two). The correction list was appended verbatim under `## Reviewer corrections` in the temporary plan; the Top agent applied both fixes and started a fresh Reviewer.
- Reviewer round 2: signed off with 0 items. The Reviewer opened all 7 new source URLs with `curl` and verified the claims, counts, groups, version and timeline move.
- Top agent (close): roasted_potatoes cut cycle completed and recounted. 17 records across 3 leaves (air_fryer 6, oven_roast 7, boil 4). Numeric sources 3, all oven_roast; boil and air_fryer stay on comparator tables with 0 numeric. Culinary groups: cut [A, B, C, D]; air_fryer [B, D]; oven_roast [A, B, C, D]; boil [B, C, D]. 6 language-index rows with fetched URLs. Temporary plan deleted. Swedish profile check: 0 errors, 5 pre-existing warnings. Version bumped to 0.11.8. User guide version and changelog updated; no GUI help anchor heading changed. Test run: 253 passed, 1460 subtests passed.

| Measure | Before | After |
|---|---|---|
| roasted_potatoes records | 10 | 17 |
| roasted_potatoes leaves | 2 | 3 |
| roasted_potatoes numeric sources | 3 | 3 |
| roasted_potatoes leaves with temperature consensus | 0 | 1 |
| roasted_potatoes language index rows | 0 | 6 |
| roasted_potatoes new record URLs | 0 | 7 |
| roasted_potatoes culinary_groups field | none | cut [A, B, C, D]; air_fryer [B, D]; oven_roast [A, B, C, D]; boil [B, C, D] |
| Reviewer notes after close | 0 | 0 (round 1: 2 mechanical fixes applied; round 2: 0 items, sign-off) |
