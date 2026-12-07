# AI recipes — what makes one good, and what this repository can prove

**Audience:** anyone (human or agent) changing the AI recipe path in
`custom_components/kitchen_cooking_engine`. This file records the reasoning, not the
recipes. Cooking data still lives in `www/recipes/**` and `www/cuisines/**` only.

**Status:** written 2026-12-07, during 0.10.8.x. The measurements it refers to are in
`docs/22f5f8cd174ece44c9d712fd-0.10.8.x.md`.

---

## 1. A recipe has three jobs, and they are not the same job

| Job | What the cook needs | What it looks like in this app today |
|---|---|---|
| **Decide** | "is this the dish I want tonight, with what I have?" | the four suggestions |
| **Execute** | "what do I do now, in what order, on which appliance?" | instructions + phases |
| **Recover** | "it is not going as planned — what now?" | *nothing* |

The third job is the one the app does not do at all, and it is the one an interactive
cooking partner would live on. Everything below is written with that in mind: a recipe
that cannot be recovered from is a script, not a recipe.

The same artifact should be able to serve all three, and in a few years a fourth surface —
a conversation, step by step, while the food is on the heat. That is only possible if the
recipe carries *why* and *what to look for*, not only *what to do*. Prose that has neither
cannot be talked about later; it can only be read out.

## 2. How cooks actually build a recipe

Read from the professional side (America's Test Kitchen's development process), the
editing side (The Kitchn's recipe style guidance, Dianne Jacob's food-writing rules) and
the teaching side (Samin Nosrat, *Salt Fat Acid Heat*; Harold McGee on heat and browning):

1. **Many recipes are read, few are cooked.** ATK reads 80–100 versions of a dish and
   cooks 5–7. The dish is the *consensus of precedents*, not an invention.
2. **Doneness is a sign, not a clock.** Every professional recipe says what the food looks,
   sounds, smells or measures like when it is done; the time is a warning, not the goal.
3. **The "why" is what lets a cook deviate.** "Sear in batches so the pan stays hot" is
   usable when the pan is crowded; "sear the meat" is not.
4. **The plate is balanced before it is garnished.** Fat, acid, salt, texture contrast.
   A dish is finished when those are in place, not when the last ingredient is used up.
5. **A cuisine is a grammar, not a shopping list.** Its fat, its acid, its aromatic base,
   its starch and its serving pattern. Without them, "Thai" is a Swedish stew with chilli.
6. **Failure is expected.** Split sauces, pale crusts, dry roasts, soggy starches — each has
   a known rescue, and the rescue is generic technique, not recipe-specific.

## 3. What this repository can and cannot use as a source of "good"

Short version: only three things can say a dish is good.

- **Precedent.** The cut files cite source recipes ("serve with", "pairs well with",
  named traditions). A combination that a cited recipe makes is defensible; one that a
  model invents is not.
- **The cook's own stars.** `save_cook` already stores `ease_rating` and `result_rating`.
  That is the only real preference signal the project will ever have.
- **Explicit editorial rules.** "A promised crust needs a dry phase", "rest the roast for
  the minutes the method publishes", "the acid must be one this cuisine uses".

What cannot be used:

- **Flavour-compound pairing scores.** The compound-matching hypothesis behind modern
  "pairing" apps has been widely criticised and the derived indices do not predict liking.
  Co-occurrence of two ingredients in a corpus is evidence that people cooked them
  together, not that the pair tastes good.
- **Ingredient checklists.** "Contains a fat, an acid and a vegetable" is satisfiable by a
  bad dish. It is a floor, never a target.
- **Longer prompts.** Measured: the detail prompt grew from ~6.5 k to ~14 k characters
  during 0.10.8.x; the recipes did not get better. Rules compete with each other and the
  model satisfies the ones that are easiest to check.

## 4. The seven things a generated recipe must carry

This is the minimum substrate for both today's static card and tomorrow's conversation.
None of it requires new cooking data — it is all in the cut files already, or it is a
sentence the model can write.

1. **Components.** Protein, starch, vegetable, sauce, garnish — each with its own cut,
   method and target. A recipe is a set of components, not a list of steps.
2. **Method per component**, chosen from that cut's published methods.
3. **Doneness**: the temperature band and the sensory sign.
4. **Why**: one clause per component, so a cook (or an agent) can adapt.
5. **Failure and rescue**: what goes wrong with this method, and what to do.
6. **Balance**: which component supplies fat, acid, salt, and which two textures the plate
   contrasts.
7. **Cuisine grammar**: the fat, acid, aromatic base and serving pattern of the chosen
   kitchen.

Today only (1)–(3) exist in the data. (4)–(7) are the roadmap in
`docs/AI_RECIPE_QUALITY_ROADMAP.md`.

## 5. The catalogue is a yardstick, and it has edges

`www/recipes/**` already answers, per cut × method: published methods, doneness bands,
rest time, carryover, dry versus wet, and the "Cut profile" paragraph that says *why* the
method suits the cut. `ai_cut_catalogue.py` turns that into prompt text and into checks
(`surface_problems`).

It does **not** answer: what a step should look like when it is done, what to do when it
is not, how the components balance, or what the cuisine's grammar is. Those are the four
gaps, in the order they should be filled.

The catalogue also has a trap: its "Cut profile" paragraph is *research prose written for
a human*, and the model reads it literally. A leaf that says oven roasting this cut means
"a semi-dry roast in a pan full of water" gets exactly that — water in the pan, no crust —
even when the dish name promises roasted potatoes. The leaf is not wrong; the recipe is
under-specified about which of the leaf's traditions it is following. When in doubt, quote
the leaf's own words in the prompt rather than paraphrasing them.

## 6. Failure taxonomy observed in simulation (December 2026)

Twelve dishes across eight cuisines, four prompt versions, one real agent, measured with
`scripts/ai_recipe_live.py` and `scripts/ai_recipe_review.py`:

| Failure | What it looked like | Where it comes from |
|---|---|---|
| **Machine prose** | "Sätt Ninja Combi på combi_roast", "välj läge 'combi_crisp'" in 10–11 of 12 recipes | a prompt rule that demanded the mode be named in the step |
| **Invented components** | "Använd MultiFry för att tillaga en sidrätt (valfritt)" | a rule (and a validator) demanding that every selected appliance be used |
| **Wrong technique for a chosen ingredient** | potatoes pressure-cooked for 30 min beside a roast | every selected ingredient must appear, and every appliance must work |
| **No reason, one texture** | 64 of 72 steps carried no why; 11–12 of 12 dishes named a single texture | the JSON has fields for steps and tips, none for the cooking itself |
| **Prompt bloat** | 6.5 k → 14.1 k characters in five weeks | rule added per bug, none removed |
| **Agent ceiling** | the same prompt through a stronger agent produced sear, cues, reasons, texture contrast and a 20-minute rest; through the configured fallback it produced six terse steps | the instance's primary agent returned HTTP 402 (credits) and the backup is markedly weaker |

The last row matters more than the others: **the recipe is as good as the agent that
writes it.** A prompt can only remove things the model would otherwise do wrong; it cannot
add craft the model does not have.

## 7. The measuring instrument

`scripts/ai_recipe_sim.py` builds the real prompts without Home Assistant.
`scripts/ai_recipe_live.py` sends them to the owner's own conversation agent and scores
the answers with this checkout's yardstick (so an older prompt is measured with today's
instrument). `scripts/ai_recipe_review.py` counts the cook-side failures above.

It can see: orphan ingredients, time-only steps, missing cues, missing reasons, mode ids in
prose, missing fat/acid/texture, unlisted seasoning, rest outside the cut's band.

It cannot see: whether the dish tastes good, whether the combination is a good idea, or
whether the timing suits a real evening. Those need the cook's stars, which is the last
item on the roadmap and the only one that cannot be automated.

## 8. What not to conclude

- The mechanical numbers are not quality. Two arms can score identically and read very
  differently; the flags are there to stop a conversation about taste from becoming an
  opinion poll, not to replace reading the recipes.
- A short recipe is not a bad recipe. The failure above is not length, it is the absence of
  a sign, a reason and a rescue.
- A rule that cannot be checked will be ignored, and a rule that can be checked will be
  satisfied cheaply. Both halves of that sentence caused a regression in 0.10.8.x.
