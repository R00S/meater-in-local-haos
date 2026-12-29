# Framework migration (framework-migration, 0.11.1.x)

## Goal

Move KCE to the framework layout: `framework/FRAMEWORK.md`, copied build and self-research rituals, KCE-owned cut, bugfix and debugger rituals, and role additions only where a role adds a local duty.

## Changes

- Added `framework/FRAMEWORK.md`, `framework/rituals/README.md` and per-ritual folders.
- Copied `build/ritual.md` and `self-research/ritual.md` from `R00S/buffy-partnership` at v0.1.0.155 with the version line.
- Added KCE-owned `cut/ritual.md`, `bugfix/ritual.md` and `debugger/ritual.md`.
- Kept role addition files only for the four cut roles that add a real duty.
- Closed the seven KCE open items with Roos decisions on 2026-12-29.
- Added the global stint timeline rule and the small debugger ritual approved by Roos.
- Changed `custom_components/kitchen_cooking_engine/www/recipes/IMPROVE_CUT_FILES.md` to point to the cut ritual.

## Verification

- Rendered all five Mermaid diagrams with mermaid-cli 11.17.1 and viewed each PNG: build, self-research, cut, bugfix and debugger are readable.
- Tests: `python3 -m pytest tests -q`.
- Version: `0.11.1.11` to `0.11.1.12` in `manifest.json`, `__init__.py` and `const.py`; no tag or release.
