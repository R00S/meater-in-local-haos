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
- boil
- braise
- grill
- oven_bake
- pan_fry
- pressure_cooker
- simmer
- steam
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
improvement_potential: 191
cooking_methods_researched: 0 # Surveyed 2026-12-06: boil (khinkali, mantı, ashak, jiaozi) and pressure_cooker (four keema recipes) are now registered with a leaf each. Still unresolved and therefore not registered: steam (the steamed dumplings found — Afghan mantu, Nepali momo — have not been collected into a leaf yet), air_fryer (no credible named-source recipe for lamb mince fetched), sous_vide (ground meat in a bag: no source publishes it) and saute (likely a duplicate of pan_fry in the enum).
quality_assessed: 2026-12-06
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

**How the mince behaves at different temperatures**: below roughly 60 °C the proteins are still loose and the mince holds water and raw fat, which is why a meatball or kofta cooked to that point stays soft but is not safe for ground meat; through the low seventies the myosin has set, the ball firms and slices cleanly, and the rendered fat has run out into the pan or sauce; beyond about 80 °C the remaining water is driven off, the fat that is left fries rather than moistens, and the mince turns dry, crumbly and — in shaped portions — liable to split. Every tradition fetched for this cut works inside that window and uses a moist environment (cover, sauce, a wrapper of dough, or a thin skewered layer) to hold the mince in the lower part of it for as long as possible, because the safety endpoint and the sensory endpoint are almost the same temperature for this cut.

## Styckesprofil

Lammfärs mals oftast på bog och hals och har därför högre fetthalt än nötfärs, vilket ger saftiga biffar men också mer fett i pannan. I Sverige används den till köfte, kibbeh, moussaka och lammburgare, och malet lamm är vanligt i merguez och i grytor från Mellanöstern och Nordafrika. Färs är den enda lammdetaljen där hela köttet måste värmas igenom — ytan räcker inte — och Livsmedelsverket rekommenderar 70 °C innertemperatur för köttfärs. Mät i mitten av biffen eller i färsklumpen och räkna med att temperaturen stiger en aning efter att pannan lämnats.

## Prominent recipes

### Adana kebab (Turkish, Faith Gorsky / An Edible Mosaic)
**Source**: anediblemosaic.com; https://www.anediblemosaic.com/adana-kebab-recipe/ (fetched 2026-12-05) · **Serves** 8
900 g ground lamb worked with grated onion, garlic, sumac, cumin and crushed red pepper, moulded onto
flat skewers and grilled over charcoal for 15–18 minutes total — the Turkish reading of the cut, in
which the mince is kneaded to a paste before it goes on the fire.

### Keema curry (Indian, Swasthi Shreekanth / Swasthi's Recipes)
**Source**: indianhealthyrecipes.com; https://www.indianhealthyrecipes.com/keema-recipe-mutton-keema-curry (fetched 2026-12-05) · **Serves** 3
300 g minced lamb cooked 25 minutes with whole garam masala, onion and ginger-garlic paste — the
Group A version of the cut, where the mince is a curry rather than a shape.

### Kefta mkaouara, meatballs in tomato sauce (Moroccan, Christine Benlafquih / Taste of Maroc)
**Source**: tasteofmaroc.com; https://tasteofmaroc.com/moroccan-meatball-tagine-tomato-sauce/ (fetched 2026-12-05) · **Serves** 4
450 g lamb minced with parsley, cilantro, paprika and cumin, rolled small and simmered 45 minutes in a
tomato-and-cumin sauce, with eggs cracked into it at the end — the tagine the project's Group C
sources keep returning to.

### Soutzoukakia, Greek baked meatballs (Suzy Karadsheh / The Mediterranean Dish)
**Source**: themediterraneandish.com; https://www.themediterraneandish.com/greek-baked-meatballs-soutzoukakia (fetched 2026-12-05) · **Serves** 8
680 g minced meat (the page allows beef or lamb) with cumin and cinnamon, shaped into oblongs and baked
1 h 40 min in tomato sauce — Smyrna-style, and the source's own note is that the spice set is what
distinguishes it from an Italian polpette.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Pan Fry | `ground_lamb-pan_fry.md` | ✅ Collection gate met — 4 sources, Groups A/B/C/D, 0 numeric (2026-12-05) |
| Grill | `ground_lamb-grill.md` | ✅ Collection gate met — 4 sources (TR, IR, IN, US), 2 numeric at 71 °C (2026-12-05) |
| Oven Bake | `ground_lamb-oven_bake.md` | ✅ Collection gate met — 4 sources (UK, LB, GR, US), 1 numeric at 71 °C (2026-12-05) |
| Braise | `ground_lamb-braise.md` | ✅ Collection gate met — 4 sources (MA, IR, GR, IN), 0 numeric — **new method 2026-12-05** |
| Simmer | `ground_lamb-simmer.md` | ✅ Collection gate met — 4 sources, Groups A/B/C/D, 0 numeric (rebuilt 2026-12-05) |
| Boil | `ground_lamb-boil.md` | ⚠️ Collection gate met — 4 sources, Groups A/C/D (GE, TR, AF, CN), 0 numeric — **new method 2026-12-06** |
| Pressure Cooker | `ground_lamb-pressure_cooker.md` | ⚠️ Count met, diversity row not met — 4 Indian sources, 0 numeric — **new method 2026-12-06** |
| Steam | `ground_lamb-steam.md` | ⚠️ 4 sources, three traditions plus the BBC's British-published Afghan version (A + B), 0 numeric — **new method 2026-12-11** |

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

191

### Improvement priorities

1. **Boil and pressure_cooker are now leaves** (2026-12-06) and both are partial in a recorded way: the
   boil leaf covers Groups A, C and D with no Group B (no European tradition boils minced lamb in a
   wrapper), and the pressure-cooker leaf is one tradition because the appliance is an Indian one.
2. **`steam` is now a leaf (2026-12-11) and it is a partial in a recorded way.** Four fetched sources:
   Afghan Cooks (Afghan home), BBC Food/Mursal Saiq (the same dish, British publication), One Turkmen
   Kitchen (Turkmen) and Karen Kerr (Nepali). That is three national traditions, and the two Afghan
   entries are the same dish, so the diversity row is not fully met. A Georgian, Uyghur or Turkish
   steamed minced-lamb source would close it. Turkmenistan is not named in the culinary-group table, so
   that source is counted as a tradition and not as a group.
3. **Numeric gap across the leaves.** The whole cut now holds four numeric data points, all at
   71 °C / 160 °F (Persian Mama, two American Lamb Board recipes, and Girl Carnivore's skillet lamb,
   added 2026-12-06). That gives pan fry its first number but still only one; oven bake, braise,
   simmer, boil and pressure cooker cannot open a consensus table until three numeric sources each
   exist. Highest-value targets: a Scandinavian source stating Livsmedelsverket's 70 °C for köttfärs,
   and a numeric braise or simmer (a Greek or Turkish source that probes the meatballs).
4. **Simmer leaf holds four traditions** (Indian keema matar, Swedish *rigatoni med lammfärs* from
   Köket.se, the American Lamb Board's lamb bolognese and a Moroccan kefta tagine) and no numeric
   source, so its consensus table stays closed.
5. **Unresolved methods** — settle by search, not assumption: `saute` (likely a duplicate of pan_fry
   in the enum), `air_fryer` (no credible named-source recipe for lamb mince has been fetched) and
   `sous_vide` (ground meat in a bag: no source read publishes it).
6. **Group gaps in the new leaves:** boil has no Group B source (no European tradition boils minced
   lamb in a wrapper) and the pressure-cooker leaf is Group A only. Group D braise and Group A/D
   oven bake are still missing from the older leaves.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
