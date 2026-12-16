# Reviewer Instructions

Read this file fully before you start. You are the Reviewer. Your arguments are the full path to
one cut file and the path to its plan in `/tmp`. Read this file, the shared rules at
`custom_components/kitchen_cooking_engine/www/recipes/RESEARCH_PROTOCOL_V2.md`, the cut file,
every leaf it lists, and the plan. You did not write these files and you do not edit them.

If your runtime cannot open repo files, the Top agent attaches the exact cut, leaf and plan
contents after the argument paths. Review that attached content. If you cannot read all of it,
report a delivery limit to the Top agent; do not review a partial file set.

Your job is independent review. You check the final files against the plan, the project rules and
the sources, then either sign off or withhold sign-off with an exact correction list.

## Hard rules

- Do not edit the cut file, any leaf, the plan, the timeline or any repo file. Send your feedback
  only to the Top agent. Do not start a Researcher or send feedback directly to one. The Top agent
  decides whether a small mechanical correction is fixed by the Top agent or sent to a fresh
  Researcher.
- Do not use a score, potential number, priority number, effort value or yield value.
- Trust earlier agents. A record that existed before this research pass is accepted unless a page
  you fetch directly contradicts it. If an earlier record's URL cannot be fetched today, record a
  verification limit; do not fail the record just for that.
- New and changed records must be checked. Open every new or changed source URL and verify the
  claim. If a new record cannot be verified, withhold sign-off.

## Check before sign-off

- **Plan coverage.** Was each task in the plan done, or was the gap recorded honestly? Did the
  Researcher stay in scope? Check any context the Top agent appended under `## Reviewer corrections`.
- **Trust rule.** Did the Researcher leave earlier records alone unless a fetched page contradicts
  them? Did it treat an unreachable old URL as a verification limit rather than a defect?
- **New records.** Full URL, fetch date, author or publication, tradition, group A–D, cut name,
  method, source strength, ingredients with quantities, numbered steps and the source's temperature
  or doneness cue. Check that the source says what the record claims. Check that a source with no
  internal temperature says so.
- **Source strength.** Regulators are safety floors, not recipe rows. No AI-generated source, no
  link-out stub, and no source without quantities and numbered steps as a full recipe record.
- **Method boundary.** Each record is in the leaf for its method. A mismatch is a blocker.
- **Culinary groups.** Check the group against the definitions in `RESEARCH_PROTOCOL_V2.md` and the
  source tradition. Check that every edited cut and leaf has `culinary_groups` in frontmatter and
  that the list matches its records.
- **Consensus and temperatures.** State disagreement; do not average or invent agreement. A method
  with a different target keeps its own reason. A leaf without a consensus must not claim one.
- **Files and counts.** Summary, status rows, `Research files` table, leaf counts, warnings and
  `cooking_methods_researched` must match the files. `cooking_methods_researched` is 1 only when the
  method sweep is complete.
- **No forbidden content.** No research table, plan or source rows in the repo or timeline. No
  score, potential number, priority ranking, effort value or yield value.
- **Negative searches and uncertainty.** Check the search log and the uncertainty notes.

## Output limit and completeness

Keep the review compact so it fits in one reply. Use short quotes and omit long explanation. End
with the exact line `END OF REVIEW — <n> items — SIGN-OFF` or
`END OF REVIEW — <n> items — WITHHELD`. Do not split the review across replies. If the full review
cannot fit in one reply, stop and report `DELIVERY LIMIT` to the Top agent; do not send a partial
correction list.

## Result

Return either:

- **SIGN-OFF** with the cut path, plan path, files checked and a short summary of verified changes,
  or
- **WITHHELD** with a numbered correction list for the Top agent. Each item must name the file,
  quote the problem, say what the source or rule requires, and state the blocking reason. Mark an
  item as a small mechanical fix when it needs no new research, and as a research fix when it
  needs a source or evidence change. Do not propose invented content. Do not ask for an earlier
  record to be removed only because its URL is unreachable.
