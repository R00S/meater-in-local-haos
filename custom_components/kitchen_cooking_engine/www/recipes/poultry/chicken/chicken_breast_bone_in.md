<!-- KCE:CUT
type: cut
slug: chicken_breast_bone_in
name: Chicken Breast (Bone-in)
name_sv: Kycklingfilé med ben
name_da: Kyllingebryst med ben
category: poultry
meat: chicken
cut_type: Breast
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: safe
methods:
- air_fryer
- grill
- oven_roast
doneness:
- name: safe
  target_c: 74
  target_f: 165
  min_c: 74
  min_f: 165
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
improvement_potential: 2286
cooking_methods_researched: 3
quality_assessed: 2026-04-27
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 4
-->
# Chicken Breast (Bone-in) — Cut Overview

## Cut profile

Bone-in, skin-on chicken breast is the largest section of the bird — the split or halved breast — with the sternum, ribs, and sometimes the wishbone still attached, covered by its skin. It is distinct from boneless skinless breast in two important ways: the bone acts as an insulating heat buffer (slowing cooking and helping retain moisture), and the intact skin bastes the meat from above during oven roasting, delivering flavour and protecting the surface from drying.

**Anatomy and structure**: the breast meat is composed almost entirely of the pectoralis major — a large, fast-twitch, nearly pure white muscle with very little connective tissue or intramuscular fat. This lean, low-collagen structure is the reason chicken breast overcooks so easily: there is no collagen to hold moisture at high temperatures, no fat to self-baste, and the fibres seize rapidly once the target temperature is passed. For bone-in breast, the bone and skin both mitigate this fragility: the bone conducts heat from inside the breast while slowing the rate of heat penetration from below; the skin seals the upper surface against evaporative moisture loss.

**Temperature target**: USDA minimum safe temperature for poultry is 74 °C / 165 °F. Unlike beef or pork, there is no culinary tradition for chicken breast that uses a lower temperature (unlike thighs, which are often cooked past safe temp for tenderness) — 74 °C (165 °F) is both the food safety minimum and the culinary pull target. Cooking beyond 77 °C (170 °F) causes noticeable dryness in breast meat. The `safe` doneness band (74–77 °C / 165–170 °F) is the correct coding target.

**Probe placement**: insert the probe horizontally from the thickest end of the breast (the larger end), keeping the tip in the geometric centre of the thickest part of the muscle, parallel to the bone and at least 1 cm away from it. Do not probe through the skin. The probe tip must not rest against the breast bone (sternum), keel, or a rib — bone heats slower and reads false-low. The centre of the thick end of the pectoralis major gives the representative read.

**Comparison with boneless breast**: boneless, skinless breast cooks faster (typically 15–20 min at 220 °C / 425 °F vs. 30–40 min at 190–220 °C for bone-in) but has the same 165 °F internal temperature target. Cook time differences are solely from the thermal insulation of the bone; the pull temperature and doneness criteria are identical.

## Styckesprofil

Kycklingfilé med ben — det halverade bröstet med bröstben, revben och skinn kvar — är samma muskel som den benfria filén, men ben och skinn ändrar tillagningen. Benet leder värme inifrån och bromsar samtidigt värmen utifrån, och skinnet skyddar ytan så att köttet inte torkar ut. Det gör detaljen mer förlåtande än den benfria filén, till priset av längre tid i ugnen. Måltemperatur i appen är 74 °C, mätt i den tjocka änden en dryg centimeter från benet — aldrig mot bröstbenet, som läser för lågt. Enligt Livsmedelsverket är det för helt kött ytan som avgör säkerheten; innertemperaturen är en smakfråga.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Air fryer | `chicken_breast_bone_in-air_fryer.md` | ✅ 4 sources, Group B — 170–190 °C, all four pull at 165 °F |
| Grill | `chicken_breast_bone_in-grill.md` | ✅ 4 sources, Group B — two zones, pull at 160 °F and rest to 165 °F |
| Oven roast | `chicken_breast_bone_in-oven_roast.md` | ⚠️ 2 sources (A and D), below the gate |

## Improvement potential

**2286** — the base for this category is 3350.
The improvement potential falls as the file gains data, so a lower number means less is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 200 leaves (air fryer and grill at the gate, oven
roast at two records), 320 records (ten), 128 culinary groups, 96 method descriptions, 96 numeric temperature
sections, 64 cut temperatures, 32 safe temperature, 0 behaviour.

The two new leaves are the strongest pair here, and they agree with each other: the air-fryer records all stop
at 165 °F and the grill records pull at 160 °F and rest to 165 °F. Together they give this cut the clearest
carryover evidence in the chicken chapter — five degrees over five to ten minutes, stated by two pages.

The oven roast leaf is the weak one: two records, Group A and D, and no Group B at all, which is the reverse of
every other chicken cut in the tree.

### Improvement priorities

1. `chicken_breast_bone_in-oven_roast.md` — two records owed for the gate, ideally a British and an American
   oven page to sit beside the Indian and Slavic records already there.
2. `groups_b_absent` (oven roast) — the only leaf in the cut with no Group B record.
3. `well_done_unsupported` — nothing here goes above 165 °F, and the cut recommends exactly that, so the
   reading is consistent; the gap is that no record explains why white meat has no margin.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*

## Data state and gaps

<!-- ledger-state: leaves=3 sources=10 silent=0 silent_leaves=0 methods=air_fryer,grill,oven_roast -->

State on 2026-12-12: three leaves, ten records, and every declared method has a file — two of them at the gate.

| gap | status | evidence | effort | yield |
|---|---|---|---|---|
| `leaf_below_gate:oven_roast` | open | two records (Group A and D) | S | two oven pages closes it |
| `groups_b_absent:oven_roast` | open | the leaf has no Group B record | S | an American or British oven roast |
| `carryover_stated` | recorded | grill leaf: pull 160 °F, rest to 165 °F, two records say so | — | supports the 74 °C recommendation

