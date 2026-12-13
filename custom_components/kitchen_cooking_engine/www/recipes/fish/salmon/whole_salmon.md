<!-- KCE:CUT
type: cut
slug: whole_salmon
name: Whole Salmon
name_sv: Hel lax
name_da: Hel laks
category: fish
meat: salmon
cut_type: Salmon
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium
methods:
- oven_bake
- grill
- smoker
doneness:
- name: medium_rare
  target_c: 49
  target_f: 120
  min_c: 46
  min_f: 115
  max_c: 52
  max_f: 125
  usda_safe: false
- name: medium
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
  recommended: true
- name: well_done
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 66
  max_f: 150
  usda_safe: true
improvement_potential: 2878
cooking_methods_researched: 0
quality_assessed: 2026-05-26
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 3
-->
# Whole Salmon — Cut Overview

## Cut profile

Whole salmon means the intact fish body: both sides still connected by the backbone and rib structure, skin on, with the head either left on or removed. Unlike fillet or side preparations, this cut includes bones and cavity geometry that change heat flow significantly — the thick shoulder section cooks slower while tail and belly finish earlier. Whole-fish cooking is often chosen for moisture retention and service presentation because skin, bones, and cavity aromatics reduce direct drying. Probe placement must target the thickest shoulder/loin mass and avoid touching bone, which can skew readings. Carryover is moderate (about 2–4 °C) because whole-fish mass is higher than portion cuts.

## Styckesprofil

Hel lax är en hel fiskkropp med skinn, ryggrad och revben kvar, med eller utan huvud. Till skillnad från en filé sitter benen kvar i köttet, och det ändrar värmeflödet: den tjocka skulderdelen tar längst tid medan stjärt och buk blir klara tidigare. Skinnet, benen och fyllningen i bukhålan håller fisken saftig under ugnsstekning, och hel fisk är därför det tacksammaste sättet att servera lax till många. Sonden sätts i den tjockaste delen vid skuldran eller ryggen utan att röra ben. Eftervärmen är måttlig, cirka 2–4 °C, så ta ut fisken innan den är helt klar i mitten.

## Research files by cooking method

- [Oven Bake](./whole_salmon-oven_bake.md)
- [Grill](./whole_salmon-grill.md)
- [Smoker](./whole_salmon-smoker.md)

## Improvement potential

2878

How the number was reached is written in he branch timeline, `docs/22f5f8cd174ece44c9d712fd-0.11.0.x.md`.

### Improvement priorities

1. **No leaf is finished, and one is empty.** `oven_bake` holds four records and `grill` three; `smoker` holds none and is a registered stub. No leaf has a `## Temperature consensus` table or a method description, so the system counts three stubs (24) where three finished leaves would give 288. This is the largest single gain in the cut and it needs sources before it can be claimed.
2. **The method survey was not done.** `cooking_methods_researched` stays 0. A whole fish is also baked in salt, poached and grilled in a cage; none of those was checked, and no new source was fetched in this pass.
3. **The culinary groups were not established.** The seven records that exist were not re-read for their traditions this pass, so their group bonus is counted at zero rather than guessed.
4. **The rating is high on purpose.** Nothing was improved here, only measured: 2878 says the cut has almost all of its work left, not that it is bad.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
