<!-- KCE:CUT
type: cut
slug: cheek
name: Cheek
name_sv: Kindkött
name_da: Kindkød
category: pork
meat: pig
cut_type: Other / Offal
usda_safe_c: 71
usda_safe_f: 160
recommended_doneness: pulled
methods:
- braise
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
improvement_potential: 2271
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-27
rest_time_min: 10
rest_time_max: 15
carryover_temp_c: 3
-->
# Cheek — Cut Overview

## Cut profile

Pork cheek (also catalogued as `pork_cheek` in this system) is the small, intensely worked jaw muscle of the pig — roughly 80–120 g per cheek — made up of densely packed, collagen-rich muscle fibres with thin sheets of intramuscular fat distributed throughout. Because the jaw is in near-constant motion, the cheek has an exceptional density of connective tissue relative to its size. This makes it unsuitable for quick dry-heat methods but ideal for long, moist-heat preparations — braising and slow cooking — that break down collagen into gelatin and leave the cheek silky, self-basting and meltingly tender.

**Anatomy and structure**: each cheek is a singular, ovoid muscle mass with little variation in thickness. It may be sold whole, trimmed of its outer silver-skin, or butterflied. The fat marbling is fine-grained and relatively uniform. The absence of large fat pockets or intermuscular separations makes it cook evenly in a braise — unlike belly or shoulder, every part of a cheek reaches the pull temperature at the same time.

**Temperature target**: braised pork cheek reaches optimal texture at **88–96 °C (190–205 °F)** internal, when collagen has fully hydrolysed to gelatin. The USDA minimum is **71 °C (160 °F)** for whole cuts, but a cheek at 71 °C is safe and still firm and fibrous. The `pulled` doneness target (88–96 °C, target 93 °C) is correct. None of the eight fetched braise and slow-cooker records publishes an internal temperature; they judge doneness by tenderness, and the leaf maps those cues to the pulled band rather than inventing numbers. In the braise leaf the liquid runs from Sichuan chili bean paste and stock to Spanish PX sherry, Polish mustard and Danish red wine; in the slow-cooker leaf the times are 4–6 hours on low (or 1 hour high plus 4–5 hours low).

**Probe placement**: insert from the thickest end of the cheek, pushing the tip to the geometric centre of the muscle. The probe should run parallel to the length of the cheek. There are no bones to avoid. If cheeks are in a braise vessel, insert the probe horizontally into the largest cheek, keeping the cable clear of the liquid surface.

**Relationship to `pork_cheek` entry**: both this slug (`cheek`) and the `pork_cheek` slug represent the same anatomical cut. `pork_cheek` has its own leaves (braise, oven_roast, pan_fry, slow_cooker); this cut now has independent braise and slow-cooker leaves built from separately fetched records.

## Styckesprofil

Kindkött från gris är den lilla, hårt arbetade käkmuskeln — under ett hekto per kind — med tätt packade, kollagenrika fibrer och tunna fettskikt. Eftersom käken är i ständig rörelse blir bindväven tätare än i andra detaljer av samma storlek, och kinden passar därför inte för snabb torr värme. Bräserad eller långkokt blir den silkeslen och nästan självbastande: kollagenet behöver lång tid strax under kokpunkten, och det är tiden som ger rätt textur. Vid 71 °C är kinden varm men fortfarande fast; först vid 88–96 °C har kollagenet lösts upp till gelatin, med 93 °C som riktvärde. I svensk butik säljs kinden ofta rimmad eller som del av griskinden.
## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Braise | [cheek-braise.md](./cheek-braise.md) | ✅ 4 fetched sources (Groups A, B, D); Group C missing |
| Slow cooker | [cheek-slow_cooker.md](./cheek-slow_cooker.md) | ⚠️ 4 fetched sources (Group B only); distinct-tradition gate open |

## Improvement potential

Improvement potential measured **2271** on 2026-12-15 under the current potential scale. The cut has two finished method leaves — braise and slow cooker — with **8 fetched source records** across **4 culinary-group placements** (braise A/B/D, slow cooker B). Both leaves meet the four-record floor. The gaps are the missing Culinary Group C tradition, the Group B-only slow-cooker leaf, and the still-unresearched oven/pan methods that keep `cooking_methods_researched` at 0.

### Improvement priorities

1. Culinary Group C: add a Caribbean, African or North African braised cheek (for example a Moroccan-spiced or Caribbean braise) to close the group set across the cut.
2. Distinct-tradition depth on the slow-cooker leaf: one Asian or Scandinavian slow-cooker record would close the open distinct-tradition gate.
3. Complete the method survey: oven roast and pan fry are already developed on the sibling `pork_cheek` slug; record whether this duplicate cut should cross-reference them or carry its own leaves, then set `cooking_methods_researched: 1` once the survey is complete.
4. No source in either leaf publishes an internal temperature; a future temperature-aware record would let the leaf state a measured pull point instead of only tactile cues.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
