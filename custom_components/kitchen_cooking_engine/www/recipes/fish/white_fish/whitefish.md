<!-- KCE:CUT
type: cut
slug: whitefish
name: Whitefish
name_sv: Sik
name_da: Helt
category: fish
meat: white_fish
cut_type: White Fish
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- pan_fry
- oven_bake
- grill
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
improvement_potential: 1814
cooking_methods_researched: 1
quality_assessed: 2026-05-31
rest_time_min: 0
rest_time_max: 3
carryover_temp_c: 2
-->
# Whitefish — Cut Overview

## Cut profile

Whitefish (*Coregonus* spp., Swedish: sik, Finnish: siika, German: Felchen / Renke / Maräne, French: corégone / lavaret, Norwegian: sik) is a group of lean, fine-textured freshwater and brackish-water salmonid fish of the subfamily Coregoninae. Key species include European whitefish (*Coregonus lavaretus* — widely distributed in Scandinavia, the Alpine lakes, and the Baltic), vendace (*Coregonus albula* — Swedish: siklöja, Finnish: muikku), and North American lake whitefish (*Coregonus clupeaformis*). Whitefish has a mild, clean flavour, low fat content (2–5 g per 100 g), and delicate white flesh that flakes easily. The thin skin is edible and crisps well in a pan. Sik is a highly prized table fish in Scandinavia (especially Finland and Sweden), where it is routinely pan-fried (*sikafilé* in Finland), hot-smoked in stovetop box smokers (*abu-röken* / *röklåda* in Sweden, *savustuslaatikko* in Finland), grilled whole, or oven-baked. Cold-smoked whitefish (*sikafilé kylmäsavustettu*) is a Finnish specialty. In German-speaking Alpine regions, Felchen and Renke from Lake Constance and Bavarian lakes are pan-fried or lightly smoked. Probe placement: insert into the thickest cross-section of the fillet or, for whole fish, behind the shoulder. Small specimens cook in 3–4 minutes per side; larger fillets 5–7 minutes.

## Styckesprofil

Sik (*Coregonus* spp.) är en grupp magra, finstrukturerade laxartade fiskar i sjöar och brackvatten, med europeisk sik (*Coregonus lavaretus*) som den viktigaste arten. Siklöjan (*Coregonus albula*), som i Finland heter muikku, är en mindre släkting som ofta äts hel och stekt. I Sverige fiskas sik i Bottenviken och i norrländska sjöar, och den säljs hel, som filé och som rom, där sikromen är en uppskattad råvara. Köttet är vitt, fint och milt med en svag sötma, och fetthalten är låg. Sik är känslig för värme och blir torr snabbt: ugnsbaka eller stek den kort, eller rök den hel. Sonden sätts i den tjockaste delen bakom huvudet.

## Research files by cooking method

- [Grill](./whitefish-grill.md) — 4 sources: Schilling Fischgrilltechnik (German, direct heat at about 200 °C, 8–9 min a side, dorsal fin test), Jouni Kuru and Sikke Sumari on Kotiliesi (Finnish, fillets in a basket turned for seconds, and a whole fish for about 25 min in a box, on the grill or in a 200 °C oven) and FIRE&FOOD (German, butterflied over charcoal, time left to the cook). Groups B and D
- [Oven Bake](./whitefish-oven_bake.md)
- [Pan Fry](./whitefish-pan_fry.md) — 4 sources: K-Ruoka (Finnish, weighted skin side first, 1–2 min on the flesh), Küchengötter (German, 4–5 min skin and 2 min mild), Schmeck den Süden (German, Reichenauer Art with sage and cream) and Vroni Lutz on WDR (German, whole floured fish 3–5 min a side in the pan or on the grill). Groups B and D
- [Smoker](./whitefish-smoker.md) — 4 sources: Fiskskaldjur citing Sjömatsfrämjandet (Swedish, 60–80 °C for 2–4 h, Vättern practice 70–80 °C), K-Ruoka (Finnish, box in a 200 °C gas grill, about 60 °C inside), Kotiliesi (Finnish, about 20 min) and Meillä kotona (Finnish, 15 min plus 10 min standing in the box). Group D only

## Improvement potential

**1814** under `IMPROVEMENT_POTENTIAL_SYSTEM.md` (base 3350 for fish): cut file 128, four leaves 384,
16 leaf records 512, leaf culinary-group bonuses 160 (Groups B and D in the grill and pan fry leaves,
Group D only in the smoker leaf; the oven bake leaf names no group), four leaf method descriptions 128,
four leaf temperature sections 128, cut preferred temperatures 64, safe temperature 32, behaviour 0.

### Improvement priorities

1. The oven bake leaf carries no `Culinary Group` label on its records — each source needs a tradition
   named from the page rather than inferred
2. Groups A and C are absent from every leaf; the smoked and dried whitefish of Siberia and Japan are
   the most likely Group A seam, and nothing was found and fetched for it in this pass
3. Only one leaf states an internal temperature (K-Ruoka's about 60 °C in the smoker); the pan fry,
   grill and oven bake leaves all judge by the fin or by colour
4. The cut profile says the fish dries quickly, which is behaviour at one temperature only; a profile
   that compares a short hot cook with a long smoke would earn the behaviour row in both languages

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
