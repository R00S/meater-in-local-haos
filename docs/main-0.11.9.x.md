# main (0.11.9.x)

## Goal

Point the use case header and the build ritual at the global use case format in `framework/roles/roos.md` and `framework/roles/orchestrator.md`, and bump the version to `0.11.9`.

## 2026-12-29

- Buffy: Created this file for 0.11.9. Moved `docs/main-0.11.8.x.md` untouched to `docs/old-branch-timelines/main-0.11.8.x.md`.
- Buffy: Rewrote the `docs/USE_CASES.md` header to point at the use case format in `framework/roles/roos.md` and `framework/roles/orchestrator.md` in `R00S/buffy-partnership` and to state that the file holds the agreed KCE use cases only. Updated `framework/rituals/build/ritual.md` lines 45, 46, 56, 77 and 83 to point at the two global role files instead of `USE_CASES.md` and the old template. Existing use case bodies unchanged. Bumped version to 0.11.9. Result: pass.
- Buffy: Set the User Guide version to 0.11.9; set the build ritual framework lines to v0.1.4; aligned the build and self-research ritual copies with the global files at v0.1.4, keeping the KCE records and local-copy notes. No version bump. Result: pass.
- Buffy: Replaced the dead references in the build ritual (`templates/use-case-template.md` and `USE_CASES.md` section Role split) with the use case format in `framework/roles/roos.md` and `framework/roles/orchestrator.md` in `R00S/buffy-partnership`. Set the remaining framework version pointers to v0.1.4 in `framework/rituals/README.md`, `bugfix/ritual.md`, `cut/ritual.md`, `debugger/ritual.md`, `REPO_FRAMEWORK.md` and `AGENTS.md`. Global gap reported: the global build ritual still points at `templates/use-case-template.md` and `USE_CASES.md` section Role split. Result: pass.
