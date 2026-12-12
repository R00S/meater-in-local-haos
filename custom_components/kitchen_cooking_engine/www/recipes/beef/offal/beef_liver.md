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
improvement_potential: 2399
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

- [Pan Fry](./beef_liver-pan_fry.md)
- [Pan Sear](./beef_liver-pan_sear.md)
## Improvement potential

**2399** — the base for this category is 3455. The reading falls as the file gains data, so a lower number means less
is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 192 leaves (two at the gate), 288 records (nine), 192 culinary groups (six
labelled instances), 64 method descriptions, 64 leaf behaviour, 32 safe temperature, 96 cut behaviour (both profiles
reason across the 60–66 °C window, the 1–2 °C carryover of a thin slice and the drying that follows). **No row is
taken for source-stated preferred temperatures**: the pan fry leaf's own table warns that no source in it prints a
probe figure, and that warning is now written into the leaf as an open contradiction rather than a quote.

What is open, and where the next pass would gain most:

1. **The leaf contradicts itself, and the contradiction is the finding.** Its recipe entries carry 60–66 °C and its
table says no source states a temperature at all. One fetched page that prints a probe figure for liver settles
which of the two is true — and would earn the temperature rows this cut currently cannot claim.
2. **No Group A and no Group C in `pan_sear`.** Five European records in that leaf, two of them British, while its
   own profile says the method belongs to South Asian, East African and South American kitchens. The profile's claim
   is unsourced under it.
3. **The method survey is not finished.** `cooking_methods_researched` stays 0: pan fry and pan sear are the two
declared methods and nobody has asked whether liver is grilled on skewers in Turkey, boiled for pâté, or cooked in
   an air fryer.
4. **The 60–66 °C band has no Group A number in it.** Jaffrey's 63–66 °C is the Indian figure and it comes from a
   book citation, not a fetched page, which is why the band leans European.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
