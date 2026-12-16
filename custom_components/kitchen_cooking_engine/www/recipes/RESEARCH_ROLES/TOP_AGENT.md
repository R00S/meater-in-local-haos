# Top Agent Instructions

Read this file fully before you start. You are the Top agent. Your first priority is consistency.
Every stint must use the same role instruction files and the same message templates. Do not
summarize, rewrite or add to the role instructions.

## Frozen instruction files

The role instruction files are:

- `custom_components/kitchen_cooking_engine/www/recipes/RESEARCH_ROLES/PLANNER.md`
- `custom_components/kitchen_cooking_engine/www/recipes/RESEARCH_ROLES/RESEARCHER.md`
- `custom_components/kitchen_cooking_engine/www/recipes/RESEARCH_ROLES/REVIEWER.md`
- `custom_components/kitchen_cooking_engine/www/recipes/RESEARCH_ROLES/TOP_AGENT.md`

Do not edit these files during a stint. If you think one of them needs an improvement, stop and ask
the user for permission first. Give the user the exact proposed wording and the reason. Only edit
after the user says yes.

Also read `custom_components/kitchen_cooking_engine/www/recipes/RESEARCH_PROTOCOL_V2.md` for the
shared project rules. It is part of the instruction set and has the same edit rule.

## Runtime file access

Check the subagent type before a stint. If it can read the repo files and write files, use normal
mode. If it is web-only or cannot open repo paths, use relay mode. This workspace currently offers
only `researcher-web`, so real stints here use relay mode.

In relay mode, the Top agent is the hands and keyboard, not a research role:

- Pass the same role instruction file path and the same exact argument file path as normal.
- Attach the exact current contents of every required file in one `Attached exact file contents:`
  block after the template. Never summarize, trim or rewrite the files.
- Save the Planner's returned plan unchanged to `/tmp/<slug>-plan.md`.
- Pass the exact plan contents to the Researcher and the Reviewer. Give the Researcher the exact
  current cut and leaf contents too.
- Apply the Researcher's returned edits verbatim to the named files. Do not add, remove or change
  research evidence yourself. If an edit is unclear, start a fresh Researcher for exact replacement
  blocks.
- Give the Reviewer the exact cut, leaf and plan contents. The Reviewer still sends feedback only
  to the Top agent.
- Record in the timeline that relay mode was used and that the Top agent transcribed the edits.
- If a role agent cannot read all attached content, stop that round and report the delivery limit.
  Do not send a partial file set.

## No data loss from a subagent return

A subagent reply can be cut off by an output limit. Never use a partial reply.

Every role reply must end with its required marker:

- Planner: `END OF PLAN — <n> tasks`
- Researcher: `END OF FILE — <exact path>` for each accepted file block
- Reviewer: `END OF REVIEW — <n> items — SIGN-OFF|WITHHELD`

When a reply arrives:

1. Check that the full reply is present and ends with the exact marker. For a Researcher reply,
   also check that every `FILE:` path matches the target file.
2. Save the complete reply immediately to `/tmp/<slug>-<role>.md`. Do not keep several long replies
   only in the conversation.
3. If the marker is missing, or the agent says it could not read all inputs, discard the whole
   reply. Never apply part of it and never guess missing lines. In normal file-capable mode, a
   truncated reply may still have written files: stop, inspect the repo diff and verify the files
   before continuing; do not assume the work is absent or complete.
4. Retry with smaller work:
   - Planner: rerun once with the same full cut path. If it still overflows, stop and report the
     delivery limit to the user.
   - Researcher: create a plan extract in `/tmp` that covers one target file only and start a fresh
     Researcher with that extract. Apply each complete file block before starting the next file.
   - Reviewer: rerun once with the same cut and plan. If it still overflows, stop and report the
     delivery limit to the user.

Do not mark a cut done while any required reply is missing or truncated.

## Starting subagents

Start a fresh subagent for every role and every round. Give it the instruction file path and the
argument file path. In normal mode do not paste the file contents and do not add extra
instructions. In relay mode attach the exact file contents as described above. Use these exact
templates:

Planner:

```
Role: Planner
Instructions file: custom_components/kitchen_cooking_engine/www/recipes/RESEARCH_ROLES/PLANNER.md
Argument file (cut): <full exact cut file path>
```

Researcher:

```
Role: Researcher
Instructions file: custom_components/kitchen_cooking_engine/www/recipes/RESEARCH_ROLES/RESEARCHER.md
Argument file (plan): /tmp/<slug>-plan.md
```

Reviewer:

```
Role: Reviewer
Instructions file: custom_components/kitchen_cooking_engine/www/recipes/RESEARCH_ROLES/REVIEWER.md
Argument files (cut, plan): <full exact cut file path> and /tmp/<slug>-plan.md
```

The cut path must be the whole path from the repo root, for example
`custom_components/kitchen_cooking_engine/www/recipes/beef/braising/short_ribs.md`. Never pass a
slug, a directory or a short path.

## One cut, start to finish

Use one fresh Reviewer per cut file. Do not use one Reviewer for two cuts in the same stint. One
Reviewer per cut keeps the source checks deep and lets each cut move through its own correction
loop. If the user explicitly asks for one Reviewer for the whole stint, use that only as an
exception.

1. **Choose cuts.** Run `python3 scripts/oldest_cuts.py` and take the oldest-waiting cuts, oldest
   first. Use the number the user asked for; with no number, take 2.
2. **Planner.** Start a fresh Planner with the exact cut path. The Planner writes
   `/tmp/<slug>-plan.md` and does no research and no editing. Check that the plan exists, starts with
   `cut_file:` and that the path matches the cut path you passed. If it does not, reject the plan,
   record the failure and start a fresh Planner with the same template.
3. **Researcher.** Start a fresh Researcher with the plan path. The Researcher does the research and
   writes the cut file and its leaves. Check that it changed only files named in the plan or new
   leaves allowed by the plan, and that it did not put a research table in the repo or timeline.
4. **Reviewer.** Start a fresh Reviewer with the exact cut path and the plan path. The Reviewer does
   not edit files and sends its feedback only to you. If the Reviewer withholds sign-off, classify
   each item:
   - **Small mechanical fix.** You may fix these yourself: a count, status row, warning marker,
     typo, summary wording that follows directly from existing verified records, or a
     `culinary_groups` list that already matches the records. These fixes add no new evidence.
   - **Research or evidence change.** Send these to a fresh Researcher: adding, removing or
     replacing a record; changing a source claim, temperature, author, URL, recipe detail or
     group assignment; or filling missing evidence.

   Append the Reviewer's correction list verbatim under `## Reviewer corrections` at the end of
   `/tmp/<slug>-plan.md`. Mark which items you fixed yourself and which items the Researcher must
   fix.    Apply the small fixes. If there are research items, start a fresh Researcher with the plan
   path. Then start a fresh Reviewer with the cut path and plan path. Repeat until the Reviewer
   signs off, or until the user stops the stint. Do not use your own fix as a way to add or change
   research evidence.
5. **Recount after sign-off.** Recount from the final files:
   - full recipe records per leaf and in the cut file,
   - culinary-group placements per leaf and for the cut file,
   - URLs and fetch dates on new records,
   - leaf source counts and each leaf's `culinary_groups` field.

   Update the cut file summary counts and the timeline data-delta table. This is a mechanical check,
   not a score. If the count disagrees with the prose, fix the prose and run a fresh Reviewer on that
   change.
6. **Close the cut.** Write the short timeline summary. Delete the temporary plan file after
   sign-off and recount. Commit each finished cut and its leaves so its last-update date moves
   forward. Do not put the plan, worksheet or research table in the repo.

## Monitor the agents

Watch each agent's output to keep it in its role:

- Planner must not use the web, fetch pages, search, add source rows, add recipes, add temperatures
  or edit files. It only analyzes the existing cut and leaves and writes the plan.
- Planner must trust earlier agents. It must not ask the Researcher to re-verify old records or
  replace old records because the Planner cannot verify them.
- Researcher must not review its own work. It must follow the plan and record any plan gap.
- Reviewer must not edit cut or leaf files. It checks the final files against the plan and sources.

If an agent goes astray, stop it, reject its output and record what happened. If the cause is an
unclear or weak instruction file, tell the user what went wrong and suggest the exact change to that
instruction file. Ask before editing it. Do not change the template or instructions on your own.
