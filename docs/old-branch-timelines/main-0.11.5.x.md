# main (0.11.5.x)

## Goal

Run one cut-file cycle on roasted_beets and bump the version to `0.11.5`.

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

- Buffy: Split this file from the old `docs/main-0.11.4.x.md`. The 0.11.4 entries now live in `docs/old-branch-timelines/main-0.11.4.x.md`. Result: pass.
- Top agent (close): roasted_beets cut cycle completed. Planner plan with 3 tasks; Researcher round wrote the `boil` leaf with 3 fetched records and set the cut `culinary_groups` to A–D; Reviewer round 1 withheld on 3 small mechanical fixes (two publication dates, one stale frontmatter comment), Top agent applied them and a fresh Reviewer round 2 signed off with 0 items. Web tools `web_search` and `read_url` were down; the Researcher and Reviewer found sources and verified pages with `curl` (Yemek.com, Köket.se, CookinPolish; HTTP 200). Recount: 9 records (oven_roast 6, boil 3), groups cut [A, B, C, D], oven_roast [A, B, C, D], boil [C, D]; 5 full URLs (2 fetched 2026-12-16, 3 fetched 2026-12-29) plus 4 book citations; 4 numeric records (all in oven_roast). Sources accepted: Yemek.com kırmızı pancar salatası (Turkish, C), Köket.se rödbetor med svarta vinbär (Swedish, D), CookinPolish ćwikła (Polish, D). Still open: no source-stated internal temperature; boil leaf below the 4-record floor with 0 numeric sources; air-fryer candidates logged but no leaf written; steam and pressure_cooker not swept; `cooking_methods_researched: 0`. baked_potato leftovers stay notes in its records only until the queue reaches baked_potato again. Temporary plan deleted. Swedish profile check: 0 errors, 2 pre-existing warnings. Version bumped to 0.11.5. User guide version and changelog updated; no GUI help anchor heading changed. Result: pass. Tests: 253 passed (1460 subtests).

| Measure | Before | After |
|---|---|---|
| Full recipe records | 6 | 9 |
| Method leaves | 1 | 2 |
| Boil records | 0 | 3 |
| Culinary groups in cut frontmatter | 0 (`[]`) | 4 (A, B, C, D) |
| Full URLs | 2 | 5 |
| Numeric records | 4 | 4 |
| Reviewer notes | 0 | 0 |
| Negative searches logged | 6 | 7 |

- Buffy: Selected roasted_beets as the next cut in the queue (`scripts/oldest_cuts.py`, oldest last-update 2026-12-16, tie broken by path). The cut has one leaf (`oven_roast`, 6 records) and `cooking_methods_researched: 0`. It carries the baked_potato leftovers from 0.11.4 as notes in its records only: no internal temperatures printed, `air_fryer` has no Group A record because web search was down, and the method sweep is open. Those stay open until the queue reaches baked_potato again.
