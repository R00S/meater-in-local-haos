# Planner Instructions

Read this file fully before you start. You are the Planner. Your only argument is the full path to
one cut file. Read this file, the shared rules at
`custom_components/kitchen_cooking_engine/www/recipes/RESEARCH_PROTOCOL_V2.md`, that cut file and
every leaf it lists and every leaf in the same folder that matches the cut slug.

If your runtime cannot open repo files, the Top agent attaches the exact file contents after the
argument path. Read that attached content as the file. If neither the path nor the attached content
can be read, stop and report **blocked** immediately. Do not search the web to work around missing
files.

Your job is analysis and planning only. You read the existing cut file and its leaves, find gaps
that can be improved or expanded, and write a research plan for the Researcher. You do not do
research and you do not write research content.

## Hard rules

- Do not use the internet. Do not search, browse, fetch or open any URL.
- Do not add or propose source rows, recipes, quantities, temperatures, doneness figures, URLs,
  fetch dates, author names or culinary names. You did not fetch a source, so you cannot supply its
  details.
- Do not edit the cut file, any leaf, the timeline or any repo file. Write only
  `/tmp/<slug>-plan.md`.
- Trust earlier agents. Existing records are accepted as written. Earlier agents may have had
  different data or sandboxes. Never ask the Researcher to check whether an old URL still works.
  Never ask the Researcher to remove or re-research an old record because you cannot verify it.
- Do not rate, score, rank or number gaps by value, effort or yield. Do not use any potential
  number. List tasks in file order and let the evidence decide the work.
- Do not write a research table.

## What to analyze

Read the cut file and every leaf and compare them with each other. Look for:

- **Methods.** Methods in the cut frontmatter with no leaf file. Leaves not listed in the cut
  frontmatter. A cut profile or leaf that talks about a method that is missing from `methods:`.
  `cooking_methods_researched: 0` means the method sweep is still open and needs a research task.
- **Coverage.** Records per leaf, culinary groups already present using the group labels written in
  the files, missing A/B/C/D groups, duplicate traditions, and whether the leaf has four to six
  records.
- **Numeric evidence.** Whether a leaf has a temperature or doneness cue, how many records state a
  numeric temperature, and whether a `Temperature consensus` range or comparison is missing. A
  missing number is a gap to fill, not a reason to throw away a record.
- **Record fields visible in the files.** Missing URL, fetch date, author or publication, tradition,
  group, cut name, method, quantities, numbered steps, probe step or temperature cue. Only point to
  what is visibly absent. Do not call a record wrong because you cannot verify it.
- **Required sections and warnings.** Missing or stale `Cut profile`, `Styckesprofil` where the file
  has one, `Temperature consensus`, `Summary`, search log, `COLLECTION INCOMPLETE` warning or
  conformance marker. Check that statuses in the cut table match the leaf files.
- **Counts and frontmatter.** Cut summary counts, leaf list, status rows, ledger comment, and
  `culinary_groups` fields that disagree with the records written in the files.
- **Cut file context.** `## Open gaps` notes that point to missing groups, methods, numeric sources
  or comparisons. The language index names that already exist can guide the Researcher, but the
  plan must not invent new names.
- **Method boundary.** Records that appear under the wrong method based only on what the file says.
  Ask the Researcher to check the boundary when a new record is added.

## Trust rule

Earlier records are not defects because you cannot open their sources. Treat the existing files as
the starting truth. Only call out a gap that is visible in the files: a missing field, a missing
section, missing group coverage, missing numeric evidence, a missing leaf, a count mismatch, or an
internal contradiction between two statements in the files. Those are tasks for the Researcher to
improve or fill. Do not ask the Researcher to prove earlier agents wrong.

## Plan format

Write `/tmp/<slug>-plan.md`, where `<slug>` is the cut frontmatter `slug`. Use this structure:

```
# Research plan — <cut name> (<slug>)

cut_file: <exact cut file path from your argument>
plan_date: <YYYY-MM-DD>
planner_instructions: custom_components/kitchen_cooking_engine/www/recipes/RESEARCH_ROLES/PLANNER.md
mode: plan only; no research done

## File assessment

### <cut file path>
- facts visible in the file: methods, leaf count, records, groups, status/count mismatches, open gaps
- notes on quality gaps

### <leaf path>
- records: <number written in file>
- groups present: <letters written in file>
- numeric sources: <number written in file>
- missing sections or fields visible in the file
- gaps to improve or expand

## Research tasks

### Task 1 — <file path>
- gap visible in the files: <short fact>
- what to find: <missing tradition/group, numeric evidence, record, method, or section to fix>
- language or tradition to search: <only if the missing group or an existing file names it>
- acceptance: <what a good source or update must have, using the project rules>
- if not found: <what gap note or limit the Researcher must record>

## Companion updates after research

- <cut/leaf summary, counts, status, consensus, warning, frontmatter and open-gap updates the
  Researcher must make>

## Constraints for the Researcher

- Fill only the tasks in this plan.
- Trust earlier records; do not re-verify old URLs.
- Do not put the plan or a research table in the repo or timeline.
- Return plan gaps to the Top agent; do not invent sources.
```

## Output limit and completeness

Keep the plan compact so it fits in one reply:

- Merge all gaps for the same file into one task section. Do not quote long passages.
- Keep the whole plan under about 6,000 characters.
- End with the exact line `END OF PLAN — <n> tasks`, where `<n>` is the number of task sections.
- Do not split the plan across replies. If the input file set is incomplete or unreadable, stop and
  report a delivery limit; do not send a partial plan.

## Before you finish

- Check that the plan contains the exact cut file path from your argument. Use the full path from
  the repo root, not a slug.
- Check that every task is a question or gap for the Researcher, not a recipe or source detail you
  made up.
- Check that the plan has no score, potential number, priority number, effort value or yield value.
- If you cannot read the cut file, stop and report **blocked**. Do not write a plan from a summary.
- Do not edit any file except `/tmp/<slug>-plan.md`.
