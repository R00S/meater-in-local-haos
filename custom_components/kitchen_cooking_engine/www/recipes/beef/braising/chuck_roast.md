<!-- KCE:CUT
type: cut
slug: chuck_roast
name: Chuck Roast / Pot Roast
name_sv: Högrev
name_da: Oksetykkam
category: beef
meat: cow
cut_type: Braising Cuts
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: pulled
methods:
- braise
- oven_roast
- slow_cooker
doneness:
- name: pulled
  target_c: 93
  target_f: 200
  min_c: 88
  min_f: 190
  max_c: 96
  max_f: 205
  usda_safe: true
  recommended: true
improvement_potential: 2199
cooking_methods_researched: 1
quality_assessed: 2026-04-28
rest_time_min: 10
rest_time_max: 20
carryover_temp_c: 3
-->
# Chuck Roast / Pot Roast — Cut Overview

## Cut profile

Chuck roast is cut from the shoulder region of the animal (the chuck primal, roughly ribs 1–5 and the neck). The shoulder muscles endure constant movement throughout the animal's life, producing densely bundled muscle fibres interlaced with thick seams of connective tissue (*collagen*) and intermuscular fat — a structure that is aggressively tough at low internal temperatures but transforms into richly flavoured, pull-apart tenderness after prolonged cooking. The chuck encompasses multiple muscles: *triceps brachii*, *supraspinatus*, *infraspinatus*, and the *longissimus costarum*. Most are heavily worked, heavily collagen-rich, and unsuitable for quick cooking methods.

## Styckesprofil

Högrev är bogpartiet på nötdjuret, revben 1–5 och ned mot halsen, och en chuck roast skärs just ur den detaljen. Högrevsmusklerna — bland andra triceps brachii, supraspinatus och infraspinatus — arbetar hela djurets liv, vilket ger täta fiberknippen med kraftiga bindvävssömmar och rikligt med fett emellan. Det gör detaljen seg vid snabb tillagning och extra smakrik efter långsam tillagning. Klassikern är därför gryta eller långkok i ugn eller slowcooker vid låg värme, där vätskan knappt sjuder, i tre till fyra timmar, då bindväven löses till gelatin och köttet faller isär. Sonden sätts i den tjockaste muskeldelen, fritt från fettvalkar och ben, och eftervärmningen är försumbar eftersom vätskan buffrar.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Braise | [chuck_roast-braise.md](./chuck_roast-braise.md) | 6 sources — no group label (debt) |
| Oven roast | [chuck_roast-oven_roast.md](./chuck_roast-oven_roast.md) | 4 sources, Group B — 275–300 °F, 2¾–5 h, fork test |
| Slow cooker | [chuck_roast-slow_cooker.md](./chuck_roast-slow_cooker.md) | 5 sources, Group B — 7–10 h low, pull 195–205 °F |
| Smoker | [chuck_roast-smoker.md](./chuck_roast-smoker.md) | empty — no records |

## Improvement potential

**2199 / 3455** — rated 2026-12-12. Deducted: 128 cut file, 296 leaves (three at the gate, the smoker leaf
empty), 480 records (fifteen), 64 culinary groups (two labelled instances), 128 method descriptions, 64 numeric
temperature sections, 64 cut temperatures, 32 safe temperature, 0 behaviour (neither profile reasons across a
degree figure).

Both owed leaves are written and both reach the gate. Together they show the cut's two finishes clearly: the oven
leaf is the slicing pot roast at 275–300 °F, where the only probe figure in print is 145 °F, and the slow-cooker
leaf is the fall-apart version at 195–205 °F on LOW for 7–10 hours. The 50 °F gap between those two numbers is the
most useful thing this pass found.

Two gaps are named and not filled. The braise leaf — the richest leaf in the cut at six records — labels no
culinary group, and the smoker leaf is an empty file.

### Improvement priorities

1. `chuck_roast-smoker.md` — empty. Either four fetched records or delete the leaf and drop `smoker` from the
   frontmatter.
2. `chuck_roast-braise.md` — six records with no culinary-group labels.
3. Group C missing — the note stands: 20+ URL probes on 2026-04-28 found no accessible Group C braised
   whole-piece chuck; Persian ghormeh sabzi uses cubed stew meat, Moroccan tagine recipes redirect to homepage,
   Turkish güveç URLs not found.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
