<!-- KCE:CUT
type: cut
slug: ground_lamb
name: Ground Lamb
name_sv: Lammfärs
name_da: Hakket lammekød
category: lamb
meat: lamb
cut_type: Ground
usda_safe_c: 71
usda_safe_f: 160
recommended_doneness: well_done
methods:
- braise
- grill
- oven_bake
- pan_fry
- simmer
doneness:
- name: well_done
  target_c: 71
  target_f: 160
  min_c: 68
  min_f: 155
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
improvement_potential: 1919
cooking_methods_researched: 0 # Set only to '1' after proper research is done: braise is now registered with a leaf (2026-12-05); saute, air_fryer, sous_vide and steam/boil (dumpling-bound mince: manti, khinkali) remain unresolved, and no Group D braise or Group A/D oven bake has been collected.
quality_assessed: 2026-12-05
rest_time_min: 2
rest_time_max: 3
carryover_temp_c: 2
-->
# Ground Lamb — Cut Overview

## Cut profile

Ground (minced) lamb is used in countless traditions — from Middle Eastern kibbeh and North African merguez to Greek moussaka, Indian keema, and Turkish Adana kebab.

**Anatomy**: ground lamb is not one muscle but the carcass's trim — typically shoulder, breast, flank and leg trimmings — passed through a grinder plate and usually set at 15–25 % fat. What defines the cut is the grind itself: mincing destroys the muscle structure that gives whole cuts their temperature gradient, multiplies the surface area many times over, and (in commercially minced meat) distributes surface bacteria through the whole mass. That is why ground lamb carries a higher contamination risk than whole cuts and must be cooked completely — no pink centre. It is also why the aromatics sautéed with the mince (onion, garlic, and each tradition's spice canon) are as important to the finished dish as the meat itself, and why fat content governs the result: lean mince dries in minutes, while 15–25 % fat keeps it moist and self-basting.

**Temperature targets**: USDA safe internal for ground meats is **71 °C / 160 °F** — the value registered in this file's frontmatter. American Lamb Board recipes for this cut restate it explicitly ("The USDA recommends that ground lamb be cooked to an internal temperature of 160 degrees F"), and Persian Mama states the same figure for grilled ground meat: "The inside temperature of grilled ground beef should be 160 F." No fetched source treats ground lamb as a pink-cooking meat; `well_done` (71 °C target) is the only doneness target supported by evidence.

Livsmedelsverket recommends 70 °C core temperature for köttfärs ([köttfärs](https://www.livsmedelsverket.se/matvanor-halsa--miljo/matsvinn/svinnkoll/kottfars)); USDA's 71 °C is the American figure recorded above.

**How the mince behaves at different temperatures**: below roughly 60 °C the proteins are still loose and the mince holds water and raw fat, which is why a meatball or kofta cooked to that point stays soft but is not safe for ground meat; through the low seventies the myosin has set, the ball firms and slices cleanly, and the rendered fat has run out into the pan or sauce; beyond about 80 °C the remaining water is driven off, the fat that is left fries rather than moistens, and the mince turns dry, crumbly and — in shaped portions — liable to split. All four fetched cooking traditions work inside that window and use a moist environment (cover, sauce, or a thin skewered layer) to hold the mince in the lower part of it for as long as possible, because the safety endpoint and the sensory endpoint are almost the same temperature for this cut.

## Styckesprofil

Lammfärs mals oftast på bog och hals och har därför högre fetthalt än nötfärs, vilket ger saftiga biffar men också mer fett i pannan. I Sverige används den till köfte, kibbeh, moussaka och lammburgare, och malet lamm är vanligt i merguez och i grytor från Mellanöstern och Nordafrika. Färs är den enda lammdetaljen där hela köttet måste värmas igenom — ytan räcker inte — och Livsmedelsverket rekommenderar 70 °C innertemperatur för köttfärs. Mät i mitten av biffen eller i färsklumpen och räkna med att temperaturen stiger en aning efter att pannan lämnats.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Pan Fry | `ground_lamb-pan_fry.md` | ✅ Collection gate met — 4 sources, Groups A/B/C/D, 0 numeric (2026-12-05) |
| Grill | `ground_lamb-grill.md` | ✅ Collection gate met — 4 sources (TR, IR, IN, US), 2 numeric at 71 °C (2026-12-05) |
| Oven Bake | `ground_lamb-oven_bake.md` | ✅ Collection gate met — 4 sources (UK, LB, GR, US), 1 numeric at 71 °C (2026-12-05) |
| Braise | `ground_lamb-braise.md` | ✅ Collection gate met — 4 sources (MA, IR, GR, IN), 0 numeric — **new method 2026-12-05** |
| Simmer | `ground_lamb-simmer.md` | ✅ Collection gate met — 4 sources, Groups A/B/C/D, 0 numeric (rebuilt 2026-12-05) |

## Names for this cut in other languages — reference index

| Group | Language / region | Name | What the source says it is | Status |
|-------|-------------------|------|----------------------------|--------|
| A | Hindi / Urdu (India) | keema, qeema (कीमा) | Swasthi's Recipes: "Keema also spelled as 'Qeema' … refers to minced meat"; "In India, largely keema comes from goat, sheep, lamb & chicken" | this cut |
| C | Turkish (Turkey) | kıyma; kuzu kıyması | Nefis Yemek Tarifleri uses "kıyma" as the ingredient of kıymalı dishes and lists "kuzu kıyması" (lamb mince) as the choice for köfte and köfteli dishes; "dana kıyma" in the same corpus is beef mince | this cut, animal named in the compound |
| C | Arabic (Morocco) | kefta (كفتة) | Taste of Maroc: "Moroccan Meatballs ~ Kefta Tagine … made with spiced ground beef or lamb"; kefta is the seasoned mince, shaped into small balls | generic, ball-oriented |
| C | Persian (Iran) | kufteh / koofteh (کوفته) | The Storied Recipe: "Koofteh Tabrizi (aka Lamb Kofta) are flavorful Persian Meatballs made from lamb, spices, lentils and rice" | generic, ball-oriented |
| B | English (USA) | ground lamb | American Lamb Board: "2 pounds ground American lamb"; "The USDA recommends that ground lamb be cooked to an internal temperature of 160 degrees F" | this cut |
| D | Russian (Russia) | фарш (farsh) | iamcook.ru: "Прокрутите подготовленное мясо в мясорубке … фарш" — meat passed through a grinder becomes farsh; the recipe names баранина (lamb) as the meat | this cut |
| D | Swedish (Sweden) | lammfärs | Köket.se, Maria Zihammou's *Kefta*: ingredient line "500 g lammfärs (eller nötfärs)" — lamb mince, or beef mince as the alternative | this cut |

**Evidence and caveats.** The Turkish row rests on two pages of the same Turkish recipe corpus: Nefis Yemek Tarifleri's *kıymalı patates* ("400 gr orta yağlı kıyma" — medium-fat mince with no animal named) and its *kuzu kıymalı* collection page, which describes "kuzu kıyması" as lightly fatty lamb mince suited to köfte. That is why the plain word is recorded as animal-neutral and only the compound as lamb. The Moroccan and Persian terms name a *dish form* (seasoned mince shaped into balls) rather than a cutting line, so they are recorded as generic/ball-oriented rather than as this cut. The Swedish row comes from the Köket.se recipe's ingredient list as indexed; the page itself was not fetched in this pass, so the term is recorded but its definition rests on that single ingredient line. Danish *hakket lammekød* is the label used in this file's frontmatter and has not been re-verified in this pass; no Danish source was fetched.

## Improvement potential

1919

### Improvement priorities

1. **Numeric gap across the leaves.** The whole cut has three numeric data points, all at 71 °C / 160 °F (Persian Mama, two American Lamb Board recipes). Pan fry, oven bake and braise cannot open their consensus tables until three numeric sources each exist. Highest-value targets: a US/AU/UK food-media pan-fry recipe that states 160 °F, a Scandinavian source stating Livsmedelsverket's 70 °C for köttfärs, and a numeric braise (a Greek or Turkish source that probes the meatballs).
2. **Simmer leaf now holds four traditions** (Indian keema matar, Swedish *rigatoni med lammfärs* from Köket.se, the American Lamb Board's lamb bolognese, and a Moroccan kefta tagine), rebuilt 2026-12-05. It has no numeric source, so its consensus table stays closed; a simmer recipe that states both a pull and a rested temperature is what it still needs.
3. **Unresolved methods** — settle by search, not assumption: `saute` (likely a duplicate of pan_fry in the enum), `air_fryer` (credible named-source recipes for lamb mince exist?), `sous_vide` (ground meat in a bag: does any credible source publish it?), and dumpling-bound mince (`steam`/`boil`: Turkish manti, Georgian khinkali, Afghan mantu). Register and write a leaf for any that has a real recipe.
4. **Group D braise and Group A/D oven bake** are the two tradition gaps left in the new leaves.
5. **Group C pan fry** is covered by one Turkish source that is published for "beef or lamb"; a lamb-specific Turkish *kıymalı* page would strengthen the row.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
