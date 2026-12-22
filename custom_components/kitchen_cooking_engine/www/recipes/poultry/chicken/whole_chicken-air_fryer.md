<!-- KCE:CUT_METHOD
type: cut_method
slug: whole_chicken
method: air_fryer
name: Whole Chicken × Air Fryer
category: poultry
meat: chicken
cut_type: Whole
rest_time_min: 10
rest_time_max: 20
carryover_temp_c: 5
culinary_groups: [A, B, C, D]
-->
# Whole Chicken × Air Fryer — Recipe Temperature Research

> ✅ **STATUS: CONFORMS TO RECIPE_COLLECTION_TOR.md** — revalidated 2026-12-22

## Cut profile

An air fryer cooks a whole chicken the way a hot fan oven does, only faster and browner: the bird goes in
breast down first so the thighs, which sit closer to the heat, take the worst of it, then it is flipped breast
up to colour. The records agree on that two-stage flip and on a breast figure at or above 165 °F / 74 °C, and
they disagree on the heat by about 25 °C — from 160 °C in the Swedish low-and-slow card to 200 °C in the
Chinese first stage.

The bird has to fit. A 1.5–2 kg chicken is the practical limit for a 5–6 litre basket: the Chinese card uses
an 850 g bird, the Turkish cards use a 1.7 kg bird, and the Swedish 1.5 kg card says a 2 kg bird needs a large
basket. Above that the skin touches the element and burns before the thigh is done.

The flip is the whole technique. The breast is the part that dries, and it spends the first half of the cook
face down in the fat that renders from the thighs. The probe goes in the thickest part of the thigh, clear of
the bone — bone reads low — or in the thickest part of the breast where a card prints a breast figure.

**Boundary.** Counted here are **whole chickens on the bone cooked in an air-fryer basket** — the whole bird
(records 1–3 and 5–11) and one spatchcocked whole bird (record 4). Air-fryer recipes using only chicken
thighs, legs, wings or breast, and air-fried breaded chicken pieces, belong to the sister chicken cuts and
are not counted. Mince does not appear.

**What this leaf holds.** Eleven records on eleven distinct URLs from all four groups: Group A ×3 (record 3,
Chinese home cooking; record 4, Filipino chicken inasal; record 5, Indian tandoori), Group B ×2 (old records
1–2: American and British), Group C ×3 (records 6–8, all Turkish) and Group D ×3 (records 9–11, all Swedish).
Two HEAD records are kept as written under the trust rule; the nine new records were fetched and read on
2026-12-22.

**The cut's bands and numeric convention.** The cut carries two bands, unchanged from HEAD: `safe`
(**74–77 °C, target 74 °C / 165 °F**) for the breast and the safety floor, and `thigh_optimal` (**77–85 °C,
target 79 °C / 175 °F**) for the thigh, which the cut recommends. A figure below 74 °C is flagged below the
safety floor and a figure above 85 °C is flagged above the thigh_optimal top. A *numeric source* prints a
pull or core figure **and** a separate served or rested figure; a single internal figure is counted as
pull/core; a water-bath figure as a bath figure; a record with none as no figure. **Numeric sources: 0;
pull or core figures: 10; bath figures: 0; records with no figure: 1** (0 + 10 + 0 + 1 = 11). No record
prints a separate rested figure, so the 3-source gate of `RECIPE_ANALYSIS_TOR.md` is not met and the leaf
keeps `## Temperature evidence — the consensus gate is not met`. One record is flagged: record 11 prints
70 °C and 72 °C at the thigh, 4 °C and 2 °C below the 74 °C floor. Records 9 and 10 print 82 °C at the
thigh bone — inside the `thigh_optimal` band and 3 °C above its 79 °C target, not flagged.

**Overlaps.** No new URL in this leaf is counted in any other leaf or cut in `www/recipes/` (tree-wide grep,
2026-12-22), and there is no duplicate URL inside this leaf. One declared pre-existing cross-cut overlap is
carried from HEAD under the trust rule: record 2's URL `https://airfriers.org/guides/air-fryer-chicken` is
also counted in `chicken_leg-air_fryer.md` and `chicken_breast_bone_in-air_fryer.md` (the whole-bird table on
that guide page was used by all three leaves before this pass; kept and declared).

**Probe placement**: insert the probe into the thickest part of the thigh, away from the bone, and read the
thigh; where a source prints a breast figure (records 1, 4, 5), read the thickest part of the breast, clear
of the bone. Pull at 74 °C (165 °F) as the floor and at 79 °C (175 °F) for the thigh; rest 10–20 minutes.

## Styckesprofil

En air fryer tillagar en hel kyckling ungefär som en varm varmluftsugn, bara snabbare och med mer färg: fågeln
läggs in med bröstsidan ned först, så att låren som sitter närmast värmen får mest, och vänds sedan upp för att
få färg. Underlagen är överens om de två stegen och om målet i bröstet, och skiljer sig om värmen med ungefär
åtta grader. Fågeln måste få plats: 1,5–2 kg är gränsen i en korg på 5–6 liter. Bröstet är den del som torkar,
och det ligger första halvan av tiden nedåt i det fett som smälter ur låren. Mät i låret, det är den
långsammaste delen, och undvik benet som läser för lågt.

## Source recipes

### 1. Air Fryer Whole Chicken (The Kitchn)
**Inspired by**: The Kitchn, "Air Fryer Whole Chicken"; https://www.thekitchn.com/air-fryer-whole-chicken-recipe-23790762 (fetched 2026-12-12; published 30 July 2026).
**Tradition**: American home cooking — **Culinary Group B** (American).
**Serves**: 4 · **Prep**: 5 min · **Cook**: 55–70 min

**Temperature guidance** (as the source states it):
- "Set the air fryer to 375ºF for 55 minutes (do not preheat the air fryer)"
- Breast down for the first 25–30 minutes, then flipped breast up for 25–40 minutes more
- "the internal temperature in the thickest part of the breast meat not touching bone registers at least
  165ºF"
- Rest 10–15 minutes before carving

**Ingredients**
- 1 whole chicken, 3½–4 lb (1.6–1.8 kg); olive oil; salt and pepper

**Method**
1. Oil the basket, chicken in breast down, 375 °F without preheating.
2. After 25–30 minutes flip it breast up with two sets of tongs.
3. Continue to 165 °F in the breast, 25–40 minutes more. Rest 10–15 minutes.

**What the source adds**: it is the only record written for a stated basket size, and the only one that says not to preheat.

---

### 2. Air Fryer Chicken: Times and Temperatures (AirFriers.org)
**Inspired by**: AirFriers.org, "Air Fryer Chicken: Times and Temperatures"; https://airfriers.org/guides/air-fryer-chicken (fetched 2026-12-12; published 8 June 2026).
**Tradition**: British air-fryer guide — **Culinary Group B** (British).
**Serves**: 4 · **Prep**: 5 min · **Cook**: 60–75 min

**Temperature guidance** (as the source states it):
- "Whole chicken (1.5–2 kg / 3–4 lb): 180°C / 360°F, 60–75 min, target 75°C / 165°F"
- The same table gives bone-in thighs 190 °C / 375 °F for 22–25 minutes and drumsticks 193 °C / 380 °F for
  20–25 minutes, all to 75 °C

**Ingredients**
- Whole chicken 1.5–2 kg; oil; seasoning

**Method**
1. Dry and oil the bird, season all over.
2. 180 °C for 60–75 minutes, checked at the thickest part of the breast to 75 °C.

**What the source adds**: it is the only record in degrees Celsius first, and the only one with a weight-banded time for the whole bird.

---

### 3. 空气炸锅烤全鸡 (Air Fryer Roast Whole Chicken) — Meggy跳舞的苹果, 美食天下 (Meishichina) (Chinese)
**Inspired by**: Meggy跳舞的苹果, "空气炸锅烤全鸡", 美食天下 (Meishichina); https://home.meishichina.com/recipe-210519.html (published 2015-02-13; fetched and read 2026-12-22). Named recipe author on a Chinese recipe publication. Source strength: full ingredients with quantities and numbered steps; no internal temperature printed.
**Tradition**: Chinese home cooking — an 850 g whole chicken massaged with a soy sauce, oyster sauce, cooking wine, Sichuan pepper, bay leaf, star anise, ginger and sugar marinade, refrigerated 24 hours, stuffed with potato, onion and red pepper chunks, air-fried at 200 °C for 20 minutes then flipped and finished at 180 °C for 15 minutes — **Culinary Group A** (Chinese). Cut name used by the source: 整鸡 (whole chicken).
**Serves**: not printed (850 g net chicken) · **Prep**: 24 h marinating + vegetable prep · **Cook**: 35 min · **Rest**: not stated

**Temperature guidance**:
- Air fryer: 200 °C for 20 minutes, then flip, brush with marinade (or honey) and cook at 180 °C for 15 minutes
- The author lowered the second stage by 20 °C and says to adjust the temperature to the size of the bird
- No internal temperature printed; the cue is the 35-minute total and the golden colour

**Ingredients**
- 整鸡 (whole chicken) 850 g
- 土豆 (potato) ½; 洋葱 (onion) ½; 红甜椒 (red bell pepper) ½
- 酱油 (soy sauce) 30 g; 蚝油 (oyster sauce) 30 g; 料酒 (cooking wine) 15 g
- 花椒 (Sichuan pepper) a pinch; 香叶 (bay leaf) 1; 八角 (star anise) 1; 鲜姜 (fresh ginger) a small piece
- 白糖 (sugar) 15 g; 盐 (salt) 3 g; 黑胡椒粉 (black pepper) 3 g

**Method**
1. Remove the innards and pin feathers; wash the chicken inside and out.
2. Add all the seasonings.
3. Massage the chicken so the marinade penetrates; refrigerate in a cool place for 24 hours, turning and massaging a few times.
4. Cut the potato, onion and red pepper into chunks; toss them in some of the marinade for 10 minutes and add extra salt.
5. Stuff the vegetables into the cavity and pour some marinade inside for colour and flavour.
6. Put the whole chicken in the preheated air-fryer basket at 200 °C for 20 minutes.
7. Pull the basket out, turn the chicken, brush with more marinade (honey if you like a sweet glaze), and air-fry at 180 °C for 15 minutes.
8. Remove, carve or tear by hand, and serve with the roasted vegetables.

**Probe / doneness cue**: no internal temperature and no probe step; the source judges by the 35-minute total and the colour ("烤好的整鸡"). The recipe is marinated cold for 24 hours; the source's photo text calls the meat tender.

**Boundary note**: whole 850 g bird stuffed and cooked whole in the basket; a whole chicken on the bone.
**Source strength**: named author, full quantities, twelve numbered steps, no printed internal temperature.

---

### 4. Chicken Inasal Air Fryer — Carmen Spillette, Eat With Carmen (Filipino; US-based publication)
**Inspired by**: Carmen Spillette, "Chicken Inasal Air Fryer", Eat With Carmen; https://www.eatwithcarmen.com/chicken-inasal-air-fryer/0 (published 2023-02-15, modified 2026-12-05; fetched and read 2026-12-22). Named author on a Filipino food blog published in English; the recipe card gives the full ingredients and steps. Source strength: named author, full quantities, numbered steps and a printed internal temperature.
**Tradition**: Filipino chicken inasal, air-fryer version — a spatchcocked whole chicken in a lemongrass, ginger, garlic, lime, fish sauce, soy sauce, sugar and annatto marinade, air-fried at 350 °F and basted with annatto butter — **Culinary Group A** (Filipino; the author is a Filipino food writer and the dish is Bacolod chicken inasal).
**Serves**: 2–4 · **Prep**: 10 min (+ 1–8 h or overnight marinating) · **Cook**: 35 min (card; 25–30 min in the text) · **Rest**: 10 min

**Temperature guidance**:
- Air fryer: 350 °F / 175 °C; air fry at 350 °F for 25 minutes, basting every 10 minutes
- "Once the chicken is fully cooked (internal temperature should be 165 degrees), let it rest for 10 minutes."
- The FAQ repeats: 25–30 minutes or until the internal temperature is 165 °F; "for crisper skin, broil for 2 minutes"

**Ingredients**
- 1 whole chicken
- Inasal marinade: 4 stalks lemongrass; 2 inch ginger; 5 smashed garlic cloves; 2 limes, zest and juice; 2 tbsp fish sauce; 2 tbsp low-sodium soy sauce; 2 tbsp sugar; 1 tbsp annatto powder; 2 red Thai chilis (optional); salt and pepper
- Baste: ¼ cup butter; 1 tsp annatto seeds

**Method**
1. In a large bowl with a lid, prepare the marinade: smash the lemongrass and slice it thinly; smash the garlic and julienne the ginger.
2. Zest and juice the limes; add the rest of the marinade ingredients, mix and set aside.
3. Spatchcock the chicken so it cooks faster and more evenly.
4. Put the chicken in the marinade, cover, and marinate at least 1 hour to 8 hours (overnight for the best flavour).
5. Preheat the air fryer to 350 °F; place the chicken on the tray with parchment paper or foil.
6. Air-fry at 350 °F, timer set to 25 minutes.
7. Meanwhile melt the butter with the annatto seeds in a small pot for 2–5 minutes until the butter turns red.
8. Brush the chicken with the baste every 10 minutes while it cooks.
9. When the chicken is fully cooked (internal temperature 165 °F), let it rest for 10 minutes, then serve.

**Probe / doneness cue**: internal temperature 165 °F (74 °C); rest 10 minutes. The page does not say where the probe goes. **Pull or core figure: 165 °F / 74 °C. Served or rested figure: none printed. Not numeric.**

**Boundary note**: whole chicken, spatchcocked (still the whole bird on the bone). The page also says the marinade works on chicken quarters, thighs, legs and wings; those alternative cuts are not counted here.
**Source strength**: named author, full quantities, numbered steps and a printed internal temperature.

---

### 5. Air Fryer Whole Tandoori Chicken — Archana Mundhe, Ministry of Curry (Indian)
**Inspired by**: Archana Mundhe, "Air Fryer Whole Tandoori Chicken", Ministry of Curry; https://ministryofcurry.com/air-fryer-whole-tandoori-chicken (published 2021-11-16, modified 2025-06-17; fetched and read 2026-12-22). Named author and founder of the publication. Source strength: named author, full quantities, numbered steps and a printed breast temperature.
**Tradition**: Indian tandoori whole chicken — a 4½–5 lb whole chicken rubbed inside and out and under the skin with Kashmiri chili, turmeric, garam masala, cumin, coriander, ginger paste, garlic paste, lemon juice and oil, tied with twine and air-fried at 360 °F — **Culinary Group A** (Indian; the author is Indian-American and the dish is tandoori chicken).
**Serves**: 8 · **Prep**: 10 min · **Cook**: 1 h (50 + 10 min) · **Rest**: 10 min

**Temperature guidance**:
- Air fryer: 360 °F; place breast side down and air-fry 50 minutes; flip with silicone tongs, coat the top with more marinade, and air-fry 10 more minutes
- "Make sure that the Internal temperature of the breast is 165 degree F. Allow the chicken to rest for 10 minutes before serving."
- Check at the 40-minute mark with a digital thermometer and adjust the time; tested in a Cosori 5.8 QT

**Ingredients**
- 1 whole chicken, 4½–5 lb
- Marinade: 2 tbsp Kashmiri red chili powder; ½ tsp ground turmeric; 1½ tbsp kosher salt; 1 tbsp garam masala; 1 tbsp ground cumin; 1 tbsp ground coriander; 2 tbsp ginger paste; 2 tbsp garlic paste; 3 tbsp lemon juice; 3 tbsp oil

**Method**
1. Remove the giblet bag; rinse the chicken and pat it dry outside and inside with paper towels; trim excess fat.
2. Mix all the marinade ingredients in a bowl; apply the marinade all over the chicken including the inside and under the skin; make 3 small slits on each breast.
3. Tie the legs with cooking twine.
4. Lightly brush the air-fryer basket with oil; place the chicken breast side down and air-fry at 360 °F for 50 minutes.
5. Flip the chicken with tongs, coat the top with more marinade, and air-fry 10 more minutes.
6. Check the internal temperature of the breast reads 165 °F; rest 10 minutes before serving.

**Probe / doneness cue**: internal temperature of the breast 165 °F (74 °C); rest 10 minutes. **Pull or core figure: 165 °F / 74 °C in the breast. Served or rested figure: none printed. Not numeric.**

**Boundary note**: the whole chicken is cooked whole and trussed; a commenter reports butterflying it to fit a smaller air fryer, which is still the whole bird. The garam masala and ginger/garlic pastes are separate purchase or preparation links on the page.
**Source strength**: named author, full quantities, numbered steps and a printed breast temperature.

---

### 6. Airfryer'da Bütün Tavuk — Çiğdem Esastürk, Yemek.com (Turkish)
**Inspired by**: Çiğdem Esastürk, "Airfryer'da Bütün Tavuk Tarifi, Nasıl Yapılır?", Yemek.com; https://yemek.com/tarif/airfryerda-butun-tavuk/ (published 2025-12-16; fetched and read 2026-12-22). Named author (site editor) and named publication. Source strength: named author, full quantities, numbered steps and an internal-temperature figure in the FAQ.
**Tradition**: Turkish air-fryer whole chicken — a whole chicken rubbed with salt, pul biber, black pepper, thyme and oil, air-fried breast down at 180 °C then flipped and finished, with an optional 200 °C blast for the skin — **Culinary Group C** (Turkish).
**Serves**: 4 · **Prep**: 15 min · **Cook**: 1 h · **Rest**: 10 min

**Temperature guidance**:
- Air fryer: 180 °C for 30 minutes breast down; turn and cook 20–25 minutes more; the last 5 minutes may go to 200 °C for a crisper surface
- The FAQ says the bird cooks at 180 °C for a total of 50–55 minutes
- "İç sıcaklık ölçer varsa en az 74°C olmalı" (if you have an internal thermometer it must be at least 74 °C); the juices should run clear and the meat should show no pink

**Ingredients**
- 1 adet tavuk (1 whole chicken)
- 2 tatlı kaşığı tuz (2 tsp salt); 1 tatlı kaşığı pul biber (1 tsp red pepper flakes); 1 tatlı kaşığı karabiber (1 tsp black pepper); 1 tatlı kaşığı kekik (1 tsp thyme); 1/3 su bardağı sıvı yağ (1/3 cup oil)

**Method**
1. Wash the whole chicken well and dry it completely with kitchen paper; mix the salt, pepper flakes, black pepper, thyme and oil in a bowl.
2. Rub the mixture all over the chicken.
3. Place the chicken in the air-fryer basket breast down. Set the air fryer to 180 °C and preheat for 5 minutes; cook the chicken at 180 °C for 30 minutes.
4. Turn the chicken and cook at 180 °C for another 20–25 minutes; for a crisper surface raise to 200 °C for the last 5 minutes.
5. Take the chicken out, let it rest 10 minutes, then slice and serve.

**Probe / doneness cue**: internal temperature at least 74 °C (165 °F); clear running juices and no pink meat; rest 10 minutes. The page does not say where the probe goes. **Pull or core figure: at least 74 °C / 165 °F. Served or rested figure: none printed. Not numeric.**

**Boundary note**: whole chicken; the page's other air-fryer recipes (chicken köfte and chicken pieces) are separate cards and not counted.
**Source strength**: named author, full quantities, numbered steps and an internal-temperature figure.

---

### 7. Airfryer da Bütün Tavuk Nasıl Yapılır? — Mutfak Sırları (Turkish publication)
**Inspired by**: Mutfak Sırları, "Airfryer da Bütün Tavuk Nasıl Yapılır?", mutfaksirlari.com; https://mutfaksirlari.com/airfryer-da-butun-tavuk-nasil-yapilir.html (published 2023-09-19, updated 2024-07-30; fetched and read 2026-12-22). Named publication (the Turkish home-cooking site of cookbook author Nilay Tulum; no individual byline shown on the page). Source strength: named publication, full quantities, numbered steps and a printed internal temperature.
**Tradition**: Turkish air-fryer whole chicken — a 1.7 kg whole bird coated in a yoghurt, tomato paste, onion powder, garlic powder, red pepper, salt, cumin and olive oil sauce, rested 30 minutes and air-fried at 180 °C, turned at half time — **Culinary Group C** (Turkish).
**Serves**: not printed · **Prep**: 30 min rest in the refrigerator · **Cook**: 60 min · **Rest**: not stated

**Temperature guidance**:
- Air fryer: 180 °C for 60 minutes, "iç sıcaklığı 75 dereceye çıkıncaya kadar" (until the internal temperature reaches 75 °C)
- Turn the chicken at the 30th minute so both sides brown

**Ingredients**
- 1 adet bütün tavuk (1 whole chicken), 1 kilo 700 gram (1.7 kg)
- Sauce: 1 tatlı kaşığı soğan tozu (1 tsp onion powder); 1 tatlı kaşığı sarımsak tozu (1 tsp garlic powder); 1 tatlı kaşığı toz kırmızı biber (1 tsp red pepper powder); 1 tatlı kaşığı tuz (1 tsp salt); 1 tatlı kaşığı kimyon (1 tsp cumin); 1 yemek kaşığı salça (1 tbsp tomato paste); 3–4 yemek kaşığı zeytinyağı (3–4 tbsp olive oil); 3 yemek kaşığı yoğurt (3 tbsp yoghurt)

**Method**
1. Whisk all the sauce ingredients in a bowl until smooth.
2. Coat the chicken well with the sauce in a container, cover with cling film and rest it in the refrigerator for 30 minutes.
3. Put a piece of baking paper in the air-fryer basket and place the chicken in it.
4. Cook at 180 °C for 60 minutes (until the internal temperature reaches 75 °C); turn the chicken at the 30th minute so the bottom and top brown.

**Probe / doneness cue**: internal temperature 75 °C (167 °F); the page does not say where the probe goes. **Pull or core figure: 75 °C. Served or rested figure: none printed. Not numeric.**

**Boundary note**: whole 1.7 kg bird; the page's related recipes (oven-bag chicken, chicken pieces) are separate and not counted.
**Source strength**: named publication, full quantities, four numbered steps and a printed internal temperature; no byline shown.

---

### 8. Airfryer'da bütün tavuk: Mükemmel pişirme sanatı — Elif Kocalı, Haber 7 (Turkish publication)
**Inspired by**: Elif Kocalı, "Airfryer'da bütün tavuk: Mükemmel pişirme sanatı", Haber 7; https://m.haber7.com/yasam/haber/3431865-airfryerda-butun-tavuk-mukemmel-pisirme-sanati (published 2024-06-13; fetched and read 2026-12-22). Named author (Haber7.com editor) and named news publication. Source strength: named author, full quantities, three numbered steps and a printed internal temperature.
**Tradition**: Turkish air-fryer whole chicken — a whole bird rested 30 minutes at room temperature, rubbed under the skin with olive oil, red pepper flakes, thyme, garlic powder, salt and black pepper, air-fried breast down at 175 °C then flipped — **Culinary Group C** (Turkish).
**Serves**: not printed · **Prep**: 30 min at room temperature · **Cook**: ~1 h · **Rest**: 10 min

**Temperature guidance**:
- Air fryer: heat to 175 °C; place breast down for 30 minutes; turn breast up and cook 30 minutes more
- "bir et termometresi ile iç sıcaklığının 75 dereceye gelip gelmediğini" (check with a meat thermometer that the internal temperature reaches 75 °C), or pierce the thickest part with a knife
- Rest 10 minutes before serving

**Ingredients**
- Bir bütün tavuk (1 whole chicken)
- 2 yemek kaşığı zeytinyağı (2 tbsp olive oil); 2 çay kaşığı kırmızı toz biber (2 tsp red pepper powder); 2 çay kaşığı kurutulmuş kekik (2 tsp dried thyme); 1 çay kaşığı sarımsak tozu (1 tsp garlic powder); 1 çay kaşığı tuz (1 tsp salt); 1 çay kaşığı karabiber (1 tsp black pepper)

**Method**
1. Leave the chicken at room temperature for 30 minutes and dry it well with paper towels; mix the oil and spices in a small bowl and rub the mixture all over the chicken, under the skin first.
2. Heat the air fryer to 175 °C and oil the basket lightly; place the chicken breast down and cook 30 minutes, then turn it breast up and cook 30 minutes more.
3. After about an hour, check the internal temperature with a meat thermometer (75 °C) or pierce the thickest part with a knife; rest the chicken 10 minutes before serving.

**Probe / doneness cue**: internal temperature 75 °C (167 °F) in the thickest part; rest 10 minutes. **Pull or core figure: 75 °C. Served or rested figure: none printed. Not numeric.**

**Boundary note**: whole chicken; no other cut is counted from the page.
**Source strength**: named author and publication, full quantities, three numbered steps and a printed internal temperature.

---

### 9. Hel kyckling i airfryer — Karolina Sparring, Arla Mat (Swedish)
**Inspired by**: Karolina Sparring, "Hel kyckling i airfryer", Arla Mat (Arla); https://www.arla.se/recept/hel-kyckling-i-airfryer/ (published 2023-08-27, updated 2026-11-24; fetched and read 2026-12-22). Named author (chef and recipe manager, Arla Mat) and named publication. Source strength: named author, full quantities, six numbered steps and a printed thigh-bone temperature.
**Tradition**: Swedish air-fryer whole chicken — a whole chicken with lemon, thyme and garlic butter pressed under the skin, air-fried breast down at 180 °C then turned — **Culinary Group D** (Swedish).
**Serves**: not printed · **Prep**: 20 min (work time) · **Cook**: 50 min · **Rest**: 10 min

**Temperature guidance**:
- Air fryer: 180 °C for 30 minutes breast down; turn and cook another 20 minutes
- "Innertemperaturen ska vara 82° vid lårbenet, då kycklingen är klar." (the internal temperature should be 82 °C at the thigh bone when the chicken is done)
- Rest 10 minutes before carving

**Ingredients**
- 1 hel kyckling (1 whole chicken)
- 1 kruka färsk timjan (1 bunch fresh thyme); 2 vitlöksklyftor (2 garlic cloves); 1 ekologisk citron (1 organic lemon)
- 50 g Svenskt Smör från Arla, rumsvarmt (50 g Swedish butter, room temperature); 2 tsk flingsalt (2 tsp flaky salt); 1 tsk nymalen svartpeppar (1 tsp ground black pepper)

**Method**
1. Rinse the chicken in cold water and dry it with kitchen paper.
2. Chop the thyme roughly; peel and finely chop the garlic. Put them in a bowl with the finely grated lemon zest and the butter, mix, and season with salt and pepper.
3. Press the butter under the skin of the chicken; halve the lemon, squeeze one half over the chicken and put the other half inside the cavity.
4. Put the chicken in the air-fryer basket breast down and cook at 180 °C for 30 minutes.
5. Turn the chicken and cook another 20 minutes; the internal temperature should be 82 °C at the thigh bone when it is done.
6. Take the chicken out and let it stand 10 minutes before carving.

**Probe / doneness cue**: 82 °C at the thigh bone; rest 10 minutes. 82 °C is inside the cut's `thigh_optimal` band (77–85 °C) and 3 °C above its 79 °C target, not flagged. **Pull or core figure: 82 °C at the thigh bone. Served or rested figure: none printed. Not numeric.**

**Boundary note**: whole chicken; the page links other air-fryer chicken cuts (drumsticks, wings, breast) which are separate recipes and not counted.
**Source strength**: named author and publication, full quantities, numbered steps and a printed thigh-bone temperature.

---

### 10. Laga hel kyckling i airfryer — Electrolux (Swedish publication)
**Inspired by**: Electrolux, "Laga hel kyckling i airfryer - fylld med timjan, citron och vitlök", Electrolux Sverige; https://electrolux.se/local/recept/airfryer-recept/laga-hel-kyckling-i-airfryer (published 2024-06-24; fetched and read 2026-12-22). Named publication (appliance brand recipe site); no human byline shown. Source strength: named publication, full quantities, six numbered steps and a printed thigh-bone temperature.
**Tradition**: Swedish air-fryer whole chicken — a 1.2 kg whole chicken stuffed with lemon, garlic and thyme, rubbed with salt and pepper and optional olive oil, air-fried at 180 °C then finished at 200 °C for the skin — **Culinary Group D** (Swedish).
**Serves**: 4 · **Prep**: not stated separately · **Cook**: about 45 min (40 + 5 min) · **Rest**: 10 min

**Temperature guidance**:
- Air fryer: use the Whole Chicken program at 180 °C for about 40 minutes, then raise to 200 °C for about 5 minutes to brown and crisp the skin
- "Innertemperaturen ska vara 82° vid lårbenet, då kycklingen är klar." (the internal temperature should be 82 °C at the thigh bone when the chicken is done)
- Rest 10 minutes after cooking

**Ingredients**
- 1 hel kyckling, 1,2 kg (1 whole chicken, 1.2 kg)
- 1 citron (1 lemon); 1 vitlöksklyfta (1 garlic clove); 1 msk salt (1 tbsp salt); 1 msk svartpeppar (1 tbsp black pepper); färsk timjan (fresh thyme); olivolja (olive oil, optional)

**Method**
1. Rinse the chicken in cold water and dry it with kitchen paper.
2. Halve the lemon and fill the chicken with the lemon, thyme and garlic; squeeze the juice of the other lemon half over the chicken.
3. Rub the chicken with salt and pepper and brush with olive oil for extra colour and flavour (optional).
4. Put the chicken in the basket and cook with the Whole Chicken program at 180 °C for about 40 minutes.
5. Raise the temperature to 200 °C for about 5 minutes for a golden-brown, crisp surface.
6. The internal temperature should be 82 °C at the thigh bone; let the chicken rest 10 minutes.

**Probe / doneness cue**: 82 °C at the thigh bone; rest 10 minutes. 82 °C is inside the `thigh_optimal` band (77–85 °C) and 3 °C above its 79 °C target, not flagged. **Pull or core figure: 82 °C at the thigh bone. Served or rested figure: none printed. Not numeric.**

**Boundary note**: whole 1.2 kg chicken; the linkage to other air-fryer recipes (salmon, chicken drumsticks, meat) on the page is separate and not counted.
**Source strength**: named publication, full quantities, numbered steps and a printed thigh-bone temperature; no byline shown.

---

### 11. Enkel hel kyckling i air fryer — Drygast, Food by Drygast (Swedish, Lund)
**Inspired by**: Drygast, "Enkel hel kyckling i air fryer", Food by Drygast; https://foodbydrygast.com/sv/recipe/easy_air_fryer_whole_chicken (published 2024-10-14; fetched and read 2026-12-22). Named author (food blogger in Lund, Sweden) and named site (Swedish and English versions). Source strength: named author, full quantities, nine numbered steps and printed thigh figures, both below the cut's 74 °C floor.
**Tradition**: Swedish air-fryer whole chicken — a 1.5 kg whole bird rubbed with olive oil, garlic powder, smoked paprika, paprika, cumin, salt and black pepper, air-fried at 160 °C in two stages and finished with a 200 °C blast for the skin — **Culinary Group D** (Swedish).
**Serves**: 4 · **Prep**: 10 min · **Cook**: 45 min (20 + 20 + 5) · **Rest**: 5 min

**Temperature guidance**:
- Air fryer: 160 °C for 20 minutes breast down; turn and cook another 20 minutes at 160 °C; finally 200 °C for 5 minutes for crisp skin and a few more degrees in the meat
- "Kontrollera temperaturen på kycklingens tjockaste del (jag mäter där lårbenet möter kroppen) - runt 70°C borde duga." (check the temperature at the thickest part, measured where the thigh bone meets the body — around 70 °C should do)
- "Kontrollera innertemperatur ännu en gång och allt över 72°C är bra." (check the internal temperature again; anything above 72 °C is good)
- Both figures sit below the cut's 74 °C safety floor — flagged 4 °C and 2 °C below it

**Ingredients**
- 1.5 kg (1 st) hel kyckling (whole chicken)
- 28 g (2 msk) olivolja (olive oil); 3.5 g (1 tsk) vitlökspulver (garlic powder); 2.3 g (1 tsk) rökt paprikapulver (smoked paprika); 2 g (1 tsk) paprikapulver (paprika); 0.87 g (½ tsk) spiskummin (cumin); 3 g (½ tsk) salt (salt); 0.5 g (1 krm) svartpeppar (black pepper)

**Method**
1. Mix the oil with all the spices.
2. Rub or brush the chicken with the spice mixture.
3. Put the chicken in the air fryer, breast side down.
4. Cook at 160 °C for 20 minutes.
5. Turn the chicken and cook another 20 minutes at 160 °C.
6. Check the temperature at the thickest part (where the thigh bone meets the body); cook longer if needed until it is reached.
7. Finish at 200 °C for 5 minutes for crisp skin and a few more degrees in the meat.
8. Check the internal temperature again.
9. Let the chicken rest a few minutes and serve with rice or roasted vegetables.

**Probe / doneness cue**: thickest part where the thigh bone meets the body, around 70 °C, then above 72 °C after the 200 °C blast — both flagged 4 °C and 2 °C below the cut's 74 °C floor. Rest a few minutes (5 min in the recipe card). **Pull or core figure: 70 °C then above 72 °C at the thigh — flagged below the 74 °C floor. Served or rested figure: none printed. Not numeric.**

**Boundary note**: whole 1.5 kg bird; the page's notes on using the cold cooked meat for sandwiches and Flygande Jacob are uses of the same bird, not separate records.
**Source strength**: named author, full quantities, numbered steps and printed thigh figures; the figures are below the cut's floor and flagged.

---

## What makes this method special

An air fryer is a small, fast fan oven, and every card in this leaf uses the same two-stage order: breast down first, then a flip. That single move is what the method contributes to a whole chicken. In the first half the thighs, which sit closer to the heating element, render their fat onto the breast; in the second half the skin on the breast and back is exposed to the moving hot air and browns. The leaf's records disagree about everything around that core:

- **Heat.** The Swedish 160 °C card (record 11) is the gentlest, the Turkish 175 °C card (record 8) sits in the middle, and the Chinese 200 °C first stage (record 3) is the hottest. Most cards set 180 °C (records 2, 6, 7, 9, 10). The British guide (record 2) and the American The Kitchn (record 1) set 360–375 °F.
- **Time.** For a 1.5–2 kg bird the total is 35–75 minutes: 35 minutes for the small 850 g Chinese bird, 45–60 minutes for the 1.2–1.7 kg Turkish and Swedish birds, and 55–75 minutes on the British weight-banded guide. The temperature is inversely related to the time, exactly as the cut profile says.
- **The finishing number.** Six cards print a single internal figure at the breast or the thickest part: 165 °F (records 1, 4, 5), 75 °C (records 2, 7, 8) and 74 °C (record 6). Two Swedish cards print 82 °C at the thigh bone (records 9 and 10) — inside the cut's `thigh_optimal` band and above its 79 °C target. One Swedish card prints 70 °C then "above 72 °C" at the thigh (record 11), both below the cut's 74 °C floor and flagged. None of the eleven prints a pull figure with a separate rested figure.

The leaf also shows where the air-fryer whole chicken lives by tradition. American, British, Chinese, Filipino, Indian, Turkish and Swedish cooks all use it; the Turkish and Swedish cards are the most explicit about the appliance (basket size, preheat, program), while the Chinese, Filipino and Indian cards treat the air fryer as a stand-in for an oven or a grill and carry the dish's full marinade and glaze. The recorded rest is 10 minutes on nine cards, 10–15 on one and "a few minutes" (5 min on the card) on one.

## Summary

Eleven air-fryer whole-chicken records on eleven distinct URLs, from all four culinary groups: Group A ×3 (record 3, Meggy跳舞的苹果's Chinese soy-marinated 850 g bird; record 4, Carmen Spillette's Filipino chicken inasal; record 5, Archana Mundhe's Indian tandoori), Group B ×2 (old records 1–2: The Kitchn and AirFriers.org, kept as written), Group C ×3 (records 6–8: Çiğdem Esastürk / Yemek.com; Mutfak Sırları; Elif Kocalı / Haber 7) and Group D ×3 (records 9–11: Karolina Sparring / Arla Mat; Electrolux; Drygast / Food by Drygast). Two records are HEAD records kept under the trust rule; nine were fetched and read on 2026-12-22.

The numeric evidence is thin: no card prints a pull figure with a separate served or rested figure, so there are 0 numeric sources, 10 pull/core figures and 1 record with no figure (record 3), and the 3-source gate is not met. Nine of the ten printed figures sit inside the cut's two bands — 74–75 °C / 165 °F at the breast or thickest part, and 82 °C at the thigh bone (records 9–10, inside `thigh_optimal` 77–85 °C). Record 11 prints 70 °C and 72 °C at the thigh and is flagged 4 °C and 2 °C below the 74 °C floor. The rest is 10 minutes on most cards; the bird weight is 0.85–2.1 kg and the practical basket limit is given as 1.5–2 kg in a 5–6 litre basket (old record 1 and the Swedish cards).

## Verified language names

- Chinese: 整鸡 (whole chicken — record 3 ingredient list), 空气炸锅 (air fryer — record 3 title), 空气炸锅烤全鸡 (air-fryer roast whole chicken — record 3 title), 腌制 (to marinate — record 3 step 3).
- Turkish: bütün tavuk (whole chicken — records 6, 7, 8 titles and ingredient lists), tavuk (chicken — records 6, 7, 8 ingredient lists), airfryer (air fryer — records 6, 7, 8 titles), iç sıcaklık (internal temperature — records 6, 7; record 8 step 3), dinlendirin (let it rest — record 6 step 5).
- Swedish: hel kyckling (whole chicken — records 9, 10, 11 titles and ingredient lists), innertemperatur (internal temperature — records 9, 10, 11), lårbenet (the thigh bone — records 9, 10; record 11 step 6 "lårbenet möter kroppen"), kyckling (chicken — records 9–11). The cut's `name_sv` is `Hel kyckling`; it is printed on records 9–11.
- English: whole chicken (records 1, 2, 4, 5), spatchcock (record 4), chicken inasal / inasal (record 4), tandoori (record 5), air fryer (records 1, 2, 4, 5), breast side down (records 1, 4, 5), breast side up (record 5).
- Filipino: the dish name *inasal* is printed in the English-language record 4; *lemongrass* (tanglad in the tagalog-free English card) and *annatto* appear in English only.
- The cut's `name_da` is `Hel kylling`; no Danish card is counted in this leaf. No Chinese, Japanese, Korean, Hindi-script or Arabic name for the cut appears in the counted records beyond the Chinese and Turkish names listed above.

## Temperature evidence — the consensus gate is not met

| # | Record | Group | Pull or core figure | Served or rested figure | Bath figure | Numeric source |
|---|--------|-------|---------------------|-------------------------|-------------|----------------|
| 1 | The Kitchn (American) | B | 165 °F / 74 °C in the breast, clear of bone | none printed (rest 10–15 min) | none | no |
| 2 | AirFriers.org (British) | B | 75 °C / 165 °F at the thickest part of the breast | none printed | none | no |
| 3 | 美食天下 / Meggy跳舞的苹果 (Chinese) | A | none printed; 35 min total and colour cue | none printed | none | no |
| 4 | Eat With Carmen / Carmen Spillette (Filipino) | A | 165 °F / 74 °C internal | none printed (rest 10 min) | none | no |
| 5 | Ministry of Curry / Archana Mundhe (Indian) | A | 165 °F / 74 °C in the breast | none printed (rest 10 min) | none | no |
| 6 | Yemek.com / Çiğdem Esastürk (Turkish) | C | at least 74 °C / 165 °F internal | none printed (rest 10 min) | none | no |
| 7 | Mutfak Sırları (Turkish publication) | C | 75 °C / 167 °F internal | none printed | none | no |
| 8 | Haber 7 / Elif Kocalı (Turkish) | C | 75 °C / 167 °F in the thickest part | none printed (rest 10 min) | none | no |
| 9 | Arla Mat / Karolina Sparring (Swedish) | D | 82 °C at the thigh bone — inside the `thigh_optimal` band (77–85 °C), 3 °C above the 79 °C target | none printed (rest 10 min) | none | no |
| 10 | Electrolux (Swedish publication) | D | 82 °C at the thigh bone — inside the `thigh_optimal` band (77–85 °C), 3 °C above the 79 °C target | none printed (rest 10 min) | none | no |
| 11 | Food by Drygast / Drygast (Swedish) | D | around 70 °C at the thigh after the 160 °C stage — flagged 4 °C below the 74 °C floor; above 72 °C after the 200 °C blast — flagged 2 °C below the 74 °C floor | none printed (rest 5 min) | none | no |

**Numeric sources: 0. Pull or core figures: 10. Bath figures: 0. Records with no figure: 1** (0 + 10 + 0 + 1 = 11; each record counted once). No record prints a pull or core figure together with a separate served or rested temperature, so the 3-source gate of `RECIPE_ANALYSIS_TOR.md` is not met and no `## Temperature consensus` is opened.

**What the figures say.** Nine of the ten printed figures sit inside the cut's two bands: records 1, 4 and 5 print 165 °F / 74 °C at the breast; records 2, 7 and 8 print 75 °C and record 6 at least 74 °C at the thickest part; records 9 and 10 print 82 °C at the thigh bone, 3 °C above the `thigh_optimal` 79 °C target but still inside its 77–85 °C band. Record 11 prints 70 °C then "above 72 °C" at the thigh and is flagged 4 °C and 2 °C below the 74 °C safety floor. One record (record 3) prints no internal figure and relies on time and colour. The figures are not averaged; the disagreement on heat (160–200 °C) and time (35–75 min) is recorded as printed.

## Collection status and search log

- **Rebuilt 2026-12-22** in the current format from HEAD's two-record leaf. The two old records and their URLs are kept as written under the trust rule and were not re-opened; the old `## Temperature discussion` and `## Tree position` sections were replaced by the current sections. The HEAD `## Styckesprofil` prose was kept byte-identical as the cycle requires; it was written when the leaf held two records ("De två underlagen…") and the current evidence is eleven records — the leaf's Cut profile, Summary, evidence table and this log state the current position.
- **9 new records fetched and read on 2026-12-22:** home.meishichina.com (record 3), eatwithcarmen.com (record 4), ministryofcurry.com (record 5), yemek.com (record 6), mutfaksirlari.com (record 7), haber7.com (record 8), arla.se (record 9), electrolux.se (record 10), foodbydrygast.com (record 11).
- **Records:** 11 on 11 distinct URLs; tree-wide grep across `www/recipes/` on 2026-12-22 found no counted URL overlap for the nine new URLs and no duplicate inside this leaf. Declared pre-existing cross-cut overlap carried from HEAD: record 2's URL `https://airfriers.org/guides/air-fryer-chicken` is also counted in `chicken_leg-air_fryer.md` and `chicken_breast_bone_in-air_fryer.md` (kept under the trust rule and declared in the Cut profile).
- **Temperature markers:** 0 numeric, 10 pull/core figures (records 1, 2, 4–11), 0 bath figures, 1 with no figure (record 3) = 11. Gate not met; no consensus opened. One record is flagged below the 74 °C floor (record 11: 70 °C and 72 °C); records 9 and 10 sit at 82 °C inside the `thigh_optimal` band (77–85 °C). Groups: A ×3, B ×2, C ×3, D ×3 — all four; `culinary_groups: [A, B, C, D]` matches.
- **The 4-record floor is met** (11 records).
- **Search languages and terms (2026-12-22):** English (*air fryer whole chicken recipe*, *air fryer whole chicken internal temperature*, *air fryer whole chicken basket size*); Chinese (*空气炸锅 烤鸡 整鸡 做法*, *空气炸锅 全鸡 温度*); Filipino (*air fryer whole chicken inasal*, *filipino air fryer whole chicken*); Indian (*air fryer whole tandoori chicken*, *whole chicken air fryer Indian masala*); Turkish (*airfryer bütün tavuk tarifi*, *airfryer bütün tavuk kaç derecede pişer*, *airfryer tavuk iç sıcaklık*); Swedish (*hel kyckling i airfryer recept*, *hel kyckling luftfryer innertemperatur*); Thai (*ไก่อบทั้งตัว หม้อทอดไร้น้ำมัน*, *ไก่ย่าง หม้อทอดไร้น้ำมัน ทั้งตัว*).
- **Negative searches / unsearched gaps:** Thai queries returned only thigh-quarter cards (สะโพกไก่) and piece recipes (`wongnai`, `trueid`), not a whole-bird card with full fields; Filipino queries returned the inasal card (record 4) and fried-chicken pieces, not a second qualifying whole-bird card; no African, Arabic, Moroccan, Egyptian or Caribbean air-fryer whole-chicken card with full fields was found; Korean, Japanese and Indonesian searches were not run this pass. The Turkish results include two brand/guide pages without a complete numbered recipe (Karaca and SofraKeyfi) and several news-site cards (Haber 7 is counted as record 8). No page at 74–77 °C with a separate rested figure was found, so the gate stays closed.
- **Examined and not used:**
  - `https://www.bbcgoodfood.com/recipes/air-fryer-roast-chicken` (Good Food, 2024-01-25; 2.25 kg bird, Group B) — qualifying whole-bird air-fryer card, not counted (the UK/US Group B slot is filled by the two HEAD records; the leaf target was met).
  - `https://easychickenrecipes.com/air-fryer-whole-chicken-recipe` (Easy Chicken Recipes, 2021-06-04; 5 lb bird, 350 °F 60 + 15 min, 165 °F, Group B), `https://www.tasteofhome.com/recipes/air-fryer-whole-chicken` (Taste of Home, 2022-03-09; 170–175 °F thigh, 165 °F breast, Group B), `https://iheartumami.com/air-fryer-whole-chicken` (I Heart Umami, 2019-07-04; Group B), `https://gritsandgouda.com/air-fryer-whole-chicken` (Grits and Gouda, 2025-06-04; 170 °F thigh, 165 °F breast, Group B) and `https://www.cookingwithanadi.com/recipes/air-fryer-whole-chicken-recipe` (Cooking With Anadi, 2026-09-12; brine, Group B call) — further qualifying Group B whole-bird cards, not counted; the leaf holds two Group B records from HEAD.
  - `https://cookingbomb.com/blogs/recipes/air-fryer-crispy-whole-chicken-空气炸锅全鸡` (CookingBomb, 2026-03-04; blanches the whole chicken first, then air-fries) — a Group A lead (Chinese-English), not counted; record 3 fills the Chinese slot.
  - `https://www.livingnorth.com/article/you-can-make-whole-tandoori-chicken-your-air-fryer` (Living North, 2025-04-02), `https://greatcurryrecipes.net/2024/05/05/air-fryer-whole-tandoori-chicken` (The Curry Guy), `https://tiffinandteaofficial.com/air-fryer-whole-tandoori-chicken` (Tiffin And Tea, 2023-01-12), `https://www.supergoldenbakes.com/tandoori-chicken` (Supergolden Bakes, 2026-04-01), `https://rachnacooks.com/air-fryer-whole-tandoori-chicken` (Rachna Cooks, 2022-11-04), `https://sinfullyspicy.com/air-fryer-whole-tandoori-chicken` (Sinfully Spicy, 2023-11-15) and `https://www.easycookingwithmolly.com/2023/11/air-fryer-whole-tandoori-chicken` (Easy Cooking with Molly, 2023-11-16) — further tandoori whole-chicken cards, many on US/UK publications; not counted (record 5 fills the Indian slot).
  - `https://crescentfoods.com/air-fried-tandoori-whole-chicken` (Crescent Foods, 2023-02-09) and `https://shop.ttkprestige.com/blog/post/air-fryer-whole-spicy-tandoori-chicken` (TTK Prestige, 2024-06-18) — halal brand and appliance brand cards; ingredients only for Crescent, no full step list fetched for TTK; not counted.
  - `https://www.yummy.ph/recipe/air-fryer-fried-chicken-recipe-a439-20200922` (Yummy.ph, 2020-09-22; 1.4 kg whole chicken halved, brined then air-fried) — a qualifying Filipino whole-bird lead presented as fried chicken; not counted (record 4 fills the Filipino slot).
  - `https://cycookery.com/article/how-to-cook-whole-chicken-in-air-fryer-filipino-style` (CyCookery, 2025-04-26) — aggregator-style page, not counted.
  - `https://www.karaca.com/blog/lezzetin-sirri-airfryer-butun-tavuk-tarifi` (Karaca, 2025-02-15), `https://sofrakeyfi.com/articles/karaca-airfryer-butun-tavuk-pisirme-rehberi` (Seda Aydın, 2025-11-04; a guide without a complete numbered recipe) — Turkish brand and guide pages; not counted.
  - `https://marcwiner.com/th/poulet-entier-air-fryer/` and `https://marcwiner.com/sv/hel-kyckling-i-airfryer/` (Marc Winer, 2026-12-18; French chef's Thai and Swedish translations) — the publication is a French chef's site (`Kök: Fransk`), a Group B call, not a Thai or Swedish source; not counted.
  - `https://airfryer-receptbok.se/hel-kyckling-i-airfryer` (2025-03-10; no named author), `https://swedeats.se/hel-kyckling-i-airfryer-recept` (SwedEats, 2024-02-29; blog), `https://www.home-appliances.philips/se/sv/recipes/meat-dishes/grilled-chicken-recipe` (Philips Home; no internal temperature printed) and `https://elvita.se/artiklar/grillad-kyckling-i-airfryer` (Elvita, 2021-04-06; brand page, prints 67 °C at the thigh bone — flagged figure, but its recipe mirrors the Philips card and the Swedish slot is filled by records 9–11) — not counted.
  - `https://pekis.eu/sv/recipe/helstekt-kyckling-i-airfryer-krispigt-skinn-saftigt-kott` (PEKIS, 2024-12-23; Swedish SEO-style page, no named author) and `https://tantannews.com/food/ELe31329b6` (TTN, 2020-12-30; a news round-up of a Facebook group post) — rejected: no named author/recipe source.
- **Groups represented:** A ×3 (records 3, 4, 5), B ×2 (records 1, 2), C ×3 (records 6, 7, 8), D ×3 (records 9, 10, 11) — all four; the leaf `culinary_groups: [A, B, C, D]` matches.
- **Boundary notes:** records 1–3 and 5–11 cook the whole bird on the bone; record 4 is a spatchcocked whole bird (still the whole bird). Air-fryer pieces (thighs, legs, wings, breast) belong to the sister chicken cuts and are not counted. No ground chicken or breaded chicken pieces are counted.
- **Overlaps:** no counted URL overlap for the nine new records; no duplicate inside this leaf. Record 2's URL is the declared pre-existing cross-cut overlap with `chicken_leg-air_fryer.md` and `chicken_breast_bone_in-air_fryer.md` (see above).
- **Uncertainty notes and limits:** old records 1–2 were not re-opened (trust rule); record 2 is a guide table rather than a full step list but was kept as written in HEAD. Record 7's site gives no byline — its book link names Nilay Tulum as the author of the Mutfak Sırları cookbook, and the publication name is used here. Record 10 has no human byline (Electrolux brand publication). Record 8 is a news-site recipe by the site's SEO editor; declared. Record 4's method card lists 35 min cooking and 10 min rest, while the text says 25–30 minutes at 350 °F; both are quoted. Record 11's two internal figures (70 °C, 72 °C) are below the cut's 74 °C floor and are flagged; its 5-minute rest is the recipe card field, the step says "a few minutes". The HEAD Styckesprofil (byte-identical) still refers to the two original records; see the note above.

> ✅ **CONFORMS TO TOR** — Verified 2026-12-22. Eleven saved source recipes with full ingredients, quantities, numbered steps and honest temperature markers; Groups A ×3, B ×2, C ×3, D ×3; 0 numeric sources, 10 pull/core figures, 0 bath figures and 1 record with no figure (0 + 10 + 0 + 1 = 11); `## Temperature evidence — the consensus gate is not met` kept; record 11 flagged below the 74 °C floor; old records 1–2 kept under the trust rule, new records 3–11 fetched 2026-12-22; record 2's declared pre-existing cross-cut overlap kept.
