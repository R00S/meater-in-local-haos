<!-- KCE:CUT
type: cut
slug: turkey_breast
name: Turkey Breast
name_sv: Kalkonfilé
name_da: Kalkunbryst
category: poultry
meat: turkey
cut_type: Turkey
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: safe
methods:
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
improvement_potential: 2726
cooking_methods_researched: 1
quality_assessed: 2026-04-26
rest_time_min: 10
rest_time_max: 20
carryover_temp_c: 5
-->
# Turkey Breast — Cut Overview

## Cut profile

Turkey breast can be purchased bone-in (half breast on the rib rack, 1.5–2.5 kg / 3–5.5 lb) or boneless (rolled and tied, 1–2 kg / 2–4.5 lb). Both have dramatically less fat than dark turkey meat and will dry out rapidly if taken past 165 °F (74 °C); the sweet spot for juicy, food-safe turkey breast is **160–165 °F (71–74 °C)** at the thickest point (the USDA minimum is 165 °F; pulling at 160 °F and resting 10–15 minutes under foil achieves safe temperatures via carryover). Bone-in breasts conduct heat more slowly near the bone and need accurate probe placement to the geometric centre of the thickest part. Boneless rolled breasts cook more evenly. At 190–200 °C oven temperature, a 1.5 kg bone-in breast takes approximately 60–75 minutes.

## Styckesprofil

Kalkonfilé säljs med ben — halva bröstet på revben — eller benfri och ihoprullad, och båda varianterna är mycket magra. Det gör filén känslig: den torkar snabbt strax över måltemperaturen, och den ihoprullade varianten tillagas jämnare än bröstet med ben. Måltemperatur i appen är 74 °C i den tjockaste delen; ta hellre ut den något tidigare och låt den vila under folie, eftersom eftervärmen fortsätter. Enligt Livsmedelsverket är det för helt kött ytan som avgör säkerheten; innertemperaturen är en smakfråga.

## Research files by cooking method

- [Oven Roast](./turkey_breast-oven_roast.md) — 3 records, no tradition labels and a temperature summary
- [Smoker](./turkey_breast-smoker.md) — 1 source: Food Doodles (225 °F, 30–40 min per lb, pulled at 160 °F and rested to 165 °F, optional 375–400 °F finish for crisp skin)

## Improvement potential

**2726** under `IMPROVEMENT_POTENTIAL_SYSTEM.md` (base 3350 for poultry): cut file 128, two leaves at
8 (neither reaches the four-source gate), 4 leaf recipes 128, 1 leaf culinary-group bonus 32 (B), 2
leaf method descriptions 64, 2 leaf temperature sections 64, cut preferred temperatures 64, safe
temperature 32, behaviour 96 (English; the Swedish profile states no degrees).

### Improvement priorities

1. The oven leaf's three records carry no `Culinary Group` labels, so its traditions cannot be counted or compared; labelling them from their own pages is the next cheap gain
2. `turkey_breast-smoker` was a stub until 2026-12-12 — it needs three more sources, and none of the fetched Group B cooks so far covers a brined bone-in breast
3. Groups A, C and D are missing from both leaves
4. The oven leaf still copies the parent cut profile in its `## Cut profile` section

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
