# Research note: KCE ToR refresh and road to first stable release

- **Date:** 2026-12-30
- **Topic:** Bring the KCE Terms of Reference up to date with the repo, list work built outside it, and list what stands between today and the first finished stable release.
- **Status:** Revision 2, after round 1 review fixes.
- **Author:** Buffy (Researcher), plan and use cases agreed with Roos.
- **Baseline:** repo `R00S/meater-in-local-haos`, branch `main`, commit `deef74a9`, manifest version `0.11.10` (`custom_components/kitchen_cooking_engine/manifest.json`).
- **Running rule for this stint:** Roos asked that only the research note (and the review file the ritual requires) is added. Existing repo files are not changed in this save. This means no version bump, no branch timeline edit, no edit to `docs/TERMS_OF_REFERENCE.md` and no new `BACKLOG.md`. The ToR draft below is a proposal for Roos to read line by line, as agreed in use case U1.

## Plan and use cases

**One question:** What does the current KCE ToR say, what does the repo actually do today, and what stands between today and the first finished stable release?

**What done looks like:** An updated ToR draft and a road-to-stable list are saved under `research/`. Every line cites its source. Anything not confirmed is marked unknown. Roos and Buffy can check any claim against the repo.

**Out of scope:** Changing the ToR file, version files, code, tests or other records in this save. Live testing on the owner's Home Assistant instance. Deciding the items marked as questions for Roos.

Agreed use cases (from Roos, 2026-12-30):

- **U1 Agree on a ToR that matches the repo.** Lines are marked met, partly met, not met, obsolete or unclear. A line with no code or test behind it shows as not met with what would count as met. Work outside the ToR is listed with where it lives. Obsolete lines are named with the reason. Vague lines are flagged for rewording.
- **U2 See the road to the first stable release.** One short list, each item with its source. Decisions for Roos appear as questions, not tasks. Items the ToR does not cover appear as candidates to add.
- **U3 Trust every line.** Every claim can be checked against a file, test, release or issue. Unconfirmed items are marked unknown.
- **U4 Take a step toward stable without asking for context.** A future agent can pick a step and find the ToR line it serves, its use cases, existing tests and what earlier attempts recorded. Blockers are named as unclear line, candidate to add, prior failed attempt, or a question for Roos.

## Sources read

Repo files, read on 2026-12-30 at commit `deef74a9` unless noted:

- Framework: `R00S/buffy-partnership` `framework/FRAMEWORK.md`, `framework/PHILOSOPHY.md`, `framework/roles/` (researcher, reviewer, planner, orchestrator, roos), `VERSION_TRACKER.md` (v0.1.12).
- KCE framework: `AGENTS.md`, `REPO_FRAMEWORK.md`, `CHORES.md`, `framework/rituals/self-research/ritual.md`, `framework/rituals/README.md`.
- ToR files: found `docs/TERMS_OF_REFERENCE.md` (v1.1), `docs/GUI_REDESIGN_TERMS_OF_REFERENCE.md` (v3.7), `docs/ANDROID_APP_TOR.md` (v0.10.0.0), and `custom_components/kitchen_cooking_engine/www/recipes/RECIPE_COLLECTION_TOR.md` (named in `AGENTS.md`). This stint uses `docs/TERMS_OF_REFERENCE.md` as "the KCE ToR" because it is the original project ToR and the one that names the KCE product. The GUI ToR and Android ToR are used as supporting evidence about what work happened and what phase status is claimed.
- Repo state: `README.md`, `docs/USER_GUIDE.md`, `docs/USE_CASES.md`, `docs/FEATURE_REQUIREMENTS.md`, `docs/TO_FIX_LATER.md`, `docs/AGENT_HANDOFF.md`, `docs/PHASE_1_CHECKLIST.md`, `docs/PHASE_1_SUMMARY.md`, `docs/main-0.11.10.x.md`, `docs/old-branch-timelines/main-0.11.*.x.md`, `docs/ANDROID_APP_TOR.md`, `docs/GUI_REDESIGN_TERMS_OF_REFERENCE.md`.
- Code: `custom_components/kitchen_cooking_engine/` (`__init__.py`, `api.py`, `sensor.py`, `storage.py`, `const.py`, `config_flow.py`, `ai_recipe_builder.py`, `appliance_manager.py`, `recipes/models.py`, `services.yaml`, `manifest.json`, `appliances/`, `i18n/`), tests under `tests/`, workflows under `.github/workflows/`.
- GitHub state checked with `gh` on 2026-12-30: open issues list returned `[]` (no open issues); recent releases; recent workflow runs (latest `main` Tests and Hassfest runs succeeded).

Source labels used in this note: `(läst)` = read in code or docs, `(testat)` = tested by running a command, `(extrapolerat)` = inference from known facts, `(intränat)` = model knowledge. Unconfirmed items are marked `unknown`.

## 1. ToR lines found and counting rule

`docs/TERMS_OF_REFERENCE.md` has 541 lines and 12 sections. Not every line is a requirement. Counting rule used here:

- One "ToR line" is one requirement, scope boundary, architecture choice, design-principle bullet, deliverable, success criterion, or future-scope module statement.
- Headings, prose intros, examples, diagrams, and the resource list are not counted separately, except where a section itself states a claim that can be checked (see T140 and T142).
- Each bullet or sub-bullet that states something checkable counts as one line. A future-scope module in section 9 counts as one line per module heading; its sub-bullets are carried in the draft and the notes.
- "met" means the ToR line matches the repo today (for a requirement: implemented and evidenced; for a scope statement: still true).
- "partly met" means some part is done and some part is missing.
- "not met" means no code or test behind it today.
- "obsolete" means later work replaced or contradicted the line.
- "unclear" means the line cannot be told met or not met as written, or no source was found either way.

## 2. ToR line-by-line assessment

Abbreviations: `TOR` = `docs/TERMS_OF_REFERENCE.md`; `README` = `README.md`; `UG` = `docs/USER_GUIDE.md`; `GUI` = `docs/GUI_REDESIGN_TERMS_OF_REFERENCE.md`; `ANDROID` = `docs/ANDROID_APP_TOR.md`; `cc` = `custom_components/kitchen_cooking_engine`.

| ID | ToR line (short) | Status | Source and evidence | Note / what would count as met |
| --- | --- | --- | --- | --- |
| T01 | §1 Purpose: local-first AI-assisted kitchen system using ingredients, equipment, time, recipes, optional temp sensors | partly met | (läst) README:8, UG:80-100; no Mealie/Grocy in code (grep in cc: mealie only unrelated recipe word, grocy none); no guest or time-constraint model (grep `guests` in cc python: none) | Ingredients, gear and probes are in; time constraints and local recipe-manager integration are not. Counts as met when the ToR names the repo's actual input model (shelf + appliances + recipe files) and the time-constraint part is either built or dropped. |
| T02 | §2 Vision: understands available ingredients | partly met | (läst) UG:1538-1597 (manual shelf), storage.py:32, api.py:1116; no automatic inventory input (TOR lines T33, T34 not built) | Counts as met when shelf is either declared the "good enough" manual inventory or automatic input exists. |
| T03 | §2 Vision: understands available gear | met | (läst) README:33-40, appliance_manager.py:29-37, `cc/appliances/` modules, `cc/features/` | Appliance records and feature catalog exist. |
| T04 | §2 Vision: knows user constraints (time, guests, assistance) | not met | (läst) grep `guests` in cc python: none; README:104 only portions 1-8; GUI:64-65 puts advanced meal planning out of scope | Counts as met when a cook or planning flow accepts guest count, time limits and helper time and uses them. |
| T05 | §2 Vision: finds or adapts recipes | met | (läst) README:94-112 (AI builder), README:329-373 and 998 (cut library 189+ international cuts, 198+ Swedish), UG:1273-1426 | Local recipe library plus AI adaptation exist. |
| T06 | §2 Vision: creates a time plan and step-by-step instructions | partly met | (läst) UG:1428-1536 (step guide, timers, parallel cooks); no phase time plan (grep `guests` none; GUI:64-65 out of scope) | Step instructions are met; a time plan is not. Counts as met when a multi-phase or backwards-from-serving time plan exists. |
| T07 | §2 Vision: uses temperature probes when relevant | met | (läst) README:42-92, UG:1492-1517 (probe subprocess), sensor.py | Probe path and recipe subprocess exist. |
| T08 | §2 Vision: works entirely locally (HA + local apps) | met | (läst) README:8, UG:97-99, manifest.json `iot_class: local_polling`; AI use is optional via a HA conversation agent (UG:1278-1299) | Local-first holds with optional opt-in AI. |
| T09 | §2 Ultimate goal example (dinner for 6, 3 menus, prep/helper windows, shopping list) | not met | (läst) README:94-112 (AI builder takes ingredients, style, cuisine, portions, complexity; returns 4 suggestions, not 3); UG:1259-1272 and no time-window input | Counts as met when a natural-language or structured request accepts guests and time windows and returns 3 menus with phased plans. |
| T10 | §3.1 Tip temperature | met | (läst) README:24-31 and 47-60, sensor.py, meater_setup.py | Probe tip temperature is read and shown. |
| T11 | §3.1 Ambient temperature | met | (läst) README:47-60, sensor.py attributes | Ambient temperature is supported where the probe exposes it. |
| T12 | §3.1 Dynamic ETA | met | (läst) sensor.py:1042 `_calculate_eta`, README:1001 | Rate-based ETA exists. |
| T13 | §3.1 Resting phase / carryover prediction | met | (läst) sensor.py:246, 601, 1135, 1232; services.yaml:107 `start_rest` | Rest timer and carryover data exist. |
| T14 | §3.1 Target by doneness | met | (läst) services.yaml:19 doneness options, services.yaml:1 `start_cook`, README:996, recipe KCE:CUT files under `cc/www/recipes/` | Doneness targets come from cut data. |
| T15 | §3.1 Notifications at key moments | met | (läst) README:432-481 (event list and notify/TTS config), sensor.py:771-853 `_send_notification`, config_flow.py:358-362 | Persistent, mobile push and TTS notifications exist. |
| T16 | §3.1 Works with MEATER+ via ESPHome BLE proxy, no cloud | met | (läst) README:78-92 and 678+, meater_setup.py, `meater*.yaml` at repo root; local BLE options also in README:42-77 | ESPHome BLE proxy configs and setup flow exist. |
| T17 | §3.2 Recipe Integration: use Mealie or similar local recipe manager | obsolete | (läst) no Mealie integration in cc (grep); recipe source is markdown under `cc/www/recipes/` (AGENTS.md:53-58, README:907-911); GUI:1442 chose own shelf; GUI:1365-1371 lists Mealie bridge as optional and unchecked | Work replaced a Mealie backend with file-driven recipe data. Proposed action in draft: replace with file-driven recipe library line. |
| T18 | §3.2 Recipe metadata: equipment, prep/cook time, tags, servings | partly met | (läst) `cc/recipes/models.py:94-140` has features, phases, probe target, ingredient/instruction fields; UG:1201-1213 (Ninja cards show servings, prep, cook, difficulty); cut files hold cut and method data | Recipe models and Ninja cards carry metadata; no unified recipe metadata set across all recipe types. Counts as met when one recipe model holds equipment, times, tags and servings for every recipe type, or the ToR line names the per-type fields. |
| T19 | §3.2 Select recipes manually or via AI suggestions | met | (läst) UG:1197-1426 (Ninja built-in, builder, AI builder), README:94-112 | Manual and AI selection exist. |
| T20 | §3.2 Import recipes from URLs automatically | not met | (läst) README:849-851 Phase 10 planned; GUI:1391-1396 unchecked; no fetch/import code found in cc | Counts as met when a URL import path exists and is tested. |
| T21 | §3.2 Imperfect inventory (manual + Grocy) | partly met | (läst) manual shelf: storage.py:32, api.py:1108-1186, UG:1538-1597; Grocy absent (grep in cc: none; README:852 lists external sync as future; GUI:1365-1371 Grocy read bridge unchecked) | Counts as met when Grocy is either built as an optional bridge or removed from the ToR line. |
| T22 | §3.2 Inventory is a hint, not strict truth | met | (läst) UG:1571-1583 (Mode A ignore shelf; Mode B/C), README:869-874 design principles | Shelf is optional and can be ignored. |
| T23 | §3.2 Short shopping lists if few items missing | met | (läst) UG:1599-1636, api.py:1188-1250, panel-class-template.js:930-979 and 4064-4105, Mode C in ai_recipe_builder.py:849-857 | Shopping list and HA export exist. |
| T24 | §3.2 Attach grocery photo to cook session | not met | (läst) README:849-851 planned; GUI:1399-1403 unchecked; no photo/upload code in cc python | Counts as met when a cook session stores and shows a grocery photo. |
| T25 | §3.2 Optional AI photo analysis later | not met | (läst) README:849-851, GUI:1399-1403, no vision/photo code in cc | Counts as met when photo analysis exists, or the line moves out of the current ToR into future scope. |
| T26 | §3.2 Ingredient Level 1 Compulsory | met | (läst) README:935, UG:1301-1354 ingredient selection, ai_recipe_builder.py:299-300 compulsory parameter | Compulsory ingredient marking exists. |
| T27 | §3.2 Level 2 Normal (default) | met | (läst) UG:1301-1354, README:935-936 | Normal selection is the default. |
| T28 | §3.2 Level 3 Available (shelf) | met | (läst) UG:1538-1597, storage.py:32, api.py:1116 | Shelf management exists. |
| T29 | §3.2 Mode A Ignore Shelf | met | (läst) UG:1571-1583, ai_recipe_builder.py:300 | Mode A exists. |
| T30 | §3.2 Mode B Cook Now | met | (läst) UG:1571-1583, ai_recipe_builder.py:834-847 (CRITICAL RULE, only available items) | Mode B exists. |
| T31 | §3.2 Mode C Cook Later with shopping list | met | (läst) UG:1571-1583 and 1603-1612, ai_recipe_builder.py:849-857 | Mode C exists and prepends a shopping list. |
| T32 | §3.2 Inventory: manual entry adds item | met | (läst) UG:1549-1559, api.py:1108-1186, storage.py:384-420 | Manual add/remove exists. |
| T33 | §3.2 Inventory: grocery photo (Phase 2) AI identifies and adds | not met | (läst) README:849-851, GUI:1399-1403, no photo code in cc | Counts as met when photo intake adds confirmed shelf items. |
| T34 | §3.2 Inventory: receipt scan OCR extracts and adds | not met | (läst) README:849-851, GUI:1399-1403, grep `receipt`/`OCR` in cc python: no match | Counts as met when receipt OCR intake exists and is tested. |
| T35 | §3.2 Inventory: item expires, auto-remove, log waste | not met | (läst) grep `expiry`/`expire`/`spoil` in cc: no expiry logic (only unrelated word in panel_data.py); GUI:1467 Option A con says "No expiry tracking" | Counts as met when shelf items carry expiry and removal/waste logging is tested. |
| T36 | §3.2 Inventory: item used in cook auto-deduct quantity | partly met | (läst) UG:1585-1597 post-cook checklist removes marked items from shelf; no quantity math on shelf items found in cc api.py:1108-1186 | Counts as met when cook completion deducts quantities automatically, or the ToR says manual post-cook removal. |
| T37 | §3.2 Inventory: item marked spoiled, remove and update expiry | not met | (läst) UG:1549-1559 only add/remove; no spoiled flag or expiry fields in storage.py:384-420 | Counts as met when spoiled marking and expiry updates exist. |
| T38 | §3.2 Gear: keep list of common kitchen equipment incl specialty | met | (läst) `cc/appliances/` (ninja_combi, delonghi_multifry, standard_oven, stovetop, microwave, custom), `cc/features/catalog.py`, README:976-984 | Appliance types and feature catalog exist. |
| T39 | §3.2 Gear: recipes declare required gear | met | (läst) `cc/recipes/models.py:94-114` `required_features`/`optional_features`; recipe matching in `cc/recipes/matcher.py`; api.py:512, 578 | Recipe models declare required and optional features. |
| T40 | §3.2 Gear: planner matches recipes to available gear | partly met | (läst) api.py:512 `/recipes/compatible` and 578 `/recipes/{id}/match`; tests/test_ai_appliance_context.py:36 test functions; no meal-planner flow | Counts as met when a planning flow uses gear matching end to end. |
| T41 | §3.2 Gear: missing gear does not block; alternatives allowed | unclear | (läst) `cc/recipes/models.py:120-121` has `alternative_appliances`; no test or doc found that shows alternatives offered when gear is missing | Needs a test or doc quote. Marked unclear until one is added or the line is dropped. |
| T42 | §3.2 Conversational Planning: natural language requests | not met | (läst) UG:1273-1426 AI builder uses structured ingredient/style/cuisine form; grep `conversational` in cc only internal code; no chat planning endpoint in api.py | Counts as met when a natural-language meal request path exists and is tested. |
| T43 | §3.2 Interprets ingredient availability | partly met | (läst) shelf and selected ingredients feed the AI prompt (UG:1301-1354, 1571-1583); no free-text parsing of a request | Counts as met when free-text requests are parsed to ingredients, or the line changes to structured input. |
| T44 | §3.2 Interprets gear availability | met | (läst) README:33-40, ai_recipe_builder.py appliance context, tests/test_ai_appliance_context.py | Appliance context is sent to AI generation. |
| T45 | §3.2 Interprets guest count | not met | (läst) grep `guests` in cc python: none; portions slider is 1-8 (README:104) | Counts as met when guest count is an input and affects suggestions. |
| T46 | §3.2 Interprets multiple time blocks | not met | (läst) no time-window input in UG:1259-1426; GUI:64-65 out of scope advanced meal planning | Counts as met when time blocks are accepted and used. |
| T47 | §3.2 Interprets cooking methods | met | (läst) README:101 (14 cooking styles), README:374-401 (methods), ai_recipe_builder.py cooking style parameters | Methods and styles are inputs to AI generation and probe cooks. |
| T48 | §3.2 Multi-Phase Timeline Support (solo prep, helper, serving) | not met | (läst) docs/USE_CASES.md UC1 and UC9 describe it; no implementation found in cc (grep no phase timeline/helper); GUI:64-65 out of scope | Counts as met when a cook produces a phased timeline with prep/helper/serve windows. |
| T49 | §3.2 Planner assigns tasks to phases | not met | (läst) no phase model beyond Ninja multi-phase appliance program (`cc/recipes/models.py:60-85` CookingPhase); no helper/serve assignment code | Counts as met when tasks are assigned to time phases. |
| T50 | §3.2 Returns 3 recipe/menu options with steps, phases, ingredients, shopping, equipment, timeline | partly met | (läst) README:94-112 returns 4 suggestions; UG:1390-1425 selection; Mode C shopping; no phases/timeline; gear comes from appliance context | Counts as met when 3 options include phases and timeline and are tested. |
| T51 | §3.2 Cook Session: recipes, ingredients snapshot, grocery photos, guests and servings, time limits, phase timeline, steps, probe | partly met | (läst) UG:1428-1536 (recipe, servings scaling, steps, probe subprocess), storage.py:28-31 (history, active cook); no grocery photos, guests, time limits or phase timeline | Counts as met when the listed missing fields exist or are removed from the ToR line. |
| T52 | §3.2 On cook completion ingredients auto-deducted | partly met | (läst) UG:1585-1597 manual checklist; no quantity deduction (api.py:1108-1186) | Counts as met when deduction is automatic or the line says manual. |
| T53 | §3.2 Cook logged to history | met | (läst) storage.py:28, 48-66, 66-105; UG:1638-1659 | Cook history is saved locally. |
| T54 | §3.2 User can rate/review cook | met | (läst) UG:1518-1529 (ease/result stars, notes), UG:1638-1685 (ratings/notes edit, delete), README:966 | Ratings and notes exist. |
| T55 | §3.2 Temperature Integration: support MEATER or other probes via ESPHome + HA | met | (läst) README:42-92 (hardware tables, HA and HACS and ESPHome), meater_setup.py, `meater*.yaml` | Multiple probe routes exist. |
| T56 | §3.2 Use tip + ambient sensor data for roasting, oven, internal tracking | met | (läst) sensor.py, README:24-31 and 47-60, UG:404-448 (monitoring view) | Tip and ambient data are used. |
| T57 | §3.2 Dynamic ETA model can be added later | obsolete | (läst) ETA is built now: sensor.py:1042, README:1001 | The word "later" is out of date. Draft removes it. |
| T58 | §3.2 Comprehensive temperature reference: proteins and cuts | met | (läst) `cc/www/recipes/` KCE:CUT files (AGENTS.md:53-58), README:329-373, README:928 and 998 (189 cuts, 198 Swedish cuts) | Cut reference data exists and is tested (tests/test_catalogue_rules.py; 253 tests passed on 2026-12-30). |
| T59 | §3.2 Doneness levels (6): rare to pulled/braised | met | (läst) services.yaml:19-48 lists rare, medium_rare, medium, medium_well, well_done, pulled and more; README:996 | Doneness set exists (and is larger than 6). |
| T60 | §3.2 Cooking methods: oven, stovetop, air fryer, sous vide, slow cooker, pressure cooker | met | (läst) README:374-401, services.yaml:50-73 method options, USE_CASES UC8 | Methods exist in data and service. |
| T61 | §3.2 Lovelace UI: step-by-step cooking view | met | (läst) UG:1477-1491 (step-by-step guide), README:879-881 panel and card | Step view exists. |
| T62 | §3.2 Ingredient checklist | met | (läst) UG:1432-1457 (full ingredients, scaled), UG:1477-1491 (step ingredient colors), README:951 | Ingredient list with step highlighting exists. |
| T63 | §3.2 Timeline | not met | (läst) UG:1477-1491 shows step number and step time only; no timeline view found in UG or panel docs; USE_CASES UC1/UC9 unbuilt | Counts as met when a cook view shows a timeline (multi-phase or backward plan). |
| T64 | §3.2 Probe temperature graph | met | (läst) README:911 mentions temperature graph in active-cook view; UG:404-448 monitoring view; sensor.py temperature history | Graph view is referenced and supported by sensor history. |
| T65 | §3.2 Shopping list integration | met | (läst) UG:1599-1636, api.py:1188-1250, panel-class-template.js:969-979 HA todo export | Built-in list plus HA todo export exist. |
| T66 | §3.2 Todo-list for prep tasks | not met | (läst) grep `todo` in cc only shopping list export (panel-class-template.js:969-979); no prep-task list generation | Counts as met when a prep todo-list is generated and shown. |
| T67 | §3.2 Cook history | met | (läst) UG:1638-1685, storage.py:28, 48-105 | Cook history exists. |
| T68 | §3.2 AI helper suggests recipes based on inventory, gear and time | partly met | (läst) README:94-112, UG:1273-1426 (ingredients, shelf, appliance context); no time-constraint input (grep `guests` none; README:104 portions only) | Counts as met when time constraints are part of the AI input, or removed from the line. |
| T69 | §3.2 AI adjusts recipes for available ingredients | met | (läst) ai_recipe_builder.py:833-857 shelf modes, UG:1571-1583, README:94-112 | AI prompt uses selected ingredients and shelf. |
| T70 | §3.2 AI suggests substitutions | unclear | (läst) no substitution prompt or UI found in cc python or UG index; tests do not cover it | Needs a source or test to show substitution advice. Marked unclear; counts as met when shown in the recipe flow and tested. |
| T71 | §3.2 AI helps plan multi-course meals | not met | (läst) GUI:64-65 puts multi-recipe coordination out of scope; no multi-course code in cc (grep `course` none) | Counts as met when multi-course planning exists. |
| T72 | §3.2 AI answers cooking questions in context | not met | (läst) UG:1273-1426 shows recipe generation only; no chat/Q&A endpoint in api.py | Counts as met when a cooking-question chat exists in context. |
| T73 | §3.2 AI coordinates timing across multiple dishes | not met | (läst) UG:1530-1536 parallel cooks run timers independently; no cross-dish timing logic found in cc | Counts as met when dishes are time-coordinated. |
| T74 | §4 Out of scope Phase 1: baking and pastry rules | obsolete | (läst) Phase 1 framing is stale: GUI:1254-1421 has its own phases 1-10; README:101 lists a Baking cooking style; README:855-858 still lists baking and pastry as future ideas; no baking module in cc | The line is not false about a baking module, but the Phase 1 boundary no longer describes the repo. Draft moves it to a future-scope line. |
| T75 | §4 Out of scope Phase 1: fermentation workflows | obsolete | (läst) Phase model stale (GUI:1254-1421); no fermentation code in cc; README:857 lists fermentation as future | Same reason as T74. Draft moves it to future scope. |
| T76 | §4 Out of scope Phase 1: sous vide profiles / slow cooking frameworks | obsolete | (läst) `sous_vide` and `slow_cooker` are built methods: services.yaml:70-71, README:374-401, USE_CASES UC8, cut-method files under `cc/www/recipes/` | Work contradicted the exclusion. |
| T77 | §4 Out of scope Phase 1: full automated pantry accuracy | met | (läst) shelf is optional and manual: UG:1538-1597, README:869-874; this scope statement still holds | Still true as a non-goal. |
| T78 | §4 Out of scope Phase 1: complex MEATER-style algorithms (predictions, rest modeling) | obsolete | (läst) ETA and rest/carryover are built: sensor.py:1042, 1135, 1232 | Work contradicted the exclusion. |
| T79 | §4 Out of scope Phase 1: AI grocery recognition from photos | met | (läst) not built; README:849-851 Phase 10 planned; GUI:1399-1403 unchecked | Still true as a non-goal. |
| T80 | §4 Out of scope Phase 1: receipt OCR | met | (läst) not built; GUI:1399-1403 unchecked; grep `receipt`/`OCR` in cc python: none | Still true as a non-goal. |
| T81 | §4 Out of scope Phase 1: label printing | met | (läst) no label code or doc found in cc; grep `label_print` none | Still true as a non-goal. |
| T82 | §4 Out of scope Phase 1: alternative probes (Combustion Inc, iGrill) | obsolete | (läst) README:42-92 lists Combustion Inc (HACS fork), iGrill (ESPHome), INKBIRD, Govee, ToGrill and generic HA sensors; `docs/ALTERNATIVE_TEMPERATURE_PROBES_RESEARCH.md` | Work contradicted the exclusion. |
| T83 | §5 Architecture: Home Assistant central coordinator, UI/Lovelace, automations, sensors | met | (läst) custom component with panel and sensor: `cc/__init__.py`, `cc/sensor.py`, manifest.json `dependencies: frontend, http, conversation`; README:636-670 | HA is the host. |
| T84 | §5 Recipe Backend (Preferred: Mealie) | obsolete | (läst) no Mealie integration in cc; recipe source is markdown under `cc/www/recipes/` (AGENTS.md:53-58, README:907-911); GUI:1365-1371 lists Mealie bridge as optional and unchecked | Replaced by file-driven recipes. |
| T85 | §5 Inventory / Gear Backend (Preferred: Grocy) | obsolete | (läst) own shelf JSON (storage.py:32, api.py:1108-1186) and own appliance manager (appliance_manager.py); GUI:1442 resolved to self-implemented shelf with optional bridges; Grocy bridge unchecked GUI:1365-1371 | Replaced by own shelf and appliance manager. |
| T86 | §5 AI Layer: structured context, ranked suggestions, plans, natural language | partly met | (läst) structured context and recipe suggestions exist (ai_recipe_builder.py, UG:1273-1426); no natural-language planning and no multi-step meal plan (grep `guests` none) | Counts as met when natural-language planning and plan building exist, or the line is narrowed to recipe generation. |
| T87 | §5 Open Source AI Options: RecipeLLM, Chefmate AI | obsolete | (läst) AI uses HA conversation agents (UG:1278-1299, README:114-132: Extended OpenAI Conversation, OpenAI, Nabu Casa, Ollama, Google); no reference to RecipeLLM or Chefmate in cc code | Replaced by HA conversation agent choice. |
| T88 | §5 Temperature Backend: ESPHome + BLE MEATER proxy, tip/ambient/battery/RSSI, graphs and ETA later | met | (läst) meater_setup.py, `meater*.yaml`, README:678+, sensor.py; graph and ETA exist (README:911, sensor.py:1042) | Backend exists; the word "later" is done. |
| T89 | §5 Architecture diagram includes Grill Buddy | obsolete | (läst) no Grill Buddy code in cc; README:867 lists it only as a related project; own cooking engine is in sensor.py | Diagram is out of date. |
| T90 | §6 Principle: local-first, no cloud dependence required | met | (läst) README:8, UG:97-99, manifest.json `iot_class: local_polling`; AI optional | Holds. |
| T91 | §6 Principle: low user workload, never require barcodes or excessive manual entry | met | (läst) README:872, UG:1538-1559 shelf is optional; no barcode requirement anywhere | Holds. |
| T92 | §6 Principle: inventory and gear progressively improved, not enforced | partly met | (läst) not enforced holds (UG:1571-1583); no progressive inventory capture (no photo/receipt code, grep; README:849-851 future) | Counts as met when shelf builds from cooks or intake over time, or the line drops "progressively improved". |
| T93 | §6 Principle: good enough ingredient accuracy, perfect pantry not required | met | (läst) README:869-874, UG:1571-1583 Mode A ignore shelf | Holds. |
| T94 | §6 Principle: inspiration over strict filtering, bias to available, creative ideas | met | (läst) README:94-112 (4 diverse suggestions, 14 styles, 102 cuisines), README:869-874 | Holds. |
| T95 | §6 Principle: flexible and expandable, modular | met | (läst) `cc/appliances/` modules, `cc/features/`, API views in api.py, file-driven recipe data (AGENTS.md:53-58), README:636-670 | Modular structure exists. |
| T96 | §6 Principle: kitchen-first, supports everyday indoor cooking | met | (läst) appliance types in UG:157-261 and README:976-984 (Ninja Combi, MultiFry, oven, stovetop, microwave); kitchen methods README:374-395 | Holds. |
| T97 | §6 Principle: human interaction first, natural language conversation and intuitive UI | partly met | (läst) UI panel, help buttons and troubleshooting exist (README:924-929, UG:1812-1910); no natural-language conversation path (grep `guests` none, no chat endpoint in api.py) | Counts as met when natural-language interaction exists, or the line is narrowed to intuitive UI. |
| T98 | §6 Principle: start simple, grow over time | unclear | (läst) no testable criterion found; it is a preference statement | Flagged for rewording. Needs a checkable meaning (for example: each release adds features without changing the recipe data format or user data files). |
| T99 | §6 Principle: open source preference, use existing tools where possible | met | (läst) built on Home Assistant, LitElement, PyYAML in tests (`.github/workflows/tests.yml:31`), README credits and LICENSE; code is BSD-3-Clause with restricted culinary data (README:1020-1029, LICENSING.md) | Holds as a preference. |
| T100 | §7 Data model: Recipes (via Mealie) | obsolete | (läst) recipe data is markdown under `cc/www/recipes/` (AGENTS.md:53-58, README:907-911); recipe models exist in `cc/recipes/models.py`; no Mealie code | Replaced by file-driven recipes and UnifiedRecipe. |
| T101 | §7 Data model: Ingredients (soft inventory via Grocy) | obsolete | (läst) own shelf JSON (storage.py:32, api.py:1108-1186); no Grocy code | Replaced by own shelf. |
| T102 | §7 Data model: Gear/equipment list | met | (läst) appliance_manager.py, `cc/appliances/`, config_flow.py, README:976-984 | Exists. |
| T103 | §7 Data model: Cook session structure | met | (läst) storage.py:28-33 (history, preferences, active recipe cook, shelf, shopping), sensor.py session attributes | Exists. |
| T104 | §7 Data model: Time planning model | not met | (läst) no time-planning model in cc; grep `guests` none; GUI:64-65 out of scope advanced meal planning | Counts as met when a time-planning data model exists and is used. |
| T105 | §7 Specification: Conversation planner specification | not met | (läst) no conversation planner spec in docs; grep `conversational` in docs and cc only internal mentions; USE_CASES.md has scenarios but no planner spec | Counts as met when a planner spec exists, or the line is moved to future scope. |
| T106 | §7 Specification: AI prompt structure for menu planning | partly met | (läst) recipe prompts exist in ai_recipe_builder.py (style, cuisine, language, shelf modes); no menu-planning prompt found | Counts as met when a menu-planning prompt spec exists. |
| T107 | §7 Specification: Temperature reference tables (proteins, cuts, doneness, methods) | met | (läst) `cc/www/recipes/` KCE:CUT and KCE:CUT_METHOD files (AGENTS.md:53-58), README:329-401; tests validate catalogue rules (tests/test_catalogue_rules.py) | Exists and tested. |
| T108 | §7 UI: Basic Lovelace UI layout | met | (läst) panel and `custom:kitchen-cooking-card` (README:879-881, UG:262-287), manifest.json and `cc/www/` | Exists. |
| T109 | §7 UI: Step-by-step cooking view | met | (läst) UG:1477-1491 | Exists. |
| T110 | §7 UI: Ingredient checklist | met | (läst) UG:1432-1457, 1477-1491 | Exists. |
| T111 | §7 UI: Shopping list view | met | (läst) UG:1599-1636, panel-class-template.js:4064-4105 | Exists. |
| T112 | §7 Integrations: Mealie (recipes) | obsolete | (läst) no Mealie code in cc; file-driven recipes (AGENTS.md:53-58, README:907-911) | Not an integration. |
| T113 | §7 Integrations: Grocy (inventory) | obsolete | (läst) no Grocy code in cc; own shelf (storage.py:32, api.py:1108-1186) | Not an integration. |
| T114 | §7 Integrations: Home Assistant sensors | met | (läst) `cc/sensor.py`, manifest.json dependencies, README:483-586 service docs | Exists. |
| T115 | §7 Integrations: Grill Buddy (temperature cooking) | obsolete | (läst) no Grill Buddy code in cc; own engine in sensor.py; README:867 link only | Not an integration. |
| T116 | §7 Optional: Probe integration (MEATER+) | met | (läst) meater_setup.py, `meater*.yaml`, README:678+ | Exists. |
| T117 | §7 Optional: ETA logic for roast cooking | obsolete | (läst) ETA is core for all cooks now: sensor.py:1042, README:1001 | No longer optional or roast-only. |
| T118 | §8 Success: user asks for dinner for 6 with 2h prep and limited ingredients; suggest 3 menus | not met | (läst) no natural-language request path (UG:1273-1426 structured form); no guest or time input (grep `guests` none); AI returns 4 suggestions (README:94-112) | Counts as met when that request works end to end and is tested. |
| T119 | §8 Success: returns three plausible menus matching available ingredients | partly met | (läst) AI returns 4 suggestions using selected ingredients and shelf (README:94-112, UG:1571-1583); no menu constraint set | Counts as met when 3 menus are returned under the stated constraints. |
| T120 | §8 Success: matches available gear | met | (läst) appliance context in AI generation (README:33-40, ai_recipe_builder.py), tests/test_ai_appliance_context.py | Gear matching exists for AI recipes and recipe match API (api.py:512, 578). |
| T121 | §8 Success: matches time constraints | not met | (läst) no time-constraint input found (grep `guests` none; README:104 portions only) | Counts as met when time constraints are accepted and affect results. |
| T122 | §8 Success: matches number of guests | not met | (läst) no guest count input; servings slider is 1-8 (README:104) | Counts as met when guest count is an input and affects results. |
| T123 | §8 Success: select one menu/recipe | met | (läst) UG:1390-1426 selection and start of a suggestion | Exists. |
| T124 | §8 Success: see the steps | met | (läst) UG:1428-1491 | Exists. |
| T125 | §8 Success: see what to buy (shopping list) | met | (läst) UG:1571-1583 Mode C, UG:1599-1636 shopping list | Exists. |
| T126 | §8 Success: see what gear is needed | partly met | (läst) UG:1432-1457 recipe overview lists description, time, ingredients, steps; gear is shown in the appliance path and appliance setup, not as a recipe gear list | Counts as met when the recipe view lists required gear. |
| T127 | §8 Success: follow plan in a Lovelace UI | met | (läst) README:879-881 panel and card, UG:1428-1536 | Exists. |
| T128 | §8 Success: optional monitor temperature with probes | met | (läst) UG:1492-1517 probe subprocess, README:42-92 | Exists. |
| T129 | §8 Success: ingredients auto-deducted on completion | partly met | (läst) UG:1585-1597 manual checklist; no quantity deduction (api.py:1108-1186) | Counts as met when deduction is automatic or the line says manual. |
| T130 | §8 Success: no barcodes and minimal data entry | met | (läst) README:872, no barcode requirement; shelf optional (UG:1538-1559) | Holds. |
| T131 | §9 Future: Baking modules (proofing, bread temp, oven alerts, timers) | not met | (läst) README:855 lists Baking as future idea; no baking module in cc | Planned, not built. Counts as met when built and tested. |
| T132 | §9 Future: Pastry modules | not met | (läst) docs/FEATURE_REQUIREMENTS.md:89-102 lists pastry as Phase 2+; no pastry code in cc | Planned, not built. |
| T133 | §9 Future: Fermentation workflows | not met | (läst) README:857 lists fermentation as future idea; no fermentation code in cc | Planned, not built. |
| T134 | §9 Future: Slow cooking and sous vide (8-24h, low holds, overnight safety, power failure, braising, sous vide profiles) | partly met | (läst) `sous_vide` and `slow_cooker` methods and cut-method files exist (services.yaml:70-71, README:374-401, USE_CASES UC8); no overnight safety or power-failure detection found in cc | Counts as met when long-cook safety and hold features exist, or the line is narrowed to methods that exist. |
| T135 | §9 Future: AI-powered grocery recognition (receipt OCR, photo, verification, auto-add, labels) | not met | (läst) README:849-851 Phase 10 planned; GUI:1391-1405 unchecked; no code in cc | Planned, not built. |
| T136 | §9 Future: Alternative temperature probes (Combustion 8 sensors, ML prediction) | partly met | (läst) README:42-92 supports Combustion Inc through a HACS fork, iGrill via ESPHome, and any HA sensor; no use of the 8 sensors or predictive ML in cc | Counts as met when that probe data is used beyond plain sensor entities, or the line is narrowed. |
| T137 | §9 Future: Advanced cooking algorithms (complex predictions, rest modeling, ETA, multi-probe coordination) | partly met | (läst) ETA, rest and carryover built (sensor.py:1042, 1135, 1232, README:1001); no ML prediction in cc; HA multi-probe coordination not confirmed (Android app supports up to 4 probes: UG:1917-1971) | Counts as met when predictions and multi-probe coordination exist, or the line is narrowed to built parts. |
| T138 | §9 Future: Smart dietary preferences (allergen, restrictions, nutrition, calories) | partly met | (läst) 14 cooking styles include Vegetarian and Vegan and Low Carb (README:101); `cc/recipes/models.py:20-34` has DietaryTag values; no allergen, nutrition or calorie code in cc (grep) | Counts as met when allergen/nutrition features exist, or the line is narrowed. |
| T139 | §9 Future: Multi-recipe coordinated meal planning | not met | (läst) GUI:64-65 puts multi-recipe coordination out of scope; no code in cc; parallel cooks run independently (UG:1530-1536) | Counts as met when multi-recipe timing and resource planning exist. |
| T140 | §10 Open Source Resources: list names the tools the project builds on | obsolete | (läst) TOR:506-526 lists Mealie, Grocy, RecipeLLM, Chefmate, Grill Buddy as core; repo integrates none of them (grep in cc: mealie/grocy/grillbuddy absent); README:861-867 lists Mealie/Grocy/Grill Buddy only as related projects; actual stack is HA + LitElement + HA conversation agents (manifest.json, UG:1278-1299) | The list is a reference list, not current dependencies. Proposed action: rewrite as related projects or move out of the ToR. |
| T141 | §11 Document history and version header | obsolete | (läst) TOR:5 header says Version 1.1 while TOR:533 has a 1.2 row; last history row is 2026-03-16 (TOR:533); no entries for work after v0.5.5.x | Out of date. Proposed action: bump to draft 2.0 with a history row when Roos approves. |
| T142 | §12 Appendix: related document paths exist | partly met | (läst) TOR:537-541 lists FEATURE_REQUIREMENTS.md, ALTERNATIVE_TEMPERATURE_PROBES_RESEARCH.md and STATUS.md; first two exist under docs/; `STATUS.md` not found at repo root (ls) | Counts as met when STATUS.md exists or is removed from the list. |

### Status counts

Total ToR lines counted: **142** (T01 to T142).

| Status | Count |
| --- | --- |
| met | 67 |
| partly met | 24 |
| not met | 29 |
| obsolete | 19 |
| unclear | 3 |

Checks run on 2026-12-30: `~/.local/bin/pytest tests -q` -> `253 passed, 1460 subtests passed in 83.22s` (testat). `gh issue list --state open --limit 100 --json number,title` -> `[]` (testat). Latest `main` workflow runs `Tests` and `Hassfest` -> `success` (testat). Latest stable release is `v0.11.1.5` (Release 0.11.1.5, 2026-12-22) and the newest prerelease is `v0.11.1.8.dev20261229050248` (2026-12-29); manifest version is `0.11.10` (läst, gh release list and manifest.json).

## 3. Updated ToR draft v2.0 (proposal for Roos)

This is a proposal. Each D-line says what it replaces: stays, changes or goes relative to the old T-lines. Every line is marked with its evidence or as a decision that needs Roos. No line here changes `docs/TERMS_OF_REFERENCE.md` until Roos says yes (U1).

### Purpose and scope

- **D01 Purpose (changes T01, T02).** KCE is a local-first, optionally AI-assisted kitchen cooking system for Home Assistant. It uses the ingredients the user selects or keeps on the shelf, the user's configured appliances, a local recipe library, and optional temperature probes. Evidence: (läst) README:8, UG:80-100, manifest.json. Proposed text removes "time constraints" and "local recipe managers" unless built (see D13 and road item S1).
- **D02 Multi-appliance support (new, candidate C1).** Supported appliance types today are MEATER probe, Ninja Combi SFP700EU, De'Longhi MultiFry, standard oven, stovetop, microwave and custom appliances. Evidence: (läst) UG:157-261, `cc/appliances/`, README:976-984.
- **D03 Probe cooking path (stays T10-T16, T55-T60, T116, T117).** For a cut and doneness, KCE reads tip and ambient temperature, calculates dynamic ETA, predicts rest and carryover, fires key-moment notifications, and logs history. Evidence: (läst) sensor.py:246, 601, 1042, 1135, 1232, README:1001, UG:288-479.
- **D04 Probe hardware (changes T82, candidate C13).** KCE reads any Home Assistant sensor entity with a numeric temperature. Listed routes include MEATER/MEATER+ via ESPHome or local BLE, INKBIRD, Govee, ToGrill, ThermoPro, Chef iQ, Combustion Inc, iGrill/Weber and generic BLE probes. Evidence: (läst) README:42-92, `docs/ALTERNATIVE_TEMPERATURE_PROBES_RESEARCH.md`.
- **D05 Recipe data source (changes T17, T84, T100, T112; sends Mealie backend lines out).** Recipes, cuts, doneness and methods live in markdown files under `cc/www/recipes/` using KCE:CUT and KCE:CUT_METHOD tags. `kitchen-cooking-panel.js` is generated and not committed. Evidence: (läst) AGENTS.md:53-58, README:907-911.
- **D06 AI recipe builder (changes T42, T43, T68, T69; candidate C3).** Optional AI generation uses a user-chosen Home Assistant conversation agent with a backup agent. Inputs are ingredients (including compulsory Level 1), shelf items, appliances, cooking style (14), cuisines (102), complexity (1-5), portions (1-8), language and measurement system. It returns four suggestions; users can save for later, cook with steps, or start from a MEATER cut shortcut. Evidence: (läst) README:94-170, UG:1273-1426, api.py:690-1050, `cc/recipes/models.py:20-34`.
- **D07 Shelf and shopping (changes T21, T23, T26-T37).** Optional manual shelf with locations (fridge, larder, freezer, spices), ingredient levels, cooking modes A/B/C, shopping list, HA todo export, and a manual post-cook removal prompt. Evidence: (läst) UG:1538-1636, storage.py:32-33, api.py:1108-1250, panel-class-template.js:969-979.
- **D08 Cook flows and history (stays T51-T54, T61-T67; changes T36, T52; candidates C2, C8, C9).** One recipe cook flow serves Ninja Combi built-in recipes, the Ninja recipe builder, and AI recipes. It has an overview, serving scaling, step guide with ingredient highlighting, timers, optional probe subprocess, ratings, notes and history. Parallel recipe cooks and cross-device active cook visibility exist. Evidence: (läst) UG:1197-1685, README:962-975, storage.py:28-33.
- **D09 Languages and measurements (new, candidate C4).** Panel and AI output support English, Swedish and Danish. Measurement systems are US, UK, Swedish and Danish. Evidence: (läst) const.py:216-217, UG:1687-1727, `cc/i18n/`, `cc/measurements.py`, README:941-956.
- **D10 Standalone Android app (new, candidate C11).** The repo also holds an Android app in alpha with its own ToR. It is not part of the HA integration release unless Roos says so. Evidence: (läst) ANDROID:1-20, UG:1912-1998, `android/`.
- **D11 Notifications and visual alerts (stays T15; candidate C7).** KCE sends persistent, mobile push and TTS notifications and fires named events. It can drive an RGB indicator light. Evidence: (läst) README:432-481, sensor.py:771-853, config_flow.py:358-362.
- **D12 Panel extras (new, candidate C15).** KCE registers a Lovelace card automatically on startup, shows contextual help buttons, and shows named setup error messages. Evidence: (läst) README:924-929, UG:1812-1910.
- **D13 Out of scope for this release (changes T74-T82; proposed).** Unless Roos decides otherwise: grocery photo, receipt OCR, barcode scanning, label printing; live Mealie or Grocy backend or bridge; free-text dinner-party planning with guests, helper time and phased timelines; multi-course or multi-recipe coordination; baking, pastry and fermentation modules; allergen, nutrition and calorie tracking; complex ML predictions. Evidence for what is not built: T24, T25, T33, T34, T35, T37, T42-T50, T66, T71-T73, T104-T106, T118-T122, T131-T133, T135, T138, T139. These lines are proposed to move to D26 future scope, not deleted without Roos's yes.

### Architecture and data

- **D14 Home Assistant host (stays T83).** KCE is a Home Assistant custom integration with a panel, a sensor entity, services and HTTP views. Evidence: (läst) manifest.json, `cc/__init__.py`, `cc/sensor.py`, `cc/api.py:58-91`.
- **D15 Local storage (changes T85, T101, T113).** Data is stored in local JSON files under `<config>/.storage/kitchen_cooking_engine/`: `cook_history.json`, `user_preferences.json`, `ai_settings.json`, `active_recipe_cook.json`, `shelf_inventory.json`, `shopping_list.json`. Evidence: (läst) storage.py:37-43 for the folder path, storage.py:28-33 for file names. Note: UG:1895-1898 says a flat `<config>/.storage/kitchen_cooking_engine_*.json` path, which disagrees with storage.py; listed as a doc fix in S9.
- **D16 AI layer (changes T86, T87).** AI generation calls the configured HA conversation agent (for example Extended OpenAI Conversation, OpenAI, Nabu Casa, Ollama, Google) with structured context and returns recipe objects. Evidence: (läst) README:114-132 (Nabu Casa example), UG:1278-1299, ai_recipe_builder.py, api.py:690-1050.
- **D17 No external recipe or inventory backend in the current release (sends T84, T85, T87, T89, T112, T113, T115, T140 out or to future scope).** Mealie, Grocy and Grill Buddy are not integrated today. Grocy and Mealie bridges are optional and unchecked in GUI:1355-1371 and README:852. Evidence: (läst) grep in cc shows no mealie, grocy or grillbuddy integration code.
- **D18 Design principles (stays T90-T96, T99; changes T97, T98).** Local-first; low user workload; shelf and gear are hints; inspiration over strict filtering; kitchen-first; modular; open source where it fits. Reword T98 to a checkable rule, for example: every release leaves existing recipe files and stored user data readable without migration. Reword T97 to "intuitive UI with help at the point of use" unless natural language is built. Evidence: (läst) README:869-874, UG:80-100, AGENTS.md:53-58.
- **D19 Licence split (new, candidate C16).** Code is BSD-3-Clause; culinary research data under `www/recipes/`, `www/cuisines/` and `docs/recipe_research/` is not open source and may not be redistributed outside the project context. Evidence: (läst) README:1020-1029, LICENSING.md.
- **D20 Data models and services (changes T100-T104, T114, T116; sends T105, T106 out).** UnifiedRecipe, CookingPhase, DietaryTag, appliance records, cook history, shelf items and shopping items exist. Services are `start_cook`, `stop_cook`, `start_rest`, `complete_session`, `set_notes`, `set_target`, `start_simple_probe_cook` and `start_multi_appliance_cook`. Evidence: (läst) `cc/recipes/models.py:20-140`, storage.py:28-33, services.yaml, UG:1729-1811.
- **D21 REST API (new).** KCE registers HTTP views for history, preferences, appliances, recipe matching, AI recipes, shelf, shopping list and active recipe cooks. Evidence: (läst) api.py:58-91 and URL definitions at api.py:108-1197.
- **D22 Success criteria for this release (changes T118-T130).** A user can start a probe cook for a cut and doneness and see ETA, rest and notifications; browse the cut library; generate AI recipes from selected and shelf ingredients and an appliance; follow a step guide with timers and probe subprocess; keep a shelf and shopping list; and see, rate and restart cook history. Evidence: (läst) UG:288-479, 1197-1685, README:94-112, 996-1002.
- **D23 Tests and CI gates (new).** `tests/` holds 31 test files; `pytest tests -q` gives 253 passed and 1460 subtests passed on 2026-12-30; CI runs tests and Hassfest on pushes to main (`.github/workflows/tests.yml`, `.github/workflows/hassfest.yml`, `gh run list`). Evidence: (testat) command output 2026-12-30, `.github/workflows/tests.yml:13-47`.
- **D24 Documentation set (changes T141, T142).** The docs that describe current behaviour are `README.md`, `docs/USER_GUIDE.md`, `docs/USE_CASES.md`, `docs/FEATURE_REQUIREMENTS.md` and the per-area docs; this ToR draft replaces the stale original ToR. `STATUS.md` does not exist and must be added or removed from the list. Evidence: (läst) ls repo root and docs, TOR:537-541.
- **D25 Change rule for the ToR (new).** A ToR line must be checkable against a file, test, release or issue. A line that cannot be checked is reworded or moved out. A change to the ToR needs Roos's yes. Evidence: (läst) framework FRAMEWORK.md source-label rule and U1/U3 from Roos 2026-12-30.
- **D26 Future scope (changes T74-T82, T131-T139; proposed).** Keep as future ideas, not release scope: baking and pastry; fermentation; long-cook safety and power-failure alerts; grocery photo and receipt OCR; barcode and label printing; Mealie/Grocy bridges; natural-language dinner-party planning with guests and time phases; multi-course coordination; allergen, nutrition and calorie tracking; complex ML predictions and multi-probe coordination. Evidence: (läst) README:844-858, GUI:1355-1421, docs/FEATURE_REQUIREMENTS.md:89-120, TOR:429-502.

## 4. Work built outside the ToR (candidates to add)

Each candidate is work the repo does today that the old ToR does not record. Status for each: proposed candidate, decision needed from Roos (add to ToR or leave out).

| ID | Candidate | Where it lives | Source | Decision |
| --- | --- | --- | --- | --- |
| C1 | Multi-appliance management and appliance feature catalog (Ninja Combi, MultiFry, oven, stovetop, microwave, custom; 30+ features; feature notes) | `cc/appliance_manager.py`, `cc/appliances/`, `cc/features/catalog.py`, config_flow.py, UG:157-261 | (läst) README:976-984, tests/test_ai_appliance_context.py | Add to ToR or leave out |
| C2 | Ninja Combi SFP700EU support: 12 modes, 32 built-in recipes, recipe builder, MEATER probe subprocess | `cc/ninja_combi_data.py`, `cc/ninja_combi_recipe_builder.py`, UG:1197-1272 | (läst) README:402-430, `docs/NINJA_COMBI_GUIDE.md` | Add or leave out |
| C3 | AI Recipe Builder details: 14 styles, 102 cuisines, complexity 1-5, portions 1-8, 4 suggestions, save for later, MEATER cut shortcut, backup agent, cancel and retry | `cc/ai_recipe_builder.py`, `cc/ai_recipe_data.py`, `cc/www/cuisines/`, UG:1273-1426 | (läst) README:94-195, api.py:641-1050, tests/test_ai_*.py | Add or leave out |
| C4 | Multilingual panel and AI output (en, sv, da), four measurement systems (US, UK, Swedish, Danish), serving-size scaling | `cc/i18n/`, `cc/measurements.py`, const.py:216-217, UG:1459-1476, 1687-1727 | (läst) README:941-956, tests/test_i18n.py, tests/test_measurements.py | Add or leave out |
| C5 | Swedish and Danish cooking data: Swedish cut profiles, Livsmedelsverket data tree, Danish catalog labels and cuisines | `cc/www/recipes/` Styckesprofil sections, `cc/catalog_metadata.json`, UG:369-390, 843-901, 1687-1727 | (läst) README:913-928, scripts/check_swedish_profiles.py, tests/test_catalog_localization.py | Add or leave out |
| C6 | File-driven recipe research library: KCE:CUT and KCE:CUT_METHOD files, cuisine profiles (102), occasions and related cuts, validation scripts | `cc/www/recipes/`, `cc/www/cuisines/`, `scripts/oldest_cuts.py`, `scripts/check_swedish_profiles.py`, tests | (läst) AGENTS.md:53-58, README:907-911, UG:954-1196, tests/test_catalogue_rules.py, tests/test_occasions.py | Add or leave out |
| C7 | Notifications and alerts: persistent, mobile push, TTS, RGB indicator light, named events | sensor.py:771-853, config_flow.py:358-362, README:432-481 | (läst) sensor.py, config_flow.py, README:432-481 | Add or leave out |
| C8 | Parallel recipe cooks, cross-device active cook visibility, ongoing cooks badge | api.py:97-148 ActiveRecipeCookView, storage.py:31, UG:1530-1536 | (läst) README:962-975, UG:1530-1536 | Add or leave out |
| C9 | Cook history extras: save for later, hide cooked/saved filters, restart, notes edit, delete | UG:1638-1685, storage.py:28, panel-class-template.js | (läst) README:889-895, UG:1638-1685 | Add or leave out |
| C10 | HA shopping list export and post-cook shelf update prompt | panel-class-template.js:969-979, 4064-4105, UG:1585-1636 | (läst) UG:1585-1636, tests not found for the panel todo export | Add or leave out |
| C11 | Standalone Android app (alpha) with own ToR | `android/`, `docs/ANDROID_APP_TOR.md`, UG:1912-1998 | (läst) ANDROID:1-20, 257-265, UG:1912-1998 | Add as sibling project or leave out of KCE ToR |
| C12 | View Assist voice blueprint | `cc/blueprints/`, README:587-626 | (läst) README:587-626, `docs/VIEW_ASSIST_INTEGRATION.md`; GUI:1611-1613 records that the old dashboard was removed | Add or leave out |
| C13 | Probe hardware support beyond MEATER: many HA and HACS and ESPHome integrations, generic temperature sensor entity | README:42-92, `docs/ALTERNATIVE_TEMPERATURE_PROBES_RESEARCH.md`, meater_setup.py | (läst) README:42-92 | Add or leave out |
| C14 | Test and release tooling: emulators, CI workflows for tests, Hassfest, HACS validation, test release, prerelease cleanup, APK build; actionlint binary | `meater-emulator/`, `halted-ble-server-dev/`, `halted-udp-server-dev/`, `scripts/`, `.github/workflows/` | (läst) repo root listing, `.github/workflows/` files, `docs/MEATER_BLE_EMULATOR.md` | Add or leave out |
| C15 | Custom Lovelace card auto-registration, contextual help buttons, named setup error messages | README:924-929, UG:1812-1910, `cc/www/panel-class-template.js` | (läst) README:924-929, UG:1812-1910 | Add or leave out |
| C16 | Licence split: BSD-3-Clause code and restricted culinary research data | README:1020-1029, LICENSE, LICENSING.md, THIRD_PARTY_NOTICES.md | (läst) README:1020-1029, LICENSING.md | Add or leave out |

Candidate count: **16** (C1 to C16).

## 5. Road to the first finished stable release

Each item is either a task or a question for Roos. Questions are decisions, not tasks. Items marked "needs candidate" point to section 4. Evidence is cited for every item.

| ID | Item | Type | Source | ToR coverage |
| --- | --- | --- | --- | --- |
| S1 | Read ToR draft v2.0 (D01-D26) line by line and say stay, change or go for each line, including D13 out-of-scope and D26 future scope | Question for Roos | (läst) T01-T142, D01-D26, TOR:5, 527-541 | This note; replaces old ToR lines |
| S2 | Decide each candidate C1-C16: add to ToR or leave out | Question for Roos | (läst) section 4, C1-C16 | Needs candidate (all 16 are outside old ToR or only partly in it) |
| S3 | Rewrite `docs/TERMS_OF_REFERENCE.md` to the approved v2.0, update version header and history, fix `STATUS.md` reference | Task after S1 | (läst) TOR:5, 527-541; T141, T142 | Covered after S1 |
| S4 | Decide whether stable must implement the original Phase 1 dinner-party success criteria (free-text request, guests, time blocks, 3 menus) or adopt the narrower D22 success criteria | Question for Roos | (läst) TOR:399-427; T42-T50, T104-T106, T118-T122; D22 | Partly; needs Roos decision |
| S5 | Decide whether Grocy/Mealie read bridges (GUI Phase 8e) are in stable scope or future | Question for Roos | (läst) GUI:1355-1371 unchecked; README:852; T21; D17 | Needs candidate / decision |
| S6 | Decide whether grocery photo, receipt OCR, barcode and label printing (GUI Phase 10b) are in stable scope or future | Question for Roos | (läst) GUI:1387-1405; README:849-851; T24, T25, T33, T34, T35, T135 | Mostly not in old ToR as Phase 1 (some are out-of-scope lines); decision needed |
| S7 | Decide whether the first stable release includes the Android app or only the HA integration; Android has alpha gaps (permission rationale dialog, signed release APK, real-device end-to-end) | Question for Roos | (läst) UG:1978-1990; ANDROID:5-7, 257-265; TOR has no Android line | Needs candidate C11 |
| S8 | Decide which GUI Phase 9 polish items are required for stable (mobile audit, visual refinement, edge cases, performance, user acceptance testing) | Question for Roos | (läst) GUI:1372-1386 unchecked items | Not in old ToR; candidate C1/C15 context |
| S9 | Update stale docs and pointers that contradict the repo: README:12 and 879 status text and version v0.9.0.0; GUI:6, 1307, 1321 marks Phase 7 and 8 NOT STARTED although built (README:935-956); ANDROID:7 status Planning; AGENTS.md:3 and REPO_FRAMEWORK.md:3 say framework v0.1.11 while partnership is v0.1.12 (`VERSION_TRACKER.md`, `framework/FRAMEWORK.md`); UG:1895-1898 storage path text disagrees with storage.py:37-43 | Task | (läst) README:12, 844-852, 879, 935-956; GUI:6, 1307, 1321; ANDROID:7; AGENTS.md:3; REPO_FRAMEWORK.md:3; R00S/buffy-partnership VERSION_TRACKER.md and framework/FRAMEWORK.md | Covered by D24; requires no Roos decision except where wording states status |
| S10 | Resolve open items in `docs/TO_FIX_LATER.md` 1, 3 and 4: duplicate `COMMON_INGREDIENTS`, legacy "Data applied to cooking_data.py" headings (about 200 files plus `docs/USER_GUIDE.md` around line 810), and `meater_experimental`/`EXP_TREE` naming. Item 2 (three failing catalog localization tests) passed on 2026-12-30 (253 passed) and should be checked against the code before closing | Task | (läst) docs/TO_FIX_LATER.md:1-26; (testat) pytest 2026-12-30 | Not in old ToR; quality debt before stable |
| S11 | Triage the `fahrenheit_fixes` PR branch Tests failure from 2026-12-29 (main is green) and fix or close it before release | Task | (testat) `gh run list` 2026-12-30 shows `Tests` failure on branch `fahrenheit_fixes` at 2026-12-29T22:50Z, while latest `main` `Tests` and `Hassfest` succeeded; open issues `[]` | Not in old ToR; release readiness |
| S12 | Decide the stable version and release timing. Manifest is 0.11.10; latest stable release is v0.11.1.5; latest prerelease is v0.11.1.8.dev20261229050248; the release workflow has a stable option that uses the manifest version and can mark latest | Question for Roos, then Task | (läst) manifest.json; (testat) `gh release list` 2026-12-30; (läst) `.github/workflows/create-test-release.yml:7-15, 81-100` | Not in old ToR; release process |
| S13 | Do the skipped record steps for this research save: add a branch timeline line, bump version in `manifest.json`, `__init__.py` and `const.py` per ritual step 5, and decide whether a `BACKLOG.md` is wanted for KCE | Task | (läst) `framework/rituals/self-research/ritual.md` step 5; CHORES.md; AGENTS.md:3; this note header records the skip per Roos brief | Not in ToR; process record |
| S14 | Settle the three unclear lines T41 (gear alternatives), T70 (AI substitutions) and T98 (start simple): add a test or doc, or reword them in the v2 ToR | Task after S1 | (läst) T41, T70, T98, D18 | Covered |
| S15 | Align `docs/USE_CASES.md` and `docs/FEATURE_REQUIREMENTS.md` with the approved ToR: mark which use cases and features are implemented, which are future, and link to the v2 ToR. Many checkboxes in FEATURE_REQUIREMENTS are unchecked although features exist today | Task after S1 | (läst) docs/USE_CASES.md summary table and sections; docs/FEATURE_REQUIREMENTS.md:89-120 and checkbox sections | Covered by D24 |

### Prior attempts and failures recorded in the repo

These lines exist so a future agent does not repeat a failed path (U4).

- **View Assist dashboard removed.** Versions v0.5.0.71-73 created broken HA sidebar panels instead of proper View Assist views and were removed. Blueprint kept. Evidence: (läst) (läst) GUI:1611-1613, README:587-626.
- **Cut cycle 0.11.8 tool gap.** The subagent tool was not available inside the first agent, so fresh Planner/Researcher/Reviewer subagents could not be started there; the Top agent wrote the plan and edits and a fresh Reviewer ran later with `spawn_agents`. Evidence: (läst) (läst) docs/old-branch-timelines/main-0.11.8.x.md:33.
- **Cut cycle 0.11.4 source outage and mismatches.** Reviewer rounds 2-3 were withheld on a web-tool outage and curl was used; round 3 found source-text mismatches that were fixed and confirmed in round 4. Evidence: (läst) (läst) docs/old-branch-timelines/main-0.11.4.x.md.
- **Framework pointer drift.** Main 0.11.2 and 0.11.3 moved KCE to framework v0.1.1 and v0.1.2, then main 0.11.10 moved pointers to v0.1.11; the partnership repo is now v0.1.12 (`VERSION_TRACKER.md`), so the pointers are stale again. Evidence: (läst) (läst) docs/old-branch-timelines/main-0.11.2.x.md, main-0.11.3.x.md, docs/main-0.11.10.x.md, R00S/buffy-partnership/VERSION_TRACKER.md.
- **Stale test-failure note.** `docs/TO_FIX_LATER.md` item 2 says three catalog localization tests fail, but the full test run on 2026-12-30 passed 253 tests. Check before spending time on it. Evidence: (läst) (läst) docs/TO_FIX_LATER.md:11-15; (testat) pytest 2026-12-30.
- **One PR branch test failure.** `fahrenheit_fixes` had a `Tests` failure on 2026-12-29 while `main` passed. Whether that branch is still wanted is unknown. Evidence: (läst) (testat) `gh run list` 2026-12-30.

## 6. What we now know and what we still do not know

**What we know:**

- `docs/TERMS_OF_REFERENCE.md` is the stale original KCE ToR (v1.1 header, last history row 1.2 on 2026-03-16). It describes Mealie, Grocy and Grill Buddy backends, a conversational dinner-party planner, and a Phase 1 boundary that the repo has passed. Evidence: (läst) TOR:5, 527-541; T17, T84, T85, T89.
- The repo today is a Home Assistant custom integration with its own file-driven recipe library, multi-appliance support, AI recipe builder via HA conversation agents, optional shelf and shopping list, cook flows with history, three languages, four measurement systems and an alpha Android app. Evidence: (läst) README:8, 42-195, 636-676; UG:80-100, 1197-1727; manifest.json.
- 142 ToR lines were checked: 67 met, 24 partly met, 29 not met, 19 obsolete, 3 unclear. Evidence: (läst) section 2 and status counts.
- 16 candidates for work outside the ToR are listed with file locations. Evidence: (läst) section 4.
- Tests pass today (253 passed, 1460 subtests), main CI is green, and there are no open issues. Evidence: (läst) (testat) pytest, gh issue list, gh run list 2026-12-30.

**What we still do not know:**

- Whether the current release (0.11.10) is installed and verified on the owner's Home Assistant instance. This stint did not call the HA API. unknown.
- Whether the Android app is part of the first stable release. Decision for Roos (S7). unknown.
- Whether gear alternatives (T41), AI substitutions (T70) and "start simple" (T98) are intended behaviour. No source or test found. unknown.
- Whether the `fahrenheit_fixes` branch is still needed for stable. unknown (S11).
- Which version and date the first stable release will use. Decision for Roos (S12). unknown.
- Whether any specific Phase 9 polish item blocks stable. Decision for Roos (S8). unknown.

## 7. Method note

I read the KCE ToR and compared each checkable line with the repo files, tests, workflow files, timeline files, releases and open issues. I ran the test suite (253 passed, 1460 subtests passed) and checked GitHub releases, issues and workflow runs with `gh` on 2026-12-30. I did not live-test the integration on the owner's Home Assistant instance and did not build or install the Android APK. Existing repo files were not changed. I did not check every line of the 102 cuisine files or the full 2005-line user guide; key feature sections were read. (läst+testat)

