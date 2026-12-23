<!-- KCE:CUT
type: cut
slug: pheasant_breast
name: Pheasant Breast
name_sv: Fasanbröst
name_da: Fasanbryst
category: poultry
meat: pheasant
cut_type: Pheasant
culinary_groups: [A, B, D]
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: safe
methods:
- deep_fry
- grill
- oven_roast
- pan_fry
- pan_sear
- poach
- sous_vide
- stir_fry
doneness:
- name: medium
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 66
  max_f: 150
  usda_safe: false
- name: medium_well
  target_c: 68
  target_f: 155
  min_c: 66
  min_f: 150
  max_c: 71
  max_f: 160
  usda_safe: false
- name: safe
  target_c: 74
  target_f: 165
  min_c: 74
  min_f: 165
  max_c: 78
  max_f: 172
  usda_safe: true
  recommended: true
- name: well_done
  target_c: 80
  target_f: 176
  min_c: 78
  min_f: 172
  max_c: 82
  max_f: 180
  usda_safe: true
cooking_methods_researched: 8 # 2026-12-23: 8 counted methods have a leaf (deep_fry, grill, oven_roast, pan_fry, pan_sear, poach, sous_vide, stir_fry); air_fryer, boil, braise, charcoal_grill, confit, cure, oven_bake, oven_broil, pressure_cooker, salt_bake, saute, simmer, slow_cooker, smoker, steam and whole_roast surveyed as honest negatives
quality_assessed: 2026-12-23
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 3
-->
# Pheasant Breast — Cut Overview

## Cut profile

The pheasant breast is the two *pectoralis* muscles of a bird that weighs 1–1.5 kg — each breast fillet
75–150 g, sold skin-on or skinless, and small enough that a single breast is a portion. It is the
leanest part of an already lean animal: almost no intramuscular fat, fine grain, and a thin skin that
renders very little. The leg is a different problem entirely, full of collagen and tendons, which is
why every serious source treats the two halves of the bird separately and takes the breasts out first.

The breast's failure mode is dryness, and every tradition has its own defence. British and Swedish
cooks wrap it in pancetta or bacon; German cooks wrap it in Serrano ham and finish it 3–5 minutes in a
200 °C oven; American cooks sear it skin-side down and baste it with butter; French cooks slide it into
cream after browning. Austrian and German cooks take the opposite route and poach it instead — in
clarified butter held at 70 °C until the breast is completely submerged, or in a soy-and-spice stock
that has been boiled and then allowed to fall to 70–80 °C — and that is the only family of methods
here that leaves the meat with no crust at all. The temperatures diverge more than for any other cut in this catalogue — Swedish,
British and American sources land between 60 and 68 °C, the Swedish retailer Swedish Wild says 55 °C
for a pink centre, and food-safety guidance asks for 74 °C — and those are genuinely different dishes,
not a disagreement about technique.

Two methods make the range explicit at its ends. Over a grill at 200–260 °C the breast has a four-to-six
minute window and a surface that browns before the centre is warm, which is why every grilled version
here is either brined, rubbed or glazed first. In a water bath at 55–62 °C the window disappears
entirely, because the meat cannot pass the temperature the cook chose; what is left to get wrong is the
two-minute sear that puts the colour on afterwards.

**What this cut holds.** Eight method leaves and **34 counted records** on **34 distinct URLs**, across
three culinary groups (A ×7, B ×23, C ×0, D ×4), plus one declared Swedish producer technique note in
`pan_sear` that is not counted. The old cut held five leaves in `methods:` — `grill` (4), `oven_roast`
(4), `pan_sear` (4 + note), `poach` (4) and `sous_vide` (5) — with `cooking_methods_researched: 1` and
no `culinary_groups`. All five leaves are now in the current format: `grill` (4), `oven_roast` (4),
`pan_sear` (5 + note), `poach` (4) and `sous_vide` (5), their HEAD records kept verbatim under the
trust rule with one `**Tradition**` line added to each. Three new leaves were opened on fetched sources:
`deep_fry` (4), `pan_fry` (4) and `stir_fry` (4). Group C is still empty; sixteen sibling methods are
honest negatives with no leaf: `air_fryer`, `boil`, `braise`, `charcoal_grill`, `confit`, `cure`,
`oven_bake`, `oven_broil`, `pressure_cooker`, `salt_bake`, `saute`, `simmer`, `slow_cooker`, `smoker`,
`steam` and `whole_roast` (not in `methods:`).

**Relationship to sibling cuts and URL overlap.** The sibling pheasant cuts own the leg
(`pheasant_leg`) and the whole bird (`pheasant_whole`); this cut counts the breast only — the two
*pectoralis* fillets on or off the bone. Two counted HEAD records share their URL with other
pheasant leaves, and both overlaps are carried from HEAD and declared here: `grill` record 1 (ooeljv.at)
is also counted in `pheasant_whole-grill.md`, and `sous_vide` record 4 (stefangourmet.com) is also
counted in `pheasant_leg-sous_vide.md`. The thirteen new URLs (one in `pan_sear`, four each in `pan_fry`,
`deep_fry` and `stir_fry`) were checked against `www/recipes/poultry/` (5,125 URLs collected from the
poultry tree on 2026-12-23) and appear nowhere else in the tree. One new record (`pan_fry` record 4 on Honda Outdoor)
names キジ肉 (pheasant meat) rather than breast; that cut-name limit is declared in its leaf.

**Temperature targets and numeric convention.** The four HEAD bands are unchanged: `medium`
(**60–66 °C, target 63 °C**), `medium_well` (**66–71 °C, target 68 °C**), `safe` (**74–78 °C, target
74 °C / 165 °F**) and `well_done` (**78–82 °C, target 80 °C**), with `usda_safe_c: 74` /
`usda_safe_f: 165` and `recommended_doneness: safe`. Any printed meat figure below 74 °C or above
82 °C is flagged; a figure in 74–78 °C is inside `safe`, 78–82 °C is inside `well_done` and 165 °F is
read as the cut's own 74 °C floor and is not flagged. A **numeric source** prints a pull or core
figure **and** a separate served or rested figure; a single internal figure is counted as
**pull/core**; a water-bath figure as **bath**; none as **no figure**. There are **0 numeric
sources**, **13 pull/core figures**, **5 bath figures** (all `sous_vide`) and **16 records with no
figure** (0 + 13 + 5 + 16 = 34). No leaf reaches the 3-source numeric gate, so every leaf keeps
`## Temperature evidence — the consensus gate is not met` and no `## Temperature consensus` is open.
**12 records in 6 leaves are flagged**: `grill` 1, 2; `oven_roast` 1, 2, 4; `pan_fry` 3; `pan_sear` 1,
3, 5; `poach` 3, 4; `deep_fry` 4. Bath temperatures (`sous_vide`) and oil, oven, stock and butter temperatures are
medium figures and are not counted as meat figures.

**Probe placement across the leaves.** The old records name no probe spot: they give a pull figure in
the meat (grill 2, 4; oven_roast 1, 2, 4; pan_sear 1, 3, 5; poach 3, 4) or judge by colour, feel or
time. The new records follow the same habit: `pan_fry` record 3 checks an internal 160 °F, `deep_fry`
record 4 checks an internal 155 °F minimum, and the other new records print frying oil temperatures or
none at all. No record in this cut prints a probe placement.

## Styckesprofil

Fasanbröstet är bröstmusklerna på en fågel som väger ett till ett och ett halvt kilo: varje filé 75–150
gram, med eller utan skinn, och liten nog att en filé är en portion. Det är den magraste delen av ett
redan magert djur — nästan inget insprängt fett, fin fiber och ett tunt skinn som ger ifrån sig
ytterst lite fett. Låret är en helt annan uppgift, fullt av bindväv och senor, och därför tar varje
seriös källa brösten ur fågeln först och behandlar dem separat.

Bröstets svaghet är torrhet, och varje tradition har sitt försvar. Brittiska och svenska kockar lindar
in det i pancetta eller bacon, tyska kockar i serranoskinka och låter det gå färdigt tre till fem
minuter i 200 graders ugn, amerikanska kockar bryner det med skinnsidan ned och öser med smör, och
franska kockar lägger det i grädde efter bryningen. Österrikiska och tyska kockar går motsatt väg och
pocherar bröstet i stället — i klarnat smör som hålls strax under kokpunkten tills bröstet ligger helt
täckt, eller i en buljong på soja och kryddor som först kokats upp och sedan fått falla — och det är
den enda metodfamiljen här som lämnar köttet helt utan skorpa. Temperaturerna skiljer sig mer än för någon annan
detalj i katalogen — svenska, brittiska och amerikanska källor landar mellan 60 och 68 grader,
uppfödaren Swedish Wild säger 55 grader för rosa kärna, och livsmedelsrådgivningen begär 74 grader —
och det är faktiskt olika rätter, inte oenighet om tekniken.

Två metoder gör spannet tydligt i sina ändar. Över en glöd på 200–260 grader har bröstet ett fönster på
fyra till sex minuter och en yta som bryns innan mitten är varm, och därför är varje grillad variant här
antingen saltad i lag, gniden med rub eller glaserad först. I ett vattenbad på 55–62 grader försvinner
fönstret helt, eftersom köttet inte kan gå förbi den temperatur kocken valt; kvar att göra fel är den
två minuter långa bryningen som ger färgen efteråt.

## Behaviour across temperatures

| Core temperature | What the meat does |
|---|---|
| 55–58 °C | Deep pink, translucent at the centre, very juicy. Swedish Wild's retail instruction calls this "pinkish-red"; it is the French and Modernist end of the range. |
| 60–65 °C | The band most Swedish, British and American recipes aim for: white-pink, still moist, sliceable. BBC Food gives 63 °C for a cock bird and 60 °C for a hen. |
| 68–70 °C | Fully white, still tender if pulled at once. Tasteline's Swedish recipe pulls at 70 °C and rests 10 minutes. |
| 74 °C | The safety figure. The breast is dry at the edges but safe; from here on the meat goes chalky quickly. |

The skin browns well before the meat is done, which is why the wrapped versions (pancetta, bacon,
Serrano) are so common: the wrap insulates the surface just enough to let the breast reach temperature
without the skin burning.

## Temperature evidence — the consensus gate is not met

Nineteen sources state a figure for this cut (including the cut's HEAD citations and the USDA safety
floor), and the remaining counted records print none, but **none states both a bolded pull temperature
and a numeric final serving temperature**, which is what `RECIPE_ANALYSIS_TOR.md` requires before a
`## Temperature consensus` may be opened. What follows is therefore the evidence, not a consensus.

| Source | Country | Figure the source states | Method |
|---|---|---|---|
| BBC Food, Rick Stein | UK | pull 63 °C | Pancetta, pan then 180 °C oven |
| BBC Food, roast pheasant | UK | pull 63 °C cock / 60 °C hen breast | 190 °C roast |
| delicious. magazine | UK | pull 65 °C | Brined, 200 °C roast |
| Campbells Meat | UK | pull 63–65 °C medium, 74 °C well done | Pan or 200 °C oven |
| honest-food.net, Hank Shaw | US | pull 60–63 °C, no hotter than 68 °C after resting | Skin-side sear, basted |
| Project Upland | US | pull 71 °C (160 °F) | General guidance |
| ShootingUK (yakitori) | UK | 75 °C at the end of the skewer cook | Grill |
| OÖ LJV, grilled | AT | core never above 60 °C | Brined, grilled, foiled at indirect heat |
| Jakt & Jägare | SE | pull 63–65 °C | Pancetta, 150 °C oven |
| Tasteline | SE | pull 70 °C | 150 °C oven |
| Anova Culinary | US | bath 62 °C for 45 min | Sous vide |
| Great British Chefs | UK | bath 62 °C for 35 min | Sous vide |
| gastromad.dk | DK | bath 58 °C for 2 h | Sous vide |
| Stefan's Gourmet Blog | NL | bath 55 °C for 3 h | Sous vide |
| Swedish Wild | SE | about 55 °C, pink | Pan, or 150 °C oven (declared technique note, not counted) |
| Retromad.dk | DK | core about 65 °C | Butter pan, 2–3 min/side then 3–5 min more |
| MeatEater (Lukas Leaf) | US | pull 160 °F (71 °C) | Breaded Kiev, fry then oven |
| Gun Dog (Jenny Nguyen-Wheatley) | US | internal at least 155 °F (68 °C) | Southern deep-fried sandwich |
| USDA FSIS | US | 74 °C (165 °F) for poultry and game birds | Safety minimum |

The pulls cluster at 63–65 °C wherever a cook is aiming for a moist breast — the BBC, the British
butcher, the Swedish hunting magazine, Hank Shaw and the new Danish `pan_sear` record all meet there —
while the sous-vide baths spread from 55 °C (Dutch, three-hour pasteurisation) to 62 °C (the American
and British main-course versions). Read against the frontmatter bands, 55–58 °C sits below `medium`,
63–65 °C is `medium`, 70 °C is `medium_well` and 74 °C is `safe`, which the app keeps as its
recommended band because pheasant is poultry; the recipe evidence says eating quality peaks about ten
degrees below it, and the Austrian grill card puts a hard ceiling at 60 °C. The three figures added
in this pass sit in the same low band and are flagged: Retromad.dk's about 65 °C, MeatEater's 160 °F
(71 °C) and Gun Dog's 155 °F (68 °C). The other new records print no meat temperature at all; the oil
temperatures of `pan_fry` and `deep_fry` (180 °C, 375 °F, 170 °C, 140 °C then 190 °C, 325–350 °F,
350 °F) are cooking-medium figures. No leaf reaches three numeric sources, so no consensus is open.

## Safety

Pheasant is a game bird and USDA treats game birds as poultry: 74 °C in the innermost part of the
thigh and wing and the thickest part of the breast. Nothing in the Swedish sources replaces that with
a lower official figure — Swedish Wild's 55 °C is a retailer's eating-quality instruction, not a
safety recommendation. The app therefore recommends the safe band and documents the pink band as the
chefs' choice.

## Prominent recipes

### Ugnsstekt fasanbröst med fikonsås (Tasteline, Sweden)
**Source**: Tasteline; https://www.tasteline.com/recept/ugnsstekt-fasanbrost-med-varm-chevresallad-och-fikonsas (fetched 2026-12-04) · **Serves** 4
6 breasts seasoned and browned in butter, roasted at 150 °C about 15 minutes **to 70 °C**, rested
10 minutes under foil and served on a warm beetroot and chèvre salad with a red wine and fig sauce.

### Fasan i pancetta (Catarina Bennetoft, Jakt & Jägare, Sweden)
**Source**: Jakt & Jägare; https://www.jaktojagare.se/mat/fasan-i-pancetta-med-italiensk-potatispure (fetched 2026-12-04) · **Serves** 4
4 breasts wrapped in 8 slices of pancetta, browned in butter and oil and finished at 150 °C **to
63–65 °C** (about 10 minutes), rested and served on a Parmesan and artichoke potato purée with a
white wine jus.

### Pheasant breasts with celeriac rösti (Rick Stein, BBC Food, UK)
**Source**: BBC Food; https://www.bbc.co.uk/food/recipes/pheasant_breasts_with_34305 (fetched 2026-12-04) · **Serves** 4
4 breasts each wrapped in 4 slices of smoked pancetta, fried 2–3 minutes then 2 minutes more and
finished 4–5 minutes at 180 °C **to 63 °C**; served with a whisky-cream sauce and a celeriac, parsnip
and apple rösti.

### Pheasant breast with parsley sauce (Hank Shaw, US)
**Source**: honest-food.net; https://honest-food.net/pheasant-breast-recipe-parsley (fetched 2026-12-04) · **Serves** 4
Two whole breasts salted 30 minutes, seared skin-side down in oil 2 minutes, then basted with butter
8–10 minutes in total and rested skin-side up — **no hotter than 68 °C after resting, 63 °C is fine**.
Served on a blanched parsley and chive sauce finished with butter.

### Sous Vide Pheasant Breast (Emily Farris & Jeff Akin, Anova Culinary, US)
**Source**: Anova Culinary; https://recipes.anovaculinary.com/recipe/sous-vide-pheasant-breast (fetched 2026-12-06) · **Serves** 2
Two bone-in breasts bagged with butter and thyme and cooked **45 minutes at 145 °F (62 °C)**, then
seared skin-side down about two minutes.

### Fasanbröst med rub och glaze (Weber, Sweden)
**Source**: Weber Sverige; https://www.weber.com/SE/sv/grillrecept/fasanbröst-med-rub-och-glaze/weber-72646.html (fetched 2026-12-06) · **Serves** 2
Two 100 g breasts rubbed with a peppery spice mix, smoked about 5 minutes at a 150 °C grill with wood
chips, glazed with honey and Dijon and finished **1 minute a side over direct heat**.

## Names for this cut in other languages

| Language | Term | Source |
|---|---|---|
| German | Brust, Fasanenbrust | Wald-Gut — "Fasan Brust 100g"; https://wald-gut.at/fasan |
| Danish | fasanbryst | Klosterhedens Vildt — "Fasanbryst (10 stk./1 kg)"; https://klosterhedensvildt.dk/intro/produkliste |
| French | poitrine; suprême | Avigros — "Poitrine de faisan sans peau"; https://www.avigros.fr/details-le+faisan-109 |
| French | suprême | Atelier du Loup — "nous préparons poitrines/suprêmes, cuisses"; https://atelierduloup.com/gibier/faisan |
| German | Gebackene Fasanenbrust | DER FEINSCHMECKER — "Gebackene Fasanenbrust auf rahmigen Trüffel-Lauch-Fettuccine"; https://www.feinschmecker.de/rezepte/gebackene-fasanenbrust-auf-rahmigen-trueffel-lauch-fettuccine |
| Danish | stegt fasanbryst | Retromad.dk — "Stegt fasanbryst"; https://retromad.dk/opskrift/stegt-fasanbryst |
| Japanese | キジ胸肉 (kiji muneniku); 胸肉 (muneniku) | お料理ダイスキ！ — "キジ胸肉のソテー"; https://cookingloverskitchen.com/2014/01/25/キジ胸肉のソテー · けもの道の狩猟ノート — "胸肉の和風ハム"; https://note.com/kemono_hunters/n/nb91f720db1d9 |
| Japanese | フライドキジ (furaido kiji); キジ肉 (kiji niku) | Honda Outdoor — "フライドキジ"; https://www.honda.co.jp/outdoor/recipe/2018-03_01.html |

## Research files by cooking method

| Method | Leaf file | Status |
|---|---|---|
| Deep Fry | `pheasant_breast-deep_fry.md` | 4 records (A2, B2), 0 numeric, 1 pull/core, 0 bath, 3 none, 1 flagged (record 4) — 4-record floor met; new leaf (all records fetched 2026-12-23); Groups C, D absent; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-23) |
| Grill | `pheasant_breast-grill.md` | 4 records (B3, D1), 0 numeric, 3 pull/core, 0 bath, 1 none, 2 flagged (records 1, 2) — 4-record floor met; rebuilt old leaf (4 HEAD records kept verbatim with one Tradition line each); Groups A, C absent; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-23) |
| Oven Roast | `pheasant_breast-oven_roast.md` | 4 records (B3, D1), 0 numeric, 3 pull/core, 0 bath, 1 none, 3 flagged (records 1, 2, 4) — 4-record floor met; rebuilt old leaf (4 HEAD records kept verbatim with one Tradition line each); Groups A, C absent; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-23) |
| Pan Fry | `pheasant_breast-pan_fry.md` | 4 records (A1, B3), 0 numeric, 1 pull/core, 0 bath, 3 none, 1 flagged (record 3) — 4-record floor met; new leaf (all records fetched 2026-12-23); Groups C, D absent; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-23) |
| Pan Sear | `pheasant_breast-pan_sear.md` | 5 records (A1, B3, D1) plus 1 declared technique note (not counted), 0 numeric, 3 pull/core, 0 bath, 2 none, 3 flagged (records 1, 3, 5) — 4-record floor met; rebuilt old leaf (4 HEAD records kept verbatim with one Tradition line each, 1 added; missing What-makes-it-special and Summary sections written); Groups C absent; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-23) |
| Poach | `pheasant_breast-poach.md` | 4 records (B4), 0 numeric, 2 pull/core, 0 bath, 2 none, 2 flagged (records 3, 4) — 4-record floor met; rebuilt old leaf (4 HEAD records kept verbatim with one Tradition line each); Groups A, C, D absent; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-23) |
| Sous Vide | `pheasant_breast-sous_vide.md` | 5 records (A1, B3, D1), 0 numeric, 0 pull/core, 5 bath, 0 none, 0 flagged — rebuilt old leaf (5 HEAD records kept verbatim with one Tradition line each); Groups C absent; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-23) |
| Stir Fry | `pheasant_breast-stir_fry.md` | 4 records (A2, B2), 0 numeric, 0 pull/core, 0 bath, 4 none, 0 flagged — 4-record floor met; new leaf (all records fetched 2026-12-23); Groups C, D absent; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-23) |
| Air Fryer | — (no leaf) | Honest negative: only anonymous content-farm cards (thecraftsandkitchen.com, kitchenstrategist.com), whole-bird air-fryer pages (eatgame.co.uk, thetopmeal.com, recipethis.com), a branded-breading card with no amounts (pheasantsforever.org) and a Kiev that offers air-frying as an alternative (wildmeat.co.uk); no four qualifying records (2026-12-23) |
| Boil | — (no leaf) | Honest negative: no boiled pheasant breast recipe found; Turkish and Japanese boiling and hot-pot material is whole-bird or technique only (lezzet.com.tr, yemek.com) (2026-12-23) |
| Braise | — (no leaf) | Honest negative: British breasts-braised-in-cider cards (BBC Food, ShootingUK, Countryside Alliance, a FoodLab copy) are one tradition and a Danish braised breast (dalgaardsupermarked.dk) adds a second; fewer than 4 distinct traditions under the one-source-per-tradition gate (2026-12-23) |
| Charcoal Grill | — (no leaf) | Honest negative: whole-bird method (`pheasant_whole`); no breast-on-kettle-grill recipe found (2026-12-23) |
| Confit | — (no leaf) | Honest negative: one US blog card confits pheasant breasts in goose fat (blixtco.com, loose quantities); every other confit page confits the legs (Hairy Bikers, Hank Shaw, Georgia Pellegrini, The Nosey Chef, Stefan's Gourmet Blog) (2026-12-23) |
| Cure | — (no leaf) | Honest negative: no cured pheasant breast recipe found; cured game pages use legs or whole birds (2026-12-23) |
| Oven Bake | — (no leaf) | Honest negative: leads found (pheasantfordinner.com honey-baked foil-covered breasts, huntingmagazine.net orange pheasant breasts, grit.com baked pheasant, blackface.co.uk breast in foil) are mostly US with one UK — under 4 distinct traditions and not fetched to record standard this pass (2026-12-23) |
| Oven Broil | — (no leaf) | Honest negative: the broiler is used only as a short finish after roasting or braising, never as the main breast cook (2026-12-23) |
| Pressure Cooker | — (no leaf) | Honest negative: cards found cook whole-bird pieces (therockymountainwoman.com, americanhunter.org, lazydayrecipes.com) or are anonymous content pages (lazypotrecipes.com, fatpotrecipes.com); no qualifying breast record (2026-12-23) |
| Salt Bake | — (no leaf) | Honest negative: no salt-crust pheasant breast recipe found (2026-12-23) |
| Saute | — (no leaf) | Honest negative: treated under `pan_sear`; no separate sauté recipe set with full quantities found (2026-12-23) |
| Simmer | — (no leaf) | Honest negative: soup and broth pages use whole birds or pieces; no pheasant breast simmered dish found (2026-12-23) |
| Slow Cooker | — (no leaf) | Honest negative: several US cards found (huntingmagazine.net, getcrocked.com, shootstraighttv.com, wideopenspaces.com, highplainsspicecompany.com), all one tradition, plus anonymous 2026 content-farm pages; not registered under the one-source-per-tradition gate (2026-12-23) |
| Smoker | — (no leaf) | Honest negative: every smoked pheasant found is a whole bird (`pheasant_whole`) or a whole-bird pellet-grill recipe (2026-12-23) |
| Steam | — (no leaf) | Honest negative: three leads only — The Field / Philippa Davis steamed breast en papillote (UK), Frances Bissell's *Times Cookbook* steamed stuffed breasts (UK) and GUSTO.at Fasanenbrust am Zimtspieß (Austria, steamed 7 minutes); fewer than 4 records (2026-12-23) |
| Whole Roast | — (no leaf) | Honest negative: whole-bird method (`pheasant_whole`) (2026-12-23) |
| Reviewer sign-off | — | see timeline (2026-12-23) |

## Open gaps

### Improvement priorities

1. **Group C is still empty.** Groups after this pass: A ×7, B ×23, C ×0, D ×4. Searches in Turkish
   (*sülün*) on 2026-12-23 returned whole-bird oven and boiling pages and technique articles only
   (klasiktatlar.com, lezzet.com.tr, yemeksozluk.com, dadagastro.com, yemek.com); no Turkish, Levantine,
   Arabic, Persian or North African pheasant breast recipe with quantities and numbered steps was found.
   The absences are unproven, not proven negative.
2. **Numeric evidence is thin.** 0 numeric sources (no record prints both a pull and a separate served
   or rested figure); 13 single pull/core figures, 5 bath figures (all `sous_vide`) and 16 records with
   no figure. No leaf reaches the 3-source numeric gate, so no `## Temperature consensus` is open.
3. **Flagged figures (12 records in 6 leaves).** `grill` 1 (60 °C ceiling), 2 (68 °C pull); `oven_roast`
   1 (70 °C), 2 (50 °C), 4 (63 °C); `pan_fry` 3 (71 °C); `pan_sear` 1 (60–63 °C), 3 (63–65 °C), 5
   (about 65 °C); `poach` 3 (64 °C minimum), 4 (71 °C); `deep_fry` 4 (68 °C minimum). All are below the 74 °C floor; no figure sits
   above 82 °C.
4. **Thin leaves.** `grill`, `oven_roast`, `pan_fry`, `poach`, `deep_fry` and `stir_fry` sit at the
   4-record floor; `pan_sear` is at 5 (plus one declared technique note) and `sous_vide` at 5.
   `poach` is B ×4 only; `grill` and `oven_roast` are B ×3, D ×1; `pan_fry` is A ×1, B ×3; `deep_fry`
   is A ×2 (Japanese and Korean dish-tradition calls — record 1 on a US site, record 3 on a UK site), B ×2
   (British, American Southern); `stir_fry` is A ×2 (Chinese
   and Thai dish-tradition calls), B ×2. Several records have declared loose quantities (see each
   leaf's uncertainty notes).
5. **New leaves this pass.** `pan_fry` (4), `deep_fry` (4) and `stir_fry` (4) were opened on fetched
   sources; `grill`, `oven_roast`, `pan_sear`, `poach` and `sous_vide` were rebuilt in the current
   format, with `pan_sear` gaining one Danish record (Retromad.dk, about 65 °C).
6. **Honest negatives (16, no leaf, not in `methods:`).** `air_fryer`, `boil`, `braise`, `charcoal_grill`,
   `confit`, `cure`, `oven_bake`, `oven_broil`, `pressure_cooker`, `salt_bake`, `saute`, `simmer`,
   `slow_cooker`, `smoker`, `steam`, `whole_roast`. Reasons and leads are in the Research-files table
   above. `slow_cooker`, `oven_bake` and `steam` have leads that fall under the one-source-per-tradition
   gate or short of 4 records; a future pass can re-open them.
7. **Old records not re-opened.** The 21 HEAD records in the five rebuilt leaves were kept verbatim
   under the trust rule with one `**Tradition**` line each; their pages were not fetched again. They
   predate the modern record shape (`**Temperature guidance**`, `**What the source adds**`) and are
   kept without those headings. The HEAD `## Cut profile` text is kept and extended; the HEAD
   `## Styckesprofil` prose is byte-identical.
8. **Declared tradition calls.** `stir_fry` records 1–2 (Chinese and Thai dishes by US/Australian
   authors), `deep_fry` records 1 and 3 (Japanese and Korean dishes on US and UK sites) and `pan_sear` record 4
   (Japanese) are grouped by dish-tradition call where the site is English-language; each leaf states
   the call. `pan_fry` record 4 names キジ肉 (pheasant meat), not breast, and `deep_fry` records 1 and 4
   share an author (Jenny Nguyen-Wheatley) in two publications.
9. **Searches not completed.** `air_fryer`, `slow_cooker`, `oven_bake`, `steam`, `pressure_cooker` and
   `boil` were checked with one or two queries only; their leads are recorded rather than assumed. No
   Arabic, Persian, Hebrew (Group C) or Chinese-language query was run to depth for methods other than
   `stir_fry`.

### From HEAD (kept as history)

The text below is the HEAD `## Open gaps` section, kept verbatim as history of the 2026-12-06 pass.
Its points are superseded by this pass: three new leaves are now open, the HEAD records are kept,
and the evidence, Research-files table and Open gaps above replace these notes.

### Improvement priorities

1. Groups A and C are still the weak rows: Group A is carried by a Japanese pan-sear card and a
   Japanese low-temperature ham and by nothing else, and Group C is empty in all five leaves — no
   Turkish (*sülün*), Levantine, North African or Persian pheasant breast recipe has been found in any
   language, and the Turkish dictionary entry read today describes the bird without giving a recipe.
   The searches are logged in each leaf rather than assumed.
2. No leaf reaches three numeric sources, so no `## Temperature consensus` is open anywhere in the
   cut. The sous-vide leaf is the closest to a defensible table: five baths from five countries, but
   no source states a serving figure after the sear. The oven leaf now holds a genuine Austrian pull
   of 50 °C, which widens the cut's observed spread to 50–70 °C.
3. Methods searched and left unregistered: `braise` (the British breasts-braised-in-cider cards — BBC
   Food, ShootingUK, Countryside Alliance and South Yorkshire Food — are all one tradition, so no leaf
   can pass the source gate), `confit` of the breast (a Swedish olive-oil confit at 100 °C and an
   Austrian butter poach exist; the butter one is registered under `poach`), the breaded
   schnitzel/Kiev pan-fry variant (German and British cards exist, none fetched to recipe standard
   yet), and `smoker` (every smoked pheasant found is a whole bird, which belongs to
   `pheasant_whole`).
