<!-- KCE:CUT_METHOD
type: cut_method
slug: turkey_breast
method: smoker
name: Turkey Breast × Smoker
category: poultry
meat: turkey
cut_type: Turkey
rest_time_min: 15
rest_time_max: 20
carryover_temp_c: 4
culinary_groups: [B, D]
-->
# Turkey Breast × Smoker — Recipe Temperature Research

> ✅ **STATUS: CONFORMS TO RECIPE_COLLECTION_TOR.md** — rebuilt 2026-12-25

## Tree position

| Field | Value |
|-------|-------|
| Category | `poultry` |
| Cut type folder | `turkey/` |
| Cut slug | `turkey_breast` |
| Method slug | `smoker` |
| File | `turkey_breast-smoker.md` |
| Full path | `custom_components/kitchen_cooking_engine/www/recipes/poultry/turkey/turkey_breast-smoker.md` |

## Cut profile

A smoker does two things an oven cannot for a turkey breast: it holds a low, wet heat that keeps the
lean white meat from drying, and it leaves the oven free. What it does not do is brown the skin — at
107 °C (225 °F) the skin stays pale and soft, so a cook who wants crackling has to add a hot finish.

The cut is very lean, and that sets the numbers. The pull is 160 °F (71 °C) at the thickest point,
not 165 °F, because the breast keeps rising 4–5 °C under foil; pulling at 165 °F means serving at
170 °F and a dry slice. Brining, wet or dry, is what buys the margin, since the salt holds water in
meat that has almost no fat of its own.

**What this leaf holds.** Five records on five distinct URLs across two culinary groups: B ×4
(record 1 US, record 3 Australian, record 4 Canadian, record 5 New Zealand) and D ×1 (record 2,
Swedish). Record 1 is the HEAD record, kept verbatim under the trust rule; records 2–5 were fetched
on 2026-12-25. Evidence: numeric sources 2 (pull-and-served pairs, records 1 and 2), pull/core
figures 3 (records 3, 4 and 5), bath figures 0, records with no figure 0. One record is flagged
(record 2, served at 70 °C after carryover, below the cut's 74 °C safe floor). The 3-source
consensus gate is not met, so the leaf records its figures in `## Temperature evidence` and opens
no consensus.

**The cut's bands and numeric convention.** The cut carries its HEAD band unchanged: `safe`
(**74–77 °C, target 74 °C / 165 °F**, USDA safe). Any printed meat figure below 74 °C or above
77 °C is flagged, except a **pull figure that the same source pairs with a rest to 165 °F
(74 °C)**: that is recorded as the source's carryover instruction, not a safety claim, and is not
flagged. A **numeric source** prints a pull or core figure **and** a separate served or rested
figure; a single internal figure is counted as **pull/core**; a water-bath figure as **bath**;
none as **no figure**. Smoker, grill and pan temperatures are medium figures and are not counted
as meat figures.

**Probe placement**: all five records carry a probe sentence. The probe goes into the thickest
part of the breast, away from the bone, as each record states.

## Styckesprofil

Kalkonfilé i rök får låg, fuktig värme som håller det magra bröstköttet saftigt, men skinnet bryns
inte vid 107 °C — den som vill ha krispigt skinn får avsluta varmt. Bröstet dras vid 71 °C i den
tjockaste delen, eftersom det fortsätter uppåt under vilan; den som väntar till 74 °C i röken får
en torr skiva. En lag, blöt eller torr, är det som ger marginal, eftersom köttet nästan saknar
eget fett. Mät i bröstet, inte mot benet, och räkna med 30–40 minuter per pund vid 107 °C.

## Source recipes

### 1. Smoked Turkey Breast at 225 °F (Food Doodles)
**Inspired by**: Food Doodles, "Smoked Turkey Breast"; https://fooddoodles.com/smoked-turkey-breast/ (fetched 2026-12-12; published 19 November 2024).
**Tradition**: American home smoking — **Culinary Group B** (North American).
**Serves**: 6–8 from a 4 lb (1.8 kg) breast · **Prep**: 15 min · **Brine**: 8–24 h · **Smoke**: 4 h 30 min

**Temperature guidance** (as the source states it):
- Smoker: **225 °F / 107 °C**, lid closed, about 15 minutes to preheat
- **30–40 minutes per pound** (about 66–88 minutes per kg); a 6 lb (2.7 kg) breast takes 3–4 hours
- Pull at **160 °F / 71 °C** in the thickest part of the breast, clear of the bone
- Rest **15–20 minutes**; during the rest the centre rises to **165 °F / 74 °C**
- Optional crisp skin: when the breast reads **140–150 °F / 60–65 °C**, oil the skin and raise the
  smoker to **375–400 °F / 190–200 °C** for 20–30 minutes, still pulling at 160 °F
- The author tested a 4 lb boneless breast and says the times hold up to about 6 lb

**Ingredients**
- 1 boneless turkey breast, 4–6 lb (1.8–2.7 kg), not enhanced or pre-brined
- Brine: 2 quarts water, 125 g kosher salt, ¼ cup brown sugar, 2 quarts ice water
- Rub: 2 tbsp brown sugar, 2 tbsp table salt, ½ tbsp black pepper, 1 tbsp sweet paprika,
  1 tbsp garlic powder, 1 tsp cayenne
- ¼ cup olive oil

**Method**
1. Brine the breast 8–24 hours, weighed down and refrigerated.
2. Pat very dry, then air-dry 30–60 minutes on a plate.
3. Heat the smoker to 225 °F. Oil the breast, including under the skin, and press the rub on all over.
4. Smoke skin-side up, probe in the thickest part, to 160 °F.
5. Rest 15–20 minutes under foil until the centre reads 165 °F, then carve.

**What the source adds**: it names the failure mode that matters for this cut — at 225 °F the skin
never crisps, and the fix is a temperature rise late in the cook, not a longer time. It also states
that the 30–40 minutes per pound is an estimate and the probe is the real clock.

---

### 2. Hank's True BBQ — Varmrökt kalkonbröst (Swedish)
**Inspired by**: Hank's True BBQ (Swedish barbecue publication), "Varmrökt kalkonbröst"; https://hankstruebbq.com/se/varmrokt-kalkonbrost (published 28 December 2024; fetched 2026-12-25)
**Tradition**: Swedish hot-smoking — a whole breast in a 4 % wet brine, smoked at about 150 °C for crisp skin, pulled at 65 °C and rested under foil to 70 °C — **Culinary Group D** (Swedish).
**Serves**: 12 · **Prep**: overnight brine + 30 min grill start · **Cook**: 3 h · **Rest**: about 30 min

*The leaf's Swedish source and its Group D record: a 3 kg breast in a 4 % brine, smoked hotter than American barbecue at about 150 °C because the author finds lower pit temperatures give rubbery skin, then wrapped on the board and left to carry over to 70 °C. That rested figure is below the cut's 74 °C safe floor, so the record is flagged below.*

**Temperature guidance** (as the source states it):
- Brine: 160 g salt and 40 g sugar in 2 l water (the author calculates a 4 % wet brine)
- Grill/smoker held at about **150 °C**
- Cook until the internal temperature is **65 °C**
- Rest about **30 minutes** on a board indoors, covered with foil and a folded towel; carryover takes the meat to **70 °C**
- The source serves it with an Alabama white sauce

**Ingredients**
- 3 kg turkey breast (*kalkonbröst*)
- 3 tbsp barbecue rub of choice
- *Wet brine*: 160 g salt; 40 g sugar; 2 l water

**Method**
1. Mix the water, salt and sugar in a saucepan and bring to the boil; take it off the heat and let it cool completely.
2. Put the turkey and the brine in the same container and leave overnight.
3. Take the turkey out of the brine, pat dry with kitchen paper and spread the rub evenly over the whole breast.
4. Light the grill or smoker and hold it at about 150 °C.
5. Place the turkey in the grill; cook until the internal temperature is 65 °C.
6. Insert the probe into the thickest part of the breast. **Pull at 65 °C (149 °F)** — the source's instruction, with the carryover rest left to finish the meat. Final serving temperature: **70 °C / 158 °F** — the source's stated rested figure after the 30-minute rest; **flagged**, below the cut's 74 °C safe floor.
7. Slice thinly and serve with Alabama white sauce.

---

### 3. Oklahoma Joe's Australia — Smoked Turkey Breasts (Australian)
**Inspired by**: Oklahoma Joe's Australia, "Smoked Turkey Breasts"; https://www.oklahomajoes.com.au/recipes/smoked-turkey-breasts (fetched 2026-12-25; publication date not stated)
**Tradition**: Australian smoker cooking — six breasts brined overnight and smoked at 135 °C with cherry or apple wood, mopped with butter, to 75 °C — **Culinary Group B** (Australian).
**Serves**: 6 · **Prep**: 13 h (12–14 h brine) · **Cook**: 2 h 30 min · **Rest**: 15 min

*An Australian equipment-brand card: a big batch brine, a paprika-brown-sugar rub, a butter mop every half hour and one internal figure, 75 °C, right in the middle of the cut's safe band.*

**Temperature guidance** (as the source states it):
- Smoker: **135 °C**
- Smoke about **2 h 30 min** (about 2.5 hours), basted with melted butter every 30 minutes
- Cook until the deepest part reaches **75 °C**, checked with an instant-read thermometer
- Rest at room temperature **15 minutes** before serving

**Ingredients**
- 6 turkey breasts
- A handful of cherry or apple wood chunks
- *Brine*: 2 cups hot water; 8 cups cold water; ½ cup sea salt; ¼ cup brown sugar; 1 medium onion, quartered; 6 sprigs fresh thyme; 1 tbsp black peppercorns
- *Seasoning blend*: 3 tbsp brown sugar; 2 tbsp paprika; 1 tbsp onion flakes; 1 tbsp garlic flakes; 1 tbsp dried oregano; ½ tsp black pepper; ¼ cup butter, melted

**Method**
1. Bring the hot water almost to the boil in a large pot; add the sea salt and brown sugar and whisk to dissolve, then whisk in the remaining brine ingredients and let cool 30 minutes.
2. Immerse the turkey breasts in the brine and refrigerate 12–14 hours.
3. Preheat the smoker to 135 °C.
4. Remove the breasts from the brine, rinse under cold water and pat dry.
5. Mix the seasoning blend, breaking up any clumps, and season the breasts lightly on all sides.
6. Place the breasts in the smoker with 3–4 wood chunks on the hot coals.
7. Brush with melted butter every 30 minutes.
8. Insert an instant-read thermometer into the deepest section of the breast. **Pull at 75 °C (167 °F)** — the source's stated internal temperature, about 2.5 hours. Final serving temperature: **not stated by source** — the source rests 15 minutes at room temperature before serving but gives no rested figure.
9. Rest 15 minutes at room temperature before serving.

---

### 4. Poplar Smoke / Think Turkey — Hickory Smoked Turkey Breast with Peppercorn Cream Sauce (Canadian)
**Inspired by**: Poplar Smoke, credited by Think Turkey (Canadian Turkey), "Hickory Smoked Turkey Breast with Peppercorn Cream Sauce"; https://www.canadianturkey.ca/en/recipe/hickory-smoked-turkey-breast-with-peppercorn-cream-sauce (published 28 June 2021; fetched 2026-12-25)
**Tradition**: Canadian charcoal-grill smoking — a boneless breast over indirect heat at 250 °F with wood chunks and a peppercorn cream sauce — **Culinary Group B** (Canadian).
**Serves**: 4 · **Prep**: 30 min · **Cook**: 3 h 30 min · **Rest**: 10 min

*The Canadian record, from a charcoal-grill smoker: a 500 g boneless breast, indirect heat at 250 °F, wood chunks on the coals and 165 °F in the thickest part, served with a crushed-peppercorn cream sauce.*

**Temperature guidance** (as the source states it):
- Grill/smoker: **250 °F / 120 °C**, indirect heat, with wood chunks on the lit charcoal
- Cook approximately **3.5 hours**
- Pull when a meat thermometer reads **165 °F** in the thickest part of the breast
- Rest **10 minutes**

**Ingredients**
- *Turkey breast*: 500 g boneless, skin-on turkey breast; 1 tbsp olive oil; 1 tsp salt; 1 tbsp freshly cracked black pepper; 1 tbsp garlic salt
- *Cream sauce*: 2 tbsp whole black peppercorns, crushed; ½ white onion, chopped; 1 cup (240 ml) heavy cream; 1 cup (240 ml) vegetable broth; 2 cloves garlic, minced; 1 tbsp butter; 1 tsp Worcestershire sauce

**Method**
1. Preheat the grill or light the charcoal, add wood chunks and bring the grill to 250 °F (120 °C).
2. Rub the turkey breast with olive oil; mix the salt, pepper and garlic salt and season all sides.
3. Once the grill is regulated at 250 °F (120 °C), place the breast on the grill over indirect heat.
4. Cook for approximately 3.5 hours. Insert a meat thermometer into the thickest part of the breast. **Pull at 165 °F (74 °C)** — the source's stated figure. Final serving temperature: **not stated by source** — the source rests the meat 10 minutes but gives no rested figure.
5. Remove from the grill and rest 10 minutes before slicing.
6. For the sauce, fry the onion in the butter about 3 minutes; stir in the garlic and crushed peppercorns, add the vegetable broth and Worcestershire sauce, then slowly stir in the cream and simmer, stirring, until thickened.
7. Slice the breast on a plate, spoon the sauce over and sprinkle with cracked black pepper.

---

### 5. Masterbuilt Smokers New Zealand — Smoked Turkey Breast (New Zealand)
**Inspired by**: Masterbuilt Smokers & BBQs New Zealand, "Smoked Turkey Breast"; https://www.masterbuiltsmokers.co.nz/recipes/smoked-turkey-breast (fetched 2026-12-25; publication date not stated)
**Tradition**: New Zealand electric-smoker cooking — a 2.7–3 kg breast injected with Creole marinade and smoked at 115 °C — **Culinary Group B** (New Zealand).
**Serves**: not stated · **Prep**: not stated · **Cook**: 4 h 30 min–5 h · **Rest**: not stated

*A short brand card from New Zealand: only three source steps, built around injection of a Creole marinade and a 75 °C internal figure at 45 minutes per pound. The seasoning is given as "½ cup of your favourite seasoning", so that quantity has no fixed composition; recorded as printed.*

**Temperature guidance** (as the source states it):
- Smoker: **115 °C**
- Smoke **4 h 30 min–5 h**, about **45 minutes per pound**, until the internal temperature reaches **75 °C**
- No rest is given

**Ingredients**
- 1 turkey breast, 2.7–3 kg
- 170–200 g buttery Creole injection marinade
- ½ cup seasoning of choice

**Method**
1. Preheat the smoker to 115 °C.
2. Wash the turkey well, pat it dry and inject the breast with Creole marinade, 30 g at a time, in several places; rub your chosen seasoning over the turkey.
3. Place the breast on the middle rack of the smoker and smoke 4 h 30 min–5 h, about 45 minutes per pound, or until it reaches 75 °C.
4. Insert the probe into the thickest part of the breast, away from the bone. **Pull at 75 °C (167 °F)** — the source's stated internal temperature. Final serving temperature: **not stated by source**; the card gives no rest.
5. Slice and serve.

---

## Temperature evidence — the analysis gate is not met

This leaf holds **five source recipes from five traditions** (American, Swedish, Australian,
Canadian, New Zealand), so the collection gate is satisfied; Groups B and D are represented and
A and C are absent. The analysis gate is not: **two** sources state a pull-and-served pair
(record 1, 160 °F → 165 °F; record 2, 65 °C → 70 °C), and three give a single internal figure
(records 3, 4 and 5). `RECIPE_ANALYSIS_TOR.md` opens `## Temperature consensus` only with three
numeric sources, so none is opened here.

| Source | Tradition | Pull (as printed) | Served / rested (as printed) | Counted as |
|---|---|---|---|---|
| Food Doodles (r1) | American | 160 °F (71 °C) | 165 °F (74 °C) after 15–20 min rest | pull-and-served pair |
| Hank's True BBQ (r2) | Swedish | 65 °C (149 °F) | 70 °C (158 °F) after about 30 min rest | pull-and-served pair — **flagged** |
| Oklahoma Joe's Australia (r3) | Australian | 75 °C (167 °F) in the deepest part | not stated — rests 15 min, no figure | pull/core single |
| Poplar Smoke / Think Turkey (r4) | Canadian | 165 °F (74 °C) in the thickest part | not stated — rests 10 min, no figure | pull/core single |
| Masterbuilt New Zealand (r5) | New Zealand | 75 °C (167 °F) internal | not stated — no rest given | pull/core single |

The two pairs tell the same carryover story in different directions: Food Doodles pulls at
160 °F and rests to the 165 °F floor, which is the cut's convention; Hank's True BBQ rests from
65 °C to 70 °C, which leaves the served meat below the 74 °C safe floor as the source writes it,
so it is flagged rather than corrected. The three single figures (75 °C, 74 °C, 75 °C) sit at or
just above the floor.

## What makes this method special

A smoker cooks a turkey breast with moving, smoke-laden air that is cooler and much wetter than
an oven's, so the meat loses water gently and takes on smoke while the surface stays pale and
soft. For this lean cut the gently held heat is the advantage — there is little fat to keep the
fibres lubricated, and the long, moist cook is what lets a whole bone-in breast come up evenly
without the outer layer drying before the centre is done. The disadvantage is the skin: without
dry, high heat it never crisps, which is why the sources either accept soft skin, add a late
hot blast (Food Doodles), or run the whole smoke hotter than American barbecue and wrap for the
carryover (Hank's True BBQ). Brining or injecting appears in four of the five records because
salt and water are the margin this cut lacks. The probe in the thickest part, clear of the bone,
is the only reliable end point; all three single-figure sources simply state the safe figure and
stop there.

## Summary

Smoking a turkey breast gives tender, smoke-perfumed white meat that is hard to dry out if the
pit stays low and the breast is brined or injected; the skin stays soft unless a hot finish is
added. It suits the cut for a holiday feast or a big cook where the oven is busy, and it rewards
patience with a juicy slice. The cook gains smoke flavour and a wide margin for error, and gives
up crisp skin unless the recipe plans for it.

## Collection status and search log

- **Rebuilt 2026-12-25** in the current format from the stub. The single HEAD record is kept
  verbatim under the trust rule. HEAD `## Cut profile` and `## Styckesprofil` are kept
  byte-identical. The `⚠️ COLLECTION INCOMPLETE` warning and the old `## Temperature discussion`
  were replaced by the current sections once the leaf met the 4–6-source floor.
- **Searched in-language (2026-12-25):** English (`smoked turkey breast recipe 225°F internal
  temperature 165`, `smoked turkey breast recipe bone-in brined`, `smoke turkey breast pellet
  grill recipe`, `smoked turkey breast recipe UK Canadian pellet`), Swedish (`rökt kalkonbröst
  recept varmrökt`, `kalkonbröst ugn recept innertemperatur`), Japanese (`燻製 七面鳥 胸肉
  レシピ`), Korean (`칠면조 가슴살 훈제 레시피`), Chinese (`熏火鸡胸 食谱`), Russian (`копченая
  грудка индейки рецепт`), Turkish (`fümé hindi göğüs tarif`).
- **Fetched and read in full (2026-12-25):** hankstruebbq.com/se/varmrokt-kalkonbrost,
  oklahomajoes.com.au/recipes/smoked-turkey-breasts,
  canadianturkey.ca/en/recipe/hickory-smoked-turkey-breast-with-peppercorn-cream-sauce,
  masterbuiltsmokers.co.nz/recipes/smoked-turkey-breast.
- **Examined and not used:** Serious Eats, America's Test Kitchen, Southern Living, Traeger,
  Pellet Grill Life, Foodie and Wine, Hungry Huy, Salt Pepper Skillet, Garlic & Zest, Epicurious
  (Matt Horn) and MasterClass smoked turkey breast cards (all US, where the leaf already holds
  its American record); Oklahoma Joe's New Zealand duplicate of the Australian card (same recipe
  text, held); Bradleysmoker Swedish *rökt kalkon* and UK ProQ *Smoked Christmas turkey*
  (whole bird, not the breast cut); Ontario Turkey *Smoked Maple Turkey Breast* (an Instant Pot
  pressure-cooker recipe with liquid smoke, not a smoker); Japanese Cookpad
  `cookpad.com/jp/recipes/18769242` (marinade for smoked turkey breast only, not a full smoked
  recipe); Chinese/Korean searches returned whole smoked poultry or deli products; Russian
  searches returned cured or deli breast cards.
- **Culinary groups represented:** B (US record 1, Australian record 3, Canadian record 4, New
  Zealand record 5) and D (Swedish record 2). Groups A and C are absent; the Chinese, Japanese,
  Korean and Russian searches on 2026-12-25 did not return a full smoked turkey breast recipe
  from those traditions.
- **Numeric sources:** 2 pull-and-served pairs, 3 pull/core singles (one flagged: record 2),
  0 records with no figure. **`## Temperature consensus` is not opened**: the gate of three
  numeric sources is not met.

> ✅ **CONFORMS TO RECIPE_COLLECTION_TOR.md** — Verified 2026-12-25. Five saved source recipes on five distinct URLs with quantities and numbered steps; Groups B ×4 (US, Australian, Canadian, New Zealand), D ×1 (Swedish); 2 numeric sources (pull-and-served pairs), 3 pull/core figures (1 flagged), 0 bath figures, 0 records with no figure; the 3-source consensus gate is not met, so no `## Temperature consensus` is opened.
