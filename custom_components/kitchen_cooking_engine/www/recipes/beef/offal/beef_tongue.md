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
improvement_potential: unrated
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

Not yet rated under the current system — read the criteria in `IMPROVEMENT_POTENTIAL_SYSTEM.md` and record a reading before using this file to order the queue.

### Improvement priorities

1. Cooking methods not researched — research what cooking methods are appropriate for this cut across culinary traditions; update the `methods:` list in the frontmatter and set `cooking_methods_researched: 1`
2. Method file `beef_tongue-braise.md` copies parent cut profile — rewrite `beef_tongue-braise.md`'s cut profile section with method-specific analysis — what this method does to this cut, carryover behaviour, why it suits it

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
