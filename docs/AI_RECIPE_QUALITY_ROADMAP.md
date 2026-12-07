# AI recipes — the long-term plan (saved, not started)

**Written:** 2026-12-07, during 0.10.8.x. **Status:** proposal for a later overhaul.
Nothing in this file is implemented; the small correction that *is* implemented is described
in `docs/22f5f8cd174ece44c9d712fd-0.10.8.x.md`.

The reasoning behind it is in `docs/AI_RECIPE_CULINARY_KNOWLEDGE.md`.

---

## The change of shape

Today the model writes **prose**: a name, a list of ingredients and numbered steps. The app
then wants phases, so the model also writes machine settings, and the prose turns into a
control-panel script ("välj läge 'combi_crisp'").

The target is a **plan**: a small state machine for the dish that the app can render three
ways.

| Surface | Rendering |
|---|---|
| Recipe card (today) | components, steps, cues, tips |
| Appliance control (today) | `phases` with appliance, mode, temperature, duration, probe |
| Cooking partner (later) | the same plan, read out step by step, with state and rescue |

If the plan is right, the card, the machine and the conversation cannot disagree. If only
prose is written, the conversation has to be built from scratch later.

## The plan object (additive; the panel keeps working)

```jsonc
{
  "components": [
    {
      "id": "roast", "role": "protein",
      "cut": "moose_roast", "method": "oven_roast",
      "contributes": ["fat", "umami"],
      "target_temp_c": 54,
      "cue": "ytan är djupt mahognybrun och köttet ger efter lätt vid tryck",
      "rescue": "för blek yta: höj till 200 °C i 5 minuter, inte längre"
    }
  ],
  "steps": [
    {
      "n": 1, "component": "roast",
      "appliance_id": "ninja_combi_ninja_combi", "mode": "combi_roast",
      "temperature_c": 140, "duration_minutes": 60,
      "why": "den låga ugnen låter det fettfattiga köttet nå 54 °C innan ytan torkar",
      "cue": "proben står still på 48 °C i tio minuter — det är platån, inte stopp",
      "if_fails": "går temperaturen för fort: sänk 20 °C, öppna inte ugnen",
      "state_after": "steken är brynt och på 54 °C, vilar"
    }
  ],
  "plate": {
    "fat": "grädde", "acid": "svarta vinbär",
    "textures": ["knaprig", "krämig"],
    "lift": "krossad kryddpeppar vid servering"
  }
}
```

`cue`, `why`, `if_fails`, `state_after`, `component` and `plate` are new. Everything else
already exists in `AIRecipeDetail`.

## Four layers, in the order they pay off

### Layer 1 — the plan shape (small, no new cooking data)

Add the fields above to the detail prompt's JSON schema and to `AIRecipeDetail`, render
`cue` and `why` in the card ("klart när …"), keep `if_fails` behind a fold. Validate
`components` against the ingredient list so nothing is orphaned.

Cost: one schema, one parser, one card section. Payoff: the same artifact starts serving a
future conversation, and today's card becomes usable while cooking.

### Layer 2 — method families (~20 small files)

Signals and rescues are *generic technique*, not cut-specific: "not browning" is the same
problem for a steak, a mushroom and a potato. There are exactly 20 method ids in
`METHOD_MODE_FAMILIES`, so this is 20 files, not 197 cuts × 3 methods.

Each file: what done looks like, what the three common failures look like, and the rescue
for each. Written from the leaves' existing "Cut profile" prose plus the owner's own
experience. `www/techniques/<method>.md`, `KCE:TECHNIQUE` frontmatter, same generator rules
(cooking data only in markdown, never in `catalog_metadata.json`).

Cost: 20 files × ~25 lines. Payoff: the rescue half of every recipe, written once.

### Layer 3 — balance and cuisine grammar (editorial, checkable)

- **Balance**: each component declares what it contributes; the plate must hold a fat, an
  acid and two textures, with no dimension doubled. This is the honest version of "what
  goes with what" — it is a floor, not a flavour-pairing database (see the knowledge doc
  for why that database was rejected).
- **Grammar**: five lines per cuisine — its fat, its acid, its aromatic base, its starch,
  its serving pattern, three signature dishes. Only for the cuisines the cook actually
  selects; a missing grammar degrades openly, like the `smoker` stub does today.

Cost: a `plate` check plus ~5 lines in each of the cuisines that get used. Payoff: a Thai
dish stops being a Swedish stew with chilli.

### Layer 4 — attribution and the star loop (the only taste signal)

`save_cook` already stores `cook_type`, `recipe_id`, `recipe_name`, `ingredients`,
`appliance_id`, `recipe_data`, `ease_rating`, `result_rating`. It does **not** store
`cut_slug`, `method` or `phase_modes`, so a star cannot be attributed to a technique.

Add those three fields at save time, then read the ratings back per cut × method. A method
that consistently rates badly on a cut is a candidate for a catalogue fix — with the caveat
that the rating is one cook's, on one evening, on one appliance.

Cost: three fields. Payoff: the first non-guess signal about whether the recipes are good.

## Order of work, and what not to build

1. Plan shape + `plate` check (weeks, no editorial work).
2. Ten method files for the most used methods, then the rest.
3. Cuisine grammar for the three or four kitchens actually in use.
4. Attribution fields, then read the stars for a month before drawing conclusions.

Do **not** build yet: a chat interface, voice, real-time appliance control, a
compound-pairing database, a fine-tuned model, or per-cut prose for every leaf. All of it
depends on the plan shape and none of it makes the plan better.

## Open questions for the owner

- Which ten methods first? (`oven_roast`, `air_fryer`, `braise`, `pan_sear`, `boil`,
  `steam`, `pressure_cooker`, `slow_cooker`, `simmer`, `grill` is the proposal.)
- Is the "why" allowed to live in `tips` (cheap) or must it be per step (better for a
  partner, more output tokens)?
- Which agent should the instance use? As of 2026-12-07 the configured primary returned
  HTTP 402 and the fallback writes markedly terser recipes than the same prompt produces
  on a capable agent. No prompt work can compensate for that.
