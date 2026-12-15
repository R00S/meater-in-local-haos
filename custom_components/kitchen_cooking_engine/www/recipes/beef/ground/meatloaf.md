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
- air_fryer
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
improvement_potential: 1567
cooking_methods_researched: 1 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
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

- [Air Fryer](./meatloaf-air_fryer.md)
- [Oven Roast](./meatloaf-oven_roast.md)
- [Slow Cooker](./meatloaf-slow_cooker.md)
- [Smoker](./meatloaf-smoker.md)

## Method survey (2026-12-13)

A fetched survey of what is actually done with a meatloaf found four methods worth a leaf: the oven it is baked
in, the slow cooker, the smoker and the air fryer. The oven and slow-cooker leaves came first, the smoker and the
slow cooker were written from ten fetched pages in the pass before this one, and the air fryer — found through
the Rachel Cooks page's own air-fryer version — is written now from six fetched pages. That was the last method
the survey found, so `cooking_methods_researched` is set to 1.

What the leaf does not change is the coverage: all four leaves are American or British, and this cut has no
Group A and no Group C record anywhere. The flag says the method survey is finished; it does not say the
research is.

## Improvement potential

**1567** — the base for this category is 3455. The improvement potential falls as the file gains data, so a lower number means less
is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 384 leaves (four, at the gate), 640 records (twenty), 160 culinary groups (five
labelled instances), 128 method descriptions, 128 preferred-temperature discussions, 128 leaf behaviour, 64 cut
temperatures, 32 safe temperature, 96 cut behaviour.

What is open, and where the next pass would gain most:

1. **No Group A and no Group C record anywhere.** Twenty records now, and every one of them is American or
   British. A spiced minced-meat loaf exists in several Group A and Group C kitchens and none of it is in this file.
   This is the biggest single gap left, and it is a research gap, not a method gap.
2. **Only one of the four leaves states minutes per pound.** Tasty Oven's air-fryer page gives 25–27 minutes for a
   1 lb loaf and 40–47 minutes for a 2 lb loaf; the smoker, slow-cooker and oven leaves give no time per weight at
   all, because pit and pot temperature is what their pages vary.
3. **The 155 °F pull in the slow-cooker leaf sits below the USDA floor.** America's Test Kitchen pulls at 155 °F and
   broils afterwards; the other four pages pull at 160–170 °F. The file records the contradiction and does not
   resolve it.
4. **The air-fryer leaf has no probe figure for thickness.** Six pages, one table of weights, and no page says how
   the pull moves when the loaf is 1 inch thick instead of 3.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
