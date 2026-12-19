<!-- KCE:CUT
type: cut
slug: kangaroo_steak
name: Kangaroo Steak
name_sv: Kängurubiff
name_da: Kængurubøf
category: game
meat: kangaroo
cut_type: Kangaroo
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- grill
- pan_sear
- slow_cooker
- stir_fry
- sous_vide
culinary_groups: [A, B, D]
doneness:
- name: rare
  target_c: 49
  target_f: 120
  min_c: 46
  min_f: 115
  max_c: 52
  max_f: 125
  usda_safe: false
- name: medium_rare
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
  recommended: true
- name: medium
  target_c: 60
  target_f: 140
  min_c: 57
  min_f: 135
  max_c: 63
  max_f: 145
  usda_safe: true
cooking_methods_researched: 0 # The 2026-12-19 sweep added slow_cooker and stir_fry leaves. pressure_cooker was searched and returned no qualifying kangaroo steak source, so the field stays 0.
quality_assessed: 2026-12-19
rest_time_min: 3
rest_time_max: 10
carryover_temp_c: 2
-->
# Kangaroo Steak — Cut Overview

## Cut profile

Kangaroo steak (*kängurubiff*, *kængurubøf*; also sold as kangaroo fillet) comes from the loin and
haunch of *Macropus* species, farmed and wild-harvested in Australia under a regulated industry.
It is the **leanest red meat in this project**: roughly 1–2 g of fat per 100 g, one source giving
2.6 % fat and 23.2 % protein against beef's 15.8 % fat and 19.0 % protein. The meat is deep
red, iron-rich, with a clean gamey flavour, and it behaves nothing like beef on the heat: with no
marbling to slow heat transfer and no fat cap to baste it, there is a narrow window between
browned and dry, and the window closes fast.

The cut is cooked by **five methods** — grill, pan sear, sous vide, stir fry and slow cooker. Fast
grilling and pan searing are the same technique applied to two heat sources: a hot surface, a short
cook and a real rest. Every fetched Australian grilling and pan-searing record says the same thing in different words —
**hot surface, short cook, real rest, slice across the grain**. Several say it as a warning: "stop
treating it like beef", "kangaroo should be cooked to medium-rare at most", "if you like your
steak well done, 'roo probably isn't for you". Sous vide holds the lean steak in a water bath and
sears it afterwards; stir fry slices it thin and tosses it for a minute or two; slow cooker
simmering is the gentle route for diced steak in curries and stews.

### What the corpus does and does not settle

**Twenty-eight sources across five leaves** (grill 7, pan sear 6, slow cooker 4, stir fry 5, sous
vide 6). Twenty-five are **Culinary Group B** (20 Australian, 3 British, 2 US), two are **Group A**
(one Korean, one Japanese) and one is **Group D** (Danish). No Group C source has been found.

The numeric evidence is uneven. Only **four records publish an internal or pull temperature**:

- **Grill** (three numeric records): **Auspit** (Melbourne spit manufacturer, 2024) pulls at
  **52 °C** with **55 °C** as the absolute ceiling; **Australian Meats** (2024) pulls at **57 °C**
  for medium-rare; **Man Law BBQ** (2013) sets **65 °C for medium** and **71 °C for well done**.
- **Pan sear** (one numeric record, second-hand): **McLaren Vale Cellars** cites "Paroo Kangaroo
  recipe guidance" at **50–52 °C for medium-rare**.

Two independent Australian grill sources sit at or below 57 °C for medium-rare (Auspit at 52 °C
and Australian Meats at 57 °C), and the pan-sear citation at 50–52 °C is 2–5 °C below the cut's
medium-rare band (52–57 °C). That discrepancy is
recorded as a pattern, not averaged: Australian kangaroo practice pulls lower than the generic game
bands the project uses, and Man Law's 65 °C "medium" sits above the cut's 57–63 °C medium band. The
cut's `medium_rare` band (52–57 °C) matches Auspit's 52 °C pull and Australian Meats' 57 °C target.

The **sous vide leaf** carries six records spanning **48–63 °C** bath settings: the two US pages
hold the meat at 48 °C and 50 °C, the Australian and British cooks sit at 54 °C, 55 °C and 60 °C,
and one UK cook at 63 °C called the result "perhaps a little over done" and would drop to 60 °C.
These are water-bath settings, not probe targets.

What the corpus does publish instead of a number:

- **Grate temperature**: 375–400 °F / 190–200 °C (Grillhound — the only explicit grill setup)
- **Timings across a 2× spread**: 2–3 min/side (HelloFresh, Grillhound), 3–4 min/side (A Bloke Who
  Can Cook, K-ROO BBQ), 4–5 min/side (K-ROO packet), 40 min indirect smoke + 3 min/side (Craig
  Cooks), 2 min/side then ~10 min low heat (Japanese Cookpad record)
- **Rests from 4 to 10 minutes**, including one warm-oven rest at 75 °C
- **One doneness test that is not a number**: the hand-firmness test, with an explicit instruction
  never to cut the steak to check
- **Slow cooker and stir fry**: no counted record publishes an internal temperature; they cook by
  time, colour and tenderness.

Resolving 50–52 °C against 52–57 °C, and what to do with Man Law's 65 °C medium / 71 °C well done,
belongs to a doneness pass, not to this leaf-level research.

### Per-method temperature application (researched 2026-12-19)

| Method | Leaf | Sources | Observed numerical evidence | Measured band | Gate status |
|---|---|---|---|---|---|
| Pan sear | [pan_sear](./kangaroo_steak-pan_sear.md) | 6 (AU ×4, JP, DK) | 50–52 °C medium-rare (cited); 2–3 / 3–4 / 4–5 min per side; 5 silent on numbers | 50–52 °C (cited) | ⚠️ count met; Group C absent; 1 numeric |
| Grill | [grill](./kangaroo_steak-grill.md) | 7 (AU ×6, KR) | **52 °C pull / 55 °C ceiling** (Auspit); **57 °C pull** (Australian Meats); **65 °C medium / 71 °C well done** (Man Law); grate 190–200 °C; 2–3 / 3–4 min per side | 52 °C pull, 57 °C pull, 65 °C medium | ✅ count + distinct met; consensus over 3 numeric sources |
| Slow cooker | [slow_cooker](./kangaroo_steak-slow_cooker.md) | 4 (AU ×4) | No internal temperature; 4–9 h on LOW, 4 h on HIGH; cook until tender | none | ⚠️ count met; distinct row open; 0 numeric |
| Stir fry | [stir_fry](./kangaroo_steak-stir_fry.md) | 5 (AU ×4, UK) | No internal temperature; 30 s–2 min sear, meat returned to warm through | none | ⚠️ count met; distinct row open; 0 numeric |
| Sous vide | [sous_vide](./kangaroo_steak-sous_vide.md) | 6 (AU ×2, US ×2, UK ×2) | **48 °C / 2 h**, **50 °C / 2 h**, **54 °C / 90 min**, **55 °C / 6 h**, **60 °C / 12 h**, **63 °C / 3 h** | 54–60 °C professional band (bath settings) | ⚠️ count met; distinct row open; bath settings only |

## Styckesprofil

Kängurubiff skärs av rygg och bakdel och är projektets magraste röda kött: ungefär 1–2 procent fett, djuprött och järnrikt med en ren, viltig smak. Utan marmorering som bromsar värmen och utan fettlock som öser finns ett smalt fönster mellan brynt och torrt, så heta ytor, kort tid och ordentlig vila är hela metoden. Dra biffen tidigt — eftervärmningen är bara omkring 2 °C — och skär den alltid tvärs fibrerna.

## Summary

Kangaroo steak is the leanest red meat in this project, so every fast method keeps the cook short and
stops the meat early. The research covers five methods — grill, pan sear, slow cooker, stir fry and
sous vide — across five leaves and **28 recipe records**. **Grill** (7 records, Groups A and B) is
the strongest leaf: a hot, oiled grate for a few minutes a side, with three numeric records spanning
**52–71 °C** (two medium-rare pulls at 52 °C and 57 °C, and Man Law's 65 °C medium / 71 °C well
done). **Pan sear** (6 records, Groups A, B and D) gives a dark crust in 2–5 minutes a side; one
record is numeric (the cited 50–52 °C medium-rare). **Sous vide** (6 records, Group B) holds the bag
at **48–63 °C** and sears afterwards; all six give bath settings only and none states a probe or
serving temperature. **Stir fry** (5 records, Group B) slices the steak thin and tosses it over
high heat for 30 seconds to 2 minutes; no record states a temperature. **Slow cooker** (4 records,
Group B) simmers diced steak for 4–9 hours in curries and stews; no record states a temperature.
Groups A, B and D are present, Group C is absent; grill is the only leaf that meets both the
distinct-tradition and three-numeric-source gates, so it is the only leaf with an internal-temperature
consensus. The frontmatter `medium_rare` band is left at 52–57 °C while the doneness pass stays open.

## Temperature consensus

The methods do not share one internal figure. Recorded as published, never averaged:

| Method | Internal figures in the leaf | How it maps to the 52–57 °C medium-rare band |
|--------|------------------------------|---------------------------------------------|
| Grill | 3 numeric records: **52 °C pull / 55 °C ceiling** (Auspit), **57 °C pull** (Australian Meats), **65 °C medium / 71 °C well done** (Man Law) | 52 °C and 57 °C sit at the band ends; 65 °C is above the cut's medium band and 71 °C is well done. Auspit and Man Law are 13 °C apart at "medium" because they define doneness differently |
| Pan sear | 1 numeric record: **50–52 °C medium-rare** (cited) | Sits 2–5 °C below the band; recorded as published, not averaged |
| Slow cooker | None; 4 records cook by 4–9 h time and tenderness | No probe figure |
| Stir fry | None; 5 records cook by colour and time (30 s–2 min sear) | No probe figure |
| Sous vide | 6 records give **bath settings only**: 48 °C / 2 h, 50 °C / 2 h, 54 °C / 90 min, 55 °C / 6 h, 60 °C / 12 h, 63 °C / 3 h | Bath settings, not probe targets; the 48–63 °C spread is a disagreement between kitchens and is not averaged |

Across the four numeric internal/pull records the range is **50–71 °C**, with two medium-rare pulls at
52 °C and 57 °C. The higher figures (Man Law's 65 °C medium and 71 °C well done) and the lower cited
50–52 °C are kept as published; no consensus is forced below each leaf's own gate.

## Research files by cooking method

| Method | Leaf | Records | Numeric records | Groups | Gate status |
|--------|------|---------|-----------------|--------|-------------|
| Grill | [grill](./kangaroo_steak-grill.md) | 7 (Australian ×6, Korean) | 3 (52/55 °C, 57 °C, 65/71 °C) | A, B | ✅ count + distinct met; consensus over 3 numeric sources |
| Pan sear | [pan_sear](./kangaroo_steak-pan_sear.md) | 6 (Australian ×4, Japanese, Danish) | 1 (cited 50–52 °C) | A, B, D | ✅ count met; Group C absent; 1 numeric, no consensus opened |
| Slow cooker | [slow_cooker](./kangaroo_steak-slow_cooker.md) | 4 (Australian ×4) | 0 | B | ⚠️ count met; distinct row open; no numeric |
| Stir fry | [stir_fry](./kangaroo_steak-stir_fry.md) | 5 (Australian ×4, British) | 0 | B | ⚠️ count met; distinct row open; no numeric |
| Sous vide | [sous_vide](./kangaroo_steak-sous_vide.md) | 6 (Australian ×2, US ×2, UK ×2) | 6 bath settings only (48–63 °C) | B | ⚠️ count met; distinct row open; no internal or serving figure |

Collection status: 28 records across 5 leaves. Total numeric records: 10 — 4 with an internal or
pull temperature (grill 3, pan sear 1) and 6 sous-vide bath settings; slow cooker and stir fry have
0. Method sweep: the 2026-12-19 sweep added `slow_cooker` (4 records) and `stir_fry` (5 records);
`pressure_cooker` was searched and returned no qualifying kangaroo steak source, so
`cooking_methods_researched` stays 0. No leaf was added for pressure cooker.

## Names for this cut in other languages

Swedish and Danish names sit in the frontmatter (`name_sv: Kängurubiff`, `name_da: Kængurubøf`). The
leaves already name dish-level titles in other languages (Japanese *カンガルー肉のしっとりステーキ* in the
pan-sear leaf; Korean bulgogi in the grill leaf), but no page fetched on 2026-12-19 adds a new
verified foreign-language name for this cut, so no new rows are written here.

| Item | Value |
|---|---|
| Reviewer sign-off | signed off 2026-12-19 (0 items) |

## Open gaps

### Integrity notes recorded this pass

- `quitelike.com`'s peppered kangaroo steaks page was fetched and **rejected**: the body carries only
  the dish introduction, no ingredient list or method, so nothing could be verified from it.
- The `kangaroo_fillet` hub and its leaves are a separate cut and were **not** touched in this pass.
- Earlier records are accepted as written; new records fetched on 2026-12-19 state which temperatures
  they give, and sources that state none say so in the record.
- `name_sv` stays **Kängurubiff**: the cut is a steak, and a fillet is a different cut in this catalog
  (`kangaroo_fillet`).

### Improvement priorities

1. **Method sweep still open:** `cooking_methods_researched` stays 0. The 2026-12-19 sweep added
   `slow_cooker` (4 records) and `stir_fry` (5 records) leaves. `pressure_cooker` was searched with no
   qualifying kangaroo steak source. Close this by finding a qualifying source, or by the user
   deciding the sweep is complete without one.
2. **Culinary group C absent, Groups A and D thin:** 25 of 28 records are Group B. Group A has one
   Korean grill record and one Japanese pan-sear record; Group D has one Danish pan-sear record; no
   Group C record was found for any of the five leaves. Slow cooker, stir fry and sous vide are
   Group B only.
3. **Numeric evidence is uneven:** only grill (3 records) meets the three-numeric-source gate and has
   an internal-temperature consensus. Pan sear has one cited numeric record (50–52 °C); sous vide
   gives bath settings only (48–63 °C); slow cooker and stir fry have none.
4. **Doneness pass open:** reconcile the cited Australian 50–52 °C medium-rare and Auspit's 55 °C
   ceiling with the cut's 52–57 °C medium-rare band, and decide what to do with Man Law's 65 °C
   medium / 71 °C well done. Not done in this pass.
5. **Language coverage:** no new verified foreign-language name for the cut was found on 2026-12-19;
   all negative searches are logged in the leaves.
