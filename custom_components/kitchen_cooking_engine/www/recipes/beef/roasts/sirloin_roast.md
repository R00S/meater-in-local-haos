<!-- KCE:CUT
type: cut
slug: sirloin_roast
name: Sirloin Roast
name_sv: Ryggbiffsstek
name_da: Tykstegsfilet
category: beef
meat: cow
cut_type: Roasts
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- oven_roast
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
improvement_potential: 2687
cooking_methods_researched: 1
quality_assessed: 2026-04-27
rest_time_min: 10
rest_time_max: 20
carryover_temp_c: 5
-->
# Sirloin Roast — Cut Overview

## Cut profile

The sirloin roast (top sirloin roast in North American butchery) is a boneless or bone-in joint from the short loin or top sirloin — the posterior section of the loin, behind the rib and forward of the round. Weight range: typically 1–2.5 kg for a whole joint; larger restaurant-quantity cuts extend to 4–5 kg.

**Anatomy**: The joint consists primarily of the top sirloin cap muscle (gluteus medius) with the fat cap on the dorsal face. It is significantly leaner than rib roast: intramuscular fat is moderate rather than heavy, and connective tissue content is modest. This is not a collagen-rich cut — braising to collagen-dissolving temperatures (88+ °C) would overcook and dry out the lean fibres. The dominant culinary method worldwide is oven roasting to medium-rare (50–57 °C).

**Cooking behaviour**: The lean muscle fibres tighten quickly above 60 °C; the fat cap renders and bastes the exterior during roasting when the joint is positioned fat-side up. Carryover is 4–8 °C on the standard high-low method (initial sear + moderate oven), and near zero on ultra-low temperature methods (70–80 °C oven for several hours). See `sirloin_roast-oven_roast.md` for the full temperature consensus table.

**Probe placement**: Insert from the end of the joint into the geometric centre of the lean muscle, avoiding the fat cap (fat is a poor thermal conductor and gives falsely low readings) and keeping at least 1.5 cm from any bone if present.

**Methods researched**: Oven roasting is the primary confirmed culinary method. Group A is represented by a Japanese loin roast and Group D by a Swedish sirloin roast, both fetched on 2026-12-13. The madensverden.dk *langtidsstegt oksefilet* recipe still cannot be confirmed as sirloin roast — "oksefilet" cut identity unconfirmed from the fetched content.

## Styckesprofil

Ryggbiffsstek är en stek av ryggbiffen — nötkreaturets långa ryggmuskel — tagen ur biffradens bakre del, ovanför filén och framför rostbiffen. Det är samma detalj som i amerikansk styckning kallas sirloin eller top sirloin roast, medan den främre delen av samma muskel säljs som strip loin. Entrecôte är revpartiet framför ryggbiffen med en helt annan fettkärna; ryggbiffssteken är magrare, med måttlig marmorering och en tunn fettkappa som ger smak vid stekning.

Bindvävsinnehållet är lågt, så steken ska ugnsstekas och inte bräseras — kollagenlösande temperaturer skulle bara torka ut de magra fibrerna. Vikten ligger oftast på 1–2,5 kg för en hel bit; större restaurangstycken kan nå 4–5 kg. Fettkappan ska sitta kvar och vändas uppåt, så att den smälter ned över ytan medan kärnan värms långsamt. Lägg sonden från stekens ände in mot mitten av den magra muskelmassan — inte i fettkappan, som leder värme dåligt och ger falskt låga värden. Räkna med 4–8 °C eftervärmning i en stek av den här storleken.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| oven_roast | [sirloin_roast-oven_roast.md](sirloin_roast-oven_roast.md) | ✅ 5 recipes — Groups A, B, C, D |

## Improvement potential

2687

How the number was reached is written in the branch timeline, `docs/22f5f8cd174ece44c9d712fd-0.11.0.x.md`.

### Notes

- `cooking_methods_researched: 1` — oven_roast confirmed as the primary method
- 5 source recipes across all four culinary groups: A Japanese (skewer test, no degree), B French and Australian, C Creole/West African, D Swedish (ICA, 55–57 °C for medium-rare)
- Both gaps named in the file until 2026-12-13 are now closed by fetched pages; the earlier claim that no East Asian kitchen oven-roasts a beef joint was wrong
- Still open: no source here roasts a sirloin above 2 kg, so nothing speaks to the large-joint case

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
