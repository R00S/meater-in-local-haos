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
- slow_cooker
- smoker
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
improvement_potential: 1983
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
- [Slow Cooker](./meatloaf-slow_cooker.md)
- [Smoker](./meatloaf-smoker.md)

## Method survey (2026-12-13)

A fetched survey of what is actually done with a meatloaf found three methods worth a leaf: the oven it is baked
in, the slow cooker and the smoker. The first two leaves were written in this pass from ten fetched pages, and
both are American to the last record. The survey also found a fourth method that is **not** in the tree: the
fetched Rachel Cooks page links its own air-fryer meatloaf version, so an air-fryer loaf exists as a written
recipe. That single method is the reason `cooking_methods_researched` is still 0 — the survey is finished but one
found method has no leaf yet, and the flag means "nothing found and nothing left", not "most of it done".

## Improvement potential

**1983** — the base for this category is 3455. The reading falls as the file gains data, so a lower number means less
is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 288 leaves (three, at the gate), 448 records (fourteen), 128 culinary groups (four
labelled instances), 96 method descriptions, 96 preferred-temperature discussions, 96 leaf behaviour, 64 cut
temperatures, 32 safe temperature, 96 cut behaviour.

What is open, and where the next pass would gain most:

1. **The air-fryer loaf, and nothing else in the method tree.** The survey named it and did not write it. Everything
   already in the tree — oven, slow cooker, smoker — is covered.
2. **No Group A and no Group C record anywhere.** Fourteen records now, and every one of them is American or
   British. A spiced minced-meat loaf exists in several Group A and Group C kitchens and none of it is in this file.
3. **No record states minutes per 500 g.** The smoker leaf spans 70 minutes to 4 hours on loaves of 700 g to 1.2 kg
   because pit temperature, not weight, is what its pages vary. The oven leaf has the same hole.
4. **The 155 °F pull in the slow-cooker leaf sits below the USDA floor.** America's Test Kitchen pulls at 155 °F and
   broils afterwards; the other four pages pull at 160–170 °F. The file records the contradiction and does not
   resolve it.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
