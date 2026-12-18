<!-- KCE:CUT
type: cut
slug: goat_leg
name: Goat Leg Roast
name_sv: Getlår
name_da: Gedekølle
category: game
meat: goat
cut_type: Goat
culinary_groups: []
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- boil
- braise
- grill
- oven_roast
- pressure_cooker
- slow_cooker
- smoker
- sous_vide
- steam
doneness:
- name: medium_rare
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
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
- name: well_done
  target_c: 71
  target_f: 160
  min_c: 68
  min_f: 155
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
cooking_methods_researched: 1 # Survey 2026-10-24 found +2 methods (grill, pressure_cooker, both registered with leaves). Follow-up survey 2026-12-18 collected the remaining plausible leads in the enum inventory: smoker (1 record), sous_vide (2 records), boil (2 records) and steam (1 record), all registered with leaves; the method sweep is complete and stays 1 until new leads appear. Numeric sources are thin (9 of 34 records; zero internal temperature in pressure_cooker, slow_cooker, boil, steam and sous_vide).
quality_assessed: 2026-12-18
rest_time_min: 15
rest_time_max: 30
carryover_temp_c: 8
-->
# Goat Leg Roast — Cut Overview

## Cut profile

Whole goat leg (*Capra hircus*) is the hind limb, comprising the femur and the major muscles: *biceps femoris*, *semimembranosus*, *semitendinosus*, and *quadriceps femoris*. Unlike lamb leg — which can be served pink at 60–65 °C — goat leg has more connective tissue and a more assertive, gamey fat profile; most culinary traditions prefer it cooked to 75–82 °C where the connective tissue has softened and the stronger flavour compounds have mellowed. Marinating in acid (yoghurt, wine, buttermilk, citrus) before cooking is strongly recommended to reduce gaminess and tenderise the outer muscle layers.

Goat leg is a defining ingredient in Caribbean (curried goat), West African (pepper soup, oven-roasted), Greek (katsiki sto fourno), and Middle Eastern (whole roast with spices) festive cooking.

## Summary

Goat leg is a collagen-heavy, lean hind limb that rewards long, gentle cooking. Nine method leaves now hold 34 fetched records: braise 6 (Jamaica, Mexico, Ecuador, Pakistan/India, Portugal, Australia), grill 5 (Jamaica, US, UK, India/Mughlai, Kenya), oven roast 6 (Germany, Greece, Russia, India/Pakistan, southern Africa, Tunisia), pressure cooker 5 (Caribbean, Greece, Pakistan, India, Uganda), slow cooker 6 (Jamaica/Trinidad, India ×2, Dominican Republic, Goan-influenced, Portuguese/Spanish-inspired), plus the four newly opened leaves: smoker 1 (Australia), sous vide 2 (UK, Italy), boil 2 (Greece, Türkiye) and steam 1 (Mexico). Nine records state a numeric thermal figure (two of them sous vide water-bath settings only) and twenty-five do not; the numeric evidence that exists converges on well-done (65.5–74 °C) for oven roast, braise and smoker's well-done target, while the US and UK grill records pull pink at 57–60 °C below the 63 °C safe line. Culinary Groups A, B, C and D are all present across the leaves; the cut file itself has no own recipes (`culinary_groups: []`). The `recommended_doneness: well_done` contradiction is reconciled: both the frontmatter field and the `doneness` block now mark `well_done` as recommended.

## Temperature consensus

No single consensus range covers all nine leaves; the three-numeric-source analysis gate is met only by oven roast. The numeric figures that exist are: oven roast **70–74 °C (160–165 °F)** internal guidance from two sources plus one pull at **150 °F (65.5 °C)**; braise **71–74 °C (160–165 °F)** page guidance from one raan source; grill **57–60 °C (135–140 °F)** from two sources, both below the cut's 63 °C safe line; smoker **140 °F (60 °C)** medium and **150 °F (65.5 °C)** well done; and sous vide water-bath settings of **62 °C** and **78 °C**, which are not internal readings. Pressure cooker, slow cooker, boil and steam publish no internal temperature and define doneness by time and tenderness. The disagreement is kept per leaf and per record, not averaged: the grill and smoker medium figures sit below the 63 °C safe line and are recorded as published divergence. The 70–74 °C guidance figures sit inside the `well_done` band (68–77 °C); the 65.5 °C oven-roast pull and the smoker's 65.5 °C well-done figure sit just above the 63 °C safe line and just below that band. That evidence supports the reconciled `recommended_doneness: well_done`; no source supports a pink roast-goat target for oven roast, braise, pressure cooker, slow cooker, boil or steam.

## Styckesprofil

Getlår är baklemmen på geten, med lårbenet och de stora musklerna kring det, och säljs som hel stek eller delad — i Sverige främst hos specialhandlare och gårdsbutiker. Geten slaktas oftare vid högre ålder än lammet, så bindväven är tätare och smaken kraftigare och mer viltig; detaljen tål därför längre tid i ugn eller gryta än lammet. Vid låg värme och fukt i formen mjuknar bindväven och den viltiga tonen mildras, medan köttet behåller struktur. Sonden sätts i den tjockaste muskeldelen borta från benet, och eftervärmningen är stor i en hel stek: räkna med omkring 8 °C.

## Research files by cooking method

- [Braise](./goat_leg-braise.md) — ✅ 6 sources (Jamaica, Mexico, Ecuador, Pakistan/India, Portugal, Australia); one numeric guidance (71–74 °C); Groups A, B, C + unlisted Ecuadorian
- [Grill](./goat_leg-grill.md) — ✅ 5 sources (Jamaica, US, UK, India/Mughlai, Kenya); 2 numeric (57–60 °C, 60 °C, both below the safe line); Groups A, B, C
- [Oven Roast](./goat_leg-oven_roast.md) — ✅ 6 sources (Germany, Greece, Russia, India/Pakistan, southern Africa, Tunisia); 3 numeric (70–74 °C guidance; one 150 °F pull); Groups A, B, C, D
- [Pressure Cooker](./goat_leg-pressure_cooker.md) — ✅ 5 sources (Caribbean, Greece, Pakistan, India, Uganda); no internal temperature; Groups A, B, C
- [Slow Cooker](./goat_leg-slow_cooker.md) — ✅ 6 sources (Jamaica/Trinidad, India, India/Goan-influenced, Dominican Republic, Portuguese/Spanish-inspired); no internal temperature; Groups A, B, C
- [Smoker](./goat_leg-smoker.md) — ⚠️ partial, 1 source (Australia); numeric 140 °F / 150 °F; Group B — **new method 2026-12-18**
- [Sous Vide](./goat_leg-sous_vide.md) — ⚠️ partial, 2 sources (UK, Italy); water-bath settings only (78 °C, 62 °C); Group B — **new method 2026-12-18**
- [Boil](./goat_leg-boil.md) — ⚠️ partial, 2 sources (Greece, Türkiye); no internal temperature; Groups B, C — **new method 2026-12-18**
- [Steam](./goat_leg-steam.md) — ⚠️ partial, 1 source (Mexico); no internal temperature; Group B — **new method 2026-12-18**

## Collection status and per-leaf table

| Leaf | Records | Numeric records | Culinary groups | Gate |
|---|---|---|---|---|
| Braise | 6 | 1 | A, B, C (+ unlisted Ecuadorian) | collection gate met; numeric gate open; Group D absent |
| Grill | 5 | 2 | A, B, C | collection gate met; numeric gate open; Group D absent |
| Oven Roast | 6 | 3 | A, B, C, D | collection and numeric gates met |
| Pressure Cooker | 5 | 0 | A, B, C | collection gate met; no numeric evidence; Group D absent |
| Slow Cooker | 6 | 0 | A, B, C | collection gate met; no numeric evidence; Group D absent |
| Smoker | 1 | 1 | B | below collection and distinct-tradition gates |
| Sous Vide | 2 | 0 internal (2 bath temps) | B | below collection and distinct-tradition gates; no internal temperature |
| Boil | 2 | 0 | B, C | below collection and distinct-tradition gates; no internal temperature |
| Steam | 1 | 0 | B | below collection and distinct-tradition gates; no internal temperature |
| **Total** | **34** | **9 (7 internal + 2 bath settings)** | **A, B, C, D across leaves** | — |

## Names for this cut in other languages

| Language | Name | What the fetched source says it is |
|---|---|---|
| German | **Ziegenkeule** | Chefkoch.de recipe title "Ziegenkeule im Römertopf" — a goat leg (Ziegenkeule) cooked in a clay roaster; recorded in the oven-roast leaf. |
| Russian | **Нога козья задняя (окорок)** | iamcook.ru ingredient line: one rear goat leg (ham), about 2 kg; recorded in the oven-roast leaf. |
| Turkish | **Bitlis Avşor Çorbası** | Taste of Türkiye recipe title for a Bitlis-style goat soup made with boneless young goat leg and shoulder; recorded in the boil leaf (fetched 2026-12-18). |

Swedish and Danish names sit in the frontmatter (`name_sv: Getlår`, `name_da: Gedekølle`). No name was taken from a fetched page in any other language, so none is written here.

| Item | Value |
|---|---|
| Reviewer sign-off | signed off 2026-12-18 (0 items) |

## Open gaps

1. **New method leaves below the 4–6-source floor:** smoker (1 record, Group B only), steam (1 record, Group B only), sous vide (2 records, both Group B) and boil (2 records, Groups B and C). Each needs more full-quantity recipes from other traditions; the smoker and steam leaves also need a second numeric source.
2. **Numeric evidence is thin:** only 9 of 34 records state any numeric thermal figure. Pressure cooker (5 records), slow cooker (6), boil (2) and steam (1) publish no internal temperature at all; sous vide publishes water-bath settings only; braise has 1 numeric record of 6 and grill 2 of 5. Only oven roast reaches the ≥3-numeric-source analysis gate (3 numeric records); the other leaves remain below it.
3. **Culinary Group D is almost absent:** present only in oven roast (the Russian record); absent from all eight other leaves. Searched-negative 2026-12-18 in braise, grill, pressure cooker and slow cooker (Swedish, Russian, Greek, Georgian, Turkish searches returned no qualifying Group D recipe).
4. **Oven roast final serving temperature:** no record states a final serving temperature; two give internal guidance (70 °C, 71–74 °C) and one gives a pull at 150 °F (65.5 °C) with a 10-minute rest; carryover is not measured by any source.
5. **Grill doneness split still open:** the US and UK records pull at 57–60 °C (below the 63 °C safe line) for medium rare/medium, while the Jamaican, Kenyan and Mughlai records grill to tenderness with no number. More numeric slow-grill sources are needed before a grill temperature band is set.
6. **Steam method boundary:** the one steam record is a masa-sealed rack-over-water Dutch-oven cook, on the boundary with braise/barbacoa; the banana-leaf Yucatan *cochinita pibil* is logged as an oven-roast/steam boundary case, not counted.
7. **Smoker hybrid recipes:** the US smoke-then-braise pages (Traeger pulled goat leg, Wild Reid Ranch, Shepherd Song Farm barbacoa) are logged but not counted because their endpoint is a braised pulled-meat temperature and quantities are partly unstated; a smoke-only recipe from a second tradition is still wanted.
