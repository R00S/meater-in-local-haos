# Planner in the cut ritual

General role file: `framework/roles/planner.md` in the partnership copy.

This file adds only the duties that are true in this ritual alone.

## Duties in this ritual

- Uses the fixed instruction file `RESEARCH_ROLES/PLANNER.md` (`AGENTS.md:7`; `android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:10`).
- Receives the full exact cut file path from the repo root, never a slug, directory or short path (`RESEARCH_ROLES/TOP_AGENT.md:107-109, 120-123`).
- Only analyzes the cut file and its leaves and writes `/tmp/<slug>-plan.md`. Does no research and edits no repo file (`AGENTS.md:7`; `android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:10`; `RESEARCH_ROLES/PLANNER.md:1-14`; `RESEARCH_PROTOCOL_V2.md:24-25, 100-101`).
- Writes `cut_file:` with the exact cut file path from the argument, and ends the plan with `END OF PLAN — <n> tasks` (`RESEARCH_ROLES/PLANNER.md:74, 120`; `RESEARCH_PROTOCOL_V2.md:137-151`).
- Does not use the internet, search, browse, fetch or open any URL (`RESEARCH_ROLES/PLANNER.md:19`).
- Does not add or propose source rows, recipes, quantities, temperatures, doneness figures, URLs, fetch dates, author names or culinary names (`RESEARCH_ROLES/PLANNER.md:20-22`).
- Trusts earlier agents. Existing records are accepted as written. Never asks the Researcher to check whether an old URL still works or to remove or re-research an old record because it cannot be verified (`RESEARCH_ROLES/PLANNER.md:25-27`; `RESEARCH_PROTOCOL_V2.md:44-56`).
- Does not rate, score, rank or number gaps by value, effort or yield, does not use a potential number, and does not write a research table (`RESEARCH_ROLES/PLANNER.md:28-30`; `RESEARCH_PROTOCOL_V2.md:33-40, 41-42`).
- Keeps the plan compact, merges gaps for the same file into one task section, and does not split the plan across replies; reports a delivery limit instead of a partial plan (`RESEARCH_ROLES/PLANNER.md:116-122`).
- Checks before finishing that the plan contains the exact cut path, has only questions or gaps for the Researcher, has no score or potential number, and reports **blocked** if the cut file cannot be read (`RESEARCH_ROLES/PLANNER.md:126-131`).

## Rule

Line test: if a line would be true in another ritual, it belongs in the general role file.
