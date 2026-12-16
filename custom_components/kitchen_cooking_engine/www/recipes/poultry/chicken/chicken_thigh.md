<!-- KCE:CUT
type: cut
slug: chicken_thigh
name: Chicken Thigh
name_sv: Kycklinglår
name_da: Kyllingeoverlår
category: poultry
meat: chicken
cut_type: Dark Meat
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: dark_meat_optimal
methods:
- air_fryer
- braise
- grill
- oven_roast
- pan_fry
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
cooking_methods_researched: 5
quality_assessed: 2026-04-29
rest_time_min: 3
rest_time_max: 5
carryover_temp_c: 3
-->
# Chicken Thigh — Cut Overview

## Cut profile

Chicken thighs are a forgiving, flavourful dark-meat cut. Their higher fat content makes them well-suited to the air fryer's rapid circulating heat, which renders the fat and crisps the skin beautifully without drying the meat out. Bone-in skin-on thighs take longer than boneless but deliver the crispiest skin. Dark meat benefits from cooking above the USDA minimum to 175 °F (79 °C), where collagen fully converts to gelatin.

Target internal temperature: **165 °F (74 °C)** minimum — **175 °F (79 °C)** preferred for dark meat

## Styckesprofil

Kycklinglår är överlåret på kycklingen — en förlåtande, smakrik detalj av mörkt kött med fett insprängt i muskulaturen. Fettet gör att låret tål högre temperatur än bröstet utan att torka, och bindväven blir mörare ju längre temperaturen hålls kring målet. Det säljs benfritt eller med ben, med skinn, och passar lika bra i air fryer som i ugn eller panna — skinnet behöver torr värme för att bli krispigt. Måltemperatur i appen är 74 °C som lägsta nivå, 79 °C för den möraste texturen. Sond i den tjockaste delen av muskulaturen, borta från benet.

## Research files by cooking method

- [Air Fryer](./chicken_thigh-air_fryer.md)
- [Braise](./chicken_thigh-braise.md)
- [Grill](./chicken_thigh-grill.md)
- [Oven Roast](./chicken_thigh-oven_roast.md)
- [Pan Fry](./chicken_thigh-pan_fry.md)
- [Smoker](./chicken_thigh-smoker.md) *(0 records — searched negative or stub, gate open)*

## Open gaps

### Improvement priorities

1. `chicken_thigh-smoker.md` — the gate is untouched; four fetched smoking records are owed, and the cut
   declares the method.
2. `groups_unlabelled` — `chicken_thigh-air_fryer.md`, `-grill.md` and `-oven_roast.md` carry records with no
   `Culinary Group` label. Re-read each page and label it; until then the group count is zero by rule.
3. Group A and C absent — the braise and pan fry leaves are American only. A Chinese, Thai, Indian, Moroccan
   or Nigerian thigh record is the next real gain.
4. `well_done_unsupported` — nothing here evidences a target above 175 °F, and one braise record goes to
   195 °F for texture, which the cut does not explain.
## Data state and gaps

<!-- ledger-state: leaves=6 sources=22 silent=0 silent_leaves=1 methods=air_fryer,braise,grill,oven_roast,pan_fry,smoker -->

State on 2026-12-12: six leaves, twenty-two records in five of them, and one leaf (`smoker`) with no record.

| gap | status | evidence | effort | yield |
|---|---|---|---|---|
| `leaf_without_records:smoker` | open | `chicken_thigh-smoker.md` carries no source recipe | L | four fetched smoking records |
| `groups_unlabelled` | open | air_fryer, grill and oven_roast name no `Culinary Group` | S | relabel the existing records from their pages |
| `groups_a_c_absent` | open | only Group B and D labels exist | L | one Group A and one Group C record |
