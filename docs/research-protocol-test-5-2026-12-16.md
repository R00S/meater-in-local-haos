# Research protocol test 5 — role-file routing test

Date: 2026-12-16. Scope: one cut, `short_ribs`, on a test copy under
`runs/protocol-test5/beef/braising/`; the real recipe files were not changed. Role instruction files
were used unchanged. The available subagent tool is web-only (`researcher-web`): it cannot read local
repo paths or edit files. The Top agent therefore passed public copies of the fixed role files and
files and transcribed the returned edits into the test copy. This is a harness limit, not a protocol
change.

## Stint flow

1. **Planner.** First attempt with local repo paths failed: the web-only Planner could not open the
   files and did web research instead of reporting blocked. The Top agent rejected it. The readable
   retry read the role file and test cut bundle and returned a plan with no URLs, no sources, no
   recipes and no temperatures from research. It explicitly stated that no source was opened and no
   record was called wrong. The Top agent corrected the missing directory path and sent a focused
   plan to the Researcher.
2. **Researcher.** Read the plan and test files, searched sources, returned two new `oven_broil`
   records (Povar.ru Group D, Manila Spoon numeric 63 °C) and research notes. The Top agent
   transcribed the records into the test copy because the subagent cannot edit files.
3. **Reviewer.** Returned **WITHHELD** to the Top agent with 13 correction items and marked the
   mechanical/research split. It did not edit files and did not send feedback to the Researcher.
4. **Top routing.** The Top agent fixed small mechanical items itself: slow_cooker four→five
   counts; cut `oven_broil` status row and Open gaps item; stale `oven_broil` profile counts;
   pressure_cooker "priority 0" wording; stale cut-note citation; oven_roast consensus count; smoker
   marker wording/date. It appended the Reviewer correction list to `/tmp/short_ribs-plan.md` with a
   routing record and started a fresh Researcher for items 2, 6, 7, 12 and 13.
5. **Fresh Researcher.** Returned research for the correction list: a second numeric `oven_broil`
   source (Ask Chef Dennis, 63 °C), a numeric slow_cooker record (Foodal, 200–205 °F), the
   slow_cooker search log, the smoker Group A negative searches, the Manila Spoon group rule
   discussion (Filipino author/Korean dish vs US publication), Princess Tafadzwa framing, Povar.ru
   steps 1–2 and the stale `quality_assessed` date. The Top agent did not apply these yet and did not
   run a final Reviewer, so the test stopped at the routing check.

## Checks requested

| Check | Result |
|---|---|
| Planner does no research | **Pass on readable retry.** Planner used only the pasted existing files, did no web fetch, and wrote no source/recipe/temperature details from research. First failed attempt showed a role violation when files are unreadable: it searched the web instead of reporting blocked. |
| Reviewer sends feedback only to Top | **Pass.** Reviewer returned a WITHHELD report to the Top agent, with no file edits and no message to a Researcher. It marked items as mechanical or research. |
| Top routes small vs research fixes | **Pass.** Top fixed count/status/profile/wording items itself and sent search-log, group, source-detail, recipe-step and date/lead items to a fresh Researcher. Top also reclassified Reviewer item 12 (recipe details) from Reviewer's "mechanical" label to a research-detail fix, because recipe content needs source verification. |

## Findings and suggested instruction changes

- Add to `PLANNER.md` a hard stop: if the instruction or cut file cannot be opened, report
  **blocked** immediately and do not search the web. The first Planner attempt broke this rule.
- The culinary-group rule needs an explicit basis: tradition of the dish/author vs country of
  publication. Manila Spoon (Filipino-American author, Korean dish, US publication) exposed the
  ambiguity.
- The Reviewer's "small mechanical" label is advice; the Top agent must still check whether the fix
  changes a source claim or recipe detail. The Top agent correctly sent item 12 to a Researcher.
- Harness limitation: web-only agents cannot write `/tmp` or edit files, so Top had to transcribe
  their output. A real run needs file-capable role agents.

## Files

- Test copy: `runs/protocol-test5/beef/braising/`
- Saved public file URLs: `runs/protocol-test5/files_urls.json`, `files_urls2.json`,
  `plan_url.txt`, `plan_url2.txt`.
- No changes were made to the production cut files or to any role instruction file during this test.
