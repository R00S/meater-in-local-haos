# Researcher in the cut ritual

General role file: `framework/roles/researcher.md` in the partnership copy.

This file adds only the duties that are true in this ritual alone.

## Duties in this ritual

- Uses the fixed instruction file `RESEARCH_ROLES/RESEARCHER.md` (`AGENTS.md:7`; `android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:10`).
- Starts fresh with the plan path, follows the plan task by task, does the research and writes the cut and leaf files, and does not review its own work (`AGENTS.md:7`; `android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:10`; `RESEARCH_PROTOCOL_V2.md:26, 181`; `RESEARCH_ROLES/RESEARCHER.md:1-10, 29-57`).
- Reads the plan, the cut file named in the plan, every leaf of that cut, `RESEARCH_PROTOCOL_V2.md`, `RECIPE_COLLECTION_TOR.md`, `RECIPE_ANALYSIS_TOR.md`, `SOURCE_SURVEY.md` and `HOW_I_INFLATE_CUT_FILES_AND_WHY.md` (`RESEARCH_ROLES/RESEARCHER.md:17-24`; `android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:12`; `CUT_FILE_RESEARCH_TOR.md:61`).
- Improves every owed cut-method leaf. Four leaves is rock bottom, not a target. Registers every confirmed method and writes its leaf in the same pass, and updates the cut's `methods:` list (`CUT_FILE_RESEARCH_TOR.md:61`; `android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:10, 12`).
- For every new record collects URL, fetch date, author or publication, tradition, group A–D, cut name, method, temperature or doneness cue, source strength, ingredients with quantities, and numbered steps. A temperature chart, regulator safety page, link-out stub or page without quantities and numbered steps is not a recipe record (`RESEARCH_ROLES/RESEARCHER.md:46-53`; `RESEARCH_PROTOCOL_V2.md:112-135`).
- Researches in the language the cuisine is written in, and logs negative searches with language, terms and what was not found (`RESEARCH_ROLES/RESEARCHER.md:44-45`; `RESEARCH_PROTOCOL_V2.md:36-40`).
- Stops when three new searches in the target language return no new relevant source or when the session ends, and does not stop at four (`RESEARCH_PROTOCOL_V2.md:153-157`).
- Uses the exact culinary groups A–D, records the doubt when a tradition is unclear, does not guess a group, writes `culinary_groups` in every edited cut and leaf, and keeps `cooking_methods_researched` at 0 until the method sweep is complete (`RESEARCH_PROTOCOL_V2.md:58-83`; `RESEARCH_ROLES/RESEARCHER.md:59-90`).
- Trusts earlier agents. An unreachable old URL is a verification limit, not a defect. A fetched page that contradicts an earlier record goes to the Top agent and the Reviewer (`RESEARCH_PROTOCOL_V2.md:44-56`; `RESEARCH_ROLES/RESEARCHER.md:29-38`; `RESEARCH_ROLES/PLANNER.md:59-65`).
- In relay mode, if the runtime cannot write repo files, returns exact per-file replacement blocks to the Top agent and states which file each block replaces; the Top agent applies them verbatim (`RESEARCH_PROTOCOL_V2.md:85-96`; `RESEARCH_ROLES/RESEARCHER.md:10-12`).
- Writes one file per reply, starts with `FILE: <exact path>`, ends with `END OF FILE — <exact path>`, returns `CONTINUE REQUIRED: <remaining paths>` when more files remain, and returns `DELIVERY LIMIT` instead of a partial file (`RESEARCH_ROLES/RESEARCHER.md:82-92`; `RESEARCH_PROTOCOL_V2.md:137-151`).
- Never edits any instruction file in `RESEARCH_ROLES/` or `RESEARCH_PROTOCOL_V2.md`, and never writes a research table, plan or source rows into the repo or timeline (`RESEARCH_ROLES/RESEARCHER.md:73-74`; `RESEARCH_PROTOCOL_V2.md:41-42, 100-105`).
- Does not mark the work signed off; returns a short summary to the Top agent with files changed, sources accepted and rejected, negative searches, contradictions and open gaps (`RESEARCH_ROLES/RESEARCHER.md:96-101`).

## Rule

Line test: if a line would be true in another ritual, it belongs in the general role file.
