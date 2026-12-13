<!-- KCE:CUT
type: cut
slug: ny_strip
name: New York Strip
name_sv: Ryggbiff, främre delen
name_da: New York strip
category: beef
meat: cow
cut_type: Steaks
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- air_fryer
- charcoal_grill
- grill
- oven_roast
- pan_fry
- pan_sear
- sous_vide
doneness:
- name: rare
  target_c: 49
  target_f: 120
  min_c: 46
  min_f: 115
  max_c: 52
  max_f: 125
  usda_safe: false
- name: medium_rare
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
  recommended: true
- name: medium
  target_c: 60
  target_f: 140
  min_c: 57
  min_f: 135
  max_c: 63
  max_f: 145
  usda_safe: false
- name: medium_well
  target_c: 66
  target_f: 150
  min_c: 63
  min_f: 145
  max_c: 68
  max_f: 155
  usda_safe: true
- name: well_done
  target_c: 71
  target_f: 160
  min_c: 68
  min_f: 155
  max_c: 77
  max_f: 170
  usda_safe: true
improvement_potential: 1703
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-27
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 3
-->
# New York Strip — Cut Overview

## Cut profile

The New York strip steak (also called strip loin, sirloin strip, Kansas City strip, or *contre-filet* in French) is cut from the short loin of the beef carcass — the *longissimus dorsi* muscle on the posterior side of the backbone, behind the ribeye primal and ahead of the sirloin. It is a single-muscle steak with moderate marbling, firmer texture than a ribeye (the muscle does slightly more work), and a pronounced beefy flavour. The fat cap along one edge is a defining characteristic and flavour source — it renders during high-heat cooking and should not be trimmed before cooking.

The strip is leaner than the ribeye but more forgiving than the tenderloin; its moderate marbling provides enough self-basting to prevent drying in most cooking methods. Carryover is 3–5 °C for a thick-cut strip steak.

## Styckesprofil

Ryggbiff, främre delen — *strip loin* i amerikansk styckning, som biff ofta såld under handelsnamnet **New York strip** — ligger mellan entrecôten och den bakre delen av ryggbiffen ovanför filén. Det är en enmuskelbiff av *longissimus dorsi* med fast, lite grövre konsistens än entrecôte och en tydlig fettkappa eller fettlist längs ena sidan som ska sitta kvar under tillagningen. Marmoreringen är måttlig: mindre självbasning än entrecôte, men betydligt mer förlåtande än filén, och smaken är tydligt nötig. I svenska butiker säljs detaljen ofta som ryggbiff eller som skivad biff med kappa. Skär bort den grova hinnan på fettlisten om den är seg, men lämna fettet. Innertemperatur: 54–57 °C medium-rare.

## Research files by cooking method

- [Air Fryer](./ny_strip-air_fryer.md)
- [Charcoal Grill](./ny_strip-charcoal_grill.md)
- [Grill](./ny_strip-grill.md)
- [Oven Roast](./ny_strip-oven_roast.md)
- [Pan Fry](./ny_strip-pan_fry.md)
- [Pan Sear](./ny_strip-pan_sear.md)
- [Sous Vide](./ny_strip-sous_vide.md)
## Improvement potential

1703

How the number was reached is written in the branch timeline, `docs/22f5f8cd174ece44c9d712fd-0.11.0.x.md`.

### Improvement priorities

1. **No leaf in this cut is finished.** Seven leaves, five records each, all with a pulled probe figure and none with a `## Temperature consensus` table or a method description; the system counts seven stubs (56) where seven finished leaves would give 672.
2. **Group A has one record in one leaf.** A Korean *채끝* pan-fry page was added on 2026-12-13 and it is the only Group A record in the cut; the other six leaves are Group B, with Group C appearing only where Ottolenghi is cited.
3. **Group D is still missing.** No Swedish, Danish or Polish strip steak page was read. The Swedish label is *ryggbiff* and the cut is sold sliced or as a whole *biffrad*.
4. `cooking_methods_researched` stays 0: the seven declared methods were not re-surveyed, and no page found a method the list is missing.

### Notes

- The duplicate italic recalculation line that this section carried twice was removed on 2026-12-13.
- Records 1–5 of every leaf are book citations without a URL.
