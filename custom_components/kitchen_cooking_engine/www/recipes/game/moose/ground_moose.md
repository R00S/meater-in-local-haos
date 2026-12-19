<!-- KCE:CUT
type: cut
slug: ground_moose
name: Minced Moose
name_sv: Älgfärs
name_da: Hakket elgkød
category: game
meat: moose
cut_type: Moose
usda_safe_c: 71
usda_safe_f: 160
recommended_doneness: well_done
methods:
- grill
- oven_bake
- pan_fry
- simmer
- smoker
culinary_groups: [B, D]
doneness:
- name: well_done
  target_c: 71
  target_f: 160
  min_c: 68
  min_f: 155
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
cooking_methods_researched: 0 # The 2026-12-19 sweep added the smoker leaf, but it holds only 2 records (below the 4–6 floor) and braise is still open, so the sweep is not complete.
quality_assessed: 2026-12-19
rest_time_min: 2
rest_time_max: 5
carryover_temp_c: 2
-->
# Minced Moose — Cut Overview

## Cut profile

Minced moose (*älgfärs*, *hakket elgkød*, *hirven jauheliha*, *лосятина*) is the moose
equivalent of ground beef: loin, haunch and shoulder trim put through a grinder, sold loose or
formed into patties, meatballs and burger shapes. It is even leaner than the whole-muscle cuts
it comes from — moose carries almost no intramuscular fat — so mince is typically blended with
pork fat, bacon, cream or stock to keep it from crumbling, which is why Nordic mince recipes so
often pair it with cream, egg and potato flour rather than treating it as a plain burger.

**This is ground meat, not a whole muscle, and the temperature rule changes with that.** The
whole-muscle moose cuts in this project target 63 °C / 145 °F, because bacteria stay on the
surface of an intact steak. Grinding spreads that surface through the mass, so the USDA
ground-meat minimum applies: **71 °C / 160 °F**, and there is no rare or medium-rare option
here the way there is for a moose steak. Carryover is small (1–2 °C) because a thin patty or a
loose pan of mince transfers heat quickly, so pull at the target rather than below it.

Lean game mince also dries fast once it passes the safety point: the same rule that makes rare
moose steak good makes well-done moose mince dry, so fat or liquid has to be built into the
mixture rather than relied on from the meat.

### What the twenty-four fetched sources say about temperature

This is the cut's most important finding. Of twenty-four recipes across five leaves, **seven
publish a numeric internal temperature**:

- **Safe probed targets (six records):** Reader's Digest Canada **160 °F / 71 °C**, Cast Iron
  Skillet Cooking **160 °F / 71 °C**, Bradley Smoker **160 °F / 71 °C**, Girl Heart Food
  **165 °F / 74 °C** (pan-fry), Grillfürst **70 °C** core, and Receptfavoriter **72 °C**. All
  sit at or above the USDA ground-meat minimum.
- **One numeric record is unsafe:** All-About-Moose (Canada) meatloaf at **150 °F / 65.6 °C**,
  5.6 °C *below* the USDA ground-meat minimum.
- **Two records publish unsafe word cues instead of numbers:** From Field to Table (US) moose
  burgers, "rare to medium rare (do not over cook)", and Lawrence Bay Lodge (Canada) moose
  burgers, "medium doneness, 4–5 minutes per side".
- **The remaining fifteen records** — the four silent pan-fry records (Swedish ×2, Danish, Russian),
  every simmer record, the Finnish and one Swedish oven record, the Canadian and the Swedish
  grill records, and the US smoker burger — publish **no temperature at all** and judge doneness
  by colour, time, or a lid.

So the 71 °C / 160 °F band carried by this cut comes from the USDA rule plus the safe numeric
records; it is not a consensus of the whole corpus, and one numeric record and two word cues
give unsafe advice. That is written down here rather than smoothed over.

### Per-method temperature application (researched 2026-12-19)

| Method | Leaf | Sources | Observed numerical evidence | Measured band | Gate status |
|---|---|---|---|---|---|
| Pan fry | [pan_fry](./ground_moose-pan_fry.md) | 5 (SE ×2, DK, RU, CA) | **165 °F / 74 °C** probed (CA); 4 silent | 74 °C (one source) | ⚠️ count + distinct met; 1 numeric, below the three-numeric gate |
| Grill | [grill](./ground_moose-grill.md) | 6 (CA ×3, US, DE, SE) | **160 °F / 71 °C** probed (CA); **70 °C core** probed (DE); "rare to medium rare" (US, unsafe); "medium doneness" (CA, unsafe); 2 silent | 70–71 °C (two safe sources) | ⚠️ count + distinct met; 2 numeric, below the three-numeric gate, no consensus claimed |
| Oven bake | [oven_bake](./ground_moose-oven_bake.md) | 5 (CA, US, FI, SE ×2) | **160 °F min.** (US); **150 °F** (CA, unsafe); **72 °C** (SE); 2 silent | 65.6–72 °C | ✅ count + distinct + three numeric met; consensus written over three sources |
| Simmer | [simmer](./ground_moose-simmer.md) | 6 (SE ×3, FI, CA, US) | **no source publishes a temperature**; 10 min to 6 h cooks | none published | ⚠️ count + distinct met; 0 numeric |
| Smoker | [smoker](./ground_moose-smoker.md) | 2 (CA, US) | **160 °F / 71 °C** probed (CA); 1 silent | 71 °C (one source) | ⚠️ count open (2 of 4–6); Group B only; COLLECTION INCOMPLETE |

**Swedish practice**: Livsmedelsverket requires ground meat to reach 70 °C core temperature before it is considered cooked through, because grinding distributes surface bacteria through the whole mass ([köttfärs](https://www.livsmedelsverket.se/matvanor-halsa--miljo/matsvinn/svinnkoll/kottfars)); the USDA figure for ground meat is 71 °C.

## Styckesprofil

Älgfärs mals av bog, bringa och bakdel och är ännu magrare än helmuskelsnitten, eftersom älgen har nästan inget intramuskulärt fett. Därför blandas den ofta med fläskfett, grädde, ägg eller ströbröd — annars smular färsen sönder i pannan. Malet kött måste vara genomstekt: Livsmedelsverket anger 70 °C för köttfärs, eftersom malningen fördelar ytans bakterier genom hela massan. Eftervärmningen är liten, omkring 2 °C, så dra inte färsen under målet; mager viltfärs torkar dessutom fort när den passerat.

## Summary

Minced moose is lean ground game meat, so every method on this cut adds fat or liquid — pork
fat, bacon, speck, pancetta, cream, a bread-and-egg panade — and cooks the mince through to the
ground-meat minimum of **71 °C / 160 °F**. The research covers five methods — pan fry, grill,
oven bake, simmer and smoker — across five leaves and **24 recipe records**. **Pan fry** (5
records, Groups B and D) pairs four Nordic and Russian stovetop recipes with one Canadian
cast-iron burger, the leaf's only numeric source (165 °F / 74 °C). **Grill** (6 records, Groups
B and D) has two safe probed targets (160 °F / 71 °C and 70 °C) and two unsafe rare/medium
cues. **Oven bake** (5 records, Groups B and D) is the strongest numeric leaf: three numeric
sources at 150 °F (unsafe), 160 °F and 72 °C, so it is the only leaf that meets the
three-numeric gate with a consensus written over three sources. **Simmer** (6 records, Groups B
and D) has no temperature at all and cooks by time and sauce. **Smoker** (2 records, Group B) is
new on 2026-12-19: one probed 160 °F / 71 °C and one silent, below the 4–6-source floor.
Groups B and D are present; Groups A and C are absent. The doneness is set at `well_done` /
71 °C and the frontmatter band (68–77 °C) is left as it is.

## Temperature consensus

The methods do not share one internal figure. Recorded as published, never averaged:

| Method | Internal figures in the leaf | How it maps to the 71 °C / 160 °F ground-meat floor |
|--------|------------------------------|----------------------------------------------------|
| Pan fry | 1 numeric record: **165 °F / 74 °C** (Girl Heart Food, probed) | 3 °C above the floor; recorded as published, not averaged; no leaf consensus (below the three-numeric gate) |
| Grill | 2 numeric records: **160 °F / 71 °C** (Reader's Digest Canada), **70 °C** (Grillfürst) | Both safe; 71 °C matches the floor and 70 °C matches Livsmedelsverket's ground-meat figure. Two word cues ("rare to medium rare", "medium doneness") are unsafe and excluded from the band |
| Oven bake | 3 numeric records: **150 °F / 65.6 °C** (All-About-Moose, unsafe), **160 °F / 71 °C** (Cast Iron Skillet Cooking), **72 °C** (Receptfavoriter) | 71 °C and 72 °C sit at or just above the floor; 150 °F is 5.6 °C below it and is recorded, not adopted. Leaf consensus written over three sources |
| Simmer | None; 6 records cook by 10 min to 6 h time and sauce | No probe figure |
| Smoker | 1 numeric record: **160 °F / 71 °C** (Bradley Smoker, probed) | Matches the floor; 1 of 2 records, no leaf consensus |

Across the seven numeric records the range is **65.6–74 °C**. Six are at or above the 71 °C
ground-meat rule and one (150 °F / 65.6 °C) is below it. The cut's `well_done` target of
71 °C / 160 °F (band 68–77 °C) covers the safe figures; the unsafe numeric record and the two
unsafe word cues are kept as flagged divergence, and no consensus is forced below each leaf's
own gate.

## Research files by cooking method

| Method | Leaf | Records | Numeric records | Groups | Gate status |
|--------|------|---------|-----------------|--------|-------------|
| Pan fry | [pan_fry](./ground_moose-pan_fry.md) | 5 (SE ×2, DK, RU, CA) | 1 (165 °F / 74 °C) | B, D | ⚠️ count + distinct met; 1 numeric, no consensus opened |
| Grill | [grill](./ground_moose-grill.md) | 6 (CA ×3, US, DE, SE) | 2 (160 °F / 71 °C; 70 °C) | B, D | ⚠️ count + distinct met; 2 numeric, below three-numeric gate, no consensus claimed |
| Oven bake | [oven_bake](./ground_moose-oven_bake.md) | 5 (CA, US, FI, SE ×2) | 3 (150 °F unsafe; 160 °F; 72 °C) | B, D | ✅ count + distinct + three numeric met; consensus written |
| Simmer | [simmer](./ground_moose-simmer.md) | 6 (SE ×3, FI, CA, US) | 0 | B, D | ⚠️ count + distinct met; 0 numeric |
| Smoker | [smoker](./ground_moose-smoker.md) | 2 (CA, US) | 1 (160 °F / 71 °C) | B | ⚠️ count open (2 of 4–6); Group B only; COLLECTION INCOMPLETE |

Collection status: 24 records across 5 leaves. Total numeric records: 7 (pan fry 1, grill 2,
oven bake 3, smoker 1; simmer 0); non-numeric records: 17. Method sweep: the 2026-12-19 sweep
added the `smoker` leaf with 2 records; `braise` was searched and returned no qualifying
sealed-pot minced moose source; `air_fryer` was searched-negative. Because the smoker leaf is
below the 4–6-source floor and `braise` stays open, `cooking_methods_researched` is 0. No leaf
was added for braise or air fryer.

## Names for this cut in other languages

Swedish and Danish names sit in the frontmatter (`name_sv: Älgfärs`, `name_da: Hakket elgkød`).
The cut profile names the Finnish *hirven jauheliha* and the Russian *лосятина*, both used by
sources in the leaves. No page fetched on 2026-12-19 adds a new verified foreign-language name
for this cut, so no new rows are written here.

| Item | Value |
|---|---|
| Reviewer sign-off | signed off 2026-12-19 (0 items) |

## Open gaps

### Integrity notes recorded this pass

- Earlier records on all four existing leaves are accepted as written. New records fetched on 2026-12-19 state
  the temperature they give or say that the source states none; no figure was inferred.
- The `moose_roast` and `moose_steak` cuts and their leaves are separate cuts and were **not**
  touched in this pass.
- One numeric record (All-About-Moose, 150 °F) and two word cues (From Field to Table, Lawrence
  Bay Lodge) give unsafe ground-meat advice. They are quoted verbatim, flagged, and excluded
  from the cut's band.
- `venisonfordinner.com` records moose burgers (grill leaf) and a moose burger soup (simmer
  leaf); `girlheartfood.com` is now counted on the pan-fry leaf as a cast-iron skillet recipe.
- Earlier notes on `sportchief.com` (rejected: no readable recipe body) and on the
  searched-negative Groups A and C remain valid.

### Improvement priorities

1. **Method sweep still open:** `cooking_methods_researched` stays 0. The 2026-12-19 sweep added
   the `smoker` leaf (2 records, Group B only, below the 4–6-source floor). `braise` was searched
   and returned no qualifying sealed-pot minced moose source; `air_fryer` was searched-negative.
   Close this by finding qualifying smoker sources (to bring the leaf to four) and a braise
   source, or by the user deciding the sweep is complete without them.
2. **Smoker leaf incomplete:** 2 of 4–6 records, Group B only, one numeric source, and one record
   (Harvesting Nature) cooks at 500 °F, which the author calls closer to grilling than smoking.
3. **Culinary groups A and C absent:** Groups B and D cover all five leaves; no Group A or Group
   C record was found for any leaf. Searched-negatives: "moose mince curry", "hirvenjauheliha
   curry", "котлеты из лосятины соус", "moose mince tagine", "elk kefta", "ground moose berbere".
4. **Numeric evidence is uneven:** oven bake is the only leaf that meets the three-numeric gate
   (3 records). Pan fry has 1 numeric record (165 °F / 74 °C); grill has 2 (160 °F / 71 °C and
   70 °C, below the gate so no consensus claimed); smoker has 1 (160 °F / 71 °C); simmer has 0.
   Getting grill to three numeric sources and pan fry and smoker to more numeric sources would
   let those leaves open a consensus.
5. **Doneness:** set at `well_done` / 71 °C and the band is defensible. The open question is
   whether the unsafe sources (All-About-Moose 150 °F, From Field to Table, Lawrence Bay Lodge)
   should be re-checked for updates rather than left as recorded.
