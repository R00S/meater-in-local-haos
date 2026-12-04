# Cross-use plan: cut files ↔ cuisine files

Status: plan, nothing built. Supersedes the idea catalogue in
`docs/cut-cuisine-crossuse-ideas.md` (that file's scoring table is kept at the end of Part 3).
Companion to the audit in `docs/22f5f8cd174ece44c9d712fd-0.10.5.x.md` (v0.10.5.2).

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

## B4 — Dish → cut mapping (and why it is rejected)

The cuisine files name dishes as if they were ingredients: `sv_kottbullar` ("Köttbullar"),
`sv_gravlax` ("Gravlax"), `sv_sill` ("Inlagd sill"). The tempting next step is a table that
says "Köttbullar → ground_pork". But which cut is a meatball? Blandfärs? Fläskfärs? And
gravlax is a *method* applied to salmon, not a cut. Every row of that table would be an
invention — exactly the class of data that `CUISINE_TO_REGION`, `INGREDIENT_CATEGORIES` and
`INGREDIENT_NAMES_SV` were removed for in 0.10.4.9.

**What we do instead:** C3 uses dish names as *prompt seeds* (the model may cook köttbullar
from the word "köttbullar"), and A3/B2 surface recipes that already exist in the cut files.
No dish is ever claimed to belong to a cut unless a cut file says so itself.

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

# Part 2 — The plan: A1, A2, A3, A4, A7, B1, B5, C1, C3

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

**P1 — per-cut doneness targets in `EXP_TREE`** (fixes a real bug on the way)
`build_experimental_tree()` currently keeps doneness *names* per cut but the temperatures land
in the global `EXP_DONENESS_OPTIONS` on a first-seen-wins basis: `pork_chop.md` says
`medium: 63 °C`, `ribeye_steak.md` says `medium: 60 °C`, and whichever file is parsed first
wins for all cuts in the generated tree. (`_getAvailableDoneness()` prefers a live API
`temperature_ranges` when the loaded cut carries one, but the tree path has no such data.) Emit `doneness_targets: {medium: 63, well_done: 71}` on each cut object
(from that cut's own file) and let the panel prefer it over the global table.
*Files:* `generate_frontend_data.py` (`build_experimental_tree`, the `cut_obj` block),
`www/panel-class-template.js` (`_getAvailableDoneness`, the doneness label lookup).
*Acceptance:* pork chop shows 63 °C medium, ribeye 60 °C, and the existing gate/tests stay green.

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

## 2.7 B1 — "Common in these cuisines" on the cut card

**Goal.** The cut card explains the cut's place in the world's kitchens — and why the AI
wizard highlights it.

**Flow.** Pure panel join (D1), no generator change needed: for the open cut, find cuisine rows
whose `base_id`/`subcat` match the cut slug, keep the strongest grade (signature > bulk >
local), sort by rating, show up to six with icon + localized cuisine name, grouped by region.
A cut with no match shows nothing.

**Files.** `www/panel-class-template.js` (`_renderCutProfileCard`, ~4572).

**Acceptance.** Entrecôte lists Argentinian/French/American as signature; a cut with no
signature match (e.g. an offal cut) either shows bulk/local or nothing; Swedish labels used in
Swedish mode.

**Effort** S. **Risk** low. This is the best value/effort item in the plan.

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

## 2.11 Sequence

| Slice | Contains | Why this order | Estimate |
|---|---|---|---|
| 1 | P1 + B1 | Both are small, both fix/stop a real problem (global doneness table, cuisines invisible outside the wizard) | 1 release |
| 2 | C1 + A7 | Pure prompt context, no new UI, immediately visible quality change | 1 release |
| 3 | P2 + A2 | Digest builder is the biggest generator change; lands with the prompt block that uses it | 1–2 releases |
| 4 | A1 + P5 + A4 | The correctness core: model stops inventing temperatures, recipe becomes cookable | 1–2 releases |
| 5 | P3 + C3, then A3 | Dish seeds, then the "already researched" strip that reuses the same join | 1–2 releases |
| 6 | P4 + B5 | Occasions, last, because it is content- and calendar-heavy | 1 release |

## 2.12 What this plan deliberately does not change

- No cut file, doneness band or Swedish profile is edited; the files stay the only source.
- No new committed data file; every new constant is generated (D3).
- No second parser at runtime (2.0), no `cut → cuisine` table (D2), no dish→cut claim (B4).
- The panel stays a git-ignored artifact; only summaries are embedded (D4).
- USDA/Livsmedelsverket rules are untouched: A1 resolves to *the cut file's* number, never to a
  number the model or the prompt invents.

## 2.13 Verification per slice

Existing: `python3 scripts/check_swedish_profiles.py` (0 errors) and
`python3 -m unittest discover -s tests` (30 today) on every slice, plus a live install on the
owner's instance with the usual panel/`system_log`/`start_cook` checks.
New tests by slice: P1 per-cut targets (pork 63 ≠ beef 60), P2 digest values appear verbatim
in their leaf, C1/A7 prompt block present only when the data is sent, A1 override + flagged
unknown cut, A4 disabled button without a cut, B1 join result for a known cut, P4 occasion ids
exist in all three i18n files.

---

# Part 3 — Documented as future possibilities (not planned now)

Each entry: what it is, what it needs, why it waits.

**A5 — canonical method ids.** Prompt block + validation list. Waits for slice 4, where the
detail prompt is already being reworked for A1 (do them together).

**A6 — cut picker in the wizard.** New wizard step reusing `AI_PROTEIN_SUBCATS`. Waits because
A1 can work without it (model picks from a list), and the UI decision — mandatory step or an
"advanced" toggle — should be made with the wizard's north star in hand, not in a data release.

**A8 — flag temperature contradictions.** Compare the model's probe target with the cut's band
and show the disagreement. Depends on A1 (same lookup); a natural follow-up once A1 exists.

**B2 — `cuisine:` per source recipe.** One line per recipe in the cut file, then a cuisine
filter in 5.9. Content work across 755 files; lands after A3, which needs the same annotation
to label the "already researched" strip.

**B3 — cuisine filter in the MEATER tree.** Needs navigation design, not data. Biggest UX
decision in the catalogue; revisit when the MEATER path gets its next redesign.

**B4 — dish → cut mapping.** Rejected on principle. Kept here only so it is not re-proposed:
the fact does not exist in any source file, and inventing it is the defect this repository has
spent three releases removing.

**B6 — related cuts from the same cuisine.** Trivial once B1 exists (same join, different
query); waiting only for a place to put it that is not clutter.

**C2 — selected ingredients' notes in the prompt.** Send the `notes` of the chips the user
picked. Small, but it overlaps C1; do it in the same release if C1 lands cleanly.

**C4 — grade/rating as prompt priorities.** Part of C1's block ("these are the signatures, build
around them"); no separate work.

**C5 — `notes_sv` / `name_da` coverage.** Content, cuisine by cuisine. E1's coverage line and
E3's test are in place so the gap stays visible.

**D1–D4.** Not work items but rules for every future slice: one join key, no hand-kept mapping,
generated not committed, respect the artifact boundary.

**E1 — `notes_sv` backlog.** Start with the signature rows of the ten most-used cuisines if it
is done at all; never bulk machine translation.

**E2 — citations in AI recipes.** Follows A2/A3: once the digest and the "known" strip carry a
source, the detail view can print it.

**E3 — the regression checks.** One done (`notes_sv`), two planned: cuisine rows must have
`cat`, and a repo check that no Python module owns data a markdown file already owns.

**E4 — one owner per fact.** The acceptance rule for everything above.

---

## Scoring (from the catalogue, kept for reference)

| # | Idea | Value | Effort | Second source of truth |
|---|---|---|---|---|
| A1 | Cut-file target temperature in AI recipes | high | M | none |
| A2 | Method research digest in the prompt | high | M–L | none |
| A3 | Researched recipes as known suggestions | medium | S–M | none |
| A4 | AI recipe → MEATER cook loop | high | M | none |
| A7 | Swedish profile as prompt context | medium | S | none |
| B1 | "Common in these cuisines" | high | S | none |
| B5 | Occasions | medium | M | none (field in the file) |
| C1 | Cuisine content in the prompt | high | S | none |
| C3 | Dish names as seeds | medium | M | low (flag in the file) |
| A5 | Canonical method ids | medium | S | none |
| A6 | Cut picker in the wizard | high | M | none |
| A8 | Flag contradictions | medium | S | none |
| B2 | `cuisine:` per source recipe | medium | M (content) | none |
| B3 | Cuisine filter in MEATER | medium | L (design) | none |
| B4 | Dish → cut mapping | — | — | **rejected** |
| B6 | Related cuts | medium | S | none |
| C2 | Ingredient notes in the prompt | high | S | none |
| C4 | Grade/rating as prompt priority | medium | S | none |
| C5 | `notes_sv` / `name_da` | medium | L (content) | none |
| E1–E4 | Coverage, citations, checks, rule | high | S–M | none |
