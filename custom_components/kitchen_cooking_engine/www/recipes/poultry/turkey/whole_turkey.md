<!-- KCE:CUT
type: cut
slug: whole_turkey
name: Whole Turkey
name_sv: Hel kalkon
name_da: Hel kalkun
category: poultry
meat: turkey
cut_type: Turkey
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: thigh_optimal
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
- name: thigh_optimal
  target_c: 77
  target_f: 170
  min_c: 74
  min_f: 165
  max_c: 82
  max_f: 180
  usda_safe: true
  recommended: true
improvement_potential: 2726
cooking_methods_researched: 1
quality_assessed: 2026-04-26
rest_time_min: 20
rest_time_max: 45
carryover_temp_c: 8
-->
# Whole Turkey — Cut Overview

## Cut profile

A whole turkey presents the same fundamental challenge as a whole chicken but at larger scale and with more extreme differences between breast and leg/thigh: the breast meat is lean and prone to drying above 160–165 °F (71–74 °C), while the legs and thighs are dark, collagen-rich and benefit from 165–175 °F (74–79 °C) to become properly tender. A 4.5 kg / 10 lb turkey feeds 6–8 people; a 7 kg / 15 lb turkey feeds 10–12. The USDA minimum for whole turkey is **165 °F (74 °C)** measured in the thigh at its thickest point, well away from bone. Probe placement in the thigh (not the breast) is the authoritative food-safety measurement. Modern approaches — brining, spatchcocking, basting — all aim to let the thigh reach 165 °F without pushing the breast past 165 °F.

Typical roasting time at 190 °C (375 °F): ~13–15 minutes per 450 g (1 lb) unstuffed. A 4.5 kg (10 lb) bird takes approximately 2.5–3 hours; a 7 kg (15 lb) bird takes approximately 3.5–4 hours.

A whole turkey presents the same fundamental challenge as a whole chicken but at larger scale and with more extreme differences between breast and leg/thigh: the breast meat is lean and prone to drying above 160–165 °F (71–74 °C), while the legs and thighs are dark, collagen-rich and benefit from 165–175 °F (74–79 °C) to become properly tender. A 4.5 kg / 10 lb turkey feeds 6–8 people; a 7 kg / 15 lb turkey feeds 10–12. The USDA minimum for whole turkey is **165 °F (74 °C)** measured in the thigh at its thickest point, well away from bone. Probe placement in the thigh (not the breast) is the authoritative food-safety measurement. Modern approaches — brining, spatchcocking, basting — all aim to let the thigh reach 165 °F without pushing the breast past 165 °F.
Typical roasting time at 190 °C (375 °F): ~13–15 minutes per 450 g (1 lb) unstuffed. A 4.5 kg (10 lb) bird takes approximately 2.5–3 hours; a 7 kg (15 lb) bird takes approximately 3.5–4 hours.

## Styckesprofil

En hel kalkon ställer samma fråga som en hel kyckling, men i större skala: bröstet är magert och tål knappt någon överkokning, medan lår och klubbor är mörka, bindvävsrika och behöver högre temperatur för att bli möra. Skillnaden mellan bröst och lår är därför större än hos kycklingen, och lösningen är densamma — bröstsidan nedåt en del av tiden, folie över bröstet när det närmar sig och sonden i låret. En kalkon på 4–5 kg tar ett par timmar i ugn. Måltemperatur i appen är 74 °C i låret och 77 °C om du vill ha det mörare. Enligt Livsmedelsverket är det för helt kött ytan som avgör säkerheten; innertemperaturen är en smakfråga.

## Research files by cooking method

- [Oven Roast](./whole_turkey-oven_roast.md) — 3 records, no tradition labels and a temperature summary
- [Smoker](./whole_turkey-smoker.md) — 1 source: Girl Carnivore (225 °F, 25–30 min per lb, thigh pulled at 175 °F and breast at 160 °F, 20 min rest, plus a weight chart)

## Improvement potential

**2726** under `IMPROVEMENT_POTENTIAL_SYSTEM.md` (base 3350 for poultry): cut file 128, two leaves at
8 (neither reaches the four-source gate), 4 leaf recipes 128, 1 leaf culinary-group bonus 32 (B), 2
leaf method descriptions 64, 2 leaf temperature sections 64, cut preferred temperatures 64, safe
temperature 32, behaviour 96 (English; the Swedish profile names two degrees but does not reason
across them).

### Improvement priorities

1. The `## Cut profile` paragraph is printed twice in the English section; the duplicate should go on the next pass
2. The oven leaf's three records carry no `Culinary Group` labels, so its traditions cannot be counted
3. `whole_turkey-smoker` was a stub until 2026-12-12 and holds one source; it needs three more, and Groups A, C and D are missing from both leaves

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
