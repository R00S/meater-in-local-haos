This is a set of instruction for the agent to conduct when the user refers to this file, the agents may never edit this file unless specificly intructed to do that
__________________

There is no score or potential number. Choose the cut files that have waited the longest since their last update. Do not chase a number or try to make a cut look finished.

## Steps

1. **Session start.** Open `CUT_FILE_RESEARCH_TOR.md` and complete its `SESSION START — MANDATORY GATE`: all four outputs written to your branch timeline file before you touch a single cut file.

2. **Choose and run the protocol.** Follow step 1 of `CUT_FILE_RESEARCH_TOR.md` for the cut files that have waited the longest since their last update. Run `python3 scripts/oldest_cuts.py` to list them, oldest first. Take the number of cut files the user asked for; with no number, take 2. For each cut, use `RESEARCH_PROTOCOL_V2.md` and the fixed role files in `RESEARCH_ROLES/`: the Top agent starts a Planner with the full exact cut file path, then a Researcher with the plan, then a Reviewer with the cut file and plan. The Planner does no research; it analyzes the cut and leaves and writes a plan. The Researcher fills the plan and writes the cut and leaf files. The Top agent keeps the instruction files unchanged and asks before improving them.

3. **Research.** The Researcher conducts the research exactly as `CUT_FILE_RESEARCH_TOR.md`, `RECIPE_COLLECTION_TOR.md`, `RECIPE_ANALYSIS_TOR.md`, `SOURCE_SURVEY.md` and the traps in `HOW_I_INFLATE_CUT_FILES_AND_WHY.md` say. The cut file's `## Open gaps` notes are useful context, not a target and not a checklist of everything to research.

4. **Record the state.** After a cut file's work is done, update its summary counts, leaf list and `## Open gaps` notes to match the files. There is no number to calculate or record.

5. **Commit and continue.** Commit each finished cut file and its leaves before you start the next cut, so its last-update date moves forward and the next run selects a different cut.

6. **Chores.** When step 1 of `CUT_FILE_RESEARCH_TOR.md` is complete (not before), do `CHORES.md`.
