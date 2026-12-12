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
improvement_potential: 2831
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
- Slow cooker — **declared in `methods:` with no leaf file**

## Improvement potential

**2831** under `IMPROVEMENT_POTENTIAL_SYSTEM.md` (base 3455 for meat): cut file 128, two leaves at
8 (neither reaches the four-source gate), 4 leaf recipes 128, 1 leaf culinary-group bonus 32 (B), 2
leaf method descriptions 64, 2 leaf temperature sections 64, cut preferred temperatures 64, safe
temperature 32, behaviour 96 (English; the Swedish profile states no degrees).

### Improvement priorities

1. `slow_cooker` is declared in `methods:` and has no leaf at all — that is the largest single gap left in this cut
2. `pork_loin_roast-smoker` was a stub outside `methods:` until 2026-12-12; it is now registered and holds one source, and needs three more
3. The smoker source pulls at 135 °F and serves at 140–145 °F, below this file's `recommended_doneness: well_done` at 71 °C; the leaf records the disagreement rather than choosing
4. Groups A and C are missing from both leaves, and the oven leaf's records carry no `Culinary Group` labels

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
