<!-- KCE:CUT
type: cut
slug: pikeperch
name: Pikeperch
name_sv: Gös
name_da: Sandart
category: fish
meat: white_fish
cut_type: White Fish
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- pan_sear
- pan_fry
- oven_bake
- grill
- smoker
- sous_vide
doneness:
- name: medium
  target_c: 57
  target_f: 135
  min_c: 54
  min_f: 130
  max_c: 60
  max_f: 140
  usda_safe: false
- name: well_done
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 68
  max_f: 154
  usda_safe: true
  recommended: true
improvement_potential: 998
cooking_methods_researched: 1
quality_assessed: 2026-12-12
rest_time_min: 0
rest_time_max: 3
carryover_temp_c: 2
-->
# Pikeperch — Cut Overview

## Cut profile

Pikeperch, also called zander (*Sander lucioperca*, Swedish: gös, German: Zander, French: sandre, Finnish: kuha), is a large freshwater and brackish-water predator native to Europe and Western Asia, now also common in the Baltic, rivers of Scandinavia, Germany, France, and Eastern Europe. It is considered one of the finest table fish in Central and Northern Europe. The flesh is lean (1–2 g fat per 100 g), firm, very white, boneless, and flaky with a mild, clean flavour superior to many sea fish — sometimes called the "freshwater turbot". Zander has fewer and larger bones than pike, making filleting much easier; the fillets are thick-sided and hold together well. Pan-searing skin-on fillets in butter is the most celebrated preparation in Scandinavian and German cooking (*gebratener Zander*). Oven-baking whole or as fillets is also traditional. Hot smoking whole pikeperch or large fillets in a stovetop box smoker (*abu-röken* / *Tischräucherofen*) is widely practised in Scandinavia and Germany. Grilling skin-on fillets over moderate heat is popular in Sweden and France. The skin is edible and crisps very well. Probe placement: insert into the thickest part of the fillet, behind the shoulder.

## Styckesprofil

Gös (*Sander lucioperca*) är en stor rovfisk i sjöar och brackvatten och räknas som en av de finaste matfiskarna i Central- och Nordeuropa. Köttet är magert (1–2 g fett per 100 g), fast, vitt och nästan benfritt, med en ren, mild smak som gör den lätt att kombinera. I Sverige säljs den hel, som filé och ibland rökt, och gösfisket är reglerat med minimimått eftersom arten växer långsamt. Den klassiska beredningen är filé i panna med smör och citron eller hel i ugn med dill. Gösen är klar när köttet lättar i stora flagor och skinnet släpper. Sonden sätts i den tjockaste delen av filén.

## Research files by cooking method

- [Pan Sear](./pikeperch-pan_sear.md)
- [Pan Fry](./pikeperch-pan_fry.md)
- [Oven Bake](./pikeperch-oven_bake.md) — 5 sources (SE, DE, FR, CZ, TR); the Turkish record added 2026-12-12 is the cut's first Culinary Group C source
- [Grill](./pikeperch-grill.md)
- [Smoker](./pikeperch-smoker.md)
- [Sous Vide](./pikeperch-sous_vide.md)

## Improvement potential

998

How the number was reached is written in the branch timeline, `docs/22f5f8cd174ece44c9d712fd-0.11.0.x.md`.

**Culinary Group C is now represented.** On 2026-12-12 a Turkish *sudak* recipe (Lezzet, tahini-sauce pikeperch baked under foil) was fetched and added to `pikeperch-oven_bake.md` as its fifth source. The earlier note in this file, which said pikeperch was absent from Turkish cooking, was wrong and has been replaced. Group A is still absent.

### Improvement priorities

1. Missing Culinary Group A tradition — search for pikeperch or zander in Chinese, Japanese, or Korean recipe sources; if found, add to any method leaf. The Turkish result shows the earlier "absent from non-European cooking" assumption was a search failure, not a fact.
2. `oven_bake` is now the only leaf with five sources; the other five sit at four. One more measuring source each — a Polish, Slovak, Dutch or Turkish record — would firm up the 61–62 °C band.
3. The cut's `methods:` list has never been surveyed method by method in the file itself. The enum-wide check is recorded only in the leaf banners; write it here on the next pass.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
