<!-- KCE:CUT
type: cut
slug: mahi_mahi
name: Mahi-Mahi
name_sv: Mahi-mahi
name_da: Mahi-mahi / guldmakrel
category: fish
meat: white_fish
cut_type: White Fish
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- air_fryer
- grill
- pan_sear
doneness:
- name: medium
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
- name: well_done
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 66
  max_f: 150
  usda_safe: true
  recommended: true
improvement_potential: 2254
cooking_methods_researched: 3
quality_assessed: 2026-04-27
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 2
-->
# Mahi-Mahi — Cut Overview

## Cut profile

Mahi-mahi (*Coryphaena hippurus*), also called dolphinfish or dorado, is a large tropical and subtropical pelagic fish found in open warm waters worldwide. The fillets are firm, moist, and moderately lean with a distinctive large-flake texture and a mild, slightly sweet flavour profile. The skin is tough with iridescent scales and is not typically eaten — most preparations use skinless fillets. Average fillet thickness: 2–3 cm. The flesh holds together well under heat, more so than thin white fish fillets, making it suitable for grilling, pan searing, and baking. The flesh dries out above 65 °C; the optimal internal temperature is 60–63 °C for moist, flaky results.

## Styckesprofil

Mahi-mahi (*Coryphaena hippurus*), också kallad dolfinfisk eller dorado, är en stor tropisk och subtropisk pelagisk fisk med fast, saftig och måttligt mager filé. Skinnet är hårt med iriserande fjäll och äts inte; det som säljs är skinfri filé, oftast 2–3 cm tjock, med tydlig storflaggig textur och mild, lätt söt smak. I Sverige är den vanligast fryst och går under sitt engelska handelsnamn i fiskdisken, eftersom det inte finns något etablerat svenskt namn på fisken. Köttet håller ihop bra vid värme och är robustare än de flesta vitfiskar, vilket gör den tacksam på grill och i panna — men den blir torr om den steks igenom, så ta den av värmen när mitten precis blivit ogenomskinlig. Sonden sticks horisontellt in i filéns tjockaste del.

## Research files by cooking method

- [Air Fryer](./mahi_mahi-air_fryer.md) *(3 records — gate open)*
- [Grill](./mahi_mahi-grill.md)
- [Pan Sear](./mahi_mahi-pan_sear.md)

## Improvement potential

**2254** — base for fish is 3350. The number falls as the file gains data, so a lower number means less is left
to add. It is not a quality mark.

What the file already holds: three method files, two at the gate, thirteen records, two culinary-group instances,
three method descriptions and three temperature discussions, cut temperatures and the safe temperature.

All three declared methods now have a leaf, and the grill leaf is the strongest: five records, a 425–450 °F grate,
and a 15 °F disagreement about where to stop — 130 °F on one page, 145 °F on another, and three pages that trust
the flake. That disagreement is the most useful thing in the cut, because 130 °F and 145 °F are different fish.

The air fryer leaf is one record short. The cut file's Group D note is untouched: thirteen records, all Group B.

### Improvement priorities

1. `mahi_mahi-air_fryer.md` — one record owed for the gate.
2. `pull_figure_conflict` — 130 °F against 145 °F is a 15 °F spread and nothing resolves it. The cut's 63 °C
   sits between them.
3. Group D absent — thirteen of thirteen records Group B. Mahi mahi is fished in the Pacific and cooked in
   Polynesian and Japanese kitchens; a Japanese or Hawaiian record would be the first non-Western one.
4. `pan_sear` group labels — the existing leaf names no `Culinary Group`, so its five records score zero groups.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*

## Data state and gaps

<!-- ledger-state: leaves=3 sources=13 silent=0 silent_leaves=0 methods=air_fryer,grill,pan_sear -->

State on 2026-12-12: three leaves, thirteen records, one leaf one short of the gate.

| gap | status | evidence | effort | yield |
|---|---|---|---|---|
| `leaf_below_gate:air_fryer` | open | three records | S | one more page |
| `pull_figure_conflict` | open | 130 °F vs 145 °F vs flake | M | a test-kitchen page with a probe |
| `groups_unlabelled` (pan sear) | open | no group label in that leaf | S | relabel from the pages |