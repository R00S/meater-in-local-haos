<!-- KCE:CUT
type: cut
slug: roe_deer_shoulder
name: Roe Deer Shoulder
name_sv: Rådjursbog
name_da: Rådyrbov
category: game
meat: roe_deer
cut_type: Roe Deer
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: pulled
methods:
- braise
- oven_roast
- slow_cooker
doneness:
- name: pulled
  target_c: 93
  target_f: 200
  min_c: 88
  min_f: 190
  max_c: 96
  max_f: 205
  usda_safe: true
  recommended: true
improvement_potential: 2095
cooking_methods_researched: 1 # Surveyed 2026-12-05 in Swedish, German, French, Austrian, English, Danish and Norwegian. braise, slow_cooker and oven_roast are registered with a leaf each; pressure cooking and grilling were searched in-language and produced no citable recipe, so neither is registered.
quality_assessed: 2026-12-05
rest_time_min: 10
rest_time_max: 20
carryover_temp_c: 2
-->
# Roe Deer Shoulder — Cut Overview

## Cut profile

The shoulder — *bog* in Swedish, *Blatt* or *Schulter* in German, *épaule* in French, *bov* in Danish
— is the upper front leg of the roe deer, taken off whole with the blade bone in or boned and cubed.
It is the most worked muscle group on a small animal and the toughest cut it yields: dense bundles of
fibre laced with collagen around the shoulder blade, very little internal fat, and a size (0.6–1.5 kg)
that makes it useless as a normal roasting joint but ideal for a pot. Swedish hunters cut it into
stewing pieces without ceremony — Jägareförbundet's own cutting instruction for roe deer is simply to
cut the shoulders off and use them for a hearty stew.

Every tradition that cooks it gives it long, wet heat. The Swedish versions use red wine, dried
mushrooms, blackcurrant jelly and cream; the German version braises it in elderflower and pear juice;
the Austrian one in a litre of red wine with juniper, pork belly and plum butter; the French one
marinates it in wine and turns it into a *civet*; and Hank Shaw's Senegalese treatment roasts it
covered at 93 °C for five hours with tamarind and chilli. Two exceptions exist and both are in the
leaves: a boned shoulder roasted dry at 80 °C in a German oven, and the American crock pot, which holds
the joint just under a simmer for seven to nine hours. The one thing the sources agree on is that the
shoulder is never served pink **unless it is that low, dry oven** — everywhere else it is cooked until
the collagen has gone, by time and texture rather than by a medium-rare band.

## Styckesprofil

Rådjursbogen är frambenets övre del — bogbladet med sitt kött, hel eller urbenad och tärnad. Det är
den mest arbetade muskelgruppen på ett litet djur och den segaste detaljen: täta fiberbuntar med
bindväv kring bogbladet och nästan inget insprängt fett. Svenska jägare styckar den rakt av till
grytbitar — Jägareförbundets egen styckningsbeskrivning för rådjur säger kort och gott att bogarna
skärs bort och används till en mustig gryta.

Alla traditioner som lagar bogen ger den lång, fuktig värme. Svensk hemma-mat lagar den i rödvin med
torkad karljohan, svarta vinbärsgelé och grädde, tyskarna bräserar i fläder- och päronjuice,
österrikarna i en liter rödvin med enbär, fläsk och plommonmos, och den franska varianten marineras i
vin och blir en civet. Undantagen finns i löven: en urbenad bog som ugnssteks torrt i svag ugnsvärme,
och den amerikanska slow cookern som håller bogen strax under sjudning i sju till nio timmar. Bogen
serveras aldrig rosa utom vid den låga, torra ugnsstekningen — annars ska den koka tills bindväven har
smält, vilket man känner på att köttet faller isär, inte mäter sig till i en rosa temperatur. Låt
grytan stå 10–20 minuter innan servering så att fettet lägger sig och skyen samlar sig.

## Behaviour across temperatures

| Core temperature | What the meat does |
|---|---|
| 60–70 °C | Muscle fibres have set but the collagen around the blade is still intact: the shoulder is cooked and simultaneously tough. This is the mistake the cut punishes, and the band a dry roast has to be stopped inside. |
| 75–85 °C | Collagen begins to hydrolyse into gelatine; the meat slices but still resists. Several German and Austrian braises run 2.5 hours to reach this stage, and the low oven sits here deliberately. |
| 88–96 °C | The band the braises aim for. The fibres separate with a fork, the seams turn to gelatin and the sauce thickens on its own. Hank Shaw's covered 93 °C oven and the slow-cooker sources both finish here. |
| Above 96 °C | The meat shreds rather than slices, and the smaller pieces disintegrate before the thicker ones are done. |

## Temperature evidence

Not a consensus table: no leaf in this cut holds three numeric sources, so `RECIPE_ANALYSIS_TOR.md`
does not allow one to be written. What the fetched sources state is this:

| Source | Treatment | Doneness reference |
|---|---|---|
| Land, Katarina Ekeström (SE) | Rådjursbog 1 kg, red wine, mushrooms, cream | "puttra på låg värme i ett par timmar" — no temperature |
| Chefkoch.de, Rehschulter mit Holundersauce (DE) | 1 kg shoulder, 160 °C, covered | 1.5–2 h — no temperature in the recipe |
| austria.info (AT) | Braised roe deer shoulder, 180 °C | 2.5 h — no temperature |
| Le Chasseur Français (FR) | 1.2 kg shoulder, civet, simmered covered | 2 h 30 — no temperature, "le civet doit être fondant" |
| eat.de (DE) | Boned shoulder, dry roast at 80 °C fan | 55 °C medium / 65 °C well done |
| honest-food.net, Hank Shaw (US) | Slow-cooked deer shoulder, Senegalese style | 93 °C oven, 3–10 h, "meat lifts off the bone" |
| The Wild Game Gourmet (US) | Slow cooker, LOW 7–9 h | fork-tender, no figure |

**Representative coding value**: 93 °C, pulled. The single measured figure in the corpus belongs to the
exception, not the rule — the low dry oven's 55 °C — and it is recorded in the oven-roast leaf rather
than folded into the `pulled` band the app uses.

## Prominent recipes

### Svamp- och bärdoftande viltgryta (Katarina Ekeström, Sweden)
**Source**: Land; https://www.land.se/recept/a/svamp-och-bardoftande-viltgryta (fetched 2026-12-04; re-checked HTTP 200 2026-12-05) · **Serves** 4
1 kg cubed shoulder browned and sweated with onion, carrot and celery for 15 minutes, then red wine,
game stock, blackcurrant jelly, dried cep and thyme; simmered low "a couple of hours", ideally rested
overnight, finished with cream and crisp bacon.

### Rehschulter mit Holundersauce (Chefkoch, Germany)
**Source**: Chefkoch.de; https://www.chefkoch.de/rezepte/1007011205844396/Rehschulter-mit-Holundersauce.html (fetched 2026-12-04) · **Serves** 4
1 kg shoulder rubbed with thyme, juniper, pepper, coriander and salt, browned 5 minutes per side,
braised covered at 160 °C for 1.5–2 hours on a bed of onion and soup vegetables with elderflower and
pear juice and a teaspoon of honey; the sauce is thickened from the roasting residues.

### Braised roe deer shoulder (Clemens Grabmer, Austria)
**Source**: austria.info; https://www.austria.info/en-gb/recipes/braised-roe-deer-shoulder/ (fetched 2026-12-04; re-checked HTTP 200 2026-12-05) · **Serves** 4
Shoulder seared in lard with root vegetables, pork belly and tomato purée, deglazed with a litre of
red wine, with juniper, allspice, lingonberries and plum butter, braised about 2.5 hours at 180 °C and
finished with a cornflour and port sauce. Served with rye-bread dumplings.

### Civet de chevreuil aux légumes de printemps (Isabelle Leca, Fédération des Chasseurs du Loir et Cher, France)
**Source**: Le Chasseur Français; https://www.lechasseurfrancais.com/recettes/recette-civet-de-chevreuil-aux-legumes-de-printemps-148669.html (fetched 2026-12-05) · **Serves** 6
1.2 kg shoulder (or haunch) marinated 12–24 hours in 75 cl red wine with carrot, onion, garlic, celery,
thyme and bay, then browned, floured and simmered covered 2 h 30 with the filtered marinade and whole
new turnips; finished with parsley and served with steamed potatoes. "Le civet doit être fondant."

## Names for this cut in other languages

| Language | Term | Source |
|---|---|---|
| Swedish | rådjursbog; bog | Land, "Svamp- och bärdoftande viltgryta" — ingredient line "1 kg rådjursbog"; Jägareförbundet's cutting instruction uses *bog* for the shoulders |
| German | Blatt (Schulterblatt); retail Schulter | DJV, Wild auf Wild — "Mit Blatt wird das Schulterblatt bezeichnet"; https://www.wild-auf-wild.de/kuechentipps/verwertbare-teilstuecke |
| German | Rehschulter | Fleisch24 — https://www.fleisch24.at/wild/reh/ |
| Danish | bov ("Rådyr bov m/ben") | Klosterhedens Vildt — https://klosterhedensvildt.dk/intro/produkliste |
| French | épaule | Académie du Goût — "le cuissot ou l'épaule peuvent être préparés en civet"; https://www.academiedugout.fr/ingredients/chevreuil_546 |
| French | épaule (recipe) | Le Chasseur Français — "1,2 kg d'épaule ou de cuissot de chevreuil (en morceaux)" |

**Evidence and caveats.** The Swedish row is taken from the ingredient line of a fetched recipe, not
from a butchery chart: no fetched Swedish source defines *rådjursbog* with cutting lines, so the row
records the word as the trade uses it rather than as a styckdetalj definition. German *Blatt* is the
shoulder blade proper and *Schulter* the retail joint; Danish *bov* and French *épaule* are the
butchers' names on the pages cited. Norwegian and Finnish names were not verified in this pass and are
therefore not written down.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Braise | `roe_deer_shoulder-braise.md` | ✅ 5 sources, 5 traditions (SE, DE, AT, FR, US), 0 numeric — analysis gate not met (2026-12-05) |
| Slow Cooker | `roe_deer_shoulder-slow_cooker.md` | ⚠️ 3 sources (US, UK, NZ), 0 numeric — one short of the collection gate (2026-12-05) |
| Oven Roast | `roe_deer_shoulder-oven_roast.md` | ⚠️ stub — 1 source (DE), one partial numeric figure; **new method 2026-12-05** |

## Improvement potential

2095

### Improvement priorities

1. **No leaf has three numeric sources.** The whole cut has exactly one measured figure — eat.de's
   55 °C/65 °C core table for the low dry oven. The braise and the slow cooker are cooked by texture
   in every tradition fetched, which is the finding, but a Swedish or German source that probes a
   braised shoulder would let the braise leaf open its consensus.
2. **Fill the oven-roast and slow-cooker leaves.** Oven roast needs three more traditions (a Swedish or
   Danish low-oven shoulder is the likeliest); slow cooker needs one more, and a German or Scandinavian
   crock-pot source from an edited site — the forum recipes on wunderkessel.de and slowcooker.de are
   real cooking but not citable.
3. **Methods searched and not registered:** `pressure_cooker` (no citable roe deer or venison shoulder
   recipe found in German or English), `grill` (the shoulder is never grilled in any tradition fetched)
   and `smoker` (nothing for this cut). They stay out of `methods:` rather than being guessed in.
4. **Groups A and C are absent** from every leaf. Roe deer is a European species, and in-language
   searches in Japanese, Chinese, Arabic and Turkish found no treatment of this cut — recorded as a
   search finding, not claimed as a wall.
5. **Group D is thin.** Swedish sources appear in the braise leaf and in this file's prominent recipes,
   but no Norwegian or Finnish shoulder recipe was verified; the Norwegian pages consulted were
   rate-limited.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
