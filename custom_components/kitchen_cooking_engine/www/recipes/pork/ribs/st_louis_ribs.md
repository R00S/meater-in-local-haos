<!-- KCE:CUT
type: cut
slug: st_louis_ribs
name: St. Louis Style Ribs
name_sv: St. Louis-revben
name_da: St. Louis-spareribs
category: pork
meat: pig
cut_type: Ribs
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: pulled
methods:
- grill
- oven_roast
- smoker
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
improvement_potential: 2663
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-27
rest_time_min: 10
rest_time_max: 15
carryover_temp_c: 3
-->
# St. Louis Style Ribs — Cut Overview

## Cut profile

St. Louis-style ribs are the rectangular, trimmed version of full pork spare ribs. They
come from the lower portion of the rib cage — below the baby back ribs where the loin has
been removed, running from approximately rib 3 through rib 12. The defining characteristic
of St. Louis style is the trim: the breastbone (sternum), cartilage, and the sternum flap
(skirt) are removed, leaving a uniform rectangular rack with flat, straight bones and a
consistent thickness across the whole rack. This trim is a butchery standard (IMPS/NAMP 416A
or similar) not a breed or cut-point — untrimmed spare ribs from the same animal are wider
and less uniform.

**Anatomy and structure**: the ribs are the curved rib bones with intercostal meat (the lean
muscle between the ribs), a thin layer of meat and fat on the bone side, and a membrane
(periosteum) on the underside that should be removed before cooking. The fat cap on the
meaty side provides basting during cooking. High collagen content in the intercostal connective
tissue means St. Louis ribs require long cooking at temperatures above 74 °C / 165 °F to convert
collagen to gelatin — the collagen-dissolution range is 88–96 °C / 190–205 °F sustained over
1–4 hours. USDA minimum of 63 °C / 145 °F is safe but does not produce tender ribs.

**Temperature targets** (per method):
- **Oven roast / Smoker**: pull at **88–96 °C / 190–205 °F** internal — this is the culinary
  preferred range for tender, pull-back ribs. Most recipes use the bend test (rack bends into
  a "U" at the centre, surface crust cracks) which corresponds to this range. The `pulled`
  doneness target of 93 °C / 200 °F in the system is accurate.
- **Grill** (indirect heat, low-and-slow): same 88–96 °C target, achieved over 3–4 hours.
  Direct high heat grilling (e.g., Chinese char siu style) aims for caramelised exterior with
  63 °C+ safe interior — a different textural goal.
- **USDA safe minimum**: 63 °C / 145 °F applies to all pork. For ribs, this means the bones
  and surrounding meat are safe at 63 °C, but the ribs will still be tough at this temperature.

**Probe placement**: insert the probe lengthwise along the widest bone (centre of the rack),
keeping the tip in the thickest continuous lean intercostal section, clear of bone surface. Run
parallel to the bone. The centre third of the rack gives the most representative reading.

## Styckesprofil

St. Louis-revben är en trimmad variant av tunna revbensspjäll: revbenen är skurna till en jämn rektangel där bröstbenet och broskkanterna tagits bort. Det ger en jämnare bit som grillas eller röks jämnt, och namnet är amerikanskt — i svensk butik får man be om trimmade tunna revben. Metoden är densamma som för tunna revben: lång tid på låg värme och glasering mot slutet.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Oven roast | `st_louis_ribs-oven_roast.md` | ⚠️ 2 sources (Groups A + B), needs C and D |
| Grill | `st_louis_ribs-grill.md` | ⚠️ 1 source (Group B, Kevin Is Cooking — indirect 350 → 375 → 250 °F, pulled at 195 °F) |
| Smoker | `st_louis_ribs-smoker.md` | ⚠️ 1 source (Group B, Girls Can Grill 3-2-1 — 225 °F, pulled at 205–210 °F) |

## Improvement potential

**2663** under `IMPROVEMENT_POTENTIAL_SYSTEM.md` (base 3455 for meat): cut file 128, three leaves at
8 (none reaches the four-source gate), 4 leaf recipes 128, 4 leaf culinary-group bonuses 128, 3 leaf
method descriptions 96, 3 leaf temperature discussions 96, cut preferred temperatures 64, safe
temperature 32, behaviour 96 (English; the Swedish profile states no degrees).

### Improvement priorities

1. Grill and smoker leaves were stubs until 2026-12-12 and now hold one source each — both need three more
2. Missing Group C and Group D in all three leaves — no African, Caribbean, Middle Eastern or German/Polish rib record has been fetched
3. The oven roast leaf's first record is a baby-back char siu recipe with an adapted cook time, not a St. Louis cook; it is labelled as adapted in the leaf and should be replaced by a record that states its own quantities for this rack

