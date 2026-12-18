<!-- KCE:CUT
type: cut
slug: trout
name: Brown Trout
name_sv: Öring
name_da: Ørred
category: fish
meat: salmonids
cut_type: Salmonids
culinary_groups: []
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium
methods:
- grill
- oven_roast
- pan_sear
- smoker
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
  recommended: true
- name: well_done
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 66
  max_f: 150
  usda_safe: true
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-05-31
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 2
-->
# Brown Trout — Cut Overview

## Cut profile

Brown trout (*Salmo trutta*) is the native trout of Sweden and much of Europe. Sea trout, lake-dwelling trout and stream-resident trout are life forms of the same species, not separate species. The flesh is delicate, flaky and mildly flavoured, with colour from white to orange-pink depending on diet and habitat. Sea trout and larger lake fish are usually firmer and fatter than small stream fish. Fillets are thin and cook quickly; whole fish suit the grill, oven and smoker. The skin crisps well in butter or oil. The key risk is overcooking: lean trout dries out quickly. Probe from the thickest edge of a fillet or through the shoulder of a whole fish.

## Styckesprofil

Öring (*Salmo trutta*) är den inhemska forellen i Sverige och finns som havsöring, insjööring och bäcköring. Alla är samma art; levnadssättet avgör storlek, färg och fetthalt. Havsöring och stor insjööring har fast, rosa till orange kött och mer fett än liten bäcköring, som är mager och ofta stekt hel. Köttet är milt och finflagigt och passar både smör och citron. Öringen säljs hel eller som filé med skinn. Pannstekning av filé: skinnsidan ned i het panna i några minuter, vänd och låt eftervärmen göra resten — den är klar när köttet lättar i flagor och skinnet är krispigt. Sonden sätts i den tjockaste delen bakom huvudet på hel fisk, i filéns mitt om den är filéad.

## Scope and names

This cut covers **öring**, *Salmo trutta*: **havsöring** (sea trout, migrates to sea), **insjööring** (lake-dwelling trout, often migrates within a lake system) and **bäcköring** (stream-resident trout). All are the same species. Farmed and stocked brown trout are also this species.

Swedish trade names: **öring**, **havsöring**, **insjööring**, **bäcköring**. Danish: **ørred**, **havørred**, **bækørred**, **søørred**. English: **brown trout**; the anadromous form is **sea trout**. German: **Forelle / Bachforelle**. French: **truite**. Norwegian: **ørret**. Finnish: **taimen**.

**Forell** is not a precise Swedish species name. It usually means a small farmed trout, most often rainbow trout (*Oncorhynchus mykiss*), but can also mean brown trout. The official Swedish trade names for rainbow trout are **regnbåge** and **regnbågslax**; that fish has its own cut, `rainbow_trout`.

English “lake trout” means **kanadaröding** (*Salvelinus namaycush*), not insjööring. Use “lake-dwelling brown trout” for insjööring in English.

Not this cut: rainbow trout (*Oncorhynchus mykiss*), Arctic char/röding (*Salvelinus alpinus*), brook trout/bäckröding (*S. fontinalis*) and lake trout/kanadaröding (*S. namaycush*).

## Form differences in the kitchen

- **Havsöring:** migrates to sea and returns to spawn. Usually the largest and fattiest form; flesh is pink to orange. Good for gravad, smoking, oven and grill. Baltic sea trout can be darker and fatter than west-coast fish.
- **Insjööring:** lives in larger lakes and often migrates within the lake system. Large fish can be firm and fatty; small lake fish are leaner. Cook by size, not by the label alone.
- **Bäcköring:** stream-resident and usually small. Lean, delicate flesh; often fried whole in butter.
- **Farmed and stocked brown trout:** raised for food or stocking. Fat and size depend on feed and age; cook as trout, not as lean cod.

The four method leaves under this cut use sources that say “trout” or “Forelle” without naming the species. They support the methods, but they are not proof that every source used *Salmo trutta*.

## Research files by cooking method

- [Grill](./trout-grill.md) — 4 sources: LECKER and Grillfürst (German, 160–200 °C, 10–25 min, 65 °C core), BURNHARD (German, sear then indirect at 150 °C to 55–60 °C) and Blick (Swiss, 10 min a side, 65–70 °C). Group B only
- [Oven Roast](./trout-oven_roast.md) — 4 sources: Thomas Sixt (German, 220 °C, 25–35 min by weight, the eye test), LECKER (German, parchment at 200 °C, 25–30 min), Cuisine Actuelle (French, 150 °C, 30 min on a wine and onion bed) and Migusto / Migros (Swiss, 220 °C, about 15 min). Group B only; no page states an internal temperature
- [Pan Sear](./trout-pan_sear.md)
- [Smoker](./trout-smoker.md)

## Open gaps

### Improvement priorities

1. Groups A, C and D are absent from both new leaves; German-language grill and oven recipes were what
   the collection found, and no Swedish, Finnish or East Asian trout recipe was fetched
2. The pan sear leaf still copies the parent cut profile, so its description is not method-specific
3. The oven roast leaf states no internal temperature at all — its four sources use the eye and the
   clock — and the 49 °C `medium_rare` and 54 °C `medium` bands rest on USDA and general practice
4. `cooking_methods_researched` stays 0: this pass filled the two owed leaves and confirmed the four
   declared methods, but no full survey of trout methods has been written down
