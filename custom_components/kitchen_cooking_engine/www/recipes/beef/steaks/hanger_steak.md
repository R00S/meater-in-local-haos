<!-- KCE:CUT
type: cut
slug: hanger_steak
name: Hanger Steak
name_sv: Njurtapp
name_da: Nyretapper
category: beef
meat: cow
cut_type: Steaks
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- charcoal_grill
- grill
- pan_fry
- pan_sear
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
improvement_potential: 1535
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 3
-->
# Hanger Steak — Cut Overview

## Cut profile

Hanger steak over live charcoal adds an important dimension to this already intensely flavoured cut. The fat-and-flavour drippings from the hanging muscle hit the hot coals and combust into brief flare-ups, depositing charred aromatic compounds onto the steak surface. This combination of deep beef flavour + charcoal smoke + char edge makes the hanger steak over charcoal one of the most intensely flavoured steak preparations achievable. The sinew-containing version (some butchers leave the central connective tissue) is convenient to cook whole and split post-resting; the sinew-removed version cooks as two thin separate muscles. Carryover from a very hot charcoal fire is 5–7 °C.

## Styckesprofil

Njurtapp är den svenska beteckningen på den muskel som på franska heter *onglet* och på engelska hanger steak eller butcher's steak — slaktaren höll den gärna för sig själv. Den sitter djupt vid mellangärdet, mellan lungorna, och håller ihop de inre organen; till skillnad från de flesta andra detaljer finns det bara en per djur, och den är V-formad eller något triangelformad. Muskeln arbetar hela tiden med andningen, vilket ger grova fibrer och en kraftig, lite söt smak som drar åt vilt — Svenskt Kött rankar smakrikedomen högst av detaljens egenskaper. Mitt i muskeln löper en grov sena som slaktaren oftast tar bort; är den kvar delas njurtappen längs hinnan efter vilan och de två platta bitarna skivas upp. Den är förhållandevis ovanlig i svenska butikshyllor och får ofta beställas, och den ska inte tillagas förbi medium — då blir den seg och torr. Skär alltid tvärs fibrerna vid servering. Innertemperatur: 52–57 °C medium-rare (mål 54 °C).

## Research files by cooking method

- [Charcoal Grill](./hanger_steak-charcoal_grill.md)
- [Grill](./hanger_steak-grill.md)
- [Pan Fry](./hanger_steak-pan_fry.md)
- [Pan Sear](./hanger_steak-pan_sear.md)
## Improvement potential

1535

How the number was reached is written in the branch timeline, `docs/22f5f8cd174ece44c9d712fd-0.11.0.x.md`.

### Improvement priorities

1. **All four leaves are finished.** Each of the four carries a `## Temperature consensus` table built from its own records and a description of what the method does to this cut; the system credits four finished leaves (384) where the last pass credited four stubs (32). The 26 leaves of the five cuts measured on 2026-12-13 were closed the same way.
2. **No leaf carries a culinary-group record in Group D.** The four leaves run on American, British, French and Australian books plus one Korean record; Swedish, Danish or Polish hanger steak pages were not found in this pass. The cut is sold in Sweden as *njurtapp* and often has to be ordered.
3. **The method survey is still open.** `cooking_methods_researched` stays 0: the four declared methods were not re-searched this pass, and no page found a fifth.
4. **The Swedish rows are not counted yet.** Every leaf's `## Styckesprofil` states the method's own band and the carryover it gives, but none of them argues why that figure belongs to the method, and no leaf has a Swedish consensus table. That is 96 per leaf — description, temperature and behaviour — still on the table.

### Notes

- `charcoal_grill` and `pan_fry` no longer copy another file's profile. The charcoal leaf's English profile was the cut file's profile word for word and the pan-fry leaf's was the pan-sear leaf's; both were rewritten on 2026-12-13 from what the method does to the cut.
- Records 1–5 of every leaf are book citations without a URL; the French Cooking Academy page added to `pan_fry` is the only URL-bearing record in the cut.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
