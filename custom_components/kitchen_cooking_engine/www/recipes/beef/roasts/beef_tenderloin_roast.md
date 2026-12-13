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
improvement_potential: 2687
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

| Method | Leaf file | Status |
|--------|-----------|--------|
| oven_roast | [beef_tenderloin_roast-oven_roast.md](beef_tenderloin_roast-oven_roast.md) | ✅ 7 records — Groups A, B, C, D |

## Improvement potential

2687

How the number was reached is written in the branch timeline, `docs/22f5f8cd174ece44c9d712fd-0.11.0.x.md`.

### Improvement priorities

1. **A grilled whole fillet is found and not written.** ICA publishes *Grillad oxfilé* (https://www.ica.se/recept/grillad-oxfile-728919), a whole fillet cooked on the grill. `methods:` lists oven_roast only, so a leaf is owed for it. Found on 2026-12-13 and not written, which is why `cooking_methods_researched` stays 0.
2. The leaf's English `## Cut profile` was a copy of this file's profile until 2026-12-13 and now describes what the oven does to the cut. Check the five book-cited rows (1–5) against pages when the leaf is next opened; they carry book citations, not URLs.
3. Group A inside the leaf rests on one Japanese-Australian record and its Wagyu variant; a Chinese or Korean whole-fillet roast is still missing.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
