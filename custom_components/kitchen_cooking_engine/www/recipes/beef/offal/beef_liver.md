<!-- KCE:CUT
type: cut
slug: beef_liver
name: Beef Liver
name_sv: Nötlever
name_da: Okselever
category: beef
meat: cow
cut_type: Other / Offal
usda_safe_c: 71
usda_safe_f: 160
recommended_doneness: well_done
methods:
- air_fryer
- boil
- grill
- pan_fry
- pan_sear
doneness:
- name: medium
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 66
  max_f: 150
  usda_safe: false
- name: well_done
  target_c: 71
  target_f: 160
  min_c: 68
  min_f: 155
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
improvement_potential: 1183
cooking_methods_researched: 1 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-28
rest_time_min: 2
rest_time_max: 5
carryover_temp_c: 2
-->
# Beef Liver — Cut Overview

## Cut profile

Beef liver is the hepatic organ — a large, lobed, dark-chocolate-coloured mass of hepatocyte tissue with an extremely fine, smooth texture and a thin connective-tissue capsule (*Glisson's capsule*). It is one of the most nutrient-dense foods available: extremely high in iron (haem iron), vitamin A, B12, zinc, and copper. The intense metallic flavour, characteristic of the high iron and bile compound content, is reduced by soaking in milk for 30–60 minutes before cooking — a near-universal preparatory step in European traditions. Retail beef liver is sold as thin slices (6–10 mm), which is the correct format for pan frying. Fat content is very low; the thin slices have minimal carryover (1–2 °C) and must be pulled before the centre passes 65 °C to avoid chalky grey-brown dry meat.

## Styckesprofil

Nötlever är en klassiker i svensk husmanskost och en av de mest näringstäta styckdetaljerna, med höga halter av järn, vitamin A och B-vitaminer och mycket låg fetthalt. Konsistensen är mycket mör, nästan som smör, och smaken är särpräglad — ju yngre djur, desto ljusare lever och mildare smak, och den ljusa levern är den man helst väljer. Putsa bort alla hinnor före tillagning, annars bågnar skivorna i pannan och drar ihop sig. Stek eller grilla levern hårt för en smakrik yta men kort, så att kärnan fortfarande är rosa; den bästa levern har fortfarande rosa kärna, och när den är genomstekt har den redan börjat bli torr. Eftersom skivorna är tunna är eftervärmningen bara 1–2 °C.

## Research files by cooking method

- [Air Fryer](./beef_liver-air_fryer.md)
- [Boil](./beef_liver-boil.md)
- [Grill](./beef_liver-grill.md)
- [Pan Fry](./beef_liver-pan_fry.md)
- [Pan Sear](./beef_liver-pan_sear.md)

## Method survey (2026-12-13)

The survey asked the question the old file left open — is liver grilled, boiled or air fried anywhere — and the
answer is yes to all three, with fetched pages behind each. Truly `grill` is the method the cut image was missing:
Turkey (ciğer şiş), South Africa (braai) and Persia (jigar) all grill liver, and two northern European pages print
core temperatures for it. The air fryer is an appliance method with no tradition and four pages. Boiling, the
method the survey found last and wrote up now, is how liver for pâté and leverpastej is cooked: five fetched
pages from Polish, Russian, Swedish and Greek kitchens, with the liver in the water from 8 to 40 minutes.

That was the last method the survey found, so `cooking_methods_researched` is set to 1. The flag says the method
survey is finished, not that the research is: the boil leaf carries no Group A and no Group C record, and no page
in it states a core temperature for the liver itself.

## Improvement potential

**1183** — the base for this category is 3455. The improvement potential falls as the file gains data, so a lower number means less
is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 480 leaves (five, at the gate), 768 records (twenty-four), 352 culinary groups
(eleven labelled instances), 160 method descriptions, 96 preferred-temperature discussions (grill, air fryer and
boil), 160 leaf behaviour, 32 safe temperature, 96 cut behaviour. **The cut still earns no row for verified
cut-level preferred temperatures**: the frontmatter bands are the app's convention, and the pan-fry leaf's warning
that no source in it prints a probe figure stands.

What is open, and where the next pass would gain most:

1. **No core temperature for boiled liver exists in five fetched pages.** Marianski times 1 cm slices at 90 °C for
   8–10 minutes, Gastronom.ru boils 8 cm pieces for 30–40 minutes, and neither prints a liver figure. The leaf says
   so instead of borrowing the 68–70 °C its sausage reaches or the 80 °C its baked pastej reaches.
2. **No Group A record in the grill leaf, and none in the boil leaf either.** The cut profile names South Asian
   kitchens for grilled liver and the survey did not find a page there with a method and a time, so the claim is
   still unsourced under it.
3. **The 60 °C and the 71 °C pulls are 11 °C apart and both are fetched.** Grillfürst and Peter's Farm pull at
   58–62 °C, Girls Can Grill at 160 °F. The air-fryer leaf splits the same way. Nothing in the tree reconciles the
   two, and the split follows the country's safety rule rather than the meat.
4. **The pan-fry leaf still contradicts itself.** Its entries carry 60–66 °C and its table says no source states a
   temperature. The new grill leaf proves that liver pages can print figures; the pan-fry leaf has not been
   re-fetched to find one.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
