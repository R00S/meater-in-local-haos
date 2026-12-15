<!-- KCE:CUT
type: cut
slug: pheasant_whole
name: Whole Pheasant
name_sv: Hel fasan
name_da: Hel fasan
category: poultry
meat: pheasant
cut_type: Pheasant
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: safe
methods:
- braise
- grill
- oven_roast
- poach
- smoker
- sous_vide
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
  max_c: 86
  max_f: 187
  usda_safe: true
improvement_potential: 1086
cooking_methods_researched: 1 # Surveyed 2026-12-04, 2026-12-06 and again 2026-12-06 in English, German, Austrian, Swedish, Danish, French, Italian, Greek, Czech, Hungarian, Finnish and Japanese. Leaves: braise, oven_roast, smoker, grill, poach and sous_vide. Pan sear belongs to the breast cut and confit to pheasant_leg, which was split out of this one. Searched and not registered: steam (no published whole-bird recipe found in any language), slow_cooker (four American crockpot recipes found, all one tradition, so no leaf can meet the diversity rule), pressure_cooker (the French cocotte-minute pages give a time only and the American page joints the bird first) and charcoal_grill (no whole-bird source with its own coal schedule). Third pass, 2026-12-06: Hungarian (fácánleves, füstölt egész fácán), French (faisan au pot), Russian (фазан на мангале), Polish, Czech and Turkish (sülün) added to the survey; poach gained the French pot-au-feu and the Hungarian broth, smoker gained a German whole-bird smoke and lost its duplicate American entry.
quality_assessed: 2026-12-06
rest_time_min: 10
rest_time_max: 15
carryover_temp_c: 3
-->
# Whole Pheasant — Cut Overview

## Cut profile

A whole pheasant is a 0.8–1.5 kg bird with two incompatible halves: a small, lean breast that is done
at 63–70 °C, and legs and thighs wrapped in collagen and tendons that are only pleasant at 80 °C or
after a long braise. No single oven temperature solves that, and every tradition in this file answers
it differently — bacon over the breast, a brine, a pot with a lid, or taking the bird apart and cooking
each half its own way.

The bird also has less fat under the skin than a chicken, so it dries faster, and its skin tears more
easily. Swedish and British sources add fat on the outside (butter inside the cavity, bacon or pancetta
over the breast, basting); French sources braise it with cabbage and cream; Danish sources pot-roast it
with bacon and finish the sauce with cream and redcurrant jelly; American sources brine it for hours
and roast it hot. Age matters too: an old cock bird needs hanging and long cooking, a pen-reared hen is
mild and cooks in half an hour.

## Styckesprofil

En hel fasan är en fågel på 0,8–1,5 kilo med två oförenliga halvor: ett litet, magert bröst som är
klart vid 63–70 grader, och lår och klubbor som är inbäddade i bindväv och senor och bara blir trevliga
vid 80 grader eller efter en lång brässering. Ingen ugnstemperatur löser det, och varje tradition i den
här filen svarar olika — bacon över bröstet, en lag, en gryta med lock, eller att man delar fågeln och
tillagar varje halva för sig.

Fågeln har också mindre fett under skinnet än en kyckling, så den torkar snabbare, och skinnet
spricker lättare. Svenska och brittiska källor lägger till fett på utsidan — smör i håligheten, bacon
eller pancetta över bröstet, ösning — franska källor bräserar den med kål och grädde, danska källor
grytsteker den med bacon och avslutar såsen med grädde och ribsgelé, och amerikanska källor lagar den i
saltlag i timmar och steker den sedan hett. Åldern spelar roll: en gammal tupp behöver hängning och lång
tillagning, en uppfödd höna är mild och klar på en halvtimme.

## Behaviour across temperatures

| Core temperature | What the bird does |
|---|---|
| 60–65 °C breast | Pink and juicy; the legs at this point are still tough and slightly bloody at the bone. British sources give 63 °C for a cock breast and 60 °C for a hen. |
| 70 °C breast | White through, still moist if rested. Swedish Tasteline pulls here. |
| 68–71 °C thigh | Hank Shaw's target for a brined roast: "about 155 to 160 °F", juices running clear. |
| 74 °C breast | USDA's safe minimum for game birds; the breast is dry at the thin end. |
| 80–82 °C leg | Where the leg collagen finally gives — BBC Food asks for 80–82 °C in the leg of a roasted bird, and confit and braises reach it by time rather than by oven. |

## Temperature evidence — the consensus gate is not met

This is not a `## Temperature consensus` table: no source in any of the six leaves states both a
pull temperature and a numeric final serving temperature, so the analysis gate in
`RECIPE_ANALYSIS_TOR.md` is not met and the table below records what the sources actually say.

| Source | Country | Figure | Method |
|---|---|---|---|
| BBC Food, roast pheasant | UK | breast 63 °C cock / 60 °C hen; leg 80–82 °C | 190 °C roast |
| Hank Shaw, roast | US | thigh 68–71 °C | Brined, 260 → 175 °C roast |
| OÖ Landesjagdverband, grilled | AT | breast 60 °C, a stated maximum | indirect grill, finished in foil |
| FIRE&FOOD, grilled | DE | core 72 °C | 160 °C indirect, beer-can stand |
| Project Upland, smoked | US | breast 160 °F; legs 180–190 °F | 180 → 275 °F smoker |
| Bradley Smoker Europe, smoked | DE | core 72 °C | cold smoke 3 h, then 160 °C |
| Waldemar Thomas, roast | DE | no figure; fixed 10 + 10 + 20 minutes | 220 °C roast |
| Martina Willmann, roast | AT | no figure; about 45 minutes | 200 °C roast |
| Danish pot-roast sources (Madens Verden, Arla) | DK | no figure; time and "slightly pink is ideal" | Pot roast, cream |
| USDA FSIS | US | 74 °C | Safety minimum |

The sources agree that the breast is served in the 60s and the legs either pushed past 80 °C or
braised separately. That is the documented structural conflict of the cut, not a range to average;
the app recommends the 74 °C safe band for the breast.

## Safety

USDA treats game birds as poultry: 74 °C measured in the innermost part of the thigh and wing and the
thickest part of the breast. The Danish and Swedish pot-roast sources give no figure at all, and the
British ones give figures below the American minimum, which is a documented disagreement rather than a
recommendation to undercook.

## Prominent recipes

### Roast pheasant and bread sauce (BBC Food, UK)
**Source**: BBC Food; https://www.bbc.co.uk/food/recipes/roast_pheasant_and_bread_70943 (fetched 2026-12-04) · **Serves** 4
2 pheasants coloured on the leg sides 3–5 minutes and on the breast 2–3 minutes in oil and butter,
then roasted at 190 °C for 30 minutes, turning halfway. **Breast 63 °C for a cock and 60 °C for a hen;
leg 80–82 °C.** Served with bread sauce.

### Brined roast pheasant with sage, pancetta and Marsala (delicious., UK)
**Source**: delicious. magazine; https://www.deliciousmagazine.co.uk/recipes/brined-roast-pheasant-with-sage-pancetta-and-marsala-gravy (fetched 2026-12-04) · **Serves** 4
2 birds brined 6 hours in salt, sugar, juniper and bay, stuffed with butter and sage, roasted 15
minutes at 240 °C then 15 minutes at 200 °C with pancetta laid over the breasts, **to 65 °C in the
breast**; finished with a Marsala gravy.

### Simple roast pheasant, 8-hour brine (Hank Shaw, US)
**Source**: honest-food.net; https://honest-food.net/roast-pheasant-recipe (fetched 2026-12-04) · **Serves** 6
2 birds brined 4–8 hours, dried in the fridge, roasted 15 minutes at 260 °C and then 30–45 minutes at
175 °C, **to a thigh temperature of about 68–71 °C** with clear juices; rested 10–15 minutes.

### Ausgelöster Fasan vom Grill (Rupert J. Pferzinger / OÖ Landesjagdverband, Austria)
**Source**: OÖ Landesjagdverband; https://www.ooeljv.at/home/rund-um-die-jagd/wildbret-rezepte/rezepte-von-fasan-rebhuhn/ausgeloester-fasan-vom-grill (fetched 2026-12-06) · **Serves** 4
Boned like a chicken, brined one hour (60 g salt and 30 g sugar per litre), seared hard and finished
wrapped in foil over indirect heat with thyme, garlic and butter, to a core the source caps at
**60 °C**; legs sliced thin, breasts halved lengthways.

### Grydestegt fasan med bacon og vildtsovs (Madens Verden, Denmark)
**Source**: Madens Verden; https://madensverden.dk/grydestegt-fasan/ (fetched 2026-12-04) · **Serves** 4
2 birds filled with parsley butter, wrapped in bacon and browned, then simmered covered about an hour
with port, stock, onion, parsley root and thyme; the sauce is finished with redcurrant jelly, cream and
a little apple vinegar.

## Names for this cut in other languages

| Language | Term | Source |
|---|---|---|
| German | Fasan im Ganzen | Wald-Gut — "Fasan im Ganzen pro Stück"; https://wald-gut.at/fasan |
| Danish | hel fugl; "Fasan plukket" (whole, plucked) | Alt om Jagt — "Fasan kan tilberedes som hel fugl, som bryst eller med lårene"; https://altomjagt.dk/opskrifter-og-tilberedning/fasan-opskrift-efteraar-laekker |
| French | faisan entier | Avigros — "son faisan entier ou en découpe"; https://www.avigros.fr/details-le+faisan-109 |
| Greek | φασιανός; *fasianos sti skhara* (φασιανός στη σχάρα), grilled pheasant | Greek Boston — "Greek Grilled Pheasant (Fasianos sti Skhara)"; https://www.greekboston.com/food/grilled-pheasant-recipe |
| Swedish | helstekt fylld fasan (whole, stuffed) | slimminge.eu — "Helstekt fylld Fasan"; http://www.slimminge.eu/jakt/recept/r_fasan1.html |
| Japanese | キジ (kiji), 雉肉 (kijiniku) — the bird and its meat | note.com, けもの道の狩猟ノート — "キジ肉の和風レシピ" and "キジ鍋"; https://note.com/kemono_hunters/n/nb91f720db1d9 |

The exact Danish retail string "hel fasan" was **not** verified; the sources say "hel fugl" and
"Fasan plukket", so those are what is recorded. That Danish reference is also weaker than it looks:
Alt om Jagt discloses that its texts are largely written with AI, so it is used here only as a
statement of the Danish wording and never as a recipe source.

## Research files by cooking method

- [Braise](./pheasant_whole-braise.md)
- [Grill](./pheasant_whole-grill.md)
- [Oven Roast](./pheasant_whole-oven_roast.md)
- [Poach](./pheasant_whole-poach.md)
- [Smoker](./pheasant_whole-smoker.md)
- [Sous Vide](./pheasant_whole-sous_vide.md)

## Improvement potential

1086

**Improvement potential set 2026-12-06:** 1 270 → **1 086**. Three scored changes in `pheasant_whole-poach.md`, which
took the French *faisan au pot* and the Hungarian *fácánleves*: two human-created recipes at 32 each, one
new culinary group (Group D, 32), and the leaf moving from a stub (8) to a finished leaf (96) — 184 points
in all. `smoker` stayed at five recipes and two groups, so its swap of a duplicate American source for a
German one changed nothing arithmetically. `pheasant_whole-sous_vide.md` remains the cut's one stub.

### Improvement priorities

1. The grill leaf holds four traditions and **all four are Group B** — Austrian, German, American and
   Greek, the last listed in Group B by the project's own definition. Groups A, C and D were searched
   again on 2026-12-06 in Russian (фазан на мангале, фазан на гриле), Polish (bażant z grilla), Czech
   (bažant na grilu), Turkish (sülün) and Hungarian and returned no grilled whole bird with
   quantities. This is now the cut's biggest structural gap and it is a search result, not a wall.
2. **The smoker leaf's duplicate tradition is gone** (third pass, 2026-12-06): Bradley Smoker
   Europe's German whole-bird smoke was re-read, the earlier "cold smoke only" verdict was a partial
   reading of a page that does go on to 160 °C and 72 °C, and with a fifth tradition in hand the
   second American entry was removed rather than excused. Five sources, five traditions. What is still
   thin there is shape rather than diversity: the Swedish entry documents the ingredient without a
   method, and the British one smokes breasts. A Swedish or Danish page that actually smokes a whole
   bird would finish that leaf.
3. No leaf states a numeric source that gives both a pull temperature and a numeric serving
   temperature, so none opens a `## Temperature consensus`. The measured figures the cut does hold —
   60 °C for a boned grilled bird, 72 °C for a German beer-can bird and 72 °C in the German smoke,
   160/180–190 °F in the American smoker and 68–71 °C in Hank Shaw's thigh — are pulls, not serving
   temperatures, and are not averaged here.
4. Culinary Groups A and C are empty in all six leaves, with the in-language searches that found
   nothing logged in each rather than presented as a wall.
5. **`poach` cleared its collection floor on the third pass** — the French *faisan au pot* and the
   Hungarian *fácánleves* took it from two sources to four, from two traditions to four and added
   Culinary Group D. **`sous_vide` is still a two-source partial** (US, DE) and is the one leaf below
   the floor. Everything checked on 2026-12-06 cooks parts rather than the bird: Forsmag and gastromad
   (DK), sousvide20 (DK), Feeders (SE), Stefan Gourmet (NL), sousvidetools and Great British Chefs
   (UK) all bag breasts or breasts-and-legs; Food Perestroika's *Pheasant Galitzin* bags two whole
   birds, but boned, stuffed and rolled, which is a ballotine rather than a whole bird under this
   leaf's question, so it is logged rather than counted. A genuine whole-bird sous-vide page in any
   language remains the cheapest single improvement on this cut.
6. **Searched and deliberately not registered (2026-12-06):** `slow_cooker` (four American crockpot
   whole-bird recipes, one tradition only), `pressure_cooker` (the French cocotte-minute pages give a
   time with no recipe, and the American pressure-cooker page joints the bird before cooking) and
   `charcoal_grill` (no whole-bird source publishes its own coal schedule; the grill leaf already
   covers the ember-and-indirect-heat traditions). A Hungarian whole-bird smoke on a kamado
   (grillreceptek.hu, 120–130 °C then 200 °C to 74 °C breast / 80 °C leg) was read today and not
   used: its author is a content brand on an affiliate shop site rather than a named cook, which does
   not clearly clear the source-selection bar, and the leaf it would have entered had one free slot
   that the German source filled.

### State of the cut — 2026-12-06 (third pass)

Six leaves, six methods, and `methods:` still equals the leaves exactly. Two real moves this pass:
`poach` is no longer a partial (4 sources / 4 traditions, Group B+D), and `smoker` lost a
same-tradition duplicate and gained the German whole-bird smoke that the previous pass had rejected on
an incomplete reading. What did not move: the grill leaf is still four Group B traditions, Groups A and
C are still empty everywhere, no leaf can open a temperature consensus, and `sous_vide` is still a
two-source partial. Those four are search results recorded with the searches behind them, not
assertions.
