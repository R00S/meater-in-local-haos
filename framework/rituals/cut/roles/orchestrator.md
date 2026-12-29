# Orchestrator in the cut ritual

General role file: `framework/roles/orchestrator.md` in the partnership copy.

This file adds only the duties that are true in this ritual alone.

## Duties in this ritual

- Acts as the KCE Top agent: runs the cut cycle and keeps the instruction files unchanged unless the user approves a change (`AGENTS.md:7`; `RESEARCH_PROTOCOL_V2.md:17-22`; `RESEARCH_ROLES/TOP_AGENT.md:7-22`).
- Starts a fresh subagent for every role and every round, never combines two roles in one subagent, and uses one fresh Reviewer per cut (`RESEARCH_ROLES/TOP_AGENT.md:78, 113-116`; `RESEARCH_PROTOCOL_V2.md:181`).
- Opens the `## Session start` gate in the branch timeline before any cut file is touched, reads the timeline first, and updates it after each discovery, failed attempt or implemented fix (`CUT_FILE_RESEARCH_TOR.md:6-8`; `android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:8`; `.github/copilot-instructions.md:39-54`).
- Chooses the oldest-waiting cuts with `python3 scripts/oldest_cuts.py`, takes the number the user asked for or 2, and uses no score or potential number (`android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:4, 10`; `CUT_FILE_RESEARCH_TOR.md:61`; `AGENTS.md:5`; `RESEARCH_PROTOCOL_V2.md:37-40`; `RESEARCH_ROLES/TOP_AGENT.md:118-119`).
- Runs `python3 scripts/check_swedish_profiles.py` with 0 errors before committing anything that touches a cut file, and does not weaken the checker (`AGENTS.md:44-46`).
- Never commits the generated panel `www/kitchen-cooking-panel.js`, and never adds cooking data to `catalog_metadata.json` or `generate_frontend_data.py` (`AGENTS.md:48-58`; `.github/copilot-instructions.md:19-27`).
- Passes the role instruction file path and argument path word for word and does not paraphrase or rewrite a role file (`AGENTS.md:7`; `RESEARCH_PROTOCOL_V2.md:4-5`; `RESEARCH_ROLES/TOP_AGENT.md:78-80`).
- Rejects a plan that lacks `cut_file:` or names a different path, and starts a fresh Planner (`RESEARCH_ROLES/TOP_AGENT.md:121-123`).
- Uses normal mode when subagents can read and write repo files. If they cannot, uses relay mode: attaches exact file contents, saves the plan unchanged, applies the Researcher's edits verbatim, and records relay mode in the timeline (`RESEARCH_PROTOCOL_V2.md:85-96`; `RESEARCH_ROLES/TOP_AGENT.md:23-44`).
- Never uses a partial reply. Saves every complete reply immediately to `/tmp/<slug>-<role>.md`, discards a reply with a missing marker, retries with smaller work, and never marks a cut done while a required reply is missing or truncated (`RESEARCH_PROTOCOL_V2.md:137-151`; `RESEARCH_ROLES/TOP_AGENT.md:46-74`).
- When the Reviewer withholds sign-off, classifies each item. A small mechanical fix (count, status row, warning marker, typo, summary wording that follows from verified records, or a matching `culinary_groups` list) may be fixed by the Top agent. A research or evidence change goes to a fresh Researcher. Appends the correction list verbatim under `## Reviewer corrections` in the plan, applies the fixes, and starts a fresh Reviewer again (`RESEARCH_ROLES/TOP_AGENT.md:128-142`).
- Repeats until the Reviewer signs off or the user stops the stint (`RESEARCH_ROLES/TOP_AGENT.md:140-142`).
- After sign-off, recounts full recipe records per leaf and cut, culinary-group placements, URLs and fetch dates, leaf source counts and `culinary_groups` fields. Updates the cut summary and the timeline data-delta table. If a count disagrees with the prose, fixes the prose and runs a fresh Reviewer on that change (`RESEARCH_ROLES/TOP_AGENT.md:143-151`).
- Writes the short timeline summary, deletes the temporary plan after sign-off and recount, commits each finished cut and its leaves so its last-update date moves forward, and keeps the plan, worksheet and research table out of the repo and timeline (`RESEARCH_ROLES/TOP_AGENT.md:152-154`; `android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:14-16`; `AGENTS.md:5`; `RESEARCH_PROTOCOL_V2.md:41-42, 103-110`).
- Does `CHORES.md` only after the requested cuts are complete, not before (`android/app/src/main/assets/recipes/IMPROVE_CUT_FILES.md:18`; `CUT_FILE_RESEARCH_TOR.md:77`).
- Runs the KCE chores, version bump, release, live verification, tests and validation checks recorded in the cut ritual's steps and gates (`CHORES.md:11-15`; `.github/copilot-instructions.md:22-27, 61-69, 143-208`; `AGENTS.md:9-26`; `.github/workflows/README.md:16-53, 183-237, 410-444`; `.github/workflows/tests.yml:1-47`).
- Does not edit any role instruction file or `RESEARCH_PROTOCOL_V2.md` without asking the user first (`RESEARCH_PROTOCOL_V2.md:19-22`; `RESEARCH_ROLES/TOP_AGENT.md:7-22`; `AGENTS.md:7`).

## Rule

Line test: if a line would be true in another ritual, it belongs in the general role file.
