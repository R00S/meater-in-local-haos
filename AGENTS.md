# Agent notes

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
