# main (0.11.10.x)

## Goal

Update the KCE framework pointers and repo-owned rituals to framework v0.1.11, add Resources sections and Philosophy pointers, and bump the version to 0.11.10.

## Session start

### Output 1 — Culinary group definitions (verbatim from `RECIPE_COLLECTION_TOR.md`)

| Culinary Group | Includes |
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

This stint improves the cut files that have waited longest since their last update, chosen oldest first with `scripts/oldest_cuts.py`, with one cut requested today. For the cut, I run the Planner, Researcher and Reviewer roles with real fetched sources, improve the cut file and its cut-method leaves (four leaves is a floor, not a target), and register confirmed methods. This is not a race: quality and honest evidence matter more than speed, and small sourced improvements are valid. After the requested cut is done and reviewed, I close the cut and commit it; CHORES.md is not part of this request (no version bump).

## 2026-12-30

- Buffy: Created this file for 0.11.10. Moved `docs/main-0.11.9.x.md` untouched to `docs/old-branch-timelines/main-0.11.9.x.md`.
- Buffy: IMPROVE_CUT_FILES stint, 1 cut (normal mode, no relay): `roasted_sweet_potato` (oldest with `scripts/oldest_cuts.py`, 2026-12-16). Planner wrote `/tmp/roasted_sweet_potato-plan.md`; Researcher created the `grill` leaf and improved the shared leaves; Reviewer opened all 10 new source URLs and signed off with 0 items. On rebase onto main, another pass on the same cut was already present (0.11.11: air_fryer, oven_bake, oven_roast, pressure_cooker; 21 records). Conflict resolution kept that pass's three shared leaves and its cut-file text unchanged, and kept this stint's new `grill` leaf, registered `grill` in `methods:`, the research table, Summary, Collection status and Open gaps, and added the `ANALYSIS GATE NOT MET` marker to the grill leaf. Sources in the final grill leaf: NORTH DISH (Ayaka Izawa, Japan), Bon Appétit (Tanya Holland, US), Lezzet Dergisi (Türkiye), Köket.se (Siri Barje, Sweden); all 4 URLs verified by the Reviewer. Negative searches: in-language Japanese, Turkish, Swedish and English searches found no grilled sweet potato recipe with an internal temperature. Reviewer sign-off: END OF REVIEW — 0 items. Still uncertain: grill has 0 numeric sources so no consensus table; method sweep incomplete (`cooking_methods_researched: 0`). Temporary plan deleted; Swedish profile check passed with 0 errors. Data delta (against origin/main):

| Item | Before | After |
|------|--------|-------|
| Leaves / methods | 4 | 5 |
| Records (cut total) | 21 | 25 |
| Records in the new grill leaf | 0 | 4 |
| Culinary groups in grill leaf | - | [A, B, C, D] |
| Numeric sources | 8 | 8 |
| Consensus tables | 2 | 2 |
| New source URLs | 0 | 4 |
| New leaf search log / negative search notes | 0 | 1 |

- Buffy: Set current framework pointers to v0.1.11 in `AGENTS.md`, `REPO_FRAMEWORK.md`, `CHORES.md`, `.github/copilot-instructions.md`, `framework/rituals/README.md` and the ritual files. Added `framework/PHILOSOPHY.md` pointers. Synced the build and self-research rituals with the global v0.1.11 text, added Resources sections with the shared-list pointer to all five rituals, fixed the build Essential Outline pointer, and changed old role labels to Orchestrator (Buffy) while keeping KCE protocol names. Bumped the version in `manifest.json`, `__init__.py`, `const.py` and `docs/USER_GUIDE.md`. Result: pass.
