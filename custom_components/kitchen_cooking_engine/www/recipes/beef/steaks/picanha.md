<!-- KCE:CUT
type: cut
slug: picanha
name: Picanha
name_sv: Picanha
name_da: Picanha / culotte
category: beef
meat: cow
cut_type: Steaks
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium
methods:
- charcoal_grill
- grill
- oven_roast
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
- name: medium
  target_c: 60
  target_f: 140
  min_c: 57
  min_f: 135
  max_c: 63
  max_f: 145
  usda_safe: false
  recommended: true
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
improvement_potential: 1535
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-27
rest_time_min: 10
rest_time_max: 15
carryover_temp_c: 5
-->
# Picanha — Cut Overview

## Cut profile

Picanha (*alcatra de capa* in Portuguese; *coulotte* in French; *sirloin cap* or *rump cap* in English) is cut from the top of the rump, between the hip bone and the start of the loin. Anatomically, it consists of the *biceps femoris* muscle capped by a thick layer of subcutaneous fat — the fat cap is its defining structural feature. The muscle itself is lean with moderate marbling for a rump-region cut, delivering a bold, beefy flavour that punches above its marbling level. The fat cap serves two culinary functions: it protects the lean meat from drying out during cooking, and it renders and bastes the muscle from above in high-heat methods.

Picanha is the most prized cut in Brazilian *churrasco* culture, where it is often cooked whole on skewers. Outside Brazil, it is increasingly recognised as an alternative to more expensive premium steaks. Typical whole weight: 800 g – 1.5 kg. In English-speaking countries it is often sold trimmed or further divided, losing the fat cap; ensure the fat cap is intact before purchase.

- [Charcoal Grill](./picanha-charcoal_grill.md)
- [Grill](./picanha-grill.md)
- [Oven Roast](./picanha-oven_roast.md)
- [Pan Sear](./picanha-pan_sear.md)
## Styckesprofil

Picanha är det portugisiska namnet på den detalj som i svensk butik oftast säljs just som picanha, medan Svenskt Kött beskriver den som ungefär samma detalj som **rostlock med kappa** eller tri-tip: en triangelformad bit högt upp på bakdelen, under biffraden. Den består av *biceps femoris* med ett tjockt lager fettkappa utanpå, och kappan är det definierande draget — den ska sitta kvar, skåras lätt så att den renderar jämnt och aldrig skäras bort före tillagning. Köttet innanför är förhållandevis magert men mört och smakrikt, och i Brasilien grillas hela biten på spett med fettkappan utåt och skivas sedan i tunna skivor. I Sverige är detaljen lättast att hitta hos välsorterade slaktare och i butiker med sydamerikansk inriktning. Innertemperatur: 52–57 °C medium-rare, eftervärmning omkring 5 °C.

## Improvement potential

1535

How the number was reached is written in the branch timeline, `docs/22f5f8cd174ece44c9d712fd-0.11.0.x.md`.

### Improvement priorities

1. **All four leaves are finished.** Each carries a `## Temperature consensus` table and a method description, so the system credits four finished leaves (384) where the last pass credited four stubs (32). `charcoal_grill` has the tightest agreement in the cut: five records, 49–52 °C pulled and 54–56 °C served.
2. **Group C is missing everywhere.** No Turkish, Lebanese, Moroccan or other Group C page for the rump cap was found; the cut's Brazilian and Argentine home is not a group in the table, and Brazilian pages were not added as a substitute for one.
3. **Group D rests on two pages, both in `grill`.** Svenskt Kött grills to 54 °C and rests 15 minutes; ICA grills twice and states no figure. No oven or pan page from a Group D kitchen was read.
4. **The method survey is still open.** `cooking_methods_researched` stays 0: the four declared methods were not re-surveyed, and no fifth method turned up.
5. **The Swedish rows are not counted yet.** Every leaf's `## Styckesprofil` states the method's own band and the carryover it gives, but none of them argues why that figure belongs to the method, and no leaf has a Swedish consensus table. That is 96 per leaf — description, temperature and behaviour — still on the table.

### Notes

- Neither Swedish page uses the word *picanha* as the cut's Swedish name alone: Svenskt Kött calls it *rostlock med kappa* or *rostbiffslock*, and ICA's page buys *rostbiff eller ryggbiff med fettet kvar*. The Swedish profile already says this.
- Records 1–5 of every leaf are book citations without a URL.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
