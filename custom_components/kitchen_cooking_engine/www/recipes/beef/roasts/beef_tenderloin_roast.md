<!-- KCE:CUT
type: cut
slug: beef_tenderloin_roast
name: Beef Tenderloin Roast
name_sv: Oxfiléstek
name_da: Hel oksemørbrad
category: beef
meat: cow
cut_type: Roasts
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- oven_roast
doneness:
- name: rare
  target_c: 49
  target_f: 120
  min_c: 46
  min_f: 115
  max_c: 52
  max_f: 125
  usda_safe: false
- name: medium_rare
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
  recommended: true
- name: medium
  target_c: 60
  target_f: 140
  min_c: 57
  min_f: 135
  max_c: 63
  max_f: 145
  usda_safe: false
- name: medium_well
  target_c: 66
  target_f: 150
  min_c: 63
  min_f: 145
  max_c: 68
  max_f: 155
  usda_safe: true
improvement_potential: unrated
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 10
rest_time_max: 20
carryover_temp_c: 6
-->
# Beef Tenderloin Roast — Cut Overview

## Cut profile

The beef tenderloin (psoas major) runs along the interior of the spine and does almost no work during the animal's life, making it the most tender, least collagen-dense muscle in the carcass. A whole tenderloin roast (the "châteaubriand" section or full fillet) weighs approximately 1–2 kg and tapers from the thick butt end to a thin tail. It is exceptionally lean, with minimal intramuscular fat, making it vulnerable to drying out if overcooked — the window between perfectly rosy and dry, grey meat is narrow. Oven roasting suits the tenderloin because gentle, even heat preserves the moisture in the lean fibres; high-heat searing before or after the oven creates the Maillard crust that the lean exterior cannot produce on its own. Carryover is significant in a whole tenderloin — the concentrated lean mass retains heat for several minutes after leaving the oven, enough to raise the internal temperature noticeably — making the pull temperature meaningfully lower than the target serving temperature.

## Styckesprofil

Oxfilén sitter på insidan av ryggraden och är den muskel som arbetar minst i djuret, vilket gör den till den möraste och mest eftertraktade detaljen. En hel oxfilé delas i tre delar — huvudet (den tjocka änden), mittpartiet som kallas filéns hjärta eller Chateaubriand, och den smala biten som blir filet mignon — och ett oxfiléstek görs på hela filén, på mittpartiet eller på den tjocka änden, ofta nätat så att det håller ihop. Filén är mycket mager med liten marmorering, och fönstret mellan rosa och torrt är kort: värmen måste komma jämnt och sakta, och en snabb bryning före eller efter ugnen ger den stekyta som det magra ytskiktet inte klarar själv. Dra steken vid 49–52 °C för rare eller 52–57 °C för medium-rare, och räkna med en eftervärmning på omkring 6 °C i en hel stek — den koncentrerade magra massan håller kvar värmen i flera minuter.

## Research files by cooking method

- [Oven Roast](./beef_tenderloin_roast-oven_roast.md)
## Improvement potential

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Method file `beef_tenderloin_roast-oven_roast.md` copies parent cut profile — rewrite `beef_tenderloin_roast-oven_roast.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it
3. Missing Culinary Group D tradition(s) — add Culinary Group D source recipes to method leaf files — each tradition needs at least one recipe across the method files

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
