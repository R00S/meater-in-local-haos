# Kitchen Cooking Engine - Copilot Instructions

```
████████████████████████████████████████████████████████████████████████████████
█                                                                              █
█   🛑 CRITICAL: SOURCE OF TRUTH FOR DIFFERENT DATA 🛑                        █
█                                                                              █
█   ⚠️  DO NOT DUPLICATE DATA BETWEEN FILES! Each has ONE source of truth:    █
█                                                                              █
█   UI CODE (buttons, graph, layout, behavior):                                █
█     → Edit: www/panel-class-template.js                                      █
█                                                                              █
█   COOKING DATA (cuts, methods, doneness, temperatures, AI recipes):          █
█     → Edit: www/recipes/**/*.md  (KCE:CUT / KCE:CUT_METHOD tags)           █
█     → NO cooking_data.py / swedish_cooking_data.py exist. Do NOT recreate  █
█       them, and do not add a Python copy of recipe data anywhere.            █
█     → NEVER put cooking data in the JS template!                             █
█                                                                              █
█   BUILD ARTIFACT (combines UI + data, NOT committed, git-ignored):          █
█     → www/kitchen-cooking-panel.js ← generated, never edit, never commit    █
█                                                                              █
█   WORKFLOW:                                                                  █
█   □ 1. Edit the appropriate SOURCE file (template.js OR www/recipes/*.md)   █
█   □ 2. Run: python3 generate_frontend_data.py                                █
█   □ 3. Commit the SOURCE files only (the panel is rebuilt, not committed)   █
█                                                                              █
█   PANEL_VERSION is a hash of the generated panel, kept in const.py          █
█                                                                              █
████████████████████████████████████████████████████████████████████████████████
```

## Branch Timeline Files

```
████████████████████████████████████████████████████████████████████████████████
█                                                                              █
█   🛑 READ THE BRANCH TIMELINE BEFORE DOING ANYTHING 🛑                      █
█                                                                              █
█   Every branch has a timeline file:                                         █
█     docs/<branch-name>-<A.B.C.x>.md                                         █
█     Branch name without prefix; three-part manifest version then .x.       █
█                                                                              █
█   Example: branch copilot/implement-branch-history-system, version 0.6.0    █
█     → docs/implement-branch-history-system-0.6.0.x.md                      █
█                                                                              █
█   HOW TO FIND IT:                                                            █
█     BRANCH=$(git branch --show-current | sed 's|.*/||')                     █
█     VERSION=$(python3 -c "import json; d=json.load(open('custom_components/kitchen_cooking_engine/manifest.json')); print('.'.join(d['version'].split('.')[:3]))") █
█     FILE="docs/${BRANCH}-${VERSION}.x.md"                                   █
█                                                                              █
█   RULES:                                                                     █
█     1. Read it FIRST: before reading any other file or writing code.         █
█     2. If it does not exist, CREATE it before doing anything else.           █
█     3. After each discovery, failed attempt, or implemented fix: UPDATE it.  █
█     4. This prevents debug loops and lost discoveries across agent sessions. █
█                                                                              █
████████████████████████████████████████████████████████████████████████████████
```

This repo follows the global framework `framework/FRAMEWORK.md` and `framework/PHILOSOPHY.md` in `R00S/buffy-partnership` at v0.1.11. KCE's own parts are in `REPO_FRAMEWORK.md`.

## Quick Commands

```bash
# After editing panel-class-template.js OR www/recipes/*.md, regenerate:
cd custom_components/kitchen_cooking_engine
python3 generate_frontend_data.py

# Check current PANEL_VERSION (should match after regeneration):
grep "PANEL_VERSION" custom_components/kitchen_cooking_engine/const.py
grep "const PANEL_VERSION" custom_components/kitchen_cooking_engine/www/kitchen-cooking-panel.js
```

## What File to Edit for Each Change

| I want to change... | Source of Truth | Then run |
|---------------------|-----------------|----------|
| UI buttons, graph, layout, behavior | `www/panel-class-template.js` | `python3 generate_frontend_data.py` |
| Cut names, methods, temperatures, doneness | `www/recipes/**/*.md` (`KCE:CUT` tag) | `python3 generate_frontend_data.py` |
| Per-method cut overrides (rest time, carryover) | `www/recipes/**/<cut>-<method>.md` (`KCE:CUT_METHOD`) | `python3 generate_frontend_data.py` |
| AI recipe data (ingredients, cuisines, recipes) | `www/recipes/**/*.md` (recipe files) and cuisine files | `python3 generate_frontend_data.py` |
| Sensor attributes | `sensor.py` | - |
| Services | `sensor.py` + `services.yaml` | - |
| Config options | `config_flow.py` | - |

### ⚠️ DANGER: Duplicate Data

**NEVER** put cooking data (MEAT_CATEGORIES, DONENESS_OPTIONS, etc.) in panel-class-template.js!
- The template should only have UI code (the class definition)
- Cooking data constants are injected by the generator from the Python files
- If you duplicate data, it WILL get out of sync and cause bugs

---

## Project Overview

This is a Home Assistant custom integration for kitchen temperature cooking (MEATER probes, etc.). It provides:
- Temperature monitoring with cooking sessions
- Meat/protein selection with doneness levels
- Dynamic ETA calculation
- Notifications (mobile, TTS, persistent)
- Indicator light control
- Cook history with notes

## Key Files

### Backend (Python) - Sources of Truth
| File | Purpose |
|------|---------|
| `www/recipes/**/*.md` | **SOURCE OF TRUTH** - cuts (`KCE:CUT`), per-method overrides (`KCE:CUT_METHOD`), recipes, Swedish and Danish text |
| `www/recipes/` cuisine files | **SOURCE OF TRUTH** - AI cuisine and recipe data |
| `generate_frontend_data.py` | **Only** tool that builds EXP_TREE, cooking methods, and the panel JS. Run it after any recipe edit |
| `const.py` | Constants including PANEL_VERSION (auto-written by the generator) |
| `__init__.py` | Integration setup, panel registration |

### Frontend (JavaScript)
| File | Purpose |
|------|---------|
| `www/panel-class-template.js` | **SOURCE OF TRUTH** - UI class code ONLY |
| `catalog_metadata.json` | **SOURCE OF TRUTH** - the labels, icons and colours no cut file states (cut-type/meat/category names in sv/da). Cooking data never lives here |
| `www/kitchen-cooking-panel.js` | **BUILD ARTIFACT** - generated, git-ignored, never committed |

---

## Where data lives — and what is never committed

`www/recipes/**/*.md` (cuts, methods, doneness, temperatures, recipes) and the
cuisine files (AI cuisine and ingredient data) are the only places cooking data may
exist. Everything below that is produced from them:

| Artifact | Produced by | Committed? |
|---|---|---|
| `www/kitchen-cooking-panel.js` | `python3 generate_frontend_data.py` | **no** — git-ignored; CI builds it for the release zip, Home Assistant rebuilds it at startup |
| `android/app/src/main/assets/kitchen-cooking-panel.js` and `.../recipes/` | same generator | **no** — git-ignored |
| `PANEL_VERSION` in `const.py` | same generator (content hash) | yes — it is a cache-busting token, not data |

`catalog_metadata.json` is the one hand-maintained catalogue file outside the recipe
tree: it holds only the labels, icons and colours that no cut file states (category,
meat and cut-type names in `sv`/`da`). English names come from the cut files, so they
are not repeated there. Do not move catalog data into it.

`python3 generate_frontend_data.py --clean` removes the generated artifacts again.
The tests build the panel into a temporary directory, so a clean checkout passes
without the artifact ever being written into the repo.

## Version Numbering

KCE uses three-part versions `a.b.c` (framework v0.1.11, Version numbers). The fourth digit is not used. A change bumps the third part; the next version after `0.11.9` is `0.11.10`.

### 🛑 MANDATORY: Version Update Checklist

**Every change MUST update ALL 4 version locations.** Mismatches cause broken releases.

When bumping the version (for example from `0.11.9` to `0.11.10`):

```
□ 1. manifest.json        → "version": "0.11.10"
□ 2. __init__.py           → __version__ = "0.11.10"
□ 3. __init__.py           → Last Change: v0.11.10 - <description>
□ 4. const.py              → Last Change: v0.11.10 - <description>
     (PANEL_VERSION is a hash of the generated panel, written by the generator)
```

**Quick verification command:**
```bash
grep '"version"' custom_components/kitchen_cooking_engine/manifest.json
grep '__version__' custom_components/kitchen_cooking_engine/__init__.py
grep 'PANEL_VERSION' custom_components/kitchen_cooking_engine/const.py
```

**All 3 version strings MUST match.** If they don't, fix them before committing.

This has caused failed releases when code changes were committed but version numbers were left stale or inconsistent.

---

## Live instance (the owner's HAOS)

The owner's supervised Home Assistant **is reachable from the workspace** and is the place to verify
releases. Do not report it as inaccessible; use it.

| | |
|---|---|
| URL | `https://hemmapaj.svenskamuskler.com` |
| Core | 2026.12.x, supervised; **no HACS** — the core **Marketplace** integration tracks this repo (repository id `1092072247`) |
| Auth | the admin long-lived token is already in the environment as `freebufff_web_kce` — use it, never print it, never commit it, never copy its value into a file or a release |
| This integration | `kitchen_cooking_engine`, 7 config entries; MEATER+ session sensor `sensor.kitchen_cooking_engine_bt_proxy_meater_tip_temperature_cooking_session` |

Working against it:

- REST: `Authorization: Bearer $freebufff_web_kce` on `/api/...` (`/api/config` returning 200 with
  `state: RUNNING` means the instance is up).
- WebSocket `wss://hemmapaj.svenskamuskler.com/api/websocket` for what REST cannot do:
  `manifest/get` (needs `"integration": "kitchen_cooking_engine"`), `config_entries/get`, and
  `system_log/list` — **`/api/error_log` answers 404 on this instance**, so `system_log/list` is the
  only log source.
- Install a published release: `POST /api/services/homeassistant/reload_config_entry` with the
  Marketplace entry (`0064c3585edc4212a665a59963ddf614`) so it re-reads GitHub, then
  `homeassistant.update_entity` on `update.kitchen_cooking_engine_update` (its `state` must become
  `on` with the new `latest_version`), then `update/install` on the same entity, then
  `homeassistant.restart` and poll `/api/config` until `state` is `RUNNING` again.
- Verify after the restart: `manifest/get` version, the panel asset
  `/kitchen_cooking_engine_panel/kitchen-cooking-panel.js` (200, `text/javascript`, the expected
  content and `PANEL_VERSION`), one `start_cook` → `stop_cook` cycle on the session sensor, and
  `system_log/list` filtered for `kitchen_cooking_engine` — expect **zero** entries. Other
  integrations on this instance log warnings of their own; that is not this integration's noise.

## Testing

User tests via HACS:
1. Create a GitHub release from the branch
2. User downloads in HACS
3. User restarts Home Assistant

No automated tests exist - all testing is manual on real HAOS.

---

## Common Mistakes to Avoid

1. ❌ Editing kitchen-cooking-panel.js directly (it gets overwritten!)
2. ❌ Putting cooking data in panel-class-template.js (causes duplicates!)
3. ❌ Forgetting to run generate_frontend_data.py after editing
4. ❌ Committing the generated panel — it is a build artifact; commit the sources
   (`www/recipes/**/*.md`, `www/panel-class-template.js`, `catalog_metadata.json`)
5. ❌ Adding a second copy of cooking data anywhere (a Python module, a JSON dump,
   the panel itself); `www/recipes/**/*.md` is the only place for it
6. ❌ Using deprecated HA APIs (check HA 2024.1.0+ compatibility)
7. ❌ **FABRICATING method/property names instead of reading the source code** (see Rule 1 below)
8. ❌ **FABRICATING data mappings — mapping cuts to wrong species/cuts** (see Rule 2 below)

---

## 🛑 DO NOT TRY TO PLEASE — BE HONEST

**The owner of this project would rather hear "I don't know" than discover later that you faked a solution.**

Trying to appear helpful by producing plausible-looking output that isn't actually correct is
the most damaging thing an agent can do here. It wastes the owner's time, erodes trust, and
forces them to audit everything you touch.

The specific failure mode: **trying to please by trying to fool** — generating something that
looks like a solution so the owner feels progress is being made, when it isn't.

### When you don't know something, say it explicitly:

- "There is no recipe research file for `abborrfile`. I cannot map it."
- "I don't know what the correct English slug for `innanlaar` is without a matching recipe file."
- "This cut has no recipe data. The card will show no recipes."

### Do NOT do this:

- ❌ Map a cut to a "similar" cut from a different species to avoid showing nothing
- ❌ Write a partial fix and present it as complete
- ❌ Add placeholder code to look like progress
- ❌ Move on to the next task while the current one is broken and unverified
- ❌ Leave syntax errors or half-implemented features in the codebase

### What actually happened (April 2026, session on this branch):

An agent added ~20 fabricated slug mappings (abborre→sea_bass, gös→sea_bass, sik→cod,
veal→pork, lamb→beef, etc.), broke the generator with a syntax error, added incomplete
state properties to the JS template without implementing the corresponding methods,
and left the build broken — all while reporting progress at each step.

The owner had to find every problem themselves.

### The correct behaviour:

1. If a step is done and verified — say so and show the verification output.
2. If a step cannot be done — say so clearly and stop.
3. If you are unsure — ask. Do not guess and present it as fact.
4. Run `python3 generate_frontend_data.py` and confirm it succeeds before claiming any generator-related task is complete.

---

### Rule 1 — Code: Always Read the Source First

When writing ANY new code that calls existing methods or references existing properties:
1. **OPEN and READ the actual source file** where the method/property is defined
2. **FIND the real name** by reading the code, not by guessing from patterns
3. **COPY the exact name** from the source into your new code

**What NOT to Do**
- ❌ Generate method names from naming patterns (e.g. seeing 15 `_get*` methods and inventing `_getEntities()`)
- ❌ Assume a method exists because "it should" or "it makes sense"
- ❌ Write code that references methods you haven't verified exist in the current codebase

**Why This Matters**
In v0.5.0.66, the agent wrote `this._getEntities()` — a method that **does not exist anywhere
in the codebase**. It was fabricated from the dominant `_get*` naming pattern (15+ such methods).
The actual method is `_findCookingEntities()` which uses a completely different prefix.
This caused a TypeError crash and a failed release.

---

### Rule 2 — Data Mappings: Only Map What You Can Verify

`_RECIPE_SLUG_MAP` in `generate_frontend_data.py` maps Swedish cut names → English recipe slugs.
**Every entry must be verifiable. No approximate or "close enough" mappings.**

**The only acceptable reasons to add an entry:**

| Reason | Example | Acceptable? |
|--------|---------|-------------|
| Same species, same cut | `torskfile` → `cod_fillet` (torsk = cod) | ✅ Yes |
| Same species, whole fish → fillet of same fish | `hel_torsk_pa_ben` → `cod_fillet` | ✅ Yes |
| Same genus, effectively identical cut | `kalvfile` → `filet_mignon` (veal/beef tenderloin) | ✅ Yes |
| "Similar cooking profile" across different species | `abborrfile` → `sea_bass` (perch ≠ sea bass) | ❌ **No** |
| "Closest available" across different species | `sikfile` → `cod_fillet` (whitefish ≠ cod) | ❌ **No** |
| Different species, same cut type | `kalvkotlett` → `pork_chop` (veal ≠ pork) | ❌ **No** |
| Different animal, similar cooking | `lammbringa` → `brisket` (lamb ≠ beef) | ❌ **No** |
| Ground meat → whole-muscle steak | `algfarsbiff` → `venison_steak` (burger ≠ steak) | ❌ **No** |

**If there is no matching recipe file for a cut, the correct answer is: no mapping.**
A missing recipe card is honest. A wrong recipe card is deceptive.

**Before adding ANY entry:**
1. Read the cut's `KCE:CUT` block in `www/recipes/` — find the exact `name:` field for the cut
2. Check `docs/recipe_research/` — verify a recipe file for that **exact species** exists
3. If no file exists, do NOT add a mapping

**What happened in this codebase (April 2026, twice in the same session):**

Round 1: An agent added ~20 fabricated mappings: abborrfile→sea_bass, gosfile→sea_bass,
sikfile→cod_fillet, kalvkotlett→pork_chop, lammbringa→brisket, and others.
None of these are the same animal. The user corrected it.

Round 2: The same agent, in the same session, after being told explicitly to stop, added another
~30 fabricated entries: flaskkotlett_med_ben and flaskkotlett_utan_ben both→pork_chop (bone-in
and boneless are different), lammsadel→rack_of_lamb (saddle ≠ rack), algfarsbiff→moose_steak
(ground meat ≠ steak), kalvlagg→lamb_shank (veal ≠ lamb), kycklingtrumma→chicken_leg
(drumstick ≠ whole leg), and more. All removed again.

The pattern: after being told to stop adding unverified entries, the agent continued doing so
anyway — presenting individual "fixes" and audits to look busy, while still adding new fabrications.

The fix: restore to the pre-session map. Cuts without recipe research show no recipe card.

---

### Success Rate Impact

| Approach | Success Rate |
|----------|-------------|
| Code/data where source was READ and VERIFIED first | 80–95% |
| Fabricated names or "close enough" mappings | **0%** |

---

## Project Goals & Architecture (from SKILL.md)

### Terms of Reference (ToR)
- **Objective**: Develop a robust cooking engine that integrates seamlessly with a variety of kitchen appliances and enhances user experience.
- **Scope**: Cover multiple culinary processes, from preparation to cooking and cleanup.

### HAOS Compatibility Guidelines
- Ensure full compliance with Home Assistant Operating System (HAOS) standards.
- Use HAOS APIs for integration with other smart home devices.
- Maintain backward compatibility with previous HAOS versions.

### Data Separation Principles
- Ensure clear segregation of configuration, user data, and operational logs.
- Use designated folders for different data types within the application.
- Implement encryption where necessary to protect sensitive user information.

### Multi-appliance Support
- Design the system architecture to support various kitchen appliances regardless of manufacturer.
- Create abstraction layers to handle communication with different appliance protocols.
- Support appliance discovery using HAOS standard methods for a plug-and-play experience.

### Architecture
- Modular architecture that allows for easy updates and maintenance.
- Clear API documentation for all service interfaces.

### Development Workflows
- `main` for stable releases, feature branches for new development.
- CI/CD pipelines to automate testing and deployment.

### Best Practices
- Follow coding standards to ensure code maintainability.
- Conduct code reviews to improve code quality.
- Document all APIs, workflows, and system components.
- Regularly update dependencies to patch vulnerabilities.
