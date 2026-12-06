# Cross-use plan: cut files ↔ cuisine files

Status: **built in v0.10.6.x** except where a row says otherwise. The idea catalogue this
plan grew out of is kept as the scoring table at the end of Part 3.

| Item | What shipped | Version |
|---|---|---|
| P1 | per-cut `doneness_targets`, temperatures out of the global table, sparse per-method leaf overlay | 0.10.5.4 |
| B1 | "Common in these cuisines" on the cut card (pure panel join) | 0.10.6.0 |
| C1 | the cuisine's own description and signature rows in the suggestion prompt | 0.10.6.2 |
| A1/A5/A7 | the cut file owns the probe target; canonical method ids; Swedish profile as terminology | 0.10.6.3 |
| A6 (payload) | `cut_context` reaches the detail prompt; the API returns `cut_slug`, `doneness`, `method` | 0.10.6.3–.5 |
| A4 | an AI recipe with a cut cooks on the probe via `start_cook`, at the cut's band | 0.10.6.6 |
| A2 | the cut × method leaf's researched temperatures and its own citation go into the detail prompt | 0.10.6.7 |
| A3 | "Already researched" strip above the model's cards, opening the existing renderer | 0.10.6.7 |
| B4 | `cuts:` on a dish row in the cuisine file, emitted as `AI_CUISINE_DISH_CUTS` | 0.10.6.7 |
| C3 | "Dish from this cuisine" seeds the request (a hint, never a rule) | 0.10.6.7 |
| B5 | fixed-date occasions named by the cuisine files, windowed in `catalog_metadata.json` | 0.10.6.7 |
| B3 | cuisine order select in front of the cut tree (sort + description, no new step) | 0.10.6.7 |
| A6 (picker) | optional cut step in the AI wizard, feeding the same `cut_context` slice | 0.10.6.7 |
| D1–D4, E2, E3 | the rules every slice follows; the repo-level checks are in `tests/test_catalogue_rules.py` | 0.10.6.7 |
| B6 | "Other cuts from these cuisines" under the chips, opening each cut's own overview | 0.10.6.9 |
| C2 | the picked ingredients' notes from the cuisine rows go into the suggestion prompt | 0.10.6.9 |
| C4 | covered by C1: the signatures are sorted by rating and capped at six before they are sent | 0.10.6.2 |
| C5/E1 | handwritten `notes_sv` and `name_da` on the signature rows of the ten biggest cuisines (60 rows), coverage printed on every build | 0.10.6.10 |
Companion to the audit in `docs/22f5f8cd174ece44c9d712fd-0.10.5.x.md` (v0.10.5.4).

---

# Part 1 — The six items you asked to have explained

## A5 — Canonical method ids in the prompt

Today the AI is free to write "grilling", "BBQ", "barbecue" or "charcoal grilled" in its
`phases[].mode` and `required_appliances`. The appliance layer only understands the ids the
rest of the panel uses: `grill`, `charcoal_grill`, `pan_sear`, `pan_fry`, `oven_roast`,
`sous_vide`, `air_fryer`, `smoker`, `braise`, `boil`, `steam`, … Every cut file lists exactly
which of those it supports in `methods:`.

**What it means in practice:** send the cut's `methods:` list with the prompt and tell the
model "for `mode`, use one of these ids, nothing else". Then a generated recipe's phases can
be matched to a real appliance program instead of being free text that nothing can act on.
It is a five-line prompt block plus a validation list, no new data.

## A6 — Cut picker in the AI wizard

Today the wizard asks for **ingredients** ("pork", "potato", "dill") and never for a **cut**,
even though the picker already draws the whole cut tree for its protein drill-down (the same
`AI_PROTEIN_SUBCATS` that lights up the ★ badges). So the model invents "pork chops" or
"pork shoulder" from the word "pork".

**What it means in practice:** one extra step (or an optional selector) where the user taps
*Fläsk → Kotletter → Fläskkotlett*, so the request carries a real cut id. It is the difference
between "a recipe with pork" and "a recipe for this cut, cooked at this cut's temperatures".
It is also the cheapest way to give A1 a cut to resolve against — without it, A1 has to let
the model choose a cut from a list (which is the fallback in the plan below).

## B3 — Cuisine filter in the MEATER tree

Today the MEATER path knows cuts, methods and temperatures, and nothing about cuisines. A
cuisine filter would sit in front of the cut tree (or beside it): pick *Svensk* and the tree
is ordered by what that kitchen actually cooks — pork and salmon first, with the cuisine's
description above it. It reuses region, icon, `description_sv` and the grade/rating data that
are already generated for the AI wizard.

**What it means in practice:** not a data problem (the data exists) but a **navigation design
problem**: the panel already has welcome → MEATER → protein → cut type → cut → cook. Adding a
cuisine dimension means deciding whether it filters, sorts or merely annotates — and that
decision is the whole task. That is why it is in the future list, not in this plan.

## B4 — Dish → cut mapping (and the only form of it that is allowed)

The cuisine files name dishes as if they were ingredients: `sv_kottbullar` ("Köttbullar"),
`sv_gravlax` ("Gravlax"), `sv_sill` ("Inlagd sill"). The tempting next step is a table that
says "Köttbullar → ground_pork". But which cut is a meatball? Blandfärs? Fläskfärs? And
gravlax is a *method* applied to salmon, not a cut. Every row of that table would be an
invention — exactly the class of data that `CUISINE_TO_REGION`, `INGREDIENT_CATEGORIES` and
`INGREDIENT_NAMES_SV` were removed for in 0.10.4.9.

**The only acceptable form:** the cuisine file that already names the dish may state the cut in
its own row (`cuts: [pork_ground]`), because that is the file that owns the fact. Nothing is
derived, inferred or filled in from a table; a row without `cuts:` simply has no mapping, and a
test rejects any slug that is not in `EXP_TREE`. C3 uses dish names as *prompt seeds* (the model
may cook köttbullar from the word "köttbullar"), A3/B2 surface recipes that already exist in the
cut files, and B4's field is a seed hint — never a temperature authority. The rejected version
was the table; the planned version (§2.13) is one optional field in the file that owns the dish.

## D — The four shared seams, concretely

- **D1 — one join key.** The two data sets share no ids: a cuisine row is `sv_lamb_bulk`, a cut
  is `leg_of_lamb`. But the generator already derives `subcat` (protein group) and `base_id`
  (species keyword, e.g. `lamb`, `cod`) from the cuisine row's *name*, and every cut has a
  slug. `lamb` prefix-matches `leg_of_lamb`, `lamb_shank`, `lamb_loin_chops`. That is the join:
  `(cat == 'p') → subcat/base_id → cut slug prefix`. D1 means: build every future cross-use on
  this key instead of inventing a new mapping.
- **D2 — never a hand-kept mapping table.** A `cut → cuisine` JSON would be a fourth copy of a
  fact the files already state. Derive it (D1), or write the fact into the file that owns it
  (B2 adds `cuisine:` to a source recipe, in that recipe's own cut file).
- **D3 — generated, never committed.** If a cross-use needs a precomputed constant (e.g.
  `AI_CUT_CUISINES`), it is emitted by `generate_frontend_data.py` like `AI_CUISINE_TO_REGION`
  is today. `www/kitchen-cooking-panel.js` stays a git-ignored build artifact; nothing new is
  checked in that can drift from the markdown.
- **D4 — the artifact boundary.** The panel is 7.9 MB and recipes are fetched lazily per cut
  file (`RECIPE_INDEX`). Cross-use may add *summaries* to the panel (a few hundred KB at most)
  but long text — full profiles, full recipes — must stay behind the existing lazy fetch or be
  sent per request, never embedded for all 187 cuts × 755 files.

## E — Quality items, concretely

- **E1 — `notes_sv` coverage.** 12 863 cuisine notes, all English, none with a Swedish
  counterpart. v0.10.5.2 made the gap visible (coverage line) and covered the mechanism (test)
  instead of machine-translating research prose. Filling it is content work, cuisine by cuisine.
- **E2 — citations in AI recipes.** Once A2/A3 land, a generated recipe can name the file its
  technique came from ("pull 52–54 °C, from `ribeye_steak-grill.md`"). It is the difference
  between "the AI says 54 °C" and a claim the user can check.
- **E3 — tests that would have caught the last three defects.** A test for `notes_sv`
  (done in 0.10.5.2), a test that every cuisine row has `cat` (the `INGREDIENT_CATEGORIES`
  fallback was dead for months), and a repo-level check that no Python module defines a
  constant whose data a markdown file already owns (would have flagged `CUISINE_TO_REGION`).
- **E4 — one owner per fact.** Every item in this plan is scored by that rule. A1/A2/A7 read
  the cut files, C1/C3/B5 read the cuisine files, B1 is derived, B2 puts the cuisine into the
  cut file. Nothing gets a second home.

---

# Part 2 — The plan: A1, A2, A3, A4, A5, A6, A7, B1, B4, B5, C1, C3

## 2.0 Architecture decision (applies to everything below)

**No new runtime reader.** No Python module in the integration reads `www/recipes/**` or
`www/cuisines/**` today — only the generator does. Adding a second parser inside the AI
builder would create two readers of the same files that can disagree (D2 in code form).

Instead: **the generator emits every cross-use dataset into the panel, the panel sends only the
slice that belongs to the current request, and the server validates and injects it.** The
servers' payloads are small (one cut's targets, one cuisine's description), the files stay the
only source, and the request/response path is the same one that already carries ingredients
and cuisine ids.

Consequence: all nine items are *generator + panel + builder* changes, no new file format
except the two small optional fields in the cuisine files (P3, P4).

## 2.1 Prerequisites (shared work, in this order)

**P1 — per-cut doneness targets + per-method leaf overrides** — **done in v0.10.5.3**

`build_experimental_tree()` kept doneness *names* per cut while the temperatures landed in the
global `EXP_DONENESS_OPTIONS` first-seen-wins: `pork_chop.md` says `medium: 63 °C`,
`ribeye_steak.md` says `medium: 60 °C`, and whichever file was parsed first won for every other
cut in the generated tree. That collapse reached the panel's doneness list and cook target **and**
the Android app's cook target; HA's `start_cook` path reads the cut file per cut, so the two paths
disagreed.

The fix keeps one owner per value and layers inheritance on top — the model this plan now assumes:

1. every cut in `EXP_TREE` carries `doneness_targets` built from **that cut's own file**; the
   global `EXP_DONENESS_OPTIONS` no longer carries temperatures at all (labels, icons and the
   safety level only), so nothing can win "first seen";
2. a method leaf may restate the levels where **that method** differs, as a sparse `doneness:`
   list in its `KCE:CUT_METHOD` tag (a pull temperature rather than the served target). The
   generator emits only those restated levels as `method_overrides[method].doneness`, and the
   panel, HA and Android merge them over the cut's band
   (`_methodDonenessTarget()` / `merge_doneness_targets()` / `Cut.methodOverrides`). Everything
   the leaf omits is inherited unchanged. No leaf states one today (0 of 555), so this layer is
   inert until research justifies it — but the seam exists and is tested.

*Files:* `generate_frontend_data.py` (`build_experimental_tree`, `merge_doneness_targets`),
`__init__.py` (`_get_exp_cut_data`), `www/panel-class-template.js` (`_getAvailableDoneness`,
`_getTargetTempForDoneness`, `_methodDonenessTarget`), `CookingDataRepository.kt`
(`Cut.donenessTargets`, `Cut.methodOverrides`), `MainActivity.kt`, `CutSelectionScreen.kt`,
`docs/USER_GUIDE.md`.

*Acceptance:* pork chop shows 63 °C medium, ribeye 60 °C; `tests/test_doneness_overrides.py`
proves inheritance + sparse overlay; `test_catalog_localization.py` asserts no temperature in the
global table; panel, HA and Android all resolve the same number.

**P2 — `AI_CUT_DIGESTS`** (bounded digest per cut × method)
For each cut method leaf, emit `{pull_c, rest_c, technique: [≤3 short sentences], source:
{title, url}}` — extracted from the leaf's own text (`## Cut profile` sentences that contain a
temperature or a technique keyword, and the first `## Source recipes` entry). Size cap: keep it
under ~300 KB total for 187 cuts × ~7 methods; drop methods without a temperature or technique.
*Files:* generator (new function next to `build_recipe_index`), panel constant.
*Acceptance:* a test asserts every emitted digest value appears in the source leaf file
(the same guarantee the Swedish gate makes for profiles).

**P3 — `kind: dish` on cuisine rows** (for C3)
A cuisine row is either an ingredient or a dish today, distinguished only by its name.
Add an optional `kind: dish` to the row (e.g. `{id: sv_kottbullar, kind: dish, …}`) and pass
it through `build_cuisine_data()` into `AI_CUISINE_INGREDIENTS`.
*Files:* `generate_frontend_data.py` (`build_cuisine_data`), cuisine files (incremental).
*Acceptance:* flagged rows reach the panel; unflagged files are unchanged.

**P4 — `occasions:` in cuisine frontmatter** (for B5)
`occasions: [midsummer, christmas]` on the cuisine, localized through `i18n/*.json`
(`occasions.midsummer`), emitted as `AI_CUISINE_OCCASIONS`.
No prose scraping: the notes already mention holidays, but prose is not a field.
*Files:* generator, `i18n/{en,sv,da}.json`, ~10 cuisine files to start (swedish, danish,
norwegian, american, british, mexican, italian, french, greek, turkish).
*Acceptance:* the constant contains only ids that exist in all three i18n files (test).

**P5 — payload additions** (server plumbing for A1, A2, A4, A7 and C1)
`AIRecipeSuggestion` / `AIRecipeDetail` gain `cut_slug: str|None`, `doneness: str|None`,
`method: str|None`, `target_source: str|None`; `api.py` passes `cut_context` (the panel's
slice: cut list with targets, digest, cuisine text) from `/ai_recipes/generate` into the
builder, which validates every id against the slice it was given.
*Acceptance:* a request without `cut_context` behaves exactly as today.

## 2.2 A1 — the cut file owns the probe temperature

**Goal.** No AI-generated meat temperature that the cut files do not support.

**Flow.** The wizard sends the chosen protein's cuts (id, `name_sv/da`, `doneness_targets`,
`supported_methods`) — or, once A6 exists, the single chosen cut. The detail prompt lists
those cuts and asks for `cut_slug` + `doneness` from the list. The server validates: unknown
cut or doneness → the field is dropped and the model's temperature is shown as
"AI estimate, not catalogued". Known → `target_temp_c` is **overwritten** with the cut file's
value, `target_source` is set to `<slug>.md`, and the UI says where it came from.

**Files.** `generate_frontend_data.py` (P1), `ai_recipe_builder.py`
(`_build_detail_prompt`, `_parse_response`, `AIRecipeDetail`), `api.py` (pass-through),
`www/panel-class-template.js` (send the slice, render the source line).

**Acceptance.** For a beef steak recipe the served target equals the cut's `target_c` for the
returned doneness; a test feeds a fake response with `target_temp_c: 74` + `cut_slug:
ribeye_steak, doneness: medium_rare` and asserts the detail comes back with 54 and
`target_source` set. A recipe whose cut is not in the list keeps the model value, flagged.

**Effort** M. **Risk** low; the only visible change is a number that can now be traced.

## 2.3 A2 — method research in the prompt

**Goal.** Generated recipes inherit technique that was actually researched, not averaged.

**Flow.** The detail request carries P2's digest for the selected cut × method (or the top
three methods of the cut when none is chosen). The prompt gets a short block:

```
Catalogued technique for ribeye_steak × grill (from the cut's research file):
- pull 52–54 °C, rest to 57 °C
- turn every 30 s; 200–250 g per steak; salt 2 h ahead
- source: Madens Verden, madensverden.dk
Use it where it applies; do not invent temperatures that contradict it.
```

**Files.** generator (P2), builder (`_build_detail_prompt`), panel (send digest).

**Acceptance.** With the block present the response mentions the pull range in `tips` or a
phase (assert on a mocked response containing it); no digest → prompt identical to today.

**Effort** M. **Risk** prompt growth — cap at three bullets and 400 characters per digest.

## 2.4 A3 — researched recipes as "known" suggestions

**Goal.** Offer what already exists before offering invention.

**Flow.** On the suggestions step, when the user has picked a protein (and optionally a
cuisine), show a small **"Already researched"** strip: the cut files' source recipes that match,
with title, method, cuisine if known (B2) and a link. Clicking opens the existing renderer
(`_openRecipeFile`, 5.9). No AI call, no new endpoint — `RECIPE_INDEX` and
`RECIPE_TITLES_INDEX` are already in the panel; matching uses the same `base_id` prefix join
as B1.

**Files.** `www/panel-class-template.js` only (`_renderAIRecipeSuggestions` + a helper).

**Acceptance.** With `ribeye_steak` matched, the strip lists the grill leaf's recipes and each
opens; with no protein match the strip is absent.

**Effort** S–M. **Risk** low; it is a view over existing data, and it must stay visually
distinct from the model's four cards so nobody mistakes research for generation.

## 2.5 A4 — an AI recipe can be cooked on the probe

**Goal.** One recipe, both paths: generate in the wizard, cook it with MEATER at the cut's
temperatures.

**Flow.** Detail now carries `cut_slug`, `doneness`, `method` (from A1/A5). The detail view
gets **"Cook with MEATER"**, enabled when all three are known and the probe is available. It
resolves the target from P1's `doneness_targets` and calls the existing `start_cook` service
with `cut_id`, `doneness`, `cooking_method`, `data_source` — the exact call the MEATER path
makes (line 4772). The MEATER session then shows the AI recipe's name as the cook's context.
Persistence is **out of scope for the first slice**: AI recipes live in `_session_recipes`
(memory) today, and choosing a store is a separate decision.

**Files.** panel (a handler beside the existing `start_cook` call at line 4772, plus the
button in the detail view), `api.py` (nothing new if the panel resolves the target), `services.yaml` (only if a new field is required).

**Acceptance.** On the live instance: generate a steak recipe, press Cook with MEATER, session
sensor goes `cooking` with the cut's target (54 °C for medium-rare ribeye), `stop_cook` 200.
Without a cut id the button is disabled with a one-line explanation.

**Effort** M. **Risk** medium: two cooking flows meet here; the button must not appear when the
generated recipe is not a probe cook (vegetarian, oven-only phases).

## 2.6 A7 — Swedish profile as context for Swedish output

**Goal.** A Swedish AI recipe uses the same vocabulary as the Swedish picker.

**Flow.** When `language == "sv"` and a cut is known, send that cut's `## Styckesprofil`
(already generated into `AI_CUT_PROFILES_SV`) and ask the model to use the cut's Swedish name
and terminology. One paragraph, one cut — token cost is negligible.

**Files.** builder (`_build_detail_prompt`), panel (send profile when `sv`).

**Acceptance.** A Swedish detail for `ribeye_steak` says *entrecôte*, not *ribeye*; the term
appears in `ingredients` or `instructions`. English output unchanged.

**Effort** S. **Risk** low; watch that the profile does not leak into the recipe as a block of
prose — instruct "terminology only, do not quote".

## 2.7 B1 — "Common in these cuisines" on the cut card — **shipped in v0.10.6.0**

**Goal.** The cut card explains the cut's place in the world's kitchens — and why the AI
wizard highlights it.

**Flow (as built).** Pure panel join (D1), no generator change: `_cutCuisineMatches(cut)` walks
`AI_CUISINE_INGREDIENTS` and keeps protein rows (`cat === 'p'`) whose `base_id` is a word of the
cut slug **or** whose `base_id`/`subcat` is the cut's protein group (the category id, or
`AI_PROTEIN_TO_SUBCAT[meat.id]`). Ranking is derived, not hand-tuned: a row whose research note
names the cut scores highest, then the cut-specific match, then the protein group; grade
(signature > bulk > local) and rating break ties. Up to six are shown as chips with the
cuisine's own icon and localized name. A cut with no match shows nothing.

That ranking replaced the original idea of "sort by rating" because almost every protein is
signature 9 in dozens of cuisines, which made the six arbitrary and alphabetical. The note match
surfaces the cuisines that actually talk about the cut (salmon → Finnish, Japanese, Norwegian;
pork chop → Danish, Chinese, Brazilian), while the protein-group fallback still lists beef
cuisines for a beef cut whose specific name no note mentions.

**Files.** `www/panel-class-template.js` (`_cutCuisineMatches`, `_cuisineIndex`,
`_renderCutProfileCard`), `i18n/{en,sv,da}.json` (`meater.common_in_cuisines`),
`tests/test_cut_cuisine_join.py` (runs the real method under node against the generated data).

**Acceptance (met).** The test asserts six-or-fewer chips, sorted scores, salmon → Finnish /
Japanese / Norwegian, pork chop → Danish, an unknown cut with no protein group → nothing, and
the i18n key in all three languages. Swedish/Danish names come from the cuisine's own
`name_sv`/`name_da`. **Effort** S–M. **Risk** low.

## 2.8 B5 — occasions on the cut card

**Goal.** "It is midsummer — here is what this kitchen cooks" without inventing seasonality.

**Flow.** P4 gives each cuisine an `occasions` list. The cut card (and the cuisine chip in the
AI wizard) shows a small note when today's date is inside an occasion window; the windows live
in `catalog_metadata.json` (`occasions: {midsummer: {month: 6, day: 20..26}}`) as labels and
dates only — no cooking data.
**Files.** cuisine frontmatter (P4), generator, `catalog_metadata.json`, i18n, panel card.

**Acceptance.** On 24 June, Swedish cuts show *Midsommar*; outside the window nothing is shown;
a cuisine without `occasions` is unaffected. **Effort** M (content + UI). **Risk** medium:
date logic is easy to get wrong across cultures (lunar holidays — Ramadan, Eid — are
deliberately **not** in scope; only fixed-date occasions).

## 2.9 C1 — the cuisine's content reaches the model

**Goal.** Stop reducing a cuisine to its name.

**Flow.** The generate request already carries cuisine ids. Add the selected cuisines'
`description` (localized) and their **top signature rows** (≤6 names + grade) from
`AI_CUISINE_DESCRIPTIONS` / `AI_CUISINE_INGREDIENTS`, and put them in
`_build_suggestion_prompt` next to the existing `cuisine_hint`:

```
Cuisine focus: Swedish — husmanskost, built on pork, salmon, herring, potato and dill.
Its signature ingredients: Gravad lax (signature), Köttbullar (signature), Inlagd sill (signature) …
```

**Files.** builder (`_build_suggestion_prompt`, ~631), panel (send the slices), api.py
(pass-through). **Acceptance.** A Swedish-cuisine request mentions at least one signature
ingredient or the cuisine's character; a request with no cuisine is byte-identical to today.
**Effort** S. **Risk** low; cap at ~600 characters per cuisine.

## 2.10 C3 — dish names as seeds

**Goal.** Recognisable dishes instead of generic AI food.

**Flow.** With P3, the wizard can show a **"Dish from this cuisine"** row (Köttbullar, Gravad
lax, Jansson…) beside the ingredient grid; tapping one adds a seed line to the request
("the user wants to cook: köttbullar"). The model then follows the dish instead of inventing.
**Files.** generator (P3), panel (row + payload), builder (seed line in `_build_suggestion_prompt`).
**Acceptance.** A seeded request names the dish in all four suggestions' `name` or
`description`; unseeded requests unchanged. **Effort** M. **Risk** medium: seeds must not
override compulsory ingredients or dietary restrictions — they are a hint, not a requirement.

## 2.11 A5 — canonical method ids in the prompt

**Goal.** The model names a method id the catalogue actually supports.

**Flow.** A1's cut slice already carries `supported_methods`. Send that list in the detail prompt
and ask for `method` from it; the server drops an unknown id (leaves the field empty) exactly like
an unknown cut. The canonical list is the slice itself — no hand-kept method registry anywhere.

**Files.** panel (send `supported_methods` with the cut slice), builder
(`_build_detail_prompt`), `api.py` (pass-through).

**Acceptance.** A `pan_sear` returned for a cut whose `methods:` does not list it is dropped and
the UI says "not in the catalogue"; a listed method passes through unchanged. A request without
the slice behaves exactly as today. **Effort** S. **Risk** low.

## 2.12 A6 — cut picker in the AI wizard

**Goal.** The user can name the cut even when a cuisine is the focus.

**Flow.** A wizard step reusing `AI_PROTEIN_SUBCATS`: category → species → cut, with a
"skip / let the AI choose" option so nothing is forced. A chosen cut fills A1's `cut_slug`
directly; the protein pills stay as the quick path. No generator change.

**Files.** `www/panel-class-template.js` (the AI wizard render), `P5` payload field.

**Acceptance.** Skipping the step produces the same request as today; picking ribeye sends
`cut_slug: ribeye_steak` and the detail resolves its targets. **Effort** M. **Risk** medium:
the wizard grows a step, and it must stay optional.

## 2.13 B4 — dish → cut, owned by the cuisine file

**Goal.** Let a cuisine say "köttbullar is made from ground pork" without anyone inventing it.

**Flow.** *Not a table.* The fact lives in the cuisine file that owns the dish, as an optional
`cuts:` list on the dish row (`{id: sv_kottbullar, kind: dish, cuts: [pork_ground]}`), and only
rows that already state it carry it. `build_cuisine_data()` passes it through as
`AI_CUISINE_DISH_CUTS`; a new test asserts every slug exists in `EXP_TREE` and that no row gains
a cut the file did not state. The AI wizard may use it as a seed hint (C3), never as validation
of a temperature.

**Files.** cuisine files (content, incremental), generator (`build_cuisine_data`),
`tests/test_cuisine_cut_refs.py` (new).

**Acceptance.** With no `cuts:` in the files the constant is empty and nothing changes; an invalid
slug fails the new test. **Effort** M. **Risk** medium — this is the one item that could recreate
a second source of truth if the data were ever written outside the cuisine files, hence D2/D4.

## 2.14 Rules from D and E that every slice follows

| Rule | What it means concretely |
|---|---|
| **D1 — one join key** | Joins stay generator-only: `(cat == 'p') → subcat/base_id → cut slug prefix`, cut ids from `EXP_TREE`. |
| **D2 — no hand-kept tables** | No `cuisine → cut` table, no dish→cut table outside the cuisine files, no duplicated temperature list outside the cut/leaf files. |
| **D3 — generated, not committed** | Every new constant is emitted by the generator; the panel stays a build artifact. |
| **D4 — the artifact boundary** | Adapters (panel, HA, Android) sit on generated constants; data never points the other way. |
| **E2 — citations** | A2/A3 carry the leaf's own source into the prompt and the detail view, as each lands. |
| **E3 — regression checks** | The gate plus one new test per slice; listed under Verification. |
| **E4 — one owner per fact** | Cut files own cuts, doneness bands and methods; cuisine files own cuisine content and dish→cut facts; `i18n/*.json` owns labels; `catalog_metadata.json` owns icons and occasions. |

**E1** (`notes_sv` coverage) is **not** a plan item: it is content work tracked by the coverage
line and its test. Content is added cuisine by cuisine, never bulk machine-translated.

## 2.15 Sequence

| Slice | Contains | Why this order | Estimate |
|---|---|---|---|
| 1a | P1 | **Shipped** in v0.10.5.3/4: per-cut `doneness_targets`, no temperatures left in the global table, per-method leaf overlay | shipped |
| 1b | B1 | **Shipped** in v0.10.6.0: "Common in these cuisines" on the cut card, the same join the rest of the plan uses | shipped |
| 2 | C1 + A7 | Pure prompt context, no new UI, immediately visible quality change | 1 release |
| 3 | P2 + A2 | Digest builder is the biggest generator change; lands with the prompt block that uses it | 1–2 releases |
| 4 | A1 + P5 + A4 + A5 | The correctness core: model stops inventing temperatures, recipe becomes cookable; A5 is the same prompt rework | 1–2 releases |
| 5 | P3 + C3, then A3 | Dish seeds, then the "already researched" strip that reuses the same join | 1–2 releases |
| 6 | P4 + B5 | Occasions, last, because it is content- and calendar-heavy | 1 release |
| 7 | A6 + B4 | Both extend what the wizard knows about the chosen cut; A6 is UI-only, B4 content + a new test | 1–2 releases |

## 2.16 What this plan deliberately does not change

- No cut file, doneness band or Swedish profile is edited; the files stay the only source (B4 only adds an optional field to cuisine files that state a dish).
- No new committed data file; every new constant is generated (D3).
- No second parser at runtime (2.0), no `cut → cuisine` table (D2), and no dish→cut claim outside the cuisine file that owns it (B4, D2/D4).
- The panel stays a git-ignored artifact; only summaries are embedded (D4).
- USDA/Livsmedelsverket rules are untouched: A1 resolves to *the cut file's* number, never to a
  number the model or the prompt invents.

## 2.17 Verification per slice

Existing: `python3 scripts/check_swedish_profiles.py` (0 errors) and
`python3 -m unittest discover -s tests` (38 today) on every slice, plus a live install on the
owner's instance with the usual panel/`system_log`/`start_cook` checks.
New tests by slice: P1 per-cut targets (pork 63 ≠ beef 60) + `test_doneness_overrides.py` (leaf inherit/restate) — both live, P2 digest values appear verbatim
in their leaf, C1/A7 prompt block present only when the data is sent, A1 override + flagged
unknown cut, A4 disabled button without a cut, B1 join result for a known cut (`test_cut_cuisine_join.py`, live), P4 occasion ids
exist in all three i18n files; A5 unknown method dropped; A6 skip leaves the request unchanged; B4 every
`cuts:` slug exists in `EXP_TREE`.

---

# Part 3 — Documented as future possibilities (not planned now)

Each entry: what it is, what it needs, why it waits.

**A8 — flag temperature contradictions.** Compare the model's probe target with the cut's band
and show the disagreement. Depends on A1 (same lookup); a natural follow-up once A1 exists.

**B2 — `cuisine:` per source recipe.** One line per recipe in the cut file, then a cuisine
filter in 5.9. Content work across 755 files; lands after A3, which needs the same annotation
to label the "already researched" strip.

**B3 — cuisine filter in the MEATER tree.** Needs navigation design, not data. Biggest UX
decision in the catalogue; revisit when the MEATER path gets its next redesign.

**B6 — related cuts from the same cuisine.** Trivial once B1 exists (same join, different
query); waiting only for a place to put it that is not clutter.

**C2 — selected ingredients' notes in the prompt.** Send the `notes` of the chips the user
picked. Small, but it overlaps C1; do it in the same release if C1 lands cleanly.

**C4 — grade/rating as prompt priorities.** Part of C1's block ("these are the signatures, build
around them"); no separate work.

**C5 — `notes_sv` / `name_da` coverage.** Content, cuisine by cuisine. E1's coverage line and
E3's test are in place so the gap stays visible.

**E1 — `notes_sv` backlog.** Start with the signature rows of the ten most-used cuisines if it
is done at all; never bulk machine translation.

**E2, E3, E4** are no longer future ideas: they are the rules every slice follows, in §2.14
(citations, one regression check per slice, one owner per fact). E3's remaining concrete check
— "cuisine rows must have `cat`" and the repo-level "no Python module owns data a markdown file
already owns" — is still to be written when the first slice that needs it lands.

---

## Scoring (from the catalogue, kept for reference)

| # | Idea | Value | Effort | Second source of truth |
|---|---|---|---|---|
| A1 | Cut-file target temperature in AI recipes | high | M | none (P1 shipped in 0.10.5.3/4) |
| A2 | Method research digest in the prompt | high | M–L | none |
| A3 | Researched recipes as known suggestions | medium | S–M | none |
| A4 | AI recipe → MEATER cook loop | high | M | none |
| A7 | Swedish profile as prompt context | medium | S | none |
| B1 | "Common in these cuisines" | high | S | none (shipped 0.10.6.0) |
| B5 | Occasions | medium | M | none (field in the file) |
| C1 | Cuisine content in the prompt | high | S | none |
| C3 | Dish names as seeds | medium | M | low (flag in the file) |
| A5 | Canonical method ids | medium | S | none (planned §2.11) |
| A6 | Cut picker in the wizard | high | M | none (planned §2.12) |
| A8 | Flag contradictions | medium | S | none |
| B2 | `cuisine:` per source recipe | medium | M (content) | none |
| B3 | Cuisine filter in MEATER | medium | L (design) | none |
| B4 | Dish → cut mapping | medium | M | low (owned by the cuisine file; planned §2.13) |
| B6 | Related cuts | medium | S | none |
| C2 | Ingredient notes in the prompt | high | S | none |
| C4 | Grade/rating as prompt priority | medium | S | none |
| C5 | `notes_sv` / `name_da` | medium | L (content) | none |
| E1–E4 | Coverage, citations, checks, rule | high | S–M | none |
