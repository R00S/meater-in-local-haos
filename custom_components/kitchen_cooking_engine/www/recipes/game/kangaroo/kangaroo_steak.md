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
- sous_vide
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
improvement_potential: 1983
cooking_methods_researched: 1 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-10-26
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

Every one of the seven fetched Australian records says the same thing in different words — **hot
surface, short cook, real rest, slice across the grain**. Several say it as a warning: "stop
treating it like beef", "kangaroo should be cooked to medium-rare at most", "if you like your
steak well done, 'roo probably isn't for you". The two methods in this cut (pan sear and grill) are
the same technique applied to two heat sources.

### What the corpus does and does not settle

Fifteen sources across three leaves. In October 2026 only one of them published an internal
temperature, and it was second-hand: McLaren Vale Cellars cites "Paroo Kangaroo recipe guidance"
at **50–52 °C for medium-rare**, resting 4–5 minutes. Six pages fetched on 2026-12-14
change that, and they push the same way:

- **Auspit** (Melbourne spit manufacturer, 2024): "pull it at **52 °C** … with **55 °C** as the
  absolute ceiling before it starts turning tough".
- **Man Law BBQ** (Australian barbecue company, 2013): once the meat passes **65 °C** it is
  medium and "will quickly increase to **71 °C** (well done)"; the company's own setting for a
  medium kangaroo steak is 65 °C.
- **Anova Culinary**'s sous vide recipe holds the steak at **48 °C** for two hours, which is the
  lowest figure anywhere in the corpus.
- The **sous vide leaf** now carries six records spanning **48–63 °C**. The professional Australian
  kitchens sit in the middle of it — TAFE NSW at **54 °C / 90 minutes** and Daniel Ridgeway at
  **60 °C / 12 hours** — and the one UK cook who went to **63 °C** called the result "perhaps a
  little over done" and would drop to 60 °C. That is independent support for Auspit's 55 °C ceiling.

So three independent Australian sources now sit at or below 55 °C for medium-rare, and the
second-hand 50–52 °C citation is no longer alone. That is **2–5 °C below this cut's current
medium-rare band (52–57 °C)**, and the discrepancy is now a documented pattern rather than a
single doubtful number: Australian kangaroo practice pulls lower than the generic game bands the
project uses, and Man Law's 65 °C "medium" is the same figure the cut calls the bottom of its
medium band (57–63 °C) — it would be well done here.

What the corpus does publish instead:

- **Grate temperature**: 375–400 °F / 190–200 °C (Grillhound — the only explicit grill setup)
- **Timings across a 2× spread**: 2–3 min/side (HelloFresh), 3–4 min/side (A Bloke Who Can Cook,
  K-ROO BBQ), 4–5 min/side (K-ROO packet), 40 min indirect smoke + 3 min/side (Craig Cooks)
- **Rests from 4 to 10 minutes**, including one warm-oven rest at 75 °C
- **One doneness test that is not a number**: the hand-firmness test, with an explicit instruction
  never to cut the steak to check

The cut's `medium_rare` recommendation is therefore supported by Australian practice and only
loosely by a measurement. Resolving 50–52 °C against 52–57 °C belongs to a doneness pass, not to
this leaf-level research.

### Per-method temperature application (researched 2026-10-26)

| Method | Leaf | Sources | Observed numerical evidence | Measured band | Gate status |
|---|---|---|---|---|---|
| Pan sear | [pan_sear](./kangaroo_steak-pan_sear.md) | 4 (AU ×4) | 50–52 °C medium-rare (cited); 2–3 / 3–4 / 4–5 min per side; 3 silent on numbers | 50–52 °C | ⚠️ distinct row open (AU ×4) |
| Grill | [grill](./kangaroo_steak-grill.md) | 5 (AU ×5) | **52 °C pull / 55 °C ceiling** (Auspit); **65 °C medium / 71 °C well done** (Man Law); grate 190–200 °C; 2–3 / 3–4 min per side | 52 °C pull, 65 °C medium | ⚠️ distinct row open (AU ×5) |
| Sous vide | [sous_vide](./kangaroo_steak-sous_vide.md) | 6 (AU ×2, US ×2, UK ×2) | **48 °C / 2 h**, **50 °C / 2 h**, **54 °C / 90 min**, **55 °C / 6 h**, **60 °C / 12 h**, **63 °C / 3 h** | 54–60 °C professional band | ⚠️ distinct row open (all Group B) |

## Styckesprofil

Kängurubiff skärs av rygg och bakdel och är projektets magraste röda kött: ungefär 1–2 procent fett, djuprött och järnrikt med en ren, viltig smak. Utan marmorering som bromsar värmen och utan fettlock som öser finns ett smalt fönster mellan brynt och torrt, så heta ytor, kort tid och ordentlig vila är hela metoden. Dra biffen tidigt — eftervärmningen är bara omkring 2 °C — och skär den alltid tvärs fibrerna.

## Research files by cooking method

- [Grill](./kangaroo_steak-grill.md) — 5 sources (AU ×5); ⚠️ distinct row open; carries the two Australian pull figures (52 °C, 65 °C), the grate temperature (190–200 °C) and the Kangaroo Industry Association's smoked-then-seared fillet
- [Pan Sear](./kangaroo_steak-pan_sear.md) — 4 sources (AU ×4); ⚠️ distinct row open; carries the 50–52 °C citation and the hand-firmness doneness test
- [Sous Vide](./kangaroo_steak-sous_vide.md) — 6 sources (AU ×2, US ×2, UK ×2); ⚠️ distinct row open; the only repeatable bath temperatures on the cut (48 °C to 63 °C, with the Australian kitchens at 54–60 °C)

## Improvement potential

**1983** — the base for this category is 3455. The improvement potential falls as the file gains data, so a lower number means less
is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 288 leaves (grill, pan sear and sous vide all finished at 96 each), 480 records (5, 4 and
6 per leaf at 32 each), 96 culinary groups (one Group B in each leaf — every grill and pan-sear record is Australian, and the
sous vide leaf's six records are US, UK and Australian, all Group B), 64 cut temperatures, 32 safe temperature, 96 cut
behaviour (the profile reasons from a 52 °C pull to the 65 °C figure Man Law calls medium), and 288 leaf certificate rows (96
for each of the three leaves).

### Integrity notes recorded this pass

- `quitelike.com`'s peppered kangaroo steaks page was fetched and **rejected**: the body carries only
  the dish introduction, no ingredient list or method, so nothing could be verified from it.
- The `kangaroo_fillet` hub and its two leaves are a separate cut and were **not** touched; the
  same Australian sources would serve it, and that is noted here rather than used to pad this cut.
- "Inspired by" records are dated 2026-10-26 throughout; each leaf names its own source count and
  its own gate status rather than repeating the hub's.
- `name_sv` was corrected from *Kängurufilé* to **Kängurubiff**: the cut is a steak, and the file's
  own English name says so — a fillet is a different cut in this catalog (`kangaroo_fillet`).

### Improvement priorities

1. `slow_cooker` / `pressure_cooker` for the tougher haunch steaks — still a lead, not yet verified. The sous vide leaf
   reached six records on 2026-12-14; its open row is the culinary group, not the count.
2. Groups A, C and D — for D this is a genuine searched-negative; for A the route
   would be a non-Australian source using kangaroo in a South-East Asian preparation (Indonesia and
   Japan both import kangaroo meat), which needs verification before it can be claimed
3. **Doneness pass** · Reconcile 50–52 °C (cited Australian practice) and Auspit's 55 °C ceiling with the registry's
   52–57 °C medium-rare band, and decide what to do with Man Law's 65 °C medium / 71 °C well done

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
