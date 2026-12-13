<!-- KCE:CUT
type: cut
slug: skirt_steak
name: Skirt Steak
name_sv: Mellangärde
name_da: Skirt steak
category: beef
meat: cow
cut_type: Steaks
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- charcoal_grill
- grill
- pan_fry
- pan_sear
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
  usda_safe: false
improvement_potential: 1471
cooking_methods_researched: 1
quality_assessed: 2026-04-29
rest_time_min: 3
rest_time_max: 5
carryover_temp_c: 2
-->
# Skirt Steak — Cut Overview

## Cut profile

Skirt steak is cut from the plate section of the beef carcass, comprising two distinct muscles: the *outside skirt* (*diaphragm* muscle, *diaphragmaticus*) and the *inside skirt* (*transverse abdominal oblique*, *transversus abdominis*). The outside skirt is the more prized cut — thicker, more heavily marbled, and more intensely flavoured than the inside skirt. Both muscles are characterised by coarse, heavily-grained long muscle fibres running along the length of the steak, with prominent fat seams between the fibre bundles. The grain structure means skirt steak must be sliced against the grain after resting or it will be unpleasantly chewy. Fat content is high (well-marbled); it is the defining cut for Mexican *arrachera* and *fajitas*, Argentine *asado* (as *entraña*), and Spanish *fraldinha*. Target: 52–57 °C (medium-rare) for maximum tenderness before muscle fibres tighten.

## Styckesprofil

Mellangärde — *skirt steak* på engelska — är en tunn muskel som sitter strax under revbenen, strax bakom frambenen. Svenskt Kött delar den i yttre bringfästet (*outside skirt*), som sitter närmast bringan och är den tjockare och saftigare delen, och inre bringfästet (*inside skirt*), som övergår i flanksteken. Båda har långa, grova muskelfibrer med tydliga fettstråk mellan fiberbuntarna och en tunn hinna som ska tas bort före tillagning. Köttet är smakrikt men blir segt om det skivas längs fibrerna, så det ska alltid skäras tvärs över dem efter vila. Detaljen är grunden i mexikansk *arrachera* och fajitas, argentinsk *entraña* och brasiliansk *fraldinha*, och är som bäst vid 52–57 °C, innan fibrerna drar ihop sig.

## Research files by cooking method

- [Charcoal Grill](./skirt_steak-charcoal_grill.md)
- [Grill](./skirt_steak-grill.md)
- [Pan Fry](./skirt_steak-pan_fry.md)
- [Pan Sear](./skirt_steak-pan_sear.md)

## Improvement potential

1471

How the number was reached is written in the branch timeline, `docs/22f5f8cd174ece44c9d712fd-0.11.0.x.md`.

### Improvement priorities

1. **All four leaves are finished.** Each carries a `## Temperature consensus` table and a method description, so the system credits four finished leaves (384) where the last pass credited four stubs (32). `pan_fry` is the only leaf in the cut with all four culinary groups in it, and it spans 55–65 °C on the plate.
2. **The Swedish name is the way in, and it was found.** Svenskt Kött's *Fajitas på marinerat mellangärde* sits in `pan_fry`: 7 minutes a side over high heat, 10 minutes' rest, and no core temperature. *Mellangärde* is the Swedish cut and the page uses it, so the gap was the word *skirt steak*, not the cooking.
3. **Group C is one page deep in three leaves.** Ottolenghi's records carry the group in `grill`, `pan_fry` and `pan_sear`; nothing else from a Group C kitchen was read.
4. **The method survey is closed for now.** `cooking_methods_researched` is 1 and stays there: no fifth method turned up in this pass.
5. **The Swedish rows are not counted yet.** Every leaf's `## Styckesprofil` states the method's own band and the carryover it gives, but none of them argues why that figure belongs to the method, and no leaf has a Swedish consensus table. That is 96 per leaf — description, temperature and behaviour — still on the table.

### Notes

- The Swedish record's own instruction is about the direction of the cut, not the probe, and it is recorded that way rather than given a borrowed figure.
- Records 1–5 of every leaf are book citations without a URL.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
