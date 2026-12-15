<!-- KCE:CUT
type: cut
slug: sole
name: Sole
name_sv: Sjötunga
name_da: Søtunge
category: fish
meat: white_fish
cut_type: White Fish
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- pan_fry
- pan_sear
- oven_bake
- grill
doneness:
- name: medium
  target_c: 57
  target_f: 135
  min_c: 54
  min_f: 130
  max_c: 60
  max_f: 140
  usda_safe: false
- name: well_done
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 68
  max_f: 154
  usda_safe: true
  recommended: true
improvement_potential: 1814
cooking_methods_researched: 4
quality_assessed: 2026-05-31
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 1
-->
# Sole — Cut Overview

## Cut profile

European sole (*Solea solea*, Swedish: sjötunga / tunga, German: Seezunge, French: sole commune, Dutch: tong) is a flatfish of the family Soleidae, found in the Eastern Atlantic and Mediterranean. It is also known as Dover sole (the UK designation for *Solea solea*) and is one of the most celebrated and expensive fish in European fine dining. The flesh is very white, extremely delicate, mildly sweet, with a low fat content (1–2 g per 100 g) and a fine, slightly firmer texture than flounder or plaice. Sole is sold whole (200–500 g) or as very thin fillets; the dark upper skin and white lower skin are traditionally removed before cooking whole fish. Pan-frying whole in clarified butter and lemon (*sole meunière* / *Seezunge Müllerin Art*) is the most famous preparation — a cornerstone of French and classical European cuisine. Grilling whole on a very hot grill with butter and herbs is traditional in Normandy and Belgium. Oven-baking with butter and white wine (*sole bonne femme*) is another classic French method. Unlike many flatfish, sole is not commonly smoked due to its extreme delicacy and expense. Probe placement: insert from the thickest edge into the upper fillet, clear of the central spine.

## Styckesprofil

Sjötunga (*Solea solea*) är en flatfisk i familjen Soleidae och en av de mest hyllade och dyraste matfiskarna i europeisk finmatlagning, känd som Dover sole. Köttet är kritvitt, ytterst fint, milt sött och magert, med en struktur som är mjukare än de flesta plattfiskar. I Sverige säljs den färsk eller fryst, hel eller filéad, och den klassiska beredningen är stekt i smör med citron eller pocherat i vitt vin — filén är tunn och behöver bara några minuter. Sjötungan är klar när köttet lättar från benet, och den faller lätt sönder, så vänd den försiktigt. Sonden sätts i den tjockaste delen ovanför ryggraden.

## Research files by cooking method

- [Pan Fry](./sole-pan_fry.md)
- [Pan Sear](./sole-pan_sear.md)
- [Oven Bake](./sole-oven_bake.md)
- [Grill](./sole-grill.md)

## Improvement potential

**1814** — the base for this category is 3350.
The improvement potential falls as the file gains data, so a lower number means less is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 384 leaves, 576 records (eighteen), 128 culinary groups,
128 method descriptions, 96 numeric temperature sections, 64 cut temperatures, 32 safe temperature,
0 behaviour.

All four methods now have a leaf at or above the four-source gate — the first cut in the fish tree where that
is true — and eighteen fetched records sit behind them. The problem is the one the pan_fry leaf already had:
every one of those eighteen is Group B. Sole is a French and British restaurant fish and the written record is
French, British, Swiss and Danish, and nothing else.

The other gain is a real one. The grill leaf has the cut's first probe figure: an American blackened-sole page
pulls at 145 °F, which is 63 °C, and so supports the cut's `well_done` recommendation for the first time. The
pan_sear and oven_bake leaves still give no number, and the oven leaf's French records test with a knife at
the bone.

### Improvement priorities

1. `groups_a_c_d_absent` — eighteen of eighteen records Group B. One Group C (Turkish, Arabic, North African)
   and one Group D (Finnish, Baltic, Polish) record would be the most valuable single repair in the cut.
2. `pan_sear_brown_butter_split` — the five records disagree on the butter (foaming, brown, oil only, split
   between cooking and sauce) and none of them states a pan temperature. A restaurant page with a pan
   temperature would settle it.
3. `oven_bake_220_dispute` — the Danish record bakes at 220 °C for 25–30 minutes and the French at 180 °C for
   10–20. One more hot-oven record would show whether that is a Danish convention or an outlier.
4. `well_done_unsupported` — partly repaired by the grill leaf's 63 °C, still unsupported in pan_fry,
   pan_sear and oven_bake.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*

## Data state and gaps

<!-- ledger-state: leaves=4 sources=18 silent=0 silent_leaves=0 methods=pan_fry,pan_sear,oven_bake,grill -->

State on 2026-12-12: four leaves, eighteen source records, one of them naming an internal temperature
(145 °F / 63 °C in the grill leaf), and all eighteen Group B. The cut declares four methods and has a leaf at
the gate for each.

| gap | status | evidence | effort | yield |
|---|---|---|---|---|
| `groups_a_c_d_absent` | open | 18 of 18 records Group B (FR, UK, CH, DK, US) | L | one Group C and one Group D record across any leaf |
| `well_done_unsupported` | partly repaired | grill leaf pulls at 63 °C; pan_fry, pan_sear and oven_bake give no figure | M | a doneness decision evidenced across methods, not one |
| `oven_bake_220_dispute` | open | Gourministeriet bakes 220 °C for 25–30 min; three French records 180 °C for 10–20 min | S | one more hot-oven sole record |
| `media_duplicate` (oven_bake) | recorded | Mariatotal, Journal des Femmes and Chef Simon publish the same recipe; counted once | — | none — held as a note so the source count is not inflated |
