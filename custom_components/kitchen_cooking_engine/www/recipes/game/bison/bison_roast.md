<!-- KCE:CUT
type: cut
slug: bison_roast
name: Bison Roast
name_sv: Bisonstek
name_da: Bisonsteg
category: game
meat: bison
cut_type: Bison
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
improvement_potential: 2751
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 10
rest_time_max: 20
carryover_temp_c: 5
-->
# Bison Roast — Cut Overview

## Cut profile

Bison roast cuts are drawn from the same primals as beef roasting joints — most commonly the
shoulder (chuck/Schulter), topside (Oberschale), silverside (Unterschale), or loin (Rücken).
The fillet roast (whole tenderloin) is also used in high-end German preparations. Like bison
steak, bison roast is substantially leaner than equivalent beef cuts: the marbling is sparse
and the outer fat layer thin, which has two important consequences. First, a bison roast dries
out faster in a hot oven than a comparably sized beef joint, making temperature monitoring with
a probe essential. Second, without intramuscular fat to buffer heat and provide moisture, the
off-flavour threshold at which overcooked meat tastes "liver-like" is reached earlier — roughly
65–68 °C for a roast compared to around 63 °C for a steak.

The two dominant German cooking traditions for bison roast diverge sharply in oven temperature
but agree on a pull temperature of approximately 60–63 °C (medium). The high-heat tradition
(200 °C, 45–60 minutes for a 1 kg joint) produces a crisper exterior but requires careful
attention because the meat approaches the pull temperature quickly. The low-heat tradition
(80–90 °C, 90–120 minutes) relies on the oven temperature being close to the desired internal
temperature, preventing overshoot and producing an evenly pink interior across the full
cross-section. Both traditions use an initial sharp sear to develop a Maillard crust before
the oven phase, since at low oven temperatures browning will not occur.

Unlike bison steak, a large roast does carry some collagen from the connective tissue that
surrounds muscle groups — particularly in shoulder or topside cuts. However, bison roast is
not a braise candidate: the collagen content is insufficient to benefit from the 85–95 °C
sustained-hold window required for full collagen conversion, and the lean muscle would be
ruined at those temperatures. The correct window is medium (60–65 °C), where the muscle is
still moist and pink throughout. Resting is critical for roasts: a minimum of 10 minutes
allows the thermal gradient within the joint to equalise and the muscle fibres to reabsorb
juices. A mozzarella-mustard herb crust, applied before the oven phase, is a distinctive
German preparation that acts as an insulating layer and baste, partially compensating for
the low fat content.

65–68 °C for a roast compared to around 63 °C for a steak.
but agree on a pull temperature of approximately 60–63 °C (medium). The high-heat tradition
(200 °C, 45–60 minutes for a 1 kg joint) produces a crisper exterior but requires careful
attention because the meat approaches the pull temperature quickly. The low-heat tradition
(80–90 °C, 90–120 minutes) relies on the oven temperature being close to the desired internal
not a braise candidate: the collagen content is insufficient to benefit from the 85–95 °C
ruined at those temperatures. The correct window is medium (60–65 °C), where the muscle is

## Styckesprofil

Bisonstek är en hel muskel från bakdelen eller bogen, oftast 1–2 kg, och skiljer sig från en nötstek genom att det nästan inte finns något intramuskulärt fett: under 3 procent, mot 10 procent eller mer i nötkött. Utan marmorering som smälter inifrån och utan fettlock som bastar ytan torkar steken snabbt, så den ska gå lågt och långsamt och gärna med fukt i formen. Behandla den som ett magert nötköttsnitt och lägg måltemperaturen i det lägre registret — bison blir besk och leverartad om den dras för långt. Sonden sätts i den tjockaste muskeldelen, och eftervärmningen är stor i en hel stek: räkna med omkring 5 °C och vila innan du skär.

## Research files by cooking method

- [Oven Roast](./bison_roast-oven_roast.md)
## Improvement potential

**Improvement potential: 2751.** The rows it counts: 128 cut file, 96 one finished leaf (oven_roast), 192 records (six in that leaf, below the eight-record threshold), 32 culinary groups (one — Group B, Germany and Canada), 64 cut temperatures, 32 safe temperature, 96 cut behaviour (the profile reasons from a 60–65 °C window to the 65–68 °C liver-like threshold), and 64 leaf certificate rows (source temperatures and behaviour; the leaf's `## Cut profile` is still the hub's German-centric text, so no method-description row is taken).

The work done this pass, and why the leaf count did not move: four Canadian records were fetched
on 2026-12-14 (Rangeland Bison, the Saskatchewan Bison Association's Bison Ridge page, Taste of
Canada's Canadian Bison Association recipe and the Canadian Bison Association's sage-rubbed
roast) and written into the oven-roast leaf, taking it from two records to six, and its consensus
section now names the Canadian layer and the label disagreement it brings (140 °F is "rare" in
Alberta and "medium" in the US corpus, and the CBA page's 165 °F "medium" is the one figure
every other source forbids). Those sources are Canadian, which is still Group B, so they deepen
the leaf without opening a tradition — the improvement potential falls by the record row only. The oven-roast
leaf remains the cut's only leaf; `smoker` and `braise` were both searched and returned nothing
fetchable.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Missing Culinary Group A, Culinary Group C and Culinary Group D tradition(s) — add Culinary Group A, Culinary Group C and Culinary Group D source recipes to method leaf files — each tradition needs at least one recipe across the method files

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
