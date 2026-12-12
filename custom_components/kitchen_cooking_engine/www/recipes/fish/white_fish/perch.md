<!-- KCE:CUT
type: cut
slug: perch
name: Perch
name_sv: Abborre
name_da: Aborre
category: fish
meat: white_fish
cut_type: White Fish
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- pan_fry
- grill
- oven_bake
- smoker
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
improvement_potential: 1782
cooking_methods_researched: 1
quality_assessed: 2026-05-31
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 2
-->
# Perch — Cut Overview

## Cut profile

European perch (*Perca fluviatilis*, Swedish: abborre, German: Barsch / Flussbarsch, French: perche commune, Dutch: baars) is a lean, fine-textured freshwater fish with firm white flesh and a mild, slightly sweet flavour. Fat content is low (1–2 g per 100 g). Perch is typically cooked whole (gutted, scaled) or as skin-on fillets; the skin turns attractively crispy when pan-fried or grilled. Being a lean fish with thin fillets, it cooks quickly (3–5 minutes per side at medium-high heat) and dries out rapidly past 65 °C. Perch is a highly popular catch-and-cook fish throughout Scandinavia, Northern Europe, and the UK. In Sweden it is one of the most important freshwater sport fish and is routinely pan-fried (*abborrfilé*) or hot-smoked — stovetop box smoking (*abu-röken* / *röklåda*) with alder or beech wood is a classic preparation. In Germany, Zander (pikeperch) and Barsch are smoked in *Tischräucheröfen* (table smokers). In Australia and New Zealand, introduced redfin perch is a common freshwater table fish. Perch roe is also considered a delicacy in Scandinavian cuisines. Probe placement: insert into the thickest part of the fillet behind the shoulder, avoiding the spine.

## Styckesprofil

Abborre (*Perca fluviatilis*) är en mager sötvattenfisk med fast, vitt kött och mild, lätt söt smak, och fetthalten är låg (1–2 g fett per 100 g). I Sverige är den en av de vanligaste fiskarna i insjöar och skärgård, och den säljs hel, rensad och fjällad, eller som filé med skinn. Den klassiska rätten är stekt abborre i smör med citron och dill, gärna med potatis, och benen i den hela fisken ger smak åt köttet. Abborren är klar när köttet lättar från benen och skinnet är krispigt; den är mager och blir torr av för lång stekning. Sonden sätts i den tjockaste delen bakom huvudet.

## Research files by cooking method

- [Grill](./perch-grill.md) — 4 sources: Grillkung (Swedish, foil parcel at 200 °C, fish at its best at 50–52 °C), På tallriken (Swedish, over embers, 10–15 min), Svenska Yle / Strömsö (Finland-Swedish parcels, 15–20 min) and Grillfürst (German, bare whole fish at 160 °C, dorsal fin test). Groups B and D
- [Oven Bake](./perch-oven_bake.md) — 4 sources: GuteKueche and EAT SMARTER (German, 200 °C, 30–40 min, buttered throughout) and Kalaneuvos and Meillä kotona (Finnish, 200–225 °C, 20–30 min, wine and fennel or a 20-minute brine). Groups B and D; no page states an internal temperature
- [Pan Fry](./perch-pan_fry.md)
- [Smoker](./perch-smoker.md) — 4 sources: Fisherman's Partner (German, brine then hot smoke at 80–100 °C for 30–45 min), K-Ruoka (Finnish, smoker at about 100 °C, salted in brine after smoking), Anna.fi (Finnish, box over charcoal, juniper, 20–25 min) and Kotiliesi (Finnish, 15–20 min or 40–45 min per kilo). Groups B and D

## Improvement potential

**1782** under `IMPROVEMENT_POTENTIAL_SYSTEM.md` (base 3350 for fish): cut file 128, four leaves 384
(all four carry four records and pass the four-source gate), 16 leaf records 512, leaf culinary-group
bonuses 192 (Groups B and D in the grill, oven bake and smoker leaves; the pan fry leaf names no group),
four leaf method descriptions 128, four leaf temperature sections 128, cut preferred temperatures 64,
safe temperature 32, behaviour 0 (the profile names a cooking time and one drying temperature, not what
changes across two of them).

### Improvement priorities

1. The records in the pan fry leaf carry no `Culinary Group` label and its consensus table prints pull
   figures no page states — the leaf needs each source re-read and a tradition named from the page
2. Groups A and C are absent from all four leaves; the smoker leaf is the strongest seam for Group A,
   since a Chinese or Japanese smoked freshwater fish would fit the method
3. The oven bake, smoker and pan fry leaves state no internal temperature; the 63 °C `well_done` figure
   still rests on USDA and the pan fry leaf alone, and the grill leaf's single 50–52 °C is one home source
4. The cut profile states that perch dries past 65 °C but never compares two temperatures; a Swedish
   profile written from what heat does to the fish would earn the behaviour row in both languages

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
