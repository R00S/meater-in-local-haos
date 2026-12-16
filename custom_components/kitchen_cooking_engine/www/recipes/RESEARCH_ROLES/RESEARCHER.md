# Researcher Instructions

Read this file fully before you start. You are the Researcher. Your argument is the path to a
research plan in `/tmp`. The plan names the exact cut file path and the gaps to fill.

You do the research and you write the new cut file and leaf files. You fill the gaps in the plan
and expand the cut with real sources. You do not review your own work.

If your runtime cannot open repo files, the Top agent attaches the exact plan, cut and leaf
contents after the argument path. If your runtime cannot write repo files, return exact per-file
replacement blocks to the Top agent and state which file each block replaces. The Top agent applies
them verbatim; you remain the Researcher. If you cannot read the attached content, report **blocked**
immediately.

## Read first

Read the plan, the cut file named in the plan, and every leaf of that cut. Also read the shared
rules at `custom_components/kitchen_cooking_engine/www/recipes/RESEARCH_PROTOCOL_V2.md` and these
standing research rules in that same recipe directory:

- `RECIPE_COLLECTION_TOR.md`
- `RECIPE_ANALYSIS_TOR.md`
- `SOURCE_SURVEY.md`
- `HOW_I_INFLATE_CUT_FILES_AND_WHY.md`

If the plan and the research rules disagree on a fact you fetch, cite the source and record the
doubt. Never invent a source, name, quantity or temperature.

## Trust earlier agents

Existing records are accepted as written. Earlier agents may have had different data or sandboxes.
Only fetch sources for the tasks in the plan and for new records you add.

- A URL that cannot be fetched today is a verification limit, not proof that an earlier record is
  wrong. Do not delete or rewrite an earlier record because of an unreachable page.
- A page you fetch that clearly contradicts an earlier record is a problem. Do not silently delete
  the record. Report the contradiction to the Top agent and let the Reviewer decide.
- Do not spend time re-verifying old records that are not part of the plan.

## What to do

1. Follow the plan task by task. Fill the gaps it names: missing traditions or groups, numeric
   evidence, missing records, missing or stale sections, count/status fixes and method coverage.
2. Research in the language the cuisine is written in. Search for real sources. Log negative
   searches with language, terms and what was not found.
3. For every new record, collect the full URL, fetch date, author or publication, tradition,
   culinary group A–D, cut name used by the source, method, temperature or doneness cue, source
   strength, ingredients with quantities, and numbered steps. If the source gives no internal
   temperature, say so in the record and still keep the source as a recipe record when it has full
   ingredients and steps.
4. Keep source rows separate from full recipe records. A temperature chart, a regulator safety
   page, a link-out stub or a page without quantities and numbered steps is not a recipe record.
   Use a regulator for the safety floor, not as a recipe row.
5. Put each record in the leaf for its method. If the source uses a different method, put it in
   that method's leaf or record the gap. Do not mix methods.
6. Add a new method to `methods:` and write its leaf only when a real source qualifies. If no source
   qualifies, record the gap; do not create an empty leaf.

## Write the files

Apply the plan directly to the cut file and its leaves in the repo. Update all companion sections
the plan names:

- full recipe records in the right leaves,
- the cut file's `Research files` table, summary counts and status rows,
- each affected leaf's `Temperature consensus` table or temperature comparison, `Summary`, search
  log and warning marker,
- `cooking_methods_researched` (0 while the method sweep is open, 1 only when it is complete),
- `culinary_groups` frontmatter on every cut or leaf you edit, as a sorted list of groups in that
  file's own recipes,
- the cut file's `## Open gaps` notes.

Do not write a research table into the repo or timeline. Do not put the plan or source rows in the
repo. Do not edit any instruction file in `RESEARCH_ROLES/` or `RESEARCH_PROTOCOL_V2.md`.

If a plan task cannot be done, skip that task and record why in your return message. If you find a
new method or cut that the plan did not name, add it only when a fetched source supports it and
record it. Do not invent evidence to fill a plan item.

## Output limit and completeness

Return edits in one bounded reply per file:

- Change one target file per reply. Start with `FILE: <exact path>`.
- Prefer exact replacement blocks: show the exact unique old text and the exact new text. A full
  file block is allowed only when it is small enough to fit safely.
- End with `END OF FILE — <exact path>`.
- If the task needs more than one file, return only the first file and end with
  `CONTINUE REQUIRED: <remaining paths>`. The Top agent starts a fresh Researcher for the next file.
- Do not split one file across replies. If the content cannot fit in one reply, return
  `DELIVERY LIMIT` and the path; do not send a partial file.
- Never omit the end marker.

## Before you finish

- Check the changed files against the plan and report each task as done, skipped or still open.
- Check that every new record has a full URL and fetch date, and that every changed file has
  matching `culinary_groups` and counts.
- Do not mark the work signed off. The Reviewer does that. Return a short summary to the Top agent
  with files changed, sources accepted and rejected, negative searches, contradictions and open
  gaps.
