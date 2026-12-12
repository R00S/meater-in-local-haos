<!-- KCE:CUT
type: cut
slug: turkey_thigh
name: Turkey Thigh
name_sv: Kalkonlår
name_da: Kalkunoverlår
category: poultry
meat: turkey
cut_type: Turkey
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: dark_meat_optimal
methods:
- braise
- oven_roast
- smoker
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
- name: dark_meat_optimal
  target_c: 77
  target_f: 170
  min_c: 74
  min_f: 165
  max_c: 82
  max_f: 180
  usda_safe: true
  recommended: true
improvement_potential: 2423
cooking_methods_researched: 3
quality_assessed: 2026-04-29
rest_time_min: 10
rest_time_max: 15
carryover_temp_c: 4
-->
# Turkey Thigh — Cut Overview

## Cut profile

The turkey thigh is the upper-leg dark-meat section of the turkey, running from the hip to the knee joint (the biceps femoris and associated muscles). It is sold bone-in skin-on or boneless skinless. Compared to turkey breast, the thigh has significantly higher fat content (≈ 5–8 % vs ≈ 1–2 % for breast) and more connective tissue (collagen-rich). This makes the thigh forgiving — it stays moist at a wider temperature range and benefits from cooking above the USDA minimum so collagen converts to gelatin, improving texture and mouthfeel.

The thigh is larger and denser than the drumstick (≈ 600–900 g bone-in per thigh), with estimated thickness around 60 mm at the thickest point. It requires longer cooking than the breast at the same oven temperature.

USDA minimum safe temperature is **74 °C (165 °F)** for all poultry. Most culinary authorities recommend pulling turkey thigh at **77–82 °C (170–180 °F)** for optimal texture — this allows full collagen conversion and eliminates any pink tinge from myoglobin. Carryover during rest is approximately 3–5 °C.

Turkey thigh is primarily cooked by oven roasting in Western culinary traditions, especially around Thanksgiving and Christmas. It appears as a holiday substitute for whole turkey in smaller households. Culinary research found almost no dedicated turkey thigh recipes outside North America — the cut is typically cooked as part of a whole bird rather than as a standalone product in most global traditions.

Target internal temperature: **165 °F (74 °C)** minimum — **170–175 °F (77–79 °C)** preferred for dark meat

## Styckesprofil

Kalkonlåret är överlåret från höften till knäleden, och till skillnad från bröstet är det fett och bindvävsrikt — cirka 5–8 % fett mot bröstets 1–2 %. Det gör låret förlåtande: det håller sig saftigt över ett bredare temperaturspann och blir mörare, inte torrare, när bindväven omvandlas till gelé ovanför måltemperaturen. Det säljs med ben och skinn eller benfritt och skinnat, och tar längre tid än bröstet i samma ugn. Måltemperatur i appen är 74 °C som lägsta nivå, 77 °C för bästa konsistens. Sond i den tjockaste muskeldelen.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Braise | [turkey_thigh-braise.md](./turkey_thigh-braise.md) | 4 sources, Group B — 325–350 °F, 1½–2 h, pulled 165–185 °F |
| Oven roast | [turkey_thigh-oven_roast.md](./turkey_thigh-oven_roast.md) | 1 source (Groups A and B) — below the gate |
| Smoker | [turkey_thigh-smoker.md](./turkey_thigh-smoker.md) | 4 sources, Group B — 180–250 °F, ~2 h to 165–175 °F |

## Improvement potential

**2423 / 3455** — rated 2026-12-12. Deducted: 128 cut file, 200 leaves (braise and smoker at the gate, oven
roast at one record), 288 records (nine), 128 culinary groups, 96 method descriptions, 96 numeric temperature
sections, 64 cut temperatures, 32 safe temperature, 0 behaviour.

Both owed leaves are now written and both reach the gate. They agree with each other and with the cut: dark meat
needs more than the 165 °F floor, and the smoker leaf's two-stage finishing records show how the skin gets crisp
after a low smoke.

The weak point is the existing oven roast leaf, which stands at one record.

### Improvement priorities

1. `turkey_thigh-oven_roast.md` — three records owed for the gate. Leads: a British or German rolled thigh, a
   Swedish *kalkonlår* oven page.
2. Groups A, C and D absent — every record in the two new leaves is Group B. The cut file's note that turkey thigh
   is almost only a North American retail cut is now supported by two more searches, not closed.
3. `oven_roast` cut profile — the page still opens with a paragraph close to the parent cut. Method-specific
   analysis is owed.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*

## Data state and gaps

<!-- ledger-state: leaves=3 sources=9 silent=0 silent_leaves=0 methods=braise,oven_roast,smoker -->

State on 2026-12-12: three leaves, nine records, two leaves at the gate and one at a single record.

| gap | status | evidence | effort | yield |
|---|---|---|---|---|
| `leaf_below_gate:oven_roast` | open | one record still | S | three oven pages |
| `groups_a_c_d_absent` | open | nine of nine records Group B | L | one record from another tradition |
| `parent_profile_in_leaf` | open | `turkey_thigh-oven_roast.md` opens with the parent cut's text | S | rewrite that paragraph |