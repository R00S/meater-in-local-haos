# Bug-fix ritual

Framework version: v0.1.0.155 from R00S/buffy-partnership.

Home: `meater-in-local-haos`.

The KCE bug-fix flow, built only from what the KCE repo records. Where the repo records no rule, the gap is written as `Open: <question>` instead of an invented step.

## Roles used

No KCE role file records a bug-fix role. No KCE file records a Debugger role or a debug step, and no KCE file assigns bug fixing to a named agent.

Open: Does KCE use a Debugger role, and when does a bug go to it? The Open item under Debugger use is the same item.

Recommendation for Roos: Use the branch timeline as the debug step: record each discovery and failed attempt there, and hand the bug to a fresh agent when the cause is still unclear. Add a Debugger role only if that step fails.

Role additions: none. The ritual uses no KCE role, so it has no role addition files.

## Purpose

Turn a reported bug into a source fix, a matching version bump, and a verified release, with the branch timeline as the record.

## Interface diagram

```mermaid
flowchart LR
  R["Reporter"]
  D["Bug-fix agent (role Open)"]
  G["repo"]
  H["Owner's Home Assistant"]
  R --- BR(("bug report<br/>Issue number and version; workflow run URL or console output, steps, expected vs actual")) -.- S1(["bug report"]) --- D
  D --- TL(("branch timeline file<br/>Goal, root cause, fix plan, session log, generator run and version bump recorded")) -.- S2(["branch timeline file"]) --- G
  D --- FX(("source fix, version bump<br/>Edit source of truth only; generator run; Swedish profile check 0 errors; version strings match")) -.- S3(["source fix, version bump"]) --- G
  G --- RL(("release, live verification result<br/>Tests workflow result and live check reported honestly; if a step cannot be done, say so and stop")) -.- S4(["release, live verification result"]) --- H
```

The ball and socket side is strict; inside each role the work follows the pull.

## Interfaces

| Edge | Rule inputs | Artifact in | Artifact out | Contract |
|---|---|---|---|---|
| Reporter to bug-fix agent (role Open) | GitHub issue guidance, testing guide | bug report | bug report | Issue number and version; workflow run URL or console output, screenshot, steps, expected vs actual |
| Bug-fix agent to repo | source files, `CHORES.md` | bug report | branch timeline file, source fix, version bump | Timeline records goal, root cause, fix plan, session log, generator run and version bump; edit source of truth only; generator run; Swedish profile check 0 errors; version strings match |
| repo to Owner's Home Assistant | release workflow, `AGENTS.md` | source fix, version bump | release, live verification result | Tests workflow result and live check reported honestly; if a step cannot be done, say so and stop |

## Order

### 1. Branch timeline first

- Every branch has a timeline file `docs/<branch-name-without-prefix>-<A.B.C.x>.md` (`.github/copilot-instructions.md:39-43`).
- Read it FIRST before reading any other file or writing code. If it does not exist, CREATE it before doing anything else. After each discovery, failed attempt or implemented fix, UPDATE it. This prevents debug loops and lost discoveries (`.github/copilot-instructions.md:50-54`).
- Bug-fix branch timelines record the goal or problem, root cause, fix plan or checklist, session log, generator run and version bump (`docs/fix-issue-85-0.7.0.x.md:3-69`; `docs/fix-hover-long-press-notes-0.8.2.x.md:3-32`; `docs/fix-meater-cook-error-0.8.2.x.md:3-27`; `docs/fix-meater-plus-discovery-0.10.0.x.md:3-22`).

### 2. Bug report

- KCE asks users to report bugs as GitHub issues at `https://github.com/R00S/meater-in-local-haos/issues` (`docs/USER_GUIDE.md:1999-2000`). Users are told to check the browser console and report errors as a GitHub issue (`docs/USER_GUIDE.md:1816`).
- The workflow README asks a new issue to include the workflow run URL, error messages from logs, steps to reproduce, and expected vs actual behaviour (`.github/workflows/README.md:457-466`).
- The testing guide asks for the browser console output, a screenshot, the appliance clicked, the panel version and a hard refresh (`docs/PHASE_1_TESTING_GUIDE.md:278-286`).
- Bug fixes are recorded against issue numbers in branch timelines, for example issues #83, #84 and #85 (`docs/old-branch-timelines/remove-placeholder-meatloaf-recipe-0.6.2.x.md:3-4`; `docs/fix-issue-85-0.7.0.x.md:1-5`).

Open: What must a bug report contain before work starts, and who decides whether it is accepted?

Recommendation for Roos: Treat the issue checklist above as the entry gate: version, steps, expected vs actual, and console output or workflow run URL. Let the owner (Roos) accept the issue.

Open: How are bug reports triaged or prioritised? No KCE file records a triage or priority rule.

Recommendation for Roos: Work issues in the order filed unless Roos marks one urgent, and record the chosen issue number in the branch timeline.

### 3. Find the cause

- KCE records root cause analysis from the actual source code, with the files read named in the branch timeline (`docs/fix-issue-85-0.7.0.x.md:7-10`; `docs/fix-meater-cook-error-0.8.2.x.md:10-14`; `docs/fix-meater-plus-discovery-0.10.0.x.md:8-22`).
- Always read the source first. Open the actual source file where a method or property is defined, find the real name by reading the code, and copy the exact name. Do not generate names from patterns or assume a method exists (`.github/copilot-instructions.md:279-295`).
- Data mappings must be verifiable. Do not map cuts to another species or "close enough" cut; a missing recipe card is honest, a wrong one is deceptive (`.github/copilot-instructions.md:299-341`).
- Never guess or reinvent. Always read all documentation in the repo before deciding. Never guess or deduct when the information is available in the repo or other documentation (`.github/agents/my-agent.agent.md:15-18`).
- Be honest about what is not known. Do not write a partial fix and present it as complete, add placeholder code, move on while the current task is broken, or leave syntax errors (`.github/copilot-instructions.md:236-275`).
- Record each discovery, failed attempt and implemented fix in the branch timeline (`.github/copilot-instructions.md:53`).

Open: What evidence must a root-cause record contain, and when is a bug's cause considered found? KCE records the branch timeline root-cause sections and the source-reading rules above, but no separate evidence bar.

Recommendation for Roos: Require the branch timeline to name the source file, the faulty line and the reproduction, and treat the cause as found when that source explains the reported symptom.

### 4. Fix the source of truth

- Edit the correct source file: UI code in `www/panel-class-template.js`; cut names, methods, temperatures, doneness and recipes in `www/recipes/**/*.md`; sensor and service code in `sensor.py` and `services.yaml`; config options in `config_flow.py` (`.github/copilot-instructions.md:71-81`).
- Never edit `www/kitchen-cooking-panel.js` directly; it is a generated build artifact and is git-ignored (`.github/copilot-instructions.md:19-20`; `AGENTS.md:48-54`; `README.md:901`).
- Do not duplicate cooking data in the JS template or anywhere else. `www/recipes/**/*.md` and the cuisine files are the only places cooking data may exist (`.github/copilot-instructions.md:83-88, 122-136`; `AGENTS.md:50-58`).
- After editing `panel-class-template.js` or `www/recipes/*.md`, run `python3 generate_frontend_data.py` from `custom_components/kitchen_cooking_engine/` and commit the source files only (`.github/copilot-instructions.md:22-25, 61-69`; `AGENTS.md:50-54`).
- Before committing anything that touches a cut file, run `python3 scripts/check_swedish_profiles.py` (optionally with a category) and get 0 errors. Do not weaken the checker (`AGENTS.md:44-46`).
- Common mistakes to avoid: editing the generated panel, putting cooking data in the template, forgetting the generator, committing the generated panel, adding a second copy of cooking data, using deprecated HA APIs, and fabricating method names or data mappings (`.github/copilot-instructions.md:221-233`).

### 5. Tests and verification

- The repo has automated tests under `tests/`. The `Tests` workflow runs on push and pull request to `main` and by hand; it installs `pytest` and `pyyaml`, regenerates the panel, checks Node.js and runs `python -m pytest tests -q` (`.github/workflows/tests.yml:1-47`).
- The older line that says "No automated tests exist - all testing is manual on real HAOS" (`.github/copilot-instructions.md:210-217`) predates the tests workflow.
- Verify a published release on the owner's Home Assistant: reload the Marketplace config entry, refresh `update.kitchen_cooking_engine_update`, call `update/install`, restart Home Assistant, poll `/api/config` until `state` is `RUNNING` (`AGENTS.md:18-21`; `.github/copilot-instructions.md:199-203`). Then check `manifest/get` version, the panel asset `/kitchen_cooking_engine_panel/kitchen-cooking-panel.js`, one `start_cook` → `stop_cook` cycle on the session sensor, and `system_log/list` filtered for `kitchen_cooking_engine` — expect zero entries (`AGENTS.md:22-26`; `.github/copilot-instructions.md:204-208`).
- HACS validation runs on push, pull request, manual and daily schedule; hassfest runs on push/PR to `main`, manual and nightly (`.github/workflows/hacs-validation.yml:1-12`; `.github/workflows/hassfest.yml:1-14`).

Open: Must a bug fix add a new test or regression test? No KCE file records that rule.

Recommendation for Roos: Add one regression test under `tests/` for each bug fix, or state in the branch timeline why a test is not practical.

Open: Which device, probe or Home Assistant setup must a bug fix be tested on before release? KCE records the owner's HAOS verification steps and manual user testing via HACS, but no per-bug test-target rule.

Recommendation for Roos: Test every integration bug on the owner's HAOS instance, and name in the branch timeline the probe and the device from the bug report.

### 6. Version bump and branch record

- Version format is `v0.1.X.YY` (`.github/copilot-instructions.md:143-149`). The fourth digit is the agent's and the third is the owner's: increment the fourth digit for every change, never touch the third digit or reset the fourth to 0 unless the owner approves (`CHORES.md:11-13`).
- Every release updates all four version locations: `manifest.json` version, `__init__.py` `__version__`, `__init__.py` Last Change line, and `const.py` Last Change line. All three version strings must match. `PANEL_VERSION` is a hash of the generated panel, written by the generator (`.github/copilot-instructions.md:151-175`).
- Update the branch history file with missing information about the branch, and update the user guide and any GUI help anchors in `panel-class-template.js` whose headings changed (`CHORES.md:14-15`).
- Bug-fix branches record the version bump and generator run in the timeline (`docs/fix-issue-85-0.7.0.x.md:60-69`; `docs/fix-hover-long-press-notes-0.8.2.x.md:17-32`; `docs/fix-meater-cook-error-0.8.2.x.md:15-21`).

### 7. Release and verify

- `main` is for stable releases; feature branches are for new development; CI/CD pipelines automate testing and deployment (`.github/skills/kitchen-cooking-engine-dev/SKILL.md:27-32`; `.github/copilot-instructions.md:378-380`).
- Use the manual `create-test-release` workflow from a pushed branch. Choose release type `test`, `beta`, `rc` or `stable`. `stable` uses the manifest version and marks the release latest; test, beta and rc are prereleases unless `make_latest` is true. The workflow regenerates the panel, writes the release version into `manifest.json`, builds the zip, writes release notes and creates the GitHub Release (`.github/workflows/README.md:16-53, 183-237`; `.github/workflows/create-test-release.yml:7-25, 56-111, 121-136, 216-228`).
- The workflow must be on `main` to appear in the Actions UI (`.github/workflows/README.md:209`).
- Test releases are used for bug fix verification (`.github/workflows/README.md:410-416`). Test releases should be deleted after the bug is fixed and verified or the test is complete; the cleanup workflow runs in dry-run mode first, then for real (`.github/workflows/README.md:432-444`; `scripts/README.md:45-57`; `.github/workflows/cleanup-prereleases.yml:1-25`).
- Install and verify the release on the owner's Home Assistant as in step 5 (`AGENTS.md:18-26`; `.github/copilot-instructions.md:199-208`).
- The release workflow runs `generate_frontend_data.py` automatically, so the panel is built for the release zip even when the developer did not run the generator locally (`README.md:934`; `.github/workflows/create-test-release.yml:121-125`).

## Flow

Reporter -> bug report -> bug-fix agent (role Open) -> branch timeline file, source fix, version bump -> repo -> release, live verification result -> Owner's Home Assistant.

## Debugger use

Same item as the Open item in Roles used (line 13). No KCE file records a Debugger role, a Debugger handoff or a rule for when to call one.

The closest recorded practice is the branch-timeline rule that prevents debug loops (`.github/copilot-instructions.md:50-54`) and the root-cause record in the branch timeline (`docs/fix-issue-85-0.7.0.x.md:7-10`).

## Gates

- The branch timeline exists and is read before any code is changed (`.github/copilot-instructions.md:50-54`).
- The fix edits only the source of truth and never the generated panel (`.github/copilot-instructions.md:19-25, 71-81`; `AGENTS.md:48-58`).
- `python3 generate_frontend_data.py` succeeds before a generator-related task is called complete (`.github/copilot-instructions.md:22-25, 270-275`).
- Cut-file changes pass `python3 scripts/check_swedish_profiles.py` with 0 errors (`AGENTS.md:44-46`).
- Version strings match in all required locations (`.github/copilot-instructions.md:151-175`).
- The branch timeline records each discovery, failed attempt and implemented fix (`.github/copilot-instructions.md:53`).
- Tests workflow result and live verification result are reported honestly; if a step cannot be done, say so and stop (`.github/copilot-instructions.md:270-275`; `.github/workflows/tests.yml:1-47`; `AGENTS.md:18-26`).

## Folder layout

```text
framework/rituals/bugfix/
  ritual.md
  roles/
    (none: KCE records no bug-fix role; see Open in Roles used)
```

One role addition file per role the ritual uses. General role files live in `R00S/buffy-partnership` under `framework/roles/`.
