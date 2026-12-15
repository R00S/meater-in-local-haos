<!-- KCE:CUT
type: cut
slug: duck_leg_confit
name: Duck Leg Confit
name_sv: Anklår confit
name_da: Confiteret andelår
category: poultry
meat: duck
cut_type: Duck
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: confit
methods:
- oven_roast
doneness:
- name: confit
  target_c: 88
  target_f: 190
  min_c: 85
  min_f: 185
  max_c: 93
  max_f: 200
  usda_safe: true
  recommended: true
improvement_potential: 2470
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-27
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 3
-->
# Duck Leg Confit — Cut Overview

## Cut profile

Duck leg confit (_confit de canard_) refers specifically to the bone-in, skin-on duck leg (thigh + drumstick, known as the *maryland* cut in Australia) prepared by the traditional French confit method: a preliminary dry cure followed by very slow cooking fully submerged in rendered duck fat at low oven temperature. This preparation has its origins in the Gascony and Périgord regions of south-western France, where it was developed as a preservation technique before refrigeration.

**Anatomy and structure**: the duck leg is composed of the thigh and drumstick. The thigh (haut de cuisse) contains the femur with a thick cap of densely worked muscle — primarily the *biceps femoris* and *semitendinosus* — bound by dense sheets of collagen and layered with intramuscular fat. The drumstick (pilon) is thinner, with a tightly wound fibrous muscle structure around the tibia and fibula. Both sections are heavily exercised muscles with high collagen content and significant intramuscular and subcutaneous fat. Raw, the meat is deep red-brown, dense, and would be tough if cooked quickly.

**Why confit works on this cut**: at the slow-cook temperature of 85–100 °C, the collagen in the connective tissue hydrolyses into gelatin over 3–8 hours, the intramuscular fat renders, and the subcutaneous skin softens into a supple, fat-saturated layer ready to be crisped at high heat. The fat bath maintains even moisture (no drying) and acts as a heat-transfer medium and flavour carrier. The result — meltingly tender, pull-apart meat with crackling skin — is not achievable by any faster dry-heat method: the skin would char before the collagen dissolved.

**Skin crisping step**: confit requires a two-phase oven process. Phase 1 (the confit) runs at 85–100 °C / 185–210 °F for 3–8 hours submerged in fat; the duck emerges pale and flabby-skinned but fully cooked and ultra-tender. Phase 2 runs at 220–240 °C / 430–465 °F for 15–40 minutes with the duck on a rack; this desiccates the subcutaneous fat and crisps the skin to a golden crackle.

**Probe placement**: insert the probe from the thick cut end of the thigh, pushing the tip toward the geometric centre of the thigh muscle. The tip must be in the lean muscle, not resting against the femur or in a fat pocket. Do not probe the drumstick — it is thinner and will equilibrate faster, giving a false-high reading for the thigh. Insert the probe before the duck goes into the fat bath.

## Styckesprofil

Anklår confit är det klassiska franska sättet att ta vara på ankans ben: först en torr saltning, sedan lång och långsam tillagning helt täckt av smält ankfett. Låret är ett hårt arbetat, bindvävsrikt snitt som aldrig blir mört av snabb värme — i fettbadet bryts bindväven ner under flera timmar, och fettet gör att köttet inte torkar. Efteråt är skinnet mjukt och fett, och det krispas i het ugn eller panna strax före servering. Måltemperatur i appen är 88 °C, mätt i lårets tjockaste muskel och inte i fettfickan. I svensk butik säljs confiterade anklår färdiga på burk eller i glas, och de behöver bara värmas och krispas.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Oven roast (confit) | `duck_leg_confit-oven_roast.md` | ✅ 5 sources (AU, US ×2, Chinese-inspired, Sierra Leone-inspired) — groups A/B/C, no published internal temperature (rebuilt 2026-12-15) |

## Improvement potential

2470

Improvement potential measured 2026-12-15 under the current system: base 3350 (poultry) − (cut 128 + one finished leaf 96 + 5 leaf recipes 144 [4 at 32 + 1 at 16, threshold 4] + 3 leaf groups 96 + leaf description × 2 languages 64 + leaf behaviour × 2 languages 64 + cut preferred temperatures 64 + safe temperature 32 + cut behaviour 192) = **2470**.

### Improvement priorities

1. The rebuilt oven-confit leaf has five fetched records, but none of the five publishes an internal or pull temperature. The older derived 85–90 °C figures were removed. Add a real source that prints a core figure if one is found; until then the leaf carries no `## Temperature consensus`.
2. Group D is missing. Search in Swedish, Danish, Polish and Russian for a confit-style duck leg. No fetched Group D recipe was found in this pass.
3. The leaf meets the count gate but mixes two French/European records with a Chinese-inspired and a Sierra Leone-inspired adaptation; the search log records those limits.

