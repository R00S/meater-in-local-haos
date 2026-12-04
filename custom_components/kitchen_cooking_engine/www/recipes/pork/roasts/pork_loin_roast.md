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
improvement_potential: unrated
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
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

- [Oven Roast](./pork_loin_roast-oven_roast.md)
## Improvement potential

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Missing method leaf file — create `pork_loin_roast-slow_cooker.md` with 4–6 diverse source recipes, a method-specific cut profile, and pull temperatures from sources
3. Missing Culinary Group A and Culinary Group C tradition(s) — add Culinary Group A and Culinary Group C source recipes to method leaf files — each tradition needs at least one recipe across the method files
4. Method file `pork_loin_roast-oven_roast.md` copies parent cut profile — rewrite `pork_loin_roast-oven_roast.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
