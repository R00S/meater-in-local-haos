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
improvement_potential: 1599
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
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
- [Grill](./beef_liver-grill.md)
- [Pan Fry](./beef_liver-pan_fry.md)
- [Pan Sear](./beef_liver-pan_sear.md)

## Method survey (2026-12-13)

The survey asked the question the old file left open — is liver grilled, boiled or air fried anywhere — and the
answer is yes to two of the three, with fetched pages behind both. Truly `grill` is the method the cut image was
missing: Turkey (ciğer şiş), South Africa (braai) and Persia (jigar) all grill liver, and two northern European
pages print core temperatures for it. The air fryer is an appliance method with no tradition and four pages. The
one method the survey found and did **not** write up is boiling, which is how liver for pâté and leverpastej is
cooked; that is a real method and it is the reason `cooking_methods_researched` stays 0.

## Improvement potential

**1599** — the base for this category is 3455. The reading falls as the file gains data, so a lower number means less
is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 384 leaves (four, at the gate), 480 records (nineteen), 288 culinary groups (nine
labelled instances), 128 method descriptions, 64 preferred-temperature discussions (grill and air fryer), 128 leaf
behaviour, 32 safe temperature, 96 cut behaviour. **The cut still earns no row for verified cut-level preferred
temperatures**: the frontmatter bands are the app's convention, and the pan-fry leaf's warning that no source in it
prints a probe figure stands.

What is open, and where the next pass would gain most:

1. **Boiling for pâté is the method left unwritten**, and the flag stays 0 because of it.
2. **No Group A record in the grill leaf.** The cut profile names South Asian kitchens for grilled liver and the
   survey did not find a page there with a method and a time, so the claim is still unsourced under it.
3. **The 60 °C and the 71 °C pulls are 11 °C apart and both are fetched.** Grillfürst and Peter's Farm pull at
   58–62 °C, Girls Can Grill at 160 °F. The air-fryer leaf splits the same way. Nothing in the tree reconciles the
   two, and the split follows the country's safety rule rather than the meat.
4. **The pan-fry leaf still contradicts itself.** Its entries carry 60–66 °C and its table says no source states a
   temperature. The new grill leaf proves that liver pages can print figures; the pan-fry leaf has not been
   re-fetched to find one.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
