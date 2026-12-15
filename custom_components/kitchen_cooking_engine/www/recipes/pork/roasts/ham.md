<!-- KCE:CUT
type: cut
slug: ham
name: Ham
name_sv: Skinka
name_da: Skinke
category: pork
meat: pig
cut_type: Roasts
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- oven_roast
- slow_cooker
- braise
doneness:
- name: medium
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 66
  max_f: 150
  usda_safe: true
- name: well_done
  target_c: 71
  target_f: 160
  min_c: 68
  min_f: 155
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
improvement_potential: 1631
cooking_methods_researched: 1 # 2026-10-24: survey completed and recorded below — oven_roast, slow_cooker and braise each have a gate-meeting leaf; the remaining enum methods are recorded as uncollected leads.
quality_assessed: 2026-10-24
rest_time_min: 15
rest_time_max: 30
carryover_temp_c: 8
-->
# Ham — Cut Overview

## Cut profile

Ham is the hind leg of the pig — the biceps femoris and surrounding muscles of the upper
rear limb — cured with salt, smoke, or both before being sold. Unlike any other pork cut,
ham does not arrive raw: curing transforms it into a shelf-stable product with a firm,
dense texture, a pronounced savoury-sweet flavour, and a characteristic mahogany rind
once cooked. The cut runs from the aitch bone (hip socket) down to and including the shank.

Two primary forms are sold for oven roasting:
- **Fully cooked (ready-to-serve) ham** — already pasteurised during commercial smoking/curing.
  The oven is used solely to heat it through (55–63 °C / 130–145 °F) and caramelise a glaze.
- **Raw/uncooked ham (UK gammon, Nordic julskinka, Filipino fresh ham)** — must reach USDA
  minimum 63 °C / 145 °F; Swedish practice specifies 72 °C / 162 °F for safety.

The bone runs along the centre of the shank end. Probe placement: insert from the thick cut
end (butt end), angle to the geometric centre of the largest lean muscle section, clear of the
central bone. Multiple muscle groups are separated by fat seams — avoid resting the tip in a
fat seam.

Glazing is universal across all traditions: sweet (maple syrup, brown sugar, honey, pineapple
juice, fruit jam) balanced with a tangy counterpoint (mustard, citrus) and warm spice (cloves,
allspice, cinnamon). The glaze is applied in the final 15–45 minutes at elevated heat (200–225 °C)
and basted repeatedly to build a lacquered crust over the scored fat.

## Styckesprofil

Skinka är grisens bakben — musklerna kring lårbenet — och säljs i svensk butik färsk, rimmad eller som färdigrökt julskinka. Hela benet väger flera kilo och är den stora steken på julbordet; den kan kokas eller ugnsbakas, och ytan griljeras med senap och ströbröd mot slutet. Färsk skinka är mörare och mildare än den rimmade och passar att ugnssteka till skivbar stek. Köttet är magert men segt om det får för hård värme, så det ska stekas länge på låg temperatur.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| oven_roast | [ham-oven_roast.md](ham-oven_roast.md) | ✅ 6 recipes — SE/PHT/KR/JM/UK/AU; 4 explicit internal targets |
| slow_cooker | [ham-slow_cooker.md](ham-slow_cooker.md) | ✅ 4 recipes — all UK gammon; 2 explicit internal targets (68 °C, 71 °C) |
| braise | [ham-braise.md](ham-braise.md) | ✅ 5 recipes — UK ×3, DE ×2; no internal temperatures |

All three declared methods now have a leaf and all three meet the 4–6-source gate.

## Method inventory — 2026-10-24 (completed survey)

| Enum method | Disposition |
|---|---|
| oven_roast | leaf, six fetched recipes (Groups A/B/C/D) |
| slow_cooker | leaf, four fetched British gammon recipes |
| braise | leaf, five fetched British/German recipes |
| poach / boil | not distinguished from braise for this cut: the hock-in-liquid recipes fetched for `braise` are simmering preparations, and no ham method separates a poach from a braise in the sources read |
| grill | ham steaks are a different format (slice, not joint); no whole-ham grill recipe fetched — recorded as a lead |
| pressure_cooker, sous_vide, air_fryer, smoker, saute, oven_bake, oven_broil | no species-format recipe fetched this session; recorded as uncollected leads, not as absence |

`cooking_methods_researched: 1` records that every method this cut declares now has fetched
evidence and that the remaining enum methods have been dispositioned. It does not claim the
surveys for `grill`, `pressure_cooker` or `sous_vide` are exhausted.

## Improvement potential

1631

Improvement potential measured 2026-12-15 under the current system: base 3455 (meat) − (cut 128 + 3 finished leaves 288 + 15 leaf recipes 480 + 6 leaf groups 192 + 3 leaf descriptions × 2 languages 192 + 2 leaf temperature discussions 64 + 6 leaf behaviour descriptions 192 + cut preferred temperatures 64 + safe temperature 32 + cut behaviour 192) = **1631**.

### Improvement priorities

1. The doneness model is the cut's main structural flaw: a fully cooked 5 kg ham should not be offered the same 71 °C target as a raw gammon joint. Splitting the two would need a cut-level change, not a text edit.
2. Fetch non-British slow-cooker and braise sources (US slow-cooker ham, Chinese braised ham/hock, Caribbean) to break the single-tradition base. The braise and slow-cooker leaves currently cover Group B only.
3. Fetch a bone-in raw gammon recipe for the slow cooker or a braise.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
