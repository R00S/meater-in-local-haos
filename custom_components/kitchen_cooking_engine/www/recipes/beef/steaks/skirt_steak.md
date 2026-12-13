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
improvement_potential: 2207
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

2207

How the number was reached is written in the branch timeline, `docs/22f5f8cd174ece44c9d712fd-0.11.0.x.md`.

### Improvement priorities

1. **No leaf in this cut is finished.** Four leaves, five or six records each, none with a `## Temperature consensus` table or a method description; the system counts four stubs (32) where four finished leaves would give 384.
2. **The Swedish name is the way in, and it was found.** The old note said the cut had no Group D tradition. Svenskt Kött's *Fajitas på marinerat mellangärde* was added to `pan_fry` on 2026-12-13: 7 minutes a side over high heat, 10 minutes' rest, and no core temperature. *Mellangärde* is the Swedish cut and the page uses it, so the gap was the word *skirt steak*, not the cooking.
3. **Group C is one page deep.** Ottolenghi's chermoula record carries the group in two leaves, and the Swedish record added nothing to it.
4. `cooking_methods_researched` is 1 and stays there: no fifth method turned up in this pass.

### Notes

- The Swedish record's own instruction is about the direction of the cut, not the probe, and it is recorded that way rather than given a borrowed figure.
- Records 1–5 of every leaf are book citations without a URL.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
