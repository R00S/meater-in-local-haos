<!-- KCE:CUT
type: cut
slug: halibut_fillet
name: Halibut Fillet
name_sv: Hälleflundrafilé
name_da: Helleflynderfilet
category: fish
meat: white_fish
cut_type: White Fish
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- grill
- oven_roast
- pan_sear
- steam
doneness:
- name: medium_rare
  target_c: 49
  target_f: 120
  min_c: 46
  min_f: 115
  max_c: 52
  max_f: 125
  usda_safe: false
- name: medium
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
- name: well_done
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 66
  max_f: 150
  usda_safe: true
  recommended: true
improvement_potential: 1294
cooking_methods_researched: 1 # 2026-10-24: survey completed and recorded below; grill, oven_roast, pan_sear and steam all have leaves built on fetched sources. Remaining enum methods recorded as leads, not silently dropped.
quality_assessed: 2026-10-24
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 3
-->
# Halibut Fillet — Cut Overview

## Cut profile

Pacific halibut (*Hippoglossus stenolepis*) and Atlantic halibut (*Hippoglossus hippoglossus*) are the largest flatfish; the fillet — cut from the meaty upper or lower side of the fish — is thick, firm, brilliant white, and lean with large, tight muscle flakes. The flesh has little connective tissue relative to its density, which gives a satisfying firm bite when properly cooked but transitions quickly to a dry, chalky texture above 60 °C. Pan searing is one of the most technically demanding preparations for halibut because the thick, lean flesh must be cooked through to approximately 58–62 °C without surface scorching; a common technique is to sear in a screaming-hot pan to set the crust, then finish in a moderate oven or with basting, treating it more like a thick beef steak than most fish. Carryover is significant — 4–5 °C for a thick fillet — so pulling early is essential.

## Styckesprofil

Hälleflundra (*Hippoglossus hippoglossus* i Atlanten, *Hippoglossus stenolepis* i Stilla havet) är den största flatfisken, och filén skärs från de köttiga sidorna: tjock, fast, klart vit och mager med stora, täta muskelknippen. Det är en av de renaste och finaste vitfiskarna i disken, och i Sverige säljs den färsk som skivor eller portionsbitar och rökt som en uppskattad delikat. Pannsearing passar: het panna, smör och några minuter per sida ger gyllenbrun yta medan den tjocka mitten förblir saftig. Filén är fast och faller inte sönder, men den blir torr om den får gå för långt — den är klar när köttet precis släpper i stora flagor. Sonden sticks in från sidan till mitten av den tjockaste delen.

## Research files by cooking method

- [Pan Sear](./halibut_fillet-pan_sear.md) — six fetched sources (US ×3, Indian/UK, Chinese-American, Spanish-language US brand); two state 130–135 °F, one 145 °F.
- [Grill](./halibut_fillet-grill.md) — nine fetched sources (Moroccan-style, Thai, Korean, Cambodian, Jamaican-jerk), plus four US records that publish 135–140 °F.
- [Oven Roast](./halibut_fillet-oven_roast.md) — six fetched sources (Asian-style, French-style, Indian, US ×2, Moroccan-style tagine); no temperatures published.
- [Steam](./halibut_fillet-steam.md) — four fetched sources (Cantonese, Chinese-Malaysian, Thai, US-Asian-inspired); no temperatures published.

All four declared methods have a leaf and all four meet the 4–6-source collection gate. Only the pan-sear and the Momsdish recipe inside it publish an internal temperature; the other three leaves are time-and-cue only.

## Method inventory — 2026-10-24 (completed survey)

| Enum method | Disposition |
|---|---|
| pan_sear | leaf, six fetched recipes |
| grill | leaf, five fetched recipes |
| oven_roast | leaf, six fetched recipes |
| steam | leaf, four fetched recipes |
| poach, simmer, braise, saute, sous_vide, air_fryer, pressure_cooker, slow_cooker, boil, oven_bake, oven_broil, smoker | no species-specific halibut recipe fetched this session; recorded as an unexhausted negative search, not as absence of the method |
| curing / gravlax / smoked-and-cured | not enum methods; out of scope |

`cooking_data.py` was corrected in the same pass: `steam` stays registered because its leaf now exists, while `slow_cooker` and `pressure_cooker` — registered without any evidence, leaf or cut-file entry — were removed. Panel and engine now list the same four methods.

## Improvement potential

**1294** — the base for this category is 3350. The improvement potential falls as the file gains data, so a lower number means less
is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 384 leaves (four finished), 648 records (six, nine, six and four, tiered at the
four-record threshold), 320 culinary groups (two, three, three and two), 128 method descriptions, 128
preferred-temperature discussions (the pan-sear and grill leaves), 64 cut temperatures, 32 safe temperature, 96 cut
behaviour, 384 leaf certificate rows.

What is open, and where the next pass would gain most:

1. Culinary Group D is still missing from every leaf: *hellefisk* is fished and eaten in Norway, Iceland and Greenland and no Nordic recipe has been fetched.
2. The measured figures exist in two leaves only; the oven-roast and steam leaves are time-and-cue throughout.
3. The 145 °F and 130–140 °F split now has a measured side (four Group B records) and an unmeasured side (every other group) — a Nordic or Group A figure would settle which side the cut belongs to.
