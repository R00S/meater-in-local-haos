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
improvement_potential: unrated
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

Nötlever är en klassiker i svensk husmanskost och en av de mest näringstäta styckdetaljerna, med höga halter av järn, vitamin A och B-vitaminer och mycket låg fetthalt. Konsistensen är mycket mör, nästan som smör, och smaken är särpräglad — ju yngre djur, desto ljusare lever och mildare smak, och den ljusa levern är den man helst väljer. Putsa bort alla hinnor före tillagning, annars bågnar skivorna i pannan och drar ihop sig. Stek eller grilla levern hårt för en smakrik yta men kort, så att kärnan fortfarande är rosa; en optimal innertemperatur ligger kring 60 °C, och vid 70 °C är levern genomstekt men börjar bli torr. Eftersom skivorna är tunna är eftervärmningen bara 1–2 °C.

## Research files by cooking method

- [Pan Fry](./beef_liver-pan_fry.md)
- [Pan Sear](./beef_liver-pan_sear.md)
## Improvement potential

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

*Note: Gaps for "copies parent cut profile" and "copies each other" that appeared in the 2026-04-26 assessment have been removed — the current leaf profiles are distinct and method-specific (pan_fry: European onion-based technique; pan_sear: South Asian/African/South American minimalist searing). Group C is now covered via the AfricanBites source in pan_fry (Imma Adamu, West African/Afro-Caribbean). pan_sear leaf still lacks Groups A and C in its own sources, but this is not a cut-level point.*

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. **pan_sear leaf** — missing Group A (South/East Asian) and Group C (Arabic/African/Caribbean) sources specifically within the pan_sear leaf; Group A (Madhur Jaffrey) is in pan_fry not pan_sear

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
