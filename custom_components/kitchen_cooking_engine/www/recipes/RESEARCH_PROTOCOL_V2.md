# Research Protocol V2 — Shared Rules and Role Split

This file holds the shared rules for every research step. Each role also has a fixed instruction
file in `RESEARCH_ROLES/`. The Top agent passes the role instruction file path and the argument file
path to each subagent. Do not summarize or rewrite a role instruction file.

Role instruction files:

- `RESEARCH_ROLES/TOP_AGENT.md` — starts the roles, monitors them, enforces consistency, routes
  Reviewer feedback, recounts after sign-off and asks before any instruction change.
- `RESEARCH_ROLES/PLANNER.md` — analyzes the existing cut and leaves and writes a plan. Does no
  research and edits no files.
- `RESEARCH_ROLES/RESEARCHER.md` — does the research and writes the new cut and leaf files.
- `RESEARCH_ROLES/REVIEWER.md` — checks the final cut and leaves against the plan and sources.
  Does not edit files and sends feedback only to the Top agent.

## Consistency and frozen instructions

The Top agent's first priority is consistency. Every stint must use the same role instruction file
paths and the same message templates. The Top agent must not edit `RESEARCH_ROLES/*.md` or this
file on its own. If an agent goes astray or a rule is unclear, the Top agent tells the user what
failed and asks permission before changing an instruction file.

The Planner receives only the full exact cut file path and its instruction file. It writes the plan
to `/tmp/<slug>-plan.md`. The Researcher receives only the plan path and its instruction file. The
Reviewer receives the full cut file path, the plan path and its instruction file.

The Reviewer sends feedback only to the Top agent. The Top agent may fix a small mechanical
problem itself, such as a count, status row, typo or a group list that already matches the records.
The Top agent sends any change that needs new research or changes evidence to a fresh Researcher.
Use one fresh Reviewer per cut file.

## The shared rules

A cut is a part of the animal. It is not "removed".

The cut file is the only source of truth. There is no score or potential number. Do not use a
number to choose or shape the research. The Top agent chooses the cuts that have waited the longest
since their last update, oldest first, using `python3 scripts/oldest_cuts.py`.

Do not put a research table in the repo or the timeline. The worksheet and plan are temporary and
stay in `/tmp`. The timeline gets only a short summary and a small data-delta count table.

Trust earlier agents. Existing records are accepted as written. Earlier agents may have had access
to data or sandboxes that differ from the current one. An existing record is not wrong because its
URL cannot be fetched today. Only a page you fetch that contradicts the record, or a missing field
in a new record, is a defect. Do not delete or reject earlier research because a page is now
unreachable. Record the unreachable page as a verification limit.

A leaf does not need agreement. Sources may disagree, and a method may need a different temperature
for culinary reasons. Write the range, state the disagreement, and say why the method differs.
Never average figures or invent agreement. A recipe without a temperature or a safe temperature is
not useless: keep it as a record that states the gap, and collect temperatures from other sources.

The cut file's `## Open gaps` notes state known gaps. They are context, not a target. Research
follows the plan and the research instructions.

## Culinary group definitions

Use these groups exactly. Do not guess a group when the tradition is unclear. Record the doubt.

- **Group A:** South Asian, Southeast Asian, East Asian, Mongolian. Examples: Japanese, Chinese,
  Korean, Thai, Vietnamese, Bengali, Ceylon, Indian, Indonesian, Filipino.
- **Group B:** North American, Western, Southern and Central European, Australasian. Examples:
  American, British, French, German, Italian, Spanish, Australian, Greek.
- **Group C:** African, Caribbean with African diaspora influence, Arabic, Levant, Persian and
  Iranian, non-western Pacific Islands. Examples: Nigerian, Ethiopian, Moroccan, Egyptian,
  Lebanese, Caribbean, Creole, Turkish.
- **Group D:** Scandinavian, Baltic, Slavic, Eastern Europe, Russia, Ukraine, Caucasus region,
  Kazakhstan, Siberia, Sami, Inuit. Examples: Swedish, Norwegian, Danish, Finnish, Icelandic,
  Russian, Polish, Georgian, Latvian, Lithuanian, Estonian, Sami, Inuit.

Every cut file and every leaf that is created or edited states its groups in the `culinary_groups`
frontmatter field, as a sorted list of the groups present in that file's own recipes. A file written
before this rule has no field; do not count its groups by machine until it is edited.

```
culinary_groups: [A, B]
```

Use `culinary_groups: []` when the file has no recipes yet. Keep the list in sync with the records
whenever a record is added, replaced or removed. This field is the single machine-readable source
for the culinary-group rows and for the frontend.

## File access

The Planner, Researcher and Reviewer must be able to read the full cut file path they receive. If
the file cannot be read, stop and report **blocked**. Do not write a plan from a summary. A plan
without the cut file is not research.

If the subagent type has no file access (as with the current web-only `researcher-web` tool), the
Top agent uses relay mode. The Top agent passes the same role instruction file path and argument
file path, attaches the exact current file contents after the path, saves the Planner's plan
unchanged, applies the Researcher's returned edits verbatim and gives the Reviewer the exact files
and plan. The Top agent never researches, trims a file or changes evidence during relay. The role
split stays the same; only the file transport changes. Record relay mode in the timeline.

## Plan and temporary files

The Planner writes the temporary research plan to `/tmp/<slug>-plan.md` and edits no repo file.
The plan names the exact cut file path and lists the gaps and tasks for the Researcher.

The Researcher applies the plan to the real cut and leaf files. The Reviewer checks those files
against the plan. After sign-off, the Top agent recounts and deletes the temporary plan. Never put
the plan or a research table in the repo or timeline.

The timeline gets only a short summary. It includes the cut, methods checked, sources accepted and
rejected, a short negative-search summary, reviewer sign-off, what remains uncertain, and that the
worksheet was deleted. It also includes a small data-delta table with before and after counts for
records, groups, URLs, temperatures, reviewer notes and negative searches.

## Source rubric

A good source:

- has a named human author or a named publication,
- has a real URL or a book citation,
- names the cut and the method,
- gives quantities and numbered steps,
- gives a temperature or a clear doneness cue,
- adds a tradition or method not already in the leaf.

A bad source:

- has no author or publication,
- is AI-generated or cannot be verified,
- is a generic recipe that uses a different cut,
- is a temperature chart with no recipe,
- repeats a tradition already in the leaf,
- has no quantities or steps,
- is only a social media post or video with no text recipe.

If you are not sure, reject it and log it. A missing source is honest. A weak source is not. A recipe
with no internal temperature is still usable evidence for the method; record the gap and fill the
temperature from another source.

## Output limits and completeness

A subagent reply can be cut off by an output limit. No partial reply may be used.

- Planner sends a compact plan ending with `END OF PLAN — <n> tasks`.
- Researcher sends one file per reply, starting with `FILE: <path>` and ending with
  `END OF FILE — <path>`. If more files need edits, it ends with `CONTINUE REQUIRED: <paths>` and
  the Top agent starts a fresh Researcher for the next file.
- Reviewer sends a compact review ending with `END OF REVIEW — <n> items — SIGN-OFF` or
  `END OF REVIEW — <n> items — WITHHELD`.

The Top agent saves each complete reply immediately, rejects any reply without its end marker,
never applies partial content and retries with smaller work. If a reply still cannot fit, the Top
agent stops and reports the delivery limit to the user. A cut is not done while a required reply is
missing or truncated.

## Stop rule

Stop when three new searches in the target language return no new relevant source, or when the
session ends. Do not stop at four. Four is a floor, not a finish line. If the session ends, report
"in progress".

## Done gate

You are done only when:

- the Planner's plan names the exact cut file path and contains no invented research content,
- the Researcher has applied the plan or recorded why a task is still open,
- every new full recipe record has complete fields, quantities and numbered steps,
- the method-boundary check is passed,
- the negative-search log and uncertainty notes are complete,
- the Reviewer has signed off the final files after any Top-agent mechanical fix or fresh
  Researcher correction,
- the cut file and leaves are updated, including summary, consensus, warning,
  `cooking_methods_researched` and `culinary_groups`,
- the Top agent has recounted records and culinary groups after review and updated the cut file
  summary and timeline,
- the temporary plan is deleted,
- the short timeline summary and data-delta table are written.

"I found four sources" is not done. "The cut has many leaves" is not done.

## What not to do

- Do not combine two roles in one subagent. Do not let a Planner research or edit, a Researcher
  review its own work, or a Reviewer edit.
- Do not summarize or compress a role instruction file for a subagent. Pass its path and the
  argument file paths.
- Do not let the Top agent edit a role instruction file without asking the user first.
- Do not edit the cut file before the Researcher applies the plan.
- Do not keep the plan or a research table in the repo.
- Do not put a research table in the timeline.
- Do not copy the plan or source rows into the timeline.
- Do not reject an earlier record because its URL cannot be fetched today. A fetched page that
  contradicts it is a defect; an unreachable page is a verification limit.
- Do not force a consensus, average disagreeing temperatures, or hide a method-specific
  temperature. State the disagreement and the culinary reason.
- Do not stop at four sources.
- Do not invent a source, name, quantity or temperature.
- Do not guess a culinary group when the tradition is unclear.
- Do not leave `culinary_groups` out of a cut file or leaf you edit, and do not let it disagree
  with the records.
- Do not file a record under the wrong method.
- Do not promote a source row to a full recipe without quantities and numbered steps.
- Do not set `cooking_methods_researched` to a group count or set it to 1 before the method sweep
  is complete.
- Do not use a score, a potential number, or a gap count to choose what to research.
- Do not write a plan from a summary when you cannot read the cut file. Report **blocked** instead.
