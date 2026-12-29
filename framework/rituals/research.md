# Research ritual (KCE)

KCE research differs from the partnership self-research ritual. KCE research works on cut files and cut-method leaves under `custom_components/kitchen_cooking_engine/www/recipes/`, uses the fixed role files in `RESEARCH_ROLES/` and the shared rules in `RESEARCH_PROTOCOL_V2.md`, and has its own source rubric, stop rule, output limits, file-access/relay mode and done gate. It does not use the partnership `BACKLOG.md`, `TASKS.md`, `inbox/`, `VOICE_ARCHIVE.md` or personal memory notes. The full cut cycle is in `framework/rituals/cut.md`; this file holds the research rules that the cut cycle applies.

## Roles used

- Top agent — `RESEARCH_ROLES/TOP_AGENT.md` (`AGENTS.md:7`; `RESEARCH_PROTOCOL_V2.md:6-15`).
- Planner — `RESEARCH_ROLES/PLANNER.md` (`AGENTS.md:7`; `IMPROVE_CUT_FILES.md:10`).
- Researcher — `RESEARCH_ROLES/RESEARCHER.md` (`AGENTS.md:7`; `IMPROVE_CUT_FILES.md:10`).
- Reviewer — `RESEARCH_ROLES/REVIEWER.md` (`AGENTS.md:7`; `IMPROVE_CUT_FILES.md:10`).

Paths are from `custom_components/kitchen_cooking_engine/www/recipes/`. Pass the role instruction file path and argument file path word for word; do not paraphrase or rewrite a role file (`AGENTS.md:7`; `RESEARCH_PROTOCOL_V2.md:4-5`; `RESEARCH_ROLES/TOP_AGENT.md:78-80`). The Top agent's first priority is consistency. The Top agent must not edit `RESEARCH_ROLES/*.md` or `RESEARCH_PROTOCOL_V2.md` without asking the user first (`AGENTS.md:7`; `RESEARCH_PROTOCOL_V2.md:17-22`; `RESEARCH_ROLES/TOP_AGENT.md:7-22`).

## Order

1. **Planner.** The Planner receives the full exact cut file path and its instruction file. It reads the cut and its leaves, analyzes gaps and writes `/tmp/<slug>-plan.md`. It does no research, uses no internet, and edits no repo file (`RESEARCH_PROTOCOL_V2.md:24-25, 100-101`; `RESEARCH_ROLES/PLANNER.md:1-14, 32-65`).
2. **Researcher.** The Researcher receives the plan path and its instruction file. It follows the plan task by task, researches real sources in the language the cuisine is written in, and writes the cut and leaf files. It does not review its own work. It does not edit `RESEARCH_ROLES/` or `RESEARCH_PROTOCOL_V2.md` (`RESEARCH_PROTOCOL_V2.md:26`; `AGENTS.md:7`; `RESEARCH_ROLES/RESEARCHER.md:1-10, 40-57, 59-90`).
3. **Reviewer.** The Reviewer receives the full cut path, the plan path and its instruction file. It checks the final files against the plan, project rules and sources. It does not edit any file and sends feedback only to the Top agent. Use one fresh Reviewer per cut file (`RESEARCH_PROTOCOL_V2.md:26-31`; `RESEARCH_ROLES/REVIEWER.md:1-26`).

## Shared rules

- A cut is a part of the animal; it is not "removed". The cut file is the only source of truth. There is no score or potential number; do not use a number to choose or shape the research (`RESEARCH_PROTOCOL_V2.md:33-40`).
- Choose cuts by the oldest last update with `python3 scripts/oldest_cuts.py` (`RESEARCH_PROTOCOL_V2.md:38-40`; `AGENTS.md:5`).
- Do not put a research table in the repo or timeline. The worksheet and plan stay in `/tmp` (`RESEARCH_PROTOCOL_V2.md:41-42, 98-105`).
- Trust earlier agents. Existing records are accepted as written. An unreachable old URL is a verification limit. A fetched page that contradicts a record is a defect to report to the Top agent and the Reviewer (`RESEARCH_PROTOCOL_V2.md:44-56`; `RESEARCH_ROLES/RESEARCHER.md:29-38`).
- Sources may disagree. Write the range, state the disagreement and say why the method differs. Never average figures or invent agreement (`RESEARCH_PROTOCOL_V2.md:49-54`; `RESEARCH_ROLES/REVIEWER.md:44-45`).
- Use culinary groups A–D exactly. Do not guess a group when the tradition is unclear; record the doubt. Every edited cut and leaf states `culinary_groups` in frontmatter, as a sorted list of groups in that file's recipes (`RESEARCH_PROTOCOL_V2.md:58-83`).
- `## Open gaps` notes are context, not a target (`RESEARCH_PROTOCOL_V2.md:56`; `IMPROVE_CUT_FILES.md:12`).

## Source rubric

A good source has a named human author or named publication, a real URL or book citation, the cut and method, quantities and numbered steps, and a temperature or clear doneness cue; it adds a tradition or method not already in the leaf. A bad source has no author or publication, is AI-generated or unverifiable, uses a different cut, is a temperature chart with no recipe, repeats an existing tradition, has no quantities or steps, or is only a social-media post or video with no text recipe. If unsure, reject it and log it (`RESEARCH_PROTOCOL_V2.md:112-135`).

A regulator is a safety floor, not a recipe row. No AI-generated source, link-out stub, temperature chart, or page without quantities and numbered steps counts as a full recipe record (`RESEARCH_ROLES/REVIEWER.md:38-39`; `RESEARCH_ROLES/RESEARCHER.md:51-53`).

## Output limits and completeness

A subagent reply can be cut off. Never use a partial reply. Every reply ends with its marker: Planner `END OF PLAN — <n> tasks`; Researcher `END OF FILE — <path>` (one file per reply); Reviewer `END OF REVIEW — <n> items — SIGN-OFF` or `— WITHHELD`. The Top agent saves every complete reply immediately and rejects any reply without its end marker. Do not mark a cut done while a required reply is missing or truncated (`RESEARCH_PROTOCOL_V2.md:137-151`; `RESEARCH_ROLES/TOP_AGENT.md:46-74`).

## Stop rule

Stop when three new searches in the target language return no new relevant source, or when the session ends. Do not stop at four; four is a floor. If the session ends, report "in progress" (`RESEARCH_PROTOCOL_V2.md:153-157`).

## Done gate

A cut is done only when:

- the Planner's plan names the exact cut file path and contains no invented research content,
- the Researcher applied the plan or recorded why a task is open,
- every new full recipe record has complete fields, quantities and numbered steps,
- the method-boundary check passed,
- the negative-search log and uncertainty notes are complete,
- the Reviewer signed off the final files after any Top-agent mechanical fix or fresh Researcher correction,
- the cut and leaves include updated summary, consensus, warning, `cooking_methods_researched` and `culinary_groups`,
- the Top agent recounted records and culinary groups after review and updated the cut summary and timeline,
- the temporary plan is deleted,
- the short timeline summary and data-delta table are written (`RESEARCH_PROTOCOL_V2.md:159-177`).

"I found four sources" is not done. "The cut has many leaves" is not done (`RESEARCH_PROTOCOL_V2.md:177`).

## What not to do

Do not combine roles in one subagent. Do not let a Planner research or edit, a Researcher review its own work, or a Reviewer edit. Do not summarize or compress a role file. Do not let the Top agent edit a role file without asking the user. Do not edit the cut file before the Researcher applies the plan. Do not keep the plan or a research table in the repo or timeline. Do not reject an earlier record because its URL cannot be fetched today. Do not force consensus or average disagreeing temperatures. Do not stop at four sources. Do not invent a source, name, quantity or temperature. Do not guess a culinary group. Do not leave `culinary_groups` out of an edited file or let it disagree with the records. Do not file a record under the wrong method. Do not promote a source row to a full recipe without quantities and numbered steps. Do not set `cooking_methods_researched` to a group count or to 1 before the method sweep is complete. Do not use a score, potential number or gap count to choose what to research. Do not write a plan from a summary when the cut cannot be read; report **blocked** (`RESEARCH_PROTOCOL_V2.md:179-204`).

## File access and relay mode

The Planner, Researcher and Reviewer must be able to read the full cut file path they receive. If a file cannot be read, stop and report **blocked** (`RESEARCH_PROTOCOL_V2.md:85-89`). If the subagent type cannot open repo paths, use relay mode: the Top agent passes the same role file and argument path, attaches exact current file contents, saves the Planner's plan unchanged, applies the Researcher's edits verbatim, gives the Reviewer the exact files and plan, and records relay mode in the timeline. The Top agent never researches, trims a file or changes evidence in relay mode (`RESEARCH_PROTOCOL_V2.md:90-96`; `RESEARCH_ROLES/TOP_AGENT.md:23-44`).

## Relationship to the cut ritual

This file is the KCE research ritual. `framework/rituals/cut.md` is the full cut cycle: it adds session start, cut selection, the Planner/Researcher/Reviewer loop, review rounds, recount and close, Swedish-profile gate, chores, version bump, release, live verification and the daily checkpoint. Use `cut.md` to run a cut cycle; use this file for the research rules it applies.
