# Cross-using the two data sets: cut files ↔ cuisine files

Status: idea catalogue, nothing implemented. Companion to the audit in
`docs/22f5f8cd174ece44c9d712fd-0.10.5.x.md` (v0.10.5.2).

---

## 0. Where the line actually runs (corrected audit)

The two data sets are both in the repository, both generated into the same panel, and both
under-used in the *other* direction.

**Cut files** — `www/recipes/**/*.md` (187 cuts, 191 tree nodes, 755 files):

| Data | Present | Who reads it today |
|---|---|---|
| `KCE:CUT` frontmatter: `category`, `meat`, `cut_type`, `methods`, `doneness` bands (`target/min/max`, `usda_safe`), `recommended_doneness`, `name_sv/da` | yes | panel tree, `start_cook`, temperature model |
| `## Cut profile` / `## Styckesprofil` | yes, all cuts | cut profile card (5.9) |
| `KCE:CUT_METHOD` leaves: pull/rest temperatures, technique notes, `## Source recipes` with citations, `## Temperature consensus` | yes | panel via lazy fetch of the markdown (`RECIPE_INDEX`) |
| Anything at all in the **AI recipe path** | — | only the 160 cut names in `AI_PROTEIN_SUBCATS`, used as badges |

**Cuisine files** — `www/cuisines/*.md` (103 cuisines, 12 863 ingredient rows):

| Data | Present | Who reads it today |
|---|---|---|
| Frontmatter: `region`, `region_name/icon`, `description`, `description_sv/da`, `icon`, `name_sv/da` | yes (103/103 sv+da descriptions) | AI wizard picker + description panel |
| Ingredient rows: `id`, `name`, `name_sv`, `cat`, `grade` (signature/bulk/local), `rating` (1–10), `notes` | yes (all rows) | AI wizard ingredient grid, ordering, badges, tooltips |
| `notes_sv` | **0 rows** | panel supports it; nothing to show (v0.10.5.2 made the gap visible) |
| Cuisine *knowledge* (what the cuisine cooks, its signature dishes, its statistics) in the **AI prompt** | — | only the cuisine id turned into a display name |

So: the cut tree is fully exploited inside MEATER and inert inside the AI builder; the
cuisine inventory is fully exploited inside the AI wizard's picker and inert everywhere
else, while the cuisine *content* never reaches the model at all.

---

## A. Cut files → AI recipe path

### A1. Let the cut file own the probe temperature
Today `_build_detail_prompt` asks the model for `"use_probe": true, "target_temp_c": 74` and
tells it to verify temperatures with web search, while `ribeye_steak.md` already states
`medium_rare: 54 °C` and `ribeye_steak-grill.md` states "pull at 52–54 °C, rest to 57 °C".
Send the cuts of the chosen protein (20–40, not 187) with their doneness bands, require
`cut_slug` + `doneness` in the answer, and resolve the served target from the file.
**Gives:** no more invented doneness for meat; the AI recipe becomes cookable on the probe.
**Needs:** two fields on `AIRecipeDetail`, a lookup, a prompt block. No new data, no new table.
**Risk:** model picks a cut that does not exist → validate against the sent list and fall back.

### A2. Prompt the method research, not just the name
Per protein/cuisine, send a compact digest from the method leaves: pull/rest temperatures,
one-line technique notes ("turn every 30 s", "salt 2 h ahead", "two zones for thick cuts"),
one source citation per method. **Gives:** generated recipes inherit real technique.
**Needs:** a digest builder in the generator (top-k per protein), a token budget cap.
**Risk:** prompt size; must stay a digest, never whole files.

### A3. Offer researched recipes as "known" suggestions
The leaves already hold attributed recipes (the ribeye grill leaf has Danish, Spanish and
Chinese-American sources with URLs). Show them next to the model's four ideas, with
attribution and `recipe_origin: known`. **Gives:** grounded alternatives, zero invention.
**Needs:** a `sources` field on the suggestion and a small retrieval step.
**Risk:** duplication of the MEATER recipe links — same files, different entry point; keep one
renderer.

### A4. Close the loop: AI recipe → MEATER cook
Attach `cut_slug`, `doneness` and `method` to the AI recipe and offer "cook with MEATER"
through the same `start_cook` call the MEATER path uses. Conversely, list an AI recipe under
its cut in the MEATER recipe links. **Gives:** one recipe, both paths.
**Needs:** A1 first; a storage key so the recipe survives a reload.
**Risk:** two recipe stores (session recipes are in-memory today) — decide the owner before building.

### A5. Method names from the file, not from the model
`methods:` in each cut lists `grill`, `sous_vide`, `air_fryer`, `oven_roast`, `pan_sear` …
Pass those canonical ids so the AI names a method the appliance layer understands, instead of
free text ("grilling", "BBQ"). **Gives:** phases and appliances line up; the recipe can pick
real programs. **Needs:** prompt block plus a validation list. **Risk:** low.

### A6. Pick the cut, not just the protein
The wizard today asks for free-text ingredients. Let the protein drill-down be the cut tree
(same `AI_PROTEIN_SUBCATS` the badges already use), so the chosen protein is a real cut id.
**Gives:** A1 falls out for free; recipes are tied to a catalog entry from the start.
**Needs:** UI step in the wizard, reuse of the existing subcat data.
**Risk:** UX addition — decide whether it is mandatory or an "advanced" toggle.

### A7. Swedish prose from the Swedish profile
When the UI is Swedish, pass the cut's `## Styckesprofil` as context so the generated recipe
uses the same terminology as the picker (entrecôte, inte ribeye). **Gives:** consistent
Swedish, no "ryggbiffsstek = entrecôtestek" class of error.
**Needs:** the Swedish profile text in the prompt (short — one paragraph per cut).
**Risk:** token budget again; one cut only, which A1/A6 already narrows.

### A8. Validate phase temperatures against the file
The detail prompt asks for phases with temperatures; compare them with the cut's bands and
the method's pull range, and flag a mismatch in the UI ("model says 74 °C, entrecôte × grill
research says 52–54 °C pull"). **Gives:** a visible, honest disagreement instead of a silent one.
**Needs:** a small comparison function; no new data. **Risk:** false positives when the phase
temperature is an oven temperature, not a core temperature — compare only probe targets.

---

## B. Cuisine files → MEATER path

### B1. "Common in these cuisines" on the cut card
Cuisine rows already carry `subcat` and `base_id` (prefixed to cut slugs) plus `grade` and
`rating`; the panel already prefix-matches cut ids for badges. Join in the panel and show e.g.
Entrecôte → Argentinian, French, American (signature). **Gives:** discovery, and an explanation
for why the AI wizard highlights a cut. **Needs:** nothing new — `_renderCutProfileCard` reads
constants already in the panel. **Risk:** very low. Best value/effort in the whole list.

### B2. Tag source recipes with a cuisine
Each `## Source recipes` entry is from a specific tradition (the ribeye leaf: Danish, Spanish,
Chinese-American). One `cuisine:` line per source recipe, written in the cut file that owns it.
**Gives:** a cuisine filter in 5.9 — "show me only the Spanish takes on this cut".
**Needs:** one line per recipe (755 files, incremental). **Risk:** low, and the fact lands in
the file that owns it instead of a side table.

### B3. A cuisine filter in the MEATER tree
Region/icon/`description_sv` are already generated. A cuisine filter before the cut tree could
reuse B1 to rank cuts, and B2 to rank recipes. **Gives:** "what do I cook tonight, Swedish?"
**Needs:** UX design; the data is there. **Risk:** a new navigation layer in a panel that is
already deep — needs a real design pass, not a bolt-on.

### B4. Signature dishes per cut
Cuisine files do contain dishes (Gravlax, Köttbullar, Inlagd sill, Surströmming), but as
*ingredient rows*, not linked to cuts. A dish→cut table would be invented data, which is the
defect this repository just spent three releases removing. Only viable if the cut file itself
names the dish (its profile or source recipes already do). **Verdict:** do not build a mapping.

### B5. Seasonality and holidays from the notes
Cuisine `notes` often carry occasions (midsummer, jul, påsk, kräftskiva). A "seasonal" flag
could highlight cuts around those dates — but the occasions are prose, not fields.
**Needs:** an explicit field per row (content work). **Risk:** string-scraping prose is fragile.

### B6. "Try another cut from the same cuisine"
On the cut card, suggest sibling cuts in the same subcat that the same cuisine rates highly.
**Gives:** a natural next step from B1. **Needs:** B1. **Risk:** low.

---

## C. Cuisine files → AI path (the half-used direction)

### C1. Send the cuisine's content, not its name
`ai_recipe_builder.py:632` reduces the selection to `c.replace('_',' ').title()`. Sending the
cuisine description (already localized) plus its signature proteins/dish names would anchor
the model in the actual tradition rather than in a Wikipedia-level idea of it.
**Needs:** pass ids through `api.py` (already there) and resolve them server-side from the
generated data — or better, from the cuisine files directly, so the prompt never depends on
the panel artifact. **Risk:** prompt size (one paragraph + ~10 names per cuisine).

### C2. Send the selected ingredients' research notes
The user's chosen chips come from cuisine rows that have `notes` with usage tips and sources.
Those notes explain *how* the ingredient is used in that kitchen — exactly the context the
model lacks. **Needs:** ids or names → notes lookup; cap at the selected ingredients.
**Risk:** notes are English; Swedish output then mixes languages in the prompt only, which is fine.

### C3. Dish names as seeds
"Köttbullar", "Gravlax", "Jansson" are already in the files as named entries. Offer them as
one-tap seeds: "suggest a recipe for this dish" instead of "invent something with pork and
potato". **Gives:** recognisable dishes rather than generic AI food.
**Needs:** distinguish dish rows from ingredient rows (they are currently mixed, e.g. `sv_gravlax`
next to `sv_fask`); one flag or a naming convention. **Risk:** the flag itself is new data —
keep it in the cuisine file, not a side list.

### C4. Grade and rating as prompt priorities
Signature ingredients are the cuisine's identity; bulk is what people actually cook; local is
regional pride. Telling the model "these three are the cuisine's signature, build around them"
is free ranking information the prompt currently ignores.
**Needs:** pass grade/rating with the ingredient names. **Risk:** none material.

### C5. Localized notes and names for the output language
`name_sv` exists on every row; `notes_sv` does not (v0.10.5.2). For Danish output there is no
`name_da` on cuisine rows at all. **Verdict:** worth doing as content, not as code.

---

## D. Shared seams worth formalising

### D1. One join key
`PROTEIN_TO_SUBCAT` (ingredient id → protein group) plus `subcat`/`base_id` (inferred from the
ingredient name) plus the cut's `meat`/`category` are enough to join the two sets without a
single new table. Any future cross-use should go through this key.

### D2. Never a hand-kept mapping table
`CUISINE_TO_REGION`, `INGREDIENT_CATEGORIES` and `INGREDIENT_NAMES_SV` were removed in 0.10.4.9
because they restated the files. A `cut → cuisine` or `dish → cut` table would be the same
mistake. Derive it, or put the fact in the file that owns it (B2), never in a third place.

### D3. Generated, not committed
If a cross-use needs a precomputed constant (e.g. `AI_CUT_CUISINES` for B1), it belongs in the
generator's output, like `AI_CUISINE_TO_REGION` today — never as a checked-in JSON that can
drift from the markdown.

### D4. Respect the artifact boundary
The panel is 7.9 MB and already fetches recipe markdown lazily per cut. Cross-use that adds
text to the panel must stay a summary; anything long stays behind the existing fetch.

---

## E. Quality and maintenance

### E1. `notes_sv` coverage
12 863 English research notes, 0 Swedish. Content backlog, never machine-translated in bulk
(that is what produced the v0.10.4.4 profile incident). Start with signature rows if it is done
at all; v0.10.5.2 prints the coverage on every build.

### E2. Citations in AI recipes
If A2/A3 land, an AI recipe can name the file its technique came from. Cheap once the digest
exists, and it makes the difference between "the AI says 54 °C" and "the entrecôte × grill
research says 54 °C" visible to the user.

### E3. Tests that would have caught the last three defects
- `notes_sv` flowing through the generator (added in v0.10.5.2);
- every cuisine row's `cat` present (the `INGREDIENT_CATEGORIES` dead fallback was invisible);
- no Python module containing a constant that a markdown file already owns (a grep-level check
  with an allowlist would have flagged `CUISINE_TO_REGION`).

### E4. One owner per fact
The recurring failure in this repository is a fact with two homes. Every idea above is scored
by that rule: A1, A2, A6, A7, A8, B1, B2, B6, C1–C4 and D1 reuse existing owners; B4, B5 and
C3 need a new field *inside the owning file*; anything requiring a new cross-reference table
is rejected.

---

## F. Scoring

| # | Idea | Value | Effort | Risk of a second source of truth |
|---|---|---|---|---|
| A1 | Cut-file target temperature in AI recipes | high | M | none |
| A2 | Method research digest in the prompt | high | M–L | none |
| A3 | Researched recipes as known suggestions | medium | M | none (reuse) |
| A4 | AI recipe → MEATER cook loop | high | M | none (storage design needed) |
| A5 | Canonical method ids in the prompt | medium | S | none |
| A6 | Cut picker in the AI wizard | high | M | none (reuse tree) |
| A7 | Swedish profile as prompt context | medium | S | none |
| A8 | Flag phase/target temperature mismatch | medium | S | none |
| B1 | "Common in these cuisines" on the cut card | high | S | none (derived join) |
| B2 | `cuisine:` per source recipe | medium | M (content) | none (fact in the file) |
| B3 | Cuisine filter in the MEATER tree | medium | L (design) | none |
| B4 | Dish → cut mapping | low | — | **high — rejected** |
| B5 | Seasonality from notes | low | M (content) | medium |
| B6 | Related cuts from the same cuisine | medium | S | none |
| C1 | Cuisine description in the prompt | high | S | none |
| C2 | Selected ingredients' notes in the prompt | high | S | none |
| C3 | Dish names as seeds | medium | M | medium (needs a flag) |
| C4 | Grade/rating as prompt priorities | medium | S | none |
| C5 | `notes_sv` / `name_da` coverage | medium | L (content) | none |
| E3 | Regression checks | high | S | none |

S ≈ a sitting, M ≈ a release or two, L ≈ a design pass or deliberate content work.

---

## G. If a first slice is picked

The cheapest honest value is **B1 + C1 + C4** (all read data that already exists, no new
fields), followed by **A1 + A5** (the correctness fix: the model stops inventing the
temperature and the method vocabulary). A6 and A4 are the bigger product moves; B2, C3 and C5
are content work with a clear owner per fact.
