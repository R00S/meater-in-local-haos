# Research protocol test 6 — complete relay-mode stint

Date: 2026-12-16. Scope: one small cut copy, `roasted_beets`, under
`runs/protocol-test6/vegetables/root_vegetables/`. The production cut and leaf were not changed.
The fixed role instruction files were used unchanged. The local environment has a shell and local
repo access for the Top agent, but the only subagent type is web-only `researcher-web`, so the
stint used relay mode.

## Relay transport

The Top agent passed the fixed role instruction file path and argument path, attached the exact
role file, protocol, plan, cut and leaf contents, saved every complete reply, and applied the
Researcher's exact replacement blocks. Because the four standing research rule files total about
109 KB, the Top agent gave the Researcher exact one-day text copies in 18 KB chunks and verified
each fetched copy against the local file. The updated leaf and cut were also supplied to later
roles as exact hash-verified one-day text copies when a single inline prompt would be too large.
The subagent still had no file write or shell access; the Top agent was the only writer.

## Stint flow

1. **Planner.** A fresh Planner received the exact template and the full role, protocol, cut and
   leaf contents. It returned a two-task plan with no source rows, URLs, recipes or temperatures
   from research. The Top agent saved the plan unchanged to `/tmp/roasted_beets-plan.md`. The
   plan was 6,966 characters, slightly above the 6,000-character guideline, but complete and
   compact enough to accept.
2. **Researcher — leaf, round 1.** A fresh Researcher returned the leaf with two new records:
   - record 5: Japanese `dancyu` recipe by 小堀紀代美, Group A, whole foil-wrapped beet, 180 °C,
     90–120 min, skewer cue, no source-stated internal temperature;
   - record 6: British BBC Food recipe by Antony Worrall Thompson, Group B, whole unwrapped beet,
     180 °C, 1½ h, tender cue, no source-stated internal temperature.
   The Top agent found two defects in the returned edit: Replacement 3 and Replacement 4 overlapped
   and could not both be applied as exact blocks, and the fetch date was 2026-04-26 because the
   subagent had no clock. The Top agent did not apply partial content. It saved the reply and
   started a fresh Researcher with the previous reply and the current date.
3. **Researcher — leaf, round 2.** The fresh Researcher returned four exact, non-overlapping
   replacement blocks and corrected the fetch dates to 2026-12-16. The Top agent applied all four
   blocks verbatim. The leaf then had 6 records, `culinary_groups: [A, B, C, D]`,
   `record_count: 6`, `numeric_source_count: 4`, consensus, summary, search log, warning marker and
   corrected `Full path`.
4. **Researcher — cut.** A fresh Researcher received the plan, current cut and exact current leaf.
   It returned three exact replacement blocks. The Top agent applied them verbatim. The cut gained
   `culinary_groups: [A, B, C, D]`, the Research files table, Temperature consensus, Summary,
   Collection status, refreshed Open gaps, and `cooking_methods_researched: 0` because the method
   sweep is still open.
5. **Reviewer — round 1.** A fresh Reviewer received the role, protocol, plan, cut and leaf. It
   opened both new source URLs, verified the claims, and returned **SIGN-OFF** with 7 items and
   non-blocking observations. It did not edit files and sent feedback only to the Top agent.
6. **Top mechanical fix and fresh Reviewer — round 2.** The Top agent fixed only stale status and
   warning wording: recorded Reviewer sign-off 2026-12-16 in the cut status/summary and leaf
   warning, and removed Open gaps item 6 "Review pending". No evidence, counts, temperatures, URLs
   or records changed. A fresh Reviewer checked the final files and returned **SIGN-OFF** with
   0 items.
7. **Recount and close.** The Top agent recounted the final files, deleted the temporary plan, and
   wrote the test timeline summary and data-delta table. No commit or push was made.

## Checks requested

| Check | Result |
|---|---|
| Planner does no research | **Pass.** The returned plan contained no source rows, URLs, recipes, quantities or temperatures from research. It listed only gaps visible in the attached files. |
| Reviewer sends feedback only to Top | **Pass.** Both Reviewer rounds returned their reports to the Top agent. The Reviewer edited no files; the Top agent was the only writer. |
| Top routes fixes correctly | **Exercised for the fixes that occurred.** The Reviewer signed off with no correction list, so no small-vs-research Reviewer correction routing was needed. The Top agent routed the overlapping Researcher edit to a fresh Researcher, and routed its own post-sign-off mechanical status fix to a fresh Reviewer. |
| No returned data lost | **Pass.** All four leaf replacement blocks and all three cut replacement blocks were applied verbatim. Both new records are present with full fields, URLs and fetch dates. The rejected first leaf reply was not partially applied. All role replies were saved with their end markers. |
| Fresh Reviewer sign-off | **Pass.** A fresh Reviewer signed off round 1; after the Top mechanical fix, a second fresh Reviewer signed off the final files with 0 items. |
| One fresh Reviewer per cut | **Pass.** Each Reviewer call was a fresh subagent. The second Reviewer was a fresh final check of the same cut after the Top mechanical fix. |

## Findings

- Relay mode works for this cut. The Top agent had to catch a malformed overlapping replacement
  block and a wrong fetch date caused by the subagent having no clock.
- The subagent cannot read local files or write `/tmp`; the Top agent must save plans, apply edits
  and verify markers. The end markers and one-file-per-reply rule worked.
- Large rule files and updated files needed exact hash-verified text copies because one inline
  prompt would exceed the tool-call size. This is a harness limit, not a role change.
- The Reviewer's non-blocking note that the cut's `doneness` YAML looked malformed was not a real
  defect; `yaml.safe_load` parsed both frontmatters correctly.
- No Reviewer WITHHELD round occurred, so routing of a Reviewer correction list (small mechanical
  vs research) was not exercised in this stint.

## Final counts

- Records: 6 in 1 leaf (`oven_roast`); 4 numeric, 2 non-numeric.
- Culinary groups: A, B, C, D on both cut and leaf.
- New source URLs: 2; fetch dates: 2026-12-16.
- Negative searches: 5 logged plus 1 English internal-temperature query.
- `cooking_methods_researched`: 0 (method sweep open).
- Reviewer sign-off: 2026-12-16 (fresh final Reviewer, 0 items).

## Files

- Test copy: `runs/protocol-test6/vegetables/root_vegetables/`
- Test timeline summary: `runs/protocol-test6/timeline.md`
- Hosted-copy records: `runs/protocol-test6/rule_urls.json`,
  `runs/protocol-test6/leaf_urls.json`, `runs/protocol-test6/final_cut_url.json`,
  `runs/protocol-test6/final_leaf_url.json`
- Saved replies in `/tmp`: `/tmp/roasted_beets-researcher.md`,
  `/tmp/roasted_beets-researcher-cut.md`, `/tmp/roasted_beets-reviewer-round1.md`,
  `/tmp/roasted_beets-reviewer-round2.md`
- Production cut and leaf hashes unchanged; role instruction file hashes unchanged.
- No commit or push.
