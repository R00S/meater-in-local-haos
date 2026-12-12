<!-- KCE:CUT
type: cut
slug: meatloaf
name: Meatloaf
name_sv: Köttfärslimpa
name_da: Farsbrød
category: beef
meat: cow
cut_type: Ground
usda_safe_c: 71
usda_safe_f: 160
recommended_doneness: done
methods:
- oven_roast
doneness:
- name: done
  target_c: 71
  target_f: 160
  min_c: 71
  min_f: 160
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
improvement_potential: 2751
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 10
rest_time_max: 15
carryover_temp_c: 5
-->
# Meatloaf — Cut Overview

## Cut profile

Meatloaf is a free-formed loaf of seasoned, bound ground meat (typically beef alone or a beef-pork-veal blend) baked in a moderate oven until cooked through. Structurally it is a colloid of ground muscle held by a panade (bread or breadcrumbs soaked in milk or stock) and bound with egg; the panade is critical because it absorbs and re-releases moisture during the bake, preventing the dry, dense loaf that pure meat-plus-egg produces. Oven temperatures of 175–190 °C give enough time for the centre to reach safe temperature without over-rendering the surface. Carryover is significant — 5–8 °C in a typical 1 kg loaf — because the loaf shape stores heat well; a 5–10 minute rest is mandatory both for carryover and for the proteins to re-absorb expressed liquid.

## Styckesprofil

Köttfärslimpa är en klassiker i svensk husmanskost, serverad med brunsås, kokt potatis, gröna ärtor och lingonsylt. Limpan binds av ströbröd som svällts i mjölk och ett ägg — motsvarigheten till den panade som används internationellt — och bindningen är avgörande: den håller kvar vätska under gräddningen och ger en saftig limpa i stället för en torr och kompakt. Färsen har ingen kollagenstruktur att bryta ner, så målet är att få igenom värmen till 70 °C enligt Livsmedelsverket utan att ytan torkar ut; en medelvarm ugn i 45–60 minuter är den vanliga svenska modellen. Eftervärmningen är betydande, 5–8 °C i en limpa på omkring ett kilo, och limpan behöver vila 5–10 minuter innan den skärs så att köttsaften hinner sugas tillbaka.


## Swedish safety temperature — Livsmedelsverket

Livsmedelsverket: "För att vara genomstekt ska köttfärs ha nått 70 graders
innertemperatur" — the colour of the meat is not a safe guide
([köttfärs](https://www.livsmedelsverket.se/matvanor-halsa--miljo/matsvinn/svinnkoll/kottfars)).
The frontmatter keeps USDA's 71 °C because the temperature model is built on it;
the Swedish `## Styckesprofil` states the Swedish 70 °C, as a Swedish cook will
follow Livsmedelsverket rather than USDA.

## Research files by cooking method

- [Oven Roast](./meatloaf-oven_roast.md)
## Improvement potential

**2751** — the base for this category is 3455. The reading falls as the file gains data, so a lower number means less
is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 96 leaf (one, at the gate), 128 records (four), 64 culinary groups (two labelled
instances), 32 method description, 32 numeric temperature section, 32 leaf behaviour, 64 cut temperatures, 32 safe
temperature, 96 cut behaviour (both profiles reason across the 68–72 °C pull, the 5–8 °C carryover and the chalky
slice above 72 °C).

What is open, and where the next pass would gain most:

1. **One leaf for the whole cut.** The loaf is baked in an oven and nothing else here is written up: no smoker, no
   slow cooker, no air fryer, no pressure cooker, and `cooking_methods_researched` stays 0 because none of those
   questions has been asked. A loaf is a shape, not a method, which is why this cut has the most leaves owed in the
   ground folder.
2. **No Group A and no Group C record anywhere.** The four records are American, Swedish and British books. A
   spiced minced-meat loaf exists in several Group A and C kitchens and none of it is in this file.
3. **The 68–72 °C pull has no fetched page behind it.** All four records are book citations from an earlier pass and
   none was re-verified against the printed page in this pass; the cavernous carryover band they report (5–8 °C)
   is exactly what a fetched, probed loaf page would settle.
4. **The leaf never states an oven temperature against a loaf size.** 175–190 °C is in the profile; the four records
   spread 60–80 minutes over loaves from 700 g to 1.1 kg and nobody gives minutes per 500 g.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
