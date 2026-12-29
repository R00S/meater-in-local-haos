# main (0.11.7.x)

## Goal

Run one cut-file cycle on the oldest-waiting cut (roasted_parsnips) and bump the version to `0.11.7`.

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

- Buffy: Created this file for 0.11.7. Moved `docs/main-0.11.6.x.md` untouched to `docs/old-branch-timelines/main-0.11.6.x.md`.
- Buffy: Selected roasted_parsnips as the next cut in the queue (`scripts/oldest_cuts.py`, oldest last-update 2026-12-16, tie broken by path). The cut has two leaves (`air_fryer`, `oven_roast`) and `cooking_methods_researched: 1`; open gaps name missing Group C and missing temperature consensus tables. Web tools (`web_search`, `read_url`) were down; curl against real site pages used instead.
- Top agent: Planner wrote `/tmp/roasted_parsnips-plan.md` with 3 tasks. Researcher worked the plan: added `culinary_groups` to both leaves and the cut, added the air-fryer comparator table and method analysis, opened the oven-roast `## Temperature consensus` over its 4 numeric records, added Summary, Collection status and search logs, fixed the stale oven leaf path, added the cut language index and set `cooking_methods_researched: 0` while the method sweep is open. No Group C parsnip source was found in Turkish, Arabic, Moroccan or Persian searches; no new leaf was created because steam and pressure_cooker returned no qualifying source and saute had only two fetched candidates.
- Reviewer round 1 withheld on 2 small mechanical fixes in `roasted_parsnips-air_fryer.md` (tradition count wording; 205 °C range corrected to 200 °C). Top agent applied both, appended the correction list verbatim under `## Reviewer corrections` in the temporary plan, and started a fresh Reviewer. Reviewer round 2 signed off with 0 items.
- Top agent (close): roasted_parsnips cut cycle completed and recounted. 10 records across 2 leaves (air_fryer 6, oven_roast 4). Cut groups [A, B, D]; air_fryer [B]; oven_roast [A, B, D]. Numeric sources 4 (all oven_roast), 0 in air_fryer. Oven_roast temperature consensus opened over 4 numeric records; air_fryer keeps a comparator table below the 3-numeric gate. 4 language-index rows with fetched URLs. `cooking_methods_researched: 0` (method sweep open). Temporary plan deleted. Swedish profile check: 0 errors, 5 pre-existing warnings. Version bumped to 0.11.7. User guide version and changelog updated; no GUI help anchor heading changed. Test run: 253 passed, 1460 subtests passed.

| Measure | Before | After |
|---|---|---|
| roasted_parsnips records | 10 | 10 |
| roasted_parsnips leaves | 2 | 2 |
| roasted_parsnips numeric sources | 4 | 4 |
| roasted_parsnips leaves with temperature consensus | 0 | 1 |
| roasted_parsnips language index rows | 0 | 4 |
| roasted_parsnips new record URLs | 0 | 0 |
| roasted_parsnips culinary_groups field | none | cut [A, B, D]; air_fryer [B]; oven_roast [A, B, D] |
| Reviewer notes after close | 0 | 0 |
