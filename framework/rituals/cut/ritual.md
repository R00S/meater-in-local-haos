# Cut ritual

Framework version: v0.1.11 from R00S/buffy-partnership.

Home: `meater-in-local-haos`.

The KCE cycle for improving cut files and their cut-method leaves with sourced research. Every rule below names the KCE line it comes from. The detailed research protocol stays in `custom_components/kitchen_cooking_engine/www/recipes/`; this file writes the cycle as a ritual.

## Roles used

- Orchestrator (Buffy, the KCE Top agent) - general role file `framework/roles/orchestrator.md` in the partnership copy, and role addition `framework/rituals/cut/roles/orchestrator.md`. Runs the cut cycle and keeps the instruction files unchanged unless the user approves a change (`AGENTS.md:7`; `RESEARCH_PROTOCOL_V2.md:17-22`; `RESEARCH_ROLES/TOP_AGENT.md:7-22`).
- Planner — general role file `framework/roles/planner.md` in the partnership copy, and role addition `framework/rituals/cut/roles/planner.md`. Fixed instruction file `RESEARCH_ROLES/PLANNER.md` (`AGENTS.md:7`; `android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:10`).
- Researcher — general role file `framework/roles/researcher.md` in the partnership copy, and role addition `framework/rituals/cut/roles/researcher.md`. Fixed instruction file `RESEARCH_ROLES/RESEARCHER.md` (`AGENTS.md:7`; `android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:10`).
- Reviewer — general role file `framework/roles/reviewer.md` in the partnership copy, and role addition `framework/rituals/cut/roles/reviewer.md`. Fixed instruction file `RESEARCH_ROLES/REVIEWER.md` (`AGENTS.md:7`; `android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:10`).

Paths are from `custom_components/kitchen_cooking_engine/www/recipes/` unless named otherwise. Line citations to `IMPROVE_CUT_FILES.md` name its full copy at `android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md`; the copy under `www/recipes/` is a link stub. Start a fresh subagent for every role and every round (`RESEARCH_ROLES/TOP_AGENT.md:78`). Do not combine two roles in one subagent (`RESEARCH_PROTOCOL_V2.md:181`). Use one fresh Reviewer per cut file (`RESEARCH_ROLES/TOP_AGENT.md:113-116`; `RESEARCH_PROTOCOL_V2.md:31`). The cut records state one agent per cut, each owning only that cut file (`docs/22f5f8cd174ece44c9d712fd-0.11.0.x.md:50`) and one agent per leaf (`docs/4ad4d8bb716f8075aba3722e-0.11.1.x.md:6088`).

## Purpose

Improve the cut files that have waited longest since their last update, with real fetched sources. Improve the child cut-method leaves and register confirmed methods. Do not chase a score or make a cut look finished (`android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:4`; `CUT_FILE_RESEARCH_TOR.md:61`; `AGENTS.md:5`).

## Interface diagram

```mermaid
flowchart LR
  T["Orchestrator (Buffy, the KCE Top agent)"]
  P["Planner"]
  RS["Researcher"]
  V["Reviewer"]
  G["repo"]
  T --- PL(("temporary plan `/tmp/&lt;slug&gt;-plan.md`<br/>Planner analyzes only; writes plan with cut_file and path match; no research or repo edits")) -.- S1(["temporary plan `/tmp/&lt;slug&gt;-plan.md`"]) --- P
  T --- RSV(("cut file and cut-method leaf files<br/>Follows plan task by task; real fetched sources; full records; no self-review")) -.- S2(["cut file and cut-method leaf files"]) --- RS
  T --- RV(("reviewer feedback (correction list)<br/>Every new or changed source opened; sign-off or withheld with numbered items; never edits")) -.- S3(["reviewer feedback (correction list)"]) --- V
  T --- CM(("commit<br/>Branch timeline file current; Swedish profile check passes; plan and worksheet stay in `/tmp`; finished cut and leaves committed")) -.- S4(["commit"]) --- G
```

The ball and socket side is strict; inside each role the work follows the pull.

## Interfaces

| Edge | Rule inputs | Artifact in | Artifact out | Contract |
|---|---|---|---|---|
| Orchestrator (Buffy) to Planner | role file, ritual file, role addition file, `RESEARCH_PROTOCOL_V2.md` | cut file path, cut file and leaf files | temporary plan `/tmp/<slug>-plan.md` | Planner analyzes only; writes plan with `cut_file` and matching exact path; no research or repo edits |
| Orchestrator (Buffy) to Researcher | role file, ritual file, role addition file, plan | temporary plan, cut file and leaf files | cut file and cut-method leaf files | Follows plan task by task; real fetched sources; full records; no self-review |
| Orchestrator (Buffy) to Reviewer | role file, ritual file, role addition file, plan | cut file and leaf files, temporary plan | reviewer feedback (correction list) | Every new or changed source opened; sign-off or withheld with numbered items; never edits |
| Orchestrator (Buffy) to repo | none | record update, branch timeline file | commit | Branch timeline file current; Swedish profile check passes; plan and worksheet stay in `/tmp`; finished cut and leaves committed |

## Artifacts

- Branch timeline file `docs/<branch-name>-<A.B.C.x>.md` with the `## Session start` gate, session summaries and data-delta tables (`CUT_FILE_RESEARCH_TOR.md:6-8`; `.github/copilot-instructions.md:39-54`; `RESEARCH_PROTOCOL_V2.md:103-110`).
- Temporary plan `/tmp/<slug>-plan.md` and worksheet. They stay in `/tmp` and never go into the repo or timeline (`RESEARCH_PROTOCOL_V2.md:41-42, 100-105`; `RESEARCH_ROLES/TOP_AGENT.md:154`).
- Cut files and cut-method leaf files under `custom_components/kitchen_cooking_engine/www/recipes/` (`android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:12`; `CUT_FILE_RESEARCH_TOR.md:61`; `AGENTS.md:50-54`).
- Reviewer feedback to the Top agent, and the correction list appended verbatim under `## Reviewer corrections` in the plan (`RESEARCH_ROLES/TOP_AGENT.md:127-139`; `RESEARCH_ROLES/REVIEWER.md:17-20`).
- Commit of each finished cut and its leaves (`android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:16`; `AGENTS.md:5`; `RESEARCH_ROLES/TOP_AGENT.md:152-154`).

## Order

### 1. Session start and daily checkpoint

- Open `CUT_FILE_RESEARCH_TOR.md` and complete its `SESSION START — MANDATORY GATE`: write all four outputs to the branch timeline file before you touch any cut file. The four outputs are the culinary group definitions verbatim, the analysis gate rule verbatim, the source integrity rule verbatim, and your own understanding of the task (`CUT_FILE_RESEARCH_TOR.md:6-8`; `android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:8`).
- Read the branch timeline first. Create it if it does not exist. Update it after each discovery, failed attempt or implemented fix; this prevents debug loops and lost discoveries (`.github/copilot-instructions.md:51-54`; `.github/copilot-instructions.md:39-54`).
- Before committing anything that touches a cut file, run `python3 scripts/check_swedish_profiles.py` (optionally with a category) and get 0 errors. Do not weaken the checker (`AGENTS.md:44-46`). The `## Styckesprofil` text rules are in `AGENTS.md:28-43`.
- Never commit the generated panel `www/kitchen-cooking-panel.js`. Do not add cooking data to `catalog_metadata.json` or `generate_frontend_data.py` (`AGENTS.md:48-58`; `.github/copilot-instructions.md:19-27`).

### 2. Choose cuts

- No score or improvement-potential number. Choose the cut files that waited longest since their last update. Run `python3 scripts/oldest_cuts.py` to list them, oldest first (`android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:4, 10`; `CUT_FILE_RESEARCH_TOR.md:61`; `AGENTS.md:5`; `RESEARCH_PROTOCOL_V2.md:37-40`).
- Take the number of cut files the user asked for; with no number, take 2 (`android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:10`; `CUT_FILE_RESEARCH_TOR.md:61`; `RESEARCH_ROLES/TOP_AGENT.md:118-119`).

### 3. Planner

- Start a fresh Planner with the full exact cut file path (`android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:10`; `RESEARCH_ROLES/TOP_AGENT.md:120-123`). The path must be the whole path from the repo root, never a slug or short path (`RESEARCH_ROLES/TOP_AGENT.md:107-109`).
- The Planner only analyzes the cut and leaves and writes `/tmp/<slug>-plan.md`. It does no research and edits no repo file (`AGENTS.md:7`; `android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:10`; `RESEARCH_ROLES/PLANNER.md:1-14`; `RESEARCH_PROTOCOL_V2.md:24-25, 100-101`).
- Reject the plan and start a fresh Planner when it lacks `cut_file:` or the path does not match (`RESEARCH_ROLES/TOP_AGENT.md:121-123`).

### 4. Researcher

- Start a fresh Researcher with the plan path. The Researcher follows the plan task by task, does the research, and writes the cut and leaf files. It does not review its own work (`AGENTS.md:7`; `android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:10`; `RESEARCH_PROTOCOL_V2.md:26, 181`; `RESEARCH_ROLES/RESEARCHER.md:1-10, 29-57`).
- Follow the research rules exactly: `CUT_FILE_RESEARCH_TOR.md`, `RECIPE_COLLECTION_TOR.md`, `RECIPE_ANALYSIS_TOR.md`, `SOURCE_SURVEY.md` and the traps in `HOW_I_INFLATE_CUT_FILES_AND_WHY.md` (`android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:12`; `CUT_FILE_RESEARCH_TOR.md:61`).
- Improve every owed cut-method leaf. Four leaves is rock bottom, not a target. Register every confirmed method and write its leaf in the same pass. Update the cut's `methods:` list (`CUT_FILE_RESEARCH_TOR.md:61`; `android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:10, 12`).
- For every new record collect URL, fetch date, author or publication, tradition, group A–D, cut name, method, temperature or doneness cue, source strength, ingredients with quantities, and numbered steps. A temperature chart, regulator safety page, link-out stub or page without quantities and numbered steps is not a recipe record (`RESEARCH_ROLES/RESEARCHER.md:46-53`; `RESEARCH_PROTOCOL_V2.md:112-135`).
- Research in the language the cuisine is written in. Log negative searches with language, terms and what was not found (`RESEARCH_ROLES/RESEARCHER.md:44-45`; `RESEARCH_PROTOCOL_V2.md:36-40`).
- Stop when three new searches in the target language return no new relevant source, or when the session ends. Do not stop at four; four is a floor (`RESEARCH_PROTOCOL_V2.md:153-157`).
- Use the exact culinary groups A–D and record the doubt when a tradition is unclear. Do not guess a group (`RESEARCH_PROTOCOL_V2.md:58-83`).
- Trust earlier agents. An unreachable old URL is a verification limit, not a defect. A fetched page that contradicts an earlier record goes to the Top agent and the Reviewer (`RESEARCH_PROTOCOL_V2.md:44-56`; `RESEARCH_ROLES/RESEARCHER.md:29-38`; `RESEARCH_ROLES/PLANNER.md:59-65`).
- Write `culinary_groups` in every edited cut and leaf, and keep `cooking_methods_researched` at 0 until the method sweep is complete (`RESEARCH_PROTOCOL_V2.md:80-83`; `RESEARCH_ROLES/RESEARCHER.md:59-90`).
- Use normal mode when subagents can read and write repo files. If they cannot, use relay mode: the Top agent passes the same role file and argument path, attaches exact file contents, saves the plan unchanged, applies the Researcher's edits verbatim, and records relay mode in the timeline (`RESEARCH_PROTOCOL_V2.md:85-96`; `RESEARCH_ROLES/TOP_AGENT.md:23-44`).

### 5. Reviewer and review rounds

- Start a fresh Reviewer with the cut path and plan path. The Reviewer checks the final files against the plan, project rules and sources. It never edits files and sends feedback only to the Top agent (`AGENTS.md:7`; `android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:10`; `RESEARCH_ROLES/TOP_AGENT.md:127-128`; `RESEARCH_ROLES/REVIEWER.md:1-20`).
- The Reviewer opens every new or changed source URL and verifies the claim. If a new record cannot be verified, it withholds sign-off (`RESEARCH_ROLES/REVIEWER.md:25-26`).
- Before sign-off the Reviewer checks plan coverage, trust rule, new records, source strength, method boundary, culinary groups, consensus and temperatures, files and counts, forbidden content, negative searches and uncertainty (`RESEARCH_ROLES/REVIEWER.md:28-51`).
- The Reviewer ends with `END OF REVIEW — <n> items — SIGN-OFF` or `— WITHHELD` and a numbered correction list (`RESEARCH_ROLES/REVIEWER.md:53-59`; `RESEARCH_PROTOCOL_V2.md:145-146`).
- When the Reviewer withholds sign-off, the Top agent classifies each item: a small mechanical fix (count, status row, warning marker, typo, summary wording that follows from verified records, or a matching `culinary_groups` list) may be fixed by the Top agent; a research or evidence change goes to a fresh Researcher. Append the correction list verbatim under `## Reviewer corrections` in the plan, apply the fixes, and start a fresh Reviewer again (`RESEARCH_ROLES/TOP_AGENT.md:128-142`).
- Repeat until the Reviewer signs off, or until the user stops the stint (`RESEARCH_ROLES/TOP_AGENT.md:140-142`). The cut records also show a user-set limit of three rounds in earlier stints (`docs/4ad4d8bb716f8075aba3722e-0.11.1.x.md:5342`, `docs/4ad4d8bb716f8075aba3722e-0.11.1.x.md:5396`).

### 6. Output limits and no data loss

- Never use a partial reply. Every role reply must end with its required marker: Planner `END OF PLAN — <n> tasks`; Researcher `END OF FILE — <path>`; Reviewer `END OF REVIEW — <n> items — SIGN-OFF|WITHHELD` (`RESEARCH_PROTOCOL_V2.md:137-151`; `RESEARCH_ROLES/TOP_AGENT.md:46-54`).
- Save every complete reply immediately to `/tmp/<slug>-<role>.md`. Discard a reply with a missing marker. Retry with smaller work; never mark a cut done while a required reply is missing or truncated (`RESEARCH_ROLES/TOP_AGENT.md:56-74`).

### 7. Recount and close

- After sign-off the Top agent recounts full recipe records per leaf and cut, culinary-group placements, URLs and fetch dates, leaf source counts and `culinary_groups` fields. Update the cut summary and the timeline data-delta table. If a count disagrees with the prose, fix the prose and run a fresh Reviewer on that change (`RESEARCH_ROLES/TOP_AGENT.md:143-151`).
- Write the short timeline summary. Delete the temporary plan after sign-off and recount. Commit each finished cut and its leaves so its last-update date moves forward. Do not put the plan, worksheet or research table in the repo or timeline (`RESEARCH_ROLES/TOP_AGENT.md:152-154`; `android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:14-16`; `AGENTS.md:5`; `RESEARCH_PROTOCOL_V2.md:41-42, 103-110`).
- Do not edit any role instruction file or `RESEARCH_PROTOCOL_V2.md` without asking the user first (`RESEARCH_PROTOCOL_V2.md:19-22`; `RESEARCH_ROLES/TOP_AGENT.md:7-22`; `AGENTS.md:7`).

### 8. After the requested cuts: chores and release

- Do `CHORES.md` only after the requested cuts are complete, not before (`android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:18`; `CUT_FILE_RESEARCH_TOR.md:77`).
- Chores: bump the third part of the version (`a.b.c`, for example `0.11.2` to `0.11.3`). Update the branch timeline file. Update the user guide and any GUI help anchors in `panel-class-template.js` whose headings changed (`CHORES.md:11-15`).
- Version format is three parts `a.b.c`. Every release updates all four version locations: `manifest.json` version, `__init__.py` `__version__`, `__init__.py` Last Change line, `const.py` Last Change line. All three version strings must match. `PANEL_VERSION` is the generated panel hash (`.github/copilot-instructions.md:143-175`).
- Run `python3 generate_frontend_data.py` after editing `panel-class-template.js` or `www/recipes/*.md`, and commit the source files only (`.github/copilot-instructions.md:22-27, 61-69`).
- Release: use the manual `create-test-release` workflow with a pushed branch and a release type `test`, `beta`, `rc` or `stable`. `stable` uses the manifest version and marks the release latest; other types are prereleases unless `make_latest` is true. The workflow regenerates the panel, writes the release version into `manifest.json`, builds the integration zip, writes the release notes and creates the GitHub Release (`.github/workflows/README.md:16-53, 183-237`; `.github/workflows/create-test-release.yml:7-25, 56-111, 121-136, 216-228`).
- Verify the published release on the owner's Home Assistant: reload the Marketplace config entry, refresh `update.kitchen_cooking_engine_update`, call `update/install`, restart Home Assistant, poll `/api/config` for `RUNNING`, and check `manifest/get` version, the panel asset and one `start_cook` → `stop_cook` cycle, and zero `kitchen_cooking_engine` entries in `system_log/list` (`AGENTS.md:9-26`; `.github/copilot-instructions.md:179-208`).
- Tests: the `Tests` workflow runs on push and pull request to `main` and by hand. It installs `pytest` and `pyyaml`, regenerates the panel, checks Node.js and runs `python -m pytest tests -q` (`.github/workflows/tests.yml:1-47`).
- Validation workflows: HACS validation runs on push, pull request, manual and daily schedule; hassfest runs on push/PR to `main`, manual and nightly (`.github/workflows/hacs-validation.yml:1-12`; `.github/workflows/hassfest.yml:1-14`; `.github/workflows/README.md:13, 395`).
- Test releases are for bug fix verification and are deleted after the fix is merged and verified or after the test is complete (`.github/workflows/README.md:410-444`). The cleanup workflow runs in dry-run mode first, then for real (`scripts/README.md:45-57`; `.github/workflows/cleanup-prereleases.yml:1-25`).

## Flow

Orchestrator (Buffy) -> cut file path -> Planner -> temporary plan -> Researcher -> cut file and cut-method leaf files -> Reviewer -> reviewer feedback -> Orchestrator (Buffy) -> record update -> commit. A withheld review goes back to a fresh Researcher or to the Top agent for a small mechanical fix, then to a fresh Reviewer.

## Daily checkpoint

What the KCE repo records as recurring checks:

- Each session starts with the mandatory `## Session start` gate in the branch timeline before any cut file is touched (`CUT_FILE_RESEARCH_TOR.md:6-8`; `android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:8`).
- Each finished cut and its leaves are committed before the next cut starts (`android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:16`; `AGENTS.md:5`).
- After the requested cuts, run `CHORES.md` with the version bump, branch history, user guide and help-anchor check (`android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:18`; `CHORES.md:11-15`).
- The daily CI checks are HACS validation by schedule and hassfest nightly (`.github/workflows/hacs-validation.yml:4-7`; `.github/workflows/hassfest.yml:8-10`; `.github/workflows/README.md:13, 395`).
- Release and live verification follow steps 8 above (`AGENTS.md:9-26`; `.github/workflows/README.md:16-53`).

- Roos decision (2026-12-29): The daily checkpoint is a short daily check of the nightly hassfest and HACS results and new issues in the GitHub issue tracker. Record the result in the branch timeline or a daily note in the repo. Start a bug-fix stint without asking when an issue looks doable; ask Roos first for a new feature bigger than very small.

## Gates

- No cut file is touched before the `## Session start` gate is written (`CUT_FILE_RESEARCH_TOR.md:6-8`).
- The cut file is the only source of truth; no score or potential number (`RESEARCH_PROTOCOL_V2.md:33-40`).
- One fresh subagent per role and round; one fresh Reviewer per cut (`RESEARCH_ROLES/TOP_AGENT.md:78, 113-116`).
- Do not put the plan, worksheet or research table in the repo or timeline (`RESEARCH_PROTOCOL_V2.md:41-42, 100-105`).
- Every edited cut and leaf carries `culinary_groups` that matches its records (`RESEARCH_PROTOCOL_V2.md:80-83`).
- Reviewer sign-off is required before recount and close (`RESEARCH_ROLES/TOP_AGENT.md:143-154`; `RESEARCH_PROTOCOL_V2.md:159-177`).
- The Swedish profile gate must pass with 0 errors before a cut-file commit (`AGENTS.md:44-46`).
- Role instruction files and `RESEARCH_PROTOCOL_V2.md` stay unchanged unless the user approves a change (`RESEARCH_PROTOCOL_V2.md:19-22`; `AGENTS.md:7`).

## Resources

- The repo.
- The branch timeline file, `docs/<branch-name>-<A.B.C.x>.md`.
- The KCE research protocol files under `custom_components/kitchen_cooking_engine/www/recipes/`.
- The cut files, leaf files, plan and reviewer feedback.
- The role files and the local role additions for this flow.
- The full shared resource list is in `framework/roles/orchestrator.md`.

## Folder layout

```text
framework/rituals/cut/
  ritual.md
  roles/
    orchestrator.md
    planner.md
    researcher.md
    reviewer.md
```

One role addition file per role the ritual uses. General role files live in `R00S/buffy-partnership` under `framework/roles/`.
