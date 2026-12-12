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
improvement_potential: 2335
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
- [Slow Cooker](./beef_tongue-slow_cooker.md)
## Improvement potential

**2335** — the base for this category is 3455. The reading falls as the file gains data, so a lower number means less
is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 192 leaves (two at the gate), 256 records (eight), 160 culinary groups (five
labelled instances), 64 method descriptions, 64 numeric temperature sections, 64 leaf behaviour, 64 cut
temperatures, 32 safe temperature, 96 cut behaviour (both profiles reason across the 85–95 °C pot, the 90–95 °C pull
and the peel-while-warm window).

What is open, and where the next pass would gain most:

1. **The method survey has not started.** `cooking_methods_researched` stays 0. Braise and slow cooker are the two
declared methods and they are near-identical pots; nobody has asked whether tongue is grilled, smoked, pressure
   cooked or served cold as a cured cut in any tradition. For an offal cut with a strong identity in several
   kitchens, that is the largest untested question in the file.
2. **The braise leaf has no Group A record.** British, French, Mexican and Levantine; the slow cooker adds Vietnamese
   but no Group C. The two leaves together cover A, B, C and D, and neither covers more than three.
3. **The disagreeing number is 90–95 °C across eight records** — a five-degree band with no page behind it. Every
   record is a book citation from an earlier pass, and the peel-while-warm instruction, which is the part a cook
   actually gets wrong, is asserted in identical words four times.
4. **Nothing in the file says how long a tongue takes per kilo.** The records give 2.5–3 hours for 1.4–2 kg and
   8 hours on LOW for the same range, and no source states a rate.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
