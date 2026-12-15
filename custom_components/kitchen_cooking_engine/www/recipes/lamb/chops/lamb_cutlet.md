<!-- KCE:CUT
type: cut
slug: lamb_cutlet
name: Lamb Cutlet
name_sv: Franskad lammkotlett
name_da: Lammekotelet
category: lamb
meat: lamb
cut_type: Chops
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- grill
- pan_fry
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
- name: medium_well
  target_c: 66
  target_f: 150
  min_c: 63
  min_f: 145
  max_c: 68
  max_f: 155
  usda_safe: true
improvement_potential: 2143
cooking_methods_researched: 1 # 2026-10-24: survey completed and recorded below — grill and pan_fry each have a gate-meeting leaf; remaining enum methods dispositioned as leads.
quality_assessed: 2026-12-14
rest_time_min: 3
rest_time_max: 5
carryover_temp_c: 2
-->
# Lamb Cutlet — Cut Overview

## Cut profile

Lamb cutlets (thin, Frenched rib chops) are the most refined lamb cut — a single rib bone with the meat formed into a small medallion. They are a bistro classic in France and the UK, a restaurant staple in Australia and New Zealand, and are popular as party food throughout the Middle East and South Asia. Cooking time is very brief — 2–3 minutes per side — making them ideal for a pan with butter basting.

Target: **52–57 °C (126–135 °F)** for medium-rare. They overcook rapidly given their thin cross-section.

## Styckesprofil

En franskad lammkotlett är en enkel revbens­kotlett där benet skrapats fritt från kött och fett och köttet formats till en liten medaljong; det är samma kotlett som på svenska menyer ofta kallas lammkotlett på revben. Den tas från den främre delen av kotlettraden, där revbenen sitter tätt, och andelen kött per ben är mindre än på en parkotlett. I svensk butik säljs den färdigfranskad, oftast i paket om fyra eller sex, och franseningen är hantverk — därför kostar de mer än vanliga kotletter. Stek dem hastigt i het panna, ett par minuter per sida, och håll koll på den tunna medaljongen och dra den vid medium-rare, så att kärnan är rosa. Vila några minuter; eftervärmen är bara 2 °C i en så tunn bit.

## Research files by cooking method

- [Grill](./lamb_cutlet-grill.md) — five fetched sources (Indian, Turkish, Moroccan, Greek, Korean); two publish a target reading (125 °F; 135–145 °F).
- [Pan Fry](./lamb_cutlet-pan_fry.md) — five fetched sources (Indian, Cantonese, Turkish, Australian, Greek); two publish a target reading (135 °F; 145–150 °F). Rebuilt 2026-10-24 after all three previous source URLs returned 404.

Both declared methods have a leaf and both meet the 4–6-source gate. No source in either leaf uses
a butter-basting finish, so the parent cut file's "butter basting" sentence is not supported by the
fetched record and should be treated as inherited text until a source is found.

## Method inventory — 2026-10-24 (completed survey)

| Enum method | Disposition |
|---|---|
| grill | leaf, five fetched recipes (Groups A, B, C) |
| pan_fry | leaf, five fetched recipes (Groups A, B, C) |
| oven_roast, oven_broil | no cutlet-specific recipe fetched; large bone-in racks are a different format — recorded as a lead |
| braise, simmer, poach, boil | no cutlet recipe fetched; the cut is too thin for a wet cook to be traditional in any source read |
| smoker, air_fryer, sous_vide, pressure_cooker, slow_cooker, saute, pan_sear, steam | no species- and cut-specific recipe fetched; recorded as uncollected leads, not as absence |

`cooking_methods_researched: 1` records that both declared methods have gate-meeting leaves and the
rest of the enum has been dispositioned. It does not claim the oven and smoker surveys are
exhausted.

## Improvement potential

**2143** under the current system (base 3455). The improvement potential counts: the cut-file row (128); two finished
leaves (2 × 96); the leaf recipe rows and their group bonuses (grill 5 × 32 + A,B,C = 256; pan fry
5 × 32 + A,B,C = 256); cut temperatures (64); safe temperature (32); the behaviour rows in English and
Swedish (2 × 96); and the two leaf certificate rows (2 × 96).

### Improvement priorities

1. The recommendation and the evidence still disagree: the cut recommends 54 °C while the two leaves'
   published targets are 125 °F (52 °C), 135 °F (57 °C), 135–145 °F (57–63 °C) and 145–150 °F (63–66 °C).
   Either find a source that recommends 54 °C for cutlets or move `recommended_doneness` up to medium.
   This is a cut-level decision, not a text edit.
2. Culinary Group D is still unrepresented. No Nordic or Baltic cutlet recipe has been fetched, and the
   Swedish ICA chop recipe found this batch is a chop, not a Frenched cutlet, so it was not used here.
3. The parent's "butter basting" and the pan-fry leaf's butter-free record still do not match; either
   find a basting source or amend the profile sentence.
4. No recipe in the cut file itself.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
