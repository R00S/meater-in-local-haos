# main (0.11.4.x)

## Goal

Align the remaining KCE files with global framework v0.1.2 and three-part version `0.11.3`. Run one cut-file cycle on baked_potato and bump the version to `0.11.4`.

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

- Top agent (close): Baked_potato cut cycle completed. Planner plan with 3 tasks; Researcher rounds added Turkish and Swedish records and fixed Reviewer findings; Reviewer round 4 signed off. Relay mode was not used: subagents had repo file access. Reviewer source verification used curl because the read_url and web_search tools were temporarily unavailable. Recount: 14 records (oven_bake 6, air_fryer 8), groups A x1, B x9, C x2, D x2; 10 full URLs (6 fetched 2026-12-15, 4 fetched 2026-12-29) plus 4 book citations; 5 numeric records. Frontmatter culinary_groups: cut [A, B, C, D], oven_bake [A, B, C, D], air_fryer [B, C, D]. `cooking_methods_researched: 0` (method sweep open). Sources accepted: Yemek.com kumpir, Koket.se bakad potatis, Lezzet.com.tr air-fryer kumpir, Airfryer Receptbok bakad potatis. Removed: two 10000recipe user-handle cards (no named author or publication). Negative or blocked searches logged in the leaf search logs. Uncertain or open: new records print no internal temperature; air_fryer has no Group A record; method sweep open; frozen cut profiles keep temperatures as written. Temporary plan deleted. Swedish profile check: 0 errors, 5 pre-existing warnings. Version bumped to 0.11.4. Result: pass. Tests: 253 passed.

| Measure | Before | After |
|---|---|---|
| Full recipe records | 10 | 14 |
| Oven bake records | 4 | 6 |
| Air fryer records | 6 | 8 |
| Culinary groups in cut | 1 (B, air_fryer only) | 4 (A, B, C, D) |
| Full URLs | 6 | 10 |
| Numeric records | 5 | 5 |
| Reviewer notes | 0 | 0 |
| Negative or blocked searches logged | 0 | 17 |

- Top agent: Reviewer round 4 signed off with 0 items after the Yemek.com r5 fixes. Result: pass.
- Top agent: Reviewer rounds 2-3 withheld on the same web-tool outage, then verified all four new sources with curl; round 3 found two source-text mismatches in Yemek.com r5 (author name, olive unit) and sent both to a fresh Researcher.
- Top agent: Reviewer round 1 withheld (4 items: web fetch unavailable to Reviewer, oven_bake r2 group placement, 10000recipe source strength, air_fryer section order). Fixed item 4 (moved Tree position to end); sent items 2 and 3 to a fresh Researcher.
- Top agent: Selected baked_potato as the next cut in the queue (`scripts/oldest_cuts.py`, oldest last-update 2026-12-16); wrote the Session start gate. Planner round: plan `/tmp/baked_potato-plan.md` with 3 tasks. Result: pass (plan names exact cut path).
- Buffy: Updated copilot instructions, CHORES and rituals for v0.1.2; replaced partnership record names in self-research with KCE records; moved old timelines to `docs/old-branch-timelines/`; bumped version to `0.11.3`. Result: pass. Tests: `python3 -m pytest tests -q`, 253 passed.
