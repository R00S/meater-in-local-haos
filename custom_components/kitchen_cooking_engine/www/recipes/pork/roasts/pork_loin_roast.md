<!-- KCE:CUT
type: cut
slug: pork_loin_roast
name: Pork Loin Roast
name_sv: Kotlettrad
name_da: Svinekam / flæskesteg
category: pork
meat: pig
cut_type: Roasts
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- oven_roast
- slow_cooker
- smoker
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
improvement_potential: 2479
cooking_methods_researched: 1
quality_assessed: 2026-04-26
rest_time_min: 10
rest_time_max: 20
carryover_temp_c: 5
-->
# Pork Loin Roast — Cut Overview

## Cut profile

Pork loin roast (svinekam in Danish; Schweinerücken / Kotelettstrang in German/Austrian) with rind (svær / Schwarte) is the quintessential Scandinavian and German Sunday dinner. The loin is leaner than the belly so it needs more careful temperature management — pull too early and it's under-safe; pull too late and it dries out. The Danish approach targets **65°C** for a juicy, slightly rosy result; German recipes often go to 72–75°C for a firmer texture. For a MEATER probe, 65°C is an excellent target with a high-heat crackling finish.

Target internal temperatures (oven roast):
- Juicy, slightly rosy (Danish-style): **60–65 °C (140–149 °F)**
- Traditional firm, fully white (German-style): **70–75 °C (158–167 °F)**

## Styckesprofil

Kotlettrad är den benfria kotlettraden med svål och fettkappa kvar — grisens rygg mellan bog och bakdel — och säljs i svensk butik som hel bit att skära själv eller som färdig stek. Det är samma muskel som kotletterna skärs ur, så steken har samma magra kött med en jämn fettkappa ovanpå. Karré är ett närliggande parti längre fram med mer fett, och namnen blandas ofta i butik. Steken ska ugnsstekas till skivbar stek, och svålen blir krispig om den ritsas och saltas.

## Research files by cooking method

- [Oven Roast](./pork_loin_roast-oven_roast.md) — 3 records, no tradition labels and a temperature summary
- [Smoker](./pork_loin_roast-smoker.md) — 1 source: Salt Pepper Skillet (225 °F, about 30 min per lb, pulled at 135 °F and rested to 140–145 °F). `smoker` is now registered in `methods:`
- [Slow Cooker](./pork_loin_roast-slow_cooker.md) — 5 sources: The Kitchn (LOW 2½–3½ h to 145 °F), Supergolden Bakes (LOW 6–8 h to 65 °C), RecipeTin Eats (LOW 4–5 h with a per-weight table), Tasting Table (LOW at least 5 h) and Wholesome Yum (LOW 2–3 h to 145–150 °F). All five are Culinary Group B; the leaf records that none reaches the well-done line below

## Improvement potential

**2479** under `IMPROVEMENT_POTENTIAL_SYSTEM.md` (base 3455 for meat): cut file 128, three leaves at
112 (the oven and smoker leaves have 3 and 1 records and stay below the four-source gate at 8 each;
the slow cooker leaf reaches it at 96), 9 leaf recipes 288, leaf culinary-group bonuses 64 (Group B
in the smoker leaf and in the slow cooker leaf), 3 leaf method descriptions 96, 3 leaf temperature
sections 96, cut preferred temperatures 64, safe temperature 32, behaviour 96 (English; the Swedish
profile states no degrees).

### Improvement priorities

1. The oven and smoker leaves have 3 and 1 records; both need three and more sources to reach the four-source gate
2. The smoker source pulls at 135 °F and serves at 140–145 °F, and all five slow cooker sources stop at 63–66 °C, below this file's `recommended_doneness: well_done` at 71 °C; both leaves record the disagreement rather than choosing
3. Groups A and C are missing from all three leaves, and the oven leaf's records carry no `Culinary Group` labels
4. Nothing is declared in `methods:` without a leaf any more; the three leaves are owed Group A and C records before the collection is more than Group B

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
