# Review file: KCE ToR refresh and road to stable

- **Reviewer:** fresh Reviewer (self-research method), round 1.
- **Date:** 2026-12-30.
- **Note under review:** `research/2026-12-30-tor-refresh-and-road-to-stable.md`.
- **Named commit:** `deef74a9` (main). Manifest version: `0.11.10`.

## Visible text from the copies read

- Note date line: `- **Date:** 2026-12-30`
- Note status line: `- **Status:** Revision 1, awaiting fresh review.`
- `ways of working` item count in `R00S/buffy-partnership/framework/FRAMEWORK.md` at v0.1.12: `16` (numbered lines 1 to 16 under "### Ways of working").
- `manifest.json` version: `0.11.10` (`custom_components/kitchen_cooking_engine/manifest.json`).
- Baseline check: `git rev-parse HEAD` = `deef74a9...`; `git status --short` = `?? research/`; `docs/TERMS_OF_REFERENCE.md` has 541 lines.

## First pass verification

I opened the cited sources and checked the main numbers, paths and claims.

- ToR assessment table: 142 rows, IDs T01 to T142, no duplicates. Status counts from the table match the note: met 67, partly met 24, not met 29, obsolete 19, unclear 3 (sum 142). `docs/TERMS_OF_REFERENCE.md` version line 5 is `Version: 1.1`; line 533 is the 1.2 history row; line 541 is `STATUS.md`.
- Candidates: 16 rows, C1 to C16. Road items: 15 rows, S1 to S15.
- Tests: I ran `~/.local/bin/pytest tests -q` and got `253 passed, 1460 subtests passed in 83.31s`. `tests/test_*.py` count is 31. This matches D23.
- GitHub: `gh issue list --state open --limit 100 --json number,title` returned `[]`. `gh release list --limit 12` shows `Release 0.11.1.5 Latest v0.11.1.5 2026-12-22T10:46:41Z` and top prerelease `v0.11.1.8.dev20261229050248`. `gh run list --limit 4` shows main Tests and Hassfest success and the `fahrenheit_fixes` Tests failure on 2026-12-29. This matches S11 and S12.
- Verified lines that match the note: TOR:5, 533, 541; README:8, 12, 101, 102, 104, 855-858, 872-875, 879, 911, 924-929, 935-939, 951, 966, 976-984, 996-1002, 1020-1029; UG:97-99, 1201-1213, 1278-1300, 1518-1529, 1897, 1912-1998; GUI:6, 63-66, 1307, 1321, 1365-1371, 1391-1405, 1442, 1467, 1492, 1611-1613; ANDROID:5-7, 257-265; AGENTS.md:3, 53-56; REPO_FRAMEWORK.md:3; docs/TO_FIX_LATER.md:11-16; docs/FEATURE_REQUIREMENTS.md:89-120.
- Note text has 0 em dash characters.

## Findings

### Must-fix (tag: close-by-reading)

**R1-01 (class S): Wrong README line references.**
Evidence: `README:103` is the Complexity Slider line (1 to 5, style-dependent defaults); portions 1 to 8 is at `README:104` (`- **Portions Slider** - 1 to 8 servings`). Rows T04, T45, T68, T121 and T122 cite `README:103` for portions. `README:871` is `1. **Local-first** - No cloud dependence required`; low workload / no barcodes is `README:872` (`2. **Low user workload** - Never require barcodes or excessive manual entry`), cited wrongly by T91 and T130. `README:949` is `- ✅ **AI recipes in the right units**`; per-step ingredient tagging is `README:951` (`- ✅ **Per-step ingredient tagging**`), cited wrongly by T62. `README:962-963` is the v0.5.4 heading and ongoing cooks badge; the MEATER cook rating screen is `README:966` (`- ✅ **MEATER cook rating screen**`), cited wrongly by T54 (UG supports the rating claim but the README range does not).
What closes it: correct these line numbers to README:104, 872, 951 and 966 (or widen to ranges that include them).

**R1-02 (class S): Wrong UG and GUI line references.**
Evidence: `UG:100` is blank; "KCE runs entirely locally" is `UG:97-99` (`KCE runs entirely locally. No cloud account is needed except for optional AI recipe`). T08 and T90 cite `UG:100` alone. `GUI:68` is blank; `Advanced meal planning features` is `GUI:64` and `Multi-recipe coordination` is `GUI:65` (under `### 3.2 Out of Scope` at GUI:62). T04, T06, T46, T48, T71, T104 and T139 cite `GUI:68`. `GUI:1487-1502` covers Option B cons and Option C table start; `No expiry tracking` is at `GUI:1467` (Option A cons row, "No expiry tracking - can't warn about items going bad"). T35 cites `GUI:1487-1502`.
What closes it: correct to UG:97-99, GUI:64 or 65 as applicable, and GUI:1467.

**R1-03 (class S): Wrong file and lines for future requirements and a prior-attempt record.**
Evidence: T132 cites `docs/FEATURE_REQUIREMENTS.md:53-58` for Pastry modules, but lines 53-58 are Guided Cooking (`### 📋 Guided Cooking` at 54). Future categories start at line 89 (`## 🔮 Future Cooking Categories (Phase 2+)`), and Pastries are at 97-102 (`### 🥐 Pastries` at 97). D26 cites `docs/FEATURE_REQUIREMENTS.md:53-72` for future ideas, but that range is Guided Cooking and Photo Management; future categories are 89-120. Under "Prior attempts and failures", the item "Cut cycle 0.11.7 tool gap" cites `docs/old-branch-timelines/main-0.11.7.x.md`, but the quoted text is in `docs/old-branch-timelines/main-0.11.8.x.md:33` (`- Top agent: the subagent tool (freebuff_projects_subagent) was not available inside the first agent...`) and the cycle is the 0.11.8 roasted_potatoes cycle.
What closes it: correct the FEATURE_REQUIREMENTS ranges to 89-102 (Pastry) and 89-120 (future), and change the prior-attempt item to the 0.11.8 cycle with `docs/old-branch-timelines/main-0.11.8.x.md:33`.

**R1-04 (class F): Missing source labels on D-lines and "What we know" bullets, and one missing source for an example.**
Evidence: The note says `Source labels used in this note: (läst) = ... (testat) = ...` and T/C/S table rows use `(läst)` or `(testat)`. The D01 to D26 lines use `Evidence: ...` without the required label (for example D01 `Evidence: README:8, UG:80-100, manifest.json`), and the "What we know" bullets use `Evidence: ...` without a label. `framework/FRAMEWORK.md` (v0.1.12) says: `Label each claim in a research note with where it comes from, using the same source labels as above.` The review rule says a claim with no label is a must-fix. Also D16 lists examples `Extended OpenAI Conversation, OpenAI, Nabu Casa, Ollama, Google` with evidence `UG:1278-1299, ai_recipe_builder.py, api.py:690-1050`; UG:1278-1299 lists OpenAI, Ollama and Google Generative AI, and api.py:690-1050 has `extended_openai_conversation_2` and `conversation.google_generative_ai_conversation`, but Nabu Casa / Home Assistant Cloud appears in `README:114-132`, not in the D16 cited sources.
What closes it: add `(läst)` or `(testat)` to each D-line Evidence and each "What we know" Evidence bullet, and cite `README:114-132` in D16 for Nabu Casa (or drop that example).

**R1-05 (class S): D15 storage path is not shown by its cited sources and conflicts with UG.**
Evidence: D15 says data is stored under `<config>/.storage/kitchen_cooking_engine/` and cites `storage.py:28-33, UG:1895-1898`. `storage.py:28-33` only lists file names (`COOK_HISTORY_FILE = "cook_history.json"` etc). The folder path is in `storage.py:37-43` (`storage_dir = Path(hass.config.path()) / ".storage" / DOMAIN`). `UG:1897` says `Shelf and shopping list data is stored in <config>/.storage/kitchen_cooking_engine_*.json.` (flat prefix, not a folder).
What closes it: cite `storage.py:37-43` for the folder path, and record the UG:1897 mismatch as a doc fix in S9 or correct D15 to match the doc if that is intended.

## Optional findings

- **O1 (class S, optional):** T13 and T78 cite `README:1001` for resting phase / carryover; README:1001 is only the Dynamic ETA line ("Time-to-target based on temperature rise rate"). sensor.py lines cited in the same rows support rest and carryover, so the claim is supported, but the README line does not show it. Reason optional: primary sources in the same row support the claim. Could drop README:1001 from those rows or cite a README line that states rest data.

## Open items

| ID | Class | Tag |
| --- | --- | --- |
| R1-01 | S | close-by-reading |
| R1-02 | S | close-by-reading |
| R1-03 | S | close-by-reading |
| R1-04 | F | close-by-reading |
| R1-05 | S | close-by-reading |

## Verdict

**Not signed off. Fix list: R1-01, R1-02, R1-03, R1-04, R1-05.** Optional: O1.

Round 1. Classes seen: S, F. Reason the review cannot stop: (a) this first round added gap classes not seen in an earlier round, and (b) close-by-reading findings R1-01 to R1-05 are open. A fresh round 2 should check the fixes by re-reading the cited sources and the note.

## Method note

I read the note under review, the role file, the ritual, FRAMEWORK.md v0.1.12, PHILOSOPHY.md, REPO_FRAMEWORK.md, manifest.json and the branch timeline. I checked counts with a script, re-ran the full test suite (253 passed, 1460 subtests), checked `gh` open issues, releases and runs, and opened cited files and line ranges with a script and sed/grep. I did not live-test Home Assistant or Android. I did not edit the note or any existing repo file; I saved only this review file. (läst+testat)

## Round 2

Visible text read at top of round 2: note date `2026-12-30`, status `Revision 2, after round 1 review fixes.`; Ways of working item count in `framework/FRAMEWORK.md` in R00S/buffy-partnership at v0.1.12: `16`; `manifest.json` version: `0.11.10`.

### Open items checked

- **R1-01 (S, close-by-reading): CLOSED.** Note now cites README:104 for portions (T04, T45, T68, T121, T122), README:872 for low workload (T91, T130), README:951 for per-step ingredient tagging (T62), and README:966 for the MEATER rating screen (T54). I opened each line and it matches the quoted claim.
- **R1-02 (S, close-by-reading): CLOSED.** Note now cites UG:97-99 (T08, T90), GUI:64-65 (T04, T06, T46, T48, T71, T104, T139) and GUI:1467 (T35). I opened each line and it matches.
- **R1-03 (S, close-by-reading): CLOSED.** T132 cites FEATURE_REQUIREMENTS.md:89-102 (Pastries at 97-102); D26 and S15 cite 89-120; the prior-attempt item is now "Cut cycle 0.11.8 tool gap" with `docs/old-branch-timelines/main-0.11.8.x.md:33`. I opened each source and it matches.
- **R1-04 (F, close-by-reading): CLOSED.** Every D-line Evidence and every "What we know" Evidence now carries `(läst)` or `(testat)`; D23 carries `(testat)`; grep found no "Evidence:" line without a label. D16 now cites README:114-132 for the Nabu Casa example; I opened README:114-132 and it lists Home Assistant Cloud / Nabu Casa.
- **R1-05 (S, close-by-reading): CLOSED.** D15 now cites `storage.py:37-43` for the folder path and `storage.py:28-33` for file names, and records the UG:1897 flat-path mismatch; S9 now includes that doc fix. I opened storage.py:37-43 and UG:1895-1898 and the mismatch is as stated.
- **O1 (S, optional): fixed.** README:1001 is no longer cited in T13 or T78; sensor.py lines support the rest and carryover claims.

### New findings

None. Table counts are unchanged: 142 rows (T01 to T142), met 67, partly met 24, not met 29, obsolete 19, unclear 3; 16 candidates C1-C16; 15 road items S1-S15. No em dash characters found. No claim without a source label found.

### Open items

| ID | Class | Tag |
| --- | --- | --- |
| none | - | - |

### Verdict

**SIGN-OFF.** No must-fix items and no close-by-reading items remain open. Round 2 added no gap class not seen earlier (classes seen across the review: S, F), and condition (b) holds because all close-by-reading items are closed.

Round 2. Classes seen: S, F. Reason the review can stop: no new gap class was added in round 2 and no close-by-reading item is open.

### Method note (round 2)

I re-read the current note and opened the cited source lines for R1-01 to R1-05 and O1, ran greps for leftover wrong cites, em dashes and unlabeled Evidence lines, and checked the counts and header text with a script. I did not live-test Home Assistant or Android and did not edit the note or any existing repo file; I appended only this round 2 section to the review file. (läst+testat)
