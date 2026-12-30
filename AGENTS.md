# Agent notes

First read the branch timeline file for the current branch: `docs/<branch-name>-<A.B.C.x>.md`. If it does not exist, create it before any other work. Then read the global framework `framework/FRAMEWORK.md` and `framework/PHILOSOPHY.md` in `R00S/buffy-partnership` at v0.1.11, then `REPO_FRAMEWORK.md`.

## Research selection

There is no score or improvement-potential number. Choose cut files that have waited the longest since their last update. Run `python3 scripts/oldest_cuts.py` to list them, oldest first. Commit each finished cut and its leaves so its last-update date moves forward.

For a research stint, follow `custom_components/kitchen_cooking_engine/www/recipes/RESEARCH_PROTOCOL_V2.md` and the fixed role instructions in `custom_components/kitchen_cooking_engine/www/recipes/RESEARCH_ROLES/`. The Top agent's first priority is consistency. Pass the role instruction file path word for word; do not paraphrase it. The Planner analyzes the cut and leaves and plans only. The Researcher does the research and writes the files. The Reviewer checks the cut and plan and does not edit. The Top agent monitors the roles and must ask the user before editing any role instruction file.

## The owner's Home Assistant is reachable

`https://hemmapaj.svenskamuskler.com` is the owner's supervised Home Assistant (2026.12.x). It is
reachable from the workspace, and releases of this integration are installed and verified there.

- Auth: the admin long-lived token is already in the environment as `freebufff_web_kce`. Use it in
  `Authorization: Bearer $freebufff_web_kce` for `/api/...` and for the WebSocket at
  `wss://hemmapaj.svenskamuskler.com/api/websocket`. Never print the value, never commit it, never
  copy it into a file or a release.
- Installing a release: reload the Marketplace config entry
  (`0064c3585edc4212a665a59963ddf614`, the core Marketplace integration tracks this repository as
  id `1092072247`), refresh `update.kitchen_cooking_engine_update`, call `update/install` on it,
  restart Home Assistant and poll `/api/config` until `state` is `RUNNING`.
- Logs: `/api/error_log` returns 404 on this instance. Read `system_log/list` over the WebSocket and
  filter for `kitchen_cooking_engine`; warnings from other integrations are not this component's.

Full details, including the verification checklist, are in
`.github/copilot-instructions.md` under "Live instance (the owner's HAOS)".

## Swedish cut profiles have a mechanical gate

`## Styckesprofil` is the text a Swedish user reads in the panel for a cut or a cut × method. It is
written from the Swedish cut's identity, never translated from the English profile, and the label
comes first:

- Verify `name_sv` against Svenskt Kött's *styckdetaljer*, *"Amerikanska styckningsdetaljer på
  svenska"* and köttskola, or Scan/HKScan, ICA, Coop, Kunskapskokboken and Martin & Servera. A label
  that is misspelled, foreign, a dish instead of a cut, or a duplicate inside the same `cut_type`
  gets fixed; a name that cannot be verified is never invented.
- Then write the Swedish body from what that cut *is* in the Swedish scheme, saying so in one clause
  where the American cut differs.
- Swedish temperatures are not USDA temperatures. Read the section of that name in
  `custom_components/kitchen_cooking_engine/www/recipes/RECIPE_COLLECTION_TOR.md`: Livsmedelsverket
  gives 70 °C for köttfärs, and for whole muscle the surface is the safety point while the interior
  is a sensory choice. A degree may appear in Swedish only if the same file already states it.
- Before committing anything that touches a cut file, run
  `python3 scripts/check_swedish_profiles.py` (optionally with a category) and get 0 errors. Do not
  weaken the checker to pass it.

## Generated files are not in the repo

`www/kitchen-cooking-panel.js` is a build artifact and is git-ignored. Do not look for
cooking data there and never commit it: `www/recipes/**/*.md` (cuts, methods, doneness,
temperatures, recipes) and the cuisine files are the only sources. The generator builds
the panel from them for the release zip, and the integration rebuilds it when Home
Assistant starts; `python3 generate_frontend_data.py --clean` removes it again.

`catalog_metadata.json` holds only the labels, icons and colours no cut file states
(category, meat and cut-type names in Swedish and Danish). Cooking data must never be
added there, and no data may be added to `generate_frontend_data.py`.
