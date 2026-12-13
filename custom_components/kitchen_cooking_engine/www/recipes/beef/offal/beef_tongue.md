<!-- KCE:CUT
type: cut
slug: beef_tongue
name: Beef Tongue
name_sv: Oxtunga
name_da: Oksetunge
category: beef
meat: cow
cut_type: Other / Offal
usda_safe_c: 71
usda_safe_f: 160
recommended_doneness: pulled
methods:
- braise
- grill
- pressure_cooker
- slow_cooker
doneness:
- name: pulled
  target_c: 93
  target_f: 200
  min_c: 88
  min_f: 190
  max_c: 96
  max_f: 205
  usda_safe: true
  recommended: true
improvement_potential: 1471
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-26
rest_time_min: 15
rest_time_max: 30
carryover_temp_c: 5
-->
# Beef Tongue — Cut Overview

## Cut profile

Beef tongue (*Bos taurus* lingual muscle) is a single dense cylindrical muscle wrapped in a thick, papillae-covered skin. The muscle itself is rich in collagen and intramuscular fat; the skin is inedible and must be peeled after cooking — the standard method is to braise the whole tongue at 85–95 °C until the collagen converts to gelatin, then peel the skin while the tongue is still warm. Cooking times of 3–4 hours for a 1.5–2 kg tongue are standard. Carryover is essentially zero (the surrounding liquid buffers the temperature) but the tongue retains heat well after removal — the skin must be peeled within 5 minutes of lifting from the braise or it cools and tightens. Pull is timed by the texture of the muscle: a paring knife should slide in with no resistance.

## Styckesprofil

Oxtunga räknas till inälvsmaten och är en del av den klassiska svenska husmanskosten — kokt tunga serveras varm med kokt potatis eller potatismos och en vit sås smaksatt med senap eller pepparrot, och kall tunnskivad tunga är pålägg och julbordsmat. Tungan är en enda tät muskel med rikligt med bindväv och fett, inpackad i ett tjockt skinn som inte går att äta; den måste därför långkokas tills kollagenet omvandlats till gelatin och skinnet dras av medan tungan fortfarande är varm. En normalstor tunga kokar eller bräseras i omkring 2 och en halv timme, och i vätska på 85–95 °C når den en innertemperatur där bindväven mjuknar — men det är texturen, inte temperaturen, som avgör när den är klar: en udd ska glida in utan motstånd. Eftervärmningen är i praktiken noll eftersom vätskan buffrar temperaturen, men tungan ska skinnas inom några minuter efter att den lyfts upp, innan den svalnar och stramar.

## Research files by cooking method

- [Braise](./beef_tongue-braise.md)
- [Grill](./beef_tongue-grill.md)
- [Pressure Cooker](./beef_tongue-pressure_cooker.md)
- [Slow Cooker](./beef_tongue-slow_cooker.md)

## Method survey (2026-12-13)

The survey asked whether tongue is grilled, smoked, pressure cooked or cured, and it answered the first and third
with fetched pages. `pressure_cooker` is the biggest gap it closed: the electric cooker is now the ordinary way a
1.5 kg tongue is cooked in five countries, and the tree had no leaf for it. `grill` turned out to be two dishes —
raw thin slices in Japan, simmered and finished in Mexico and the United States — which is why one leaf carries two
temperatures 43 °F apart. The survey also found **smoked tongue**, written up by Fine Dining Lovers at 225 °F to
150 °F internal and by Lang BBQ Smokers at 205 °F, and that method was not written in this pass. It is the reason
`cooking_methods_researched` stays 0.

## Improvement potential

**1471** — the base for this category is 3455. The reading falls as the file gains data, so a lower number means less
is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 384 leaves (four, at the gate), 416 records (eighteen), 320 culinary groups (ten
labelled instances), 128 method descriptions, 128 preferred-temperature discussions, 128 leaf behaviour, 64 cut
temperatures, 32 safe temperature, 96 cut behaviour.

What is open, and where the next pass would gain most:

1. **Smoked tongue is the method left unwritten**, and the flag stays 0 because of it. Two fetched pages give 150 °F
   and 205 °F for the same cut, which is a bigger disagreement than anything currently in the tree.
2. **Still no Group C in the braise leaf and none at all in the pressure-cooker leaf.** The two new leaves added
   Group A (Japan, India) and Group D (Ukrainian), so the cut now covers all four groups somewhere; no single new
   leaf covers more than three.
3. **The pressure-cooker times span 20 to 90 minutes** for tongues of 1–1.8 kg, and only one page prints a probe
   figure, in its FAQ rather than its method. The clock is the whole method and the clock is not agreed.
4. **No page states minutes per kilo for a braise or a slow cooker**, and the cured tongue (saltkokt) is still only
   touched through the Nordic slow-cooker adaptation.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
