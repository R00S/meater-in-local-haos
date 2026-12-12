<!-- KCE:CUT
type: cut
slug: swordfish
name: Swordfish Steak
name_sv: Svärdfisk
name_da: Sværdfiskebøf
category: fish
meat: white_fish
cut_type: White Fish
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- charcoal_grill
- grill
- pan_sear
- oven_bake
- braise
- sous_vide
doneness:
- name: medium
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
- name: well_done
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 66
  max_f: 150
  usda_safe: true
  recommended: true
improvement_potential: 886
cooking_methods_researched: 1 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-12-12
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 2
-->
# Swordfish Steak — Cut Overview

## Cut profile

Swordfish (*Xiphias gladius*, Italian: pesce spada, Turkish: kılıçbalığı, Swedish: svärdfisk, Spanish: pez espada) is a large, apex-predator, open-ocean fish found across tropical and temperate seas. Its flesh is uniquely dense, compact, and non-flaking — unlike the laminar flake structure of most fish, swordfish flesh is organised in coarse, meaty segments similar in texture to tuna or veal, which means it holds together under direct high heat instead of breaking apart. The flesh is white-to-pale-pink when raw, turning creamy-white and opaque when cooked. Fat content is moderate and distributed throughout, making it more forgiving than lean white fish.

Retail swordfish comes as cross-cut steaks (2–3 cm thick) containing the characteristic central grey-brown blood line, which is edible but stronger in flavour; it can be cut away if preferred. Internal temperature targets: pull at 52–57 °C for medium-rare (slightly translucent centre, preferred by Italian/Mediterranean cooks); 57–60 °C for medium. USDA minimum: 63 °C (145 °F).

Per-method application of the temperature evidence (each leaf carries its own consensus):

- **Pan sear** (5 sources): European cluster 52–60 °C, American band 54–63 °C — pull 54–57 °C fast, colour-judged.
- **Grill** (4 sources): 54–63 °C observed; thermometer-guided pull 54 °C, time-guided sources cook "through".
- **Charcoal grill** (4 sources): measured cluster 54–58 °C (SnS 54–57 °C, Sixt 55–58 °C), retail voice 63 °C.
- **Oven bake** (4 sources): only measured band 60–63 °C (Greek *plaki*); others timed 15–25 min, "cooked through".
- **Braise** (4 sources): only measured value 60 °C (Chinese red braise); moist-heat endpoints are texture-based.
- **Sous vide** (5 sources): bath cluster 54.4–55.5 °C, outliers 49 °C and 59 °C — full observed span 49–59 °C.

## Styckesprofil

Svärdfisk (*Xiphias gladius*) är en stor rovfisk från tropiska och tempererade hav, i Sverige vanligast som frysta biffar. Köttet är unikt tätt och kompakt, delat i grova köttiga segment som liknar tonfisk eller kalvkött snarare än vit fisk — det flagar inte och är ett av få fiskstycken som kan behandlas som en köttstek. Skär alltid tvärs mot fibern och grilla eller stek den på hög värme; den tål direkt grillvärme utan att falla isär och har högre temperaturtolerans än vanlig vitfisk. Är biffen för tunn blir den torr, så välj tjocka skivor och ta dem av värmen medan mitten fortfarande är glansig. Sonden sticks horisontellt in i den tjockaste delen.

## Research files by cooking method

- [Pan Sear](./swordfish-pan_sear.md)
- [Grill](./swordfish-grill.md)
- [Charcoal Grill](./swordfish-charcoal_grill.md)
- [Oven Bake](./swordfish-oven_bake.md)
- [Braise](./swordfish-braise.md)
- [Sous Vide](./swordfish-sous_vide.md)
## Improvement potential

886

How the number was reached is written in the branch timeline, `docs/22f5f8cd174ece44c9d712fd-0.11.0.x.md`.

Searched on 2026-12-12 for a second European sous-vide source: the German blog already in the leaf was the only one that surfaced, and the French query ("espadon sous vide") returned only American and UK-adjacent pages. So the US ×4 duplication in `sous_vide` and the BBC ×2 duplication in `pan_sear` are still open, and nothing was added to this cut.

**Remaining wall evidence — none claimed.** The two failed gate rows are ordinary incomplete collection, not hard walls: pan_sear keeps two BBC Good Food recipes (same publisher, one tradition) because both are the leaf's most temperature-explicit primary sources and deleting valid data to pass a metric would degrade it — the honest fix is a future non-British widening; sous_vide's corpus retrieved this session was four American sources plus one German, and a Dutch/French query returned zero results — the honest fix is a future search for UK/European sous-vide sources. Neither row carries a user-approved exception; both are open work.

### Improvement priorities

1. pan_sear: replace-or-add until no two sources share a tradition (one more non-British source does not fix it — one of the two BBC recipes must eventually be superseded by a distinct tradition)
2. sous_vide: find UK/European/Asian sous-vide swordfish sources to break the US ×4 duplication
3. Watch-list: sous_vide and oven_bake each rest on one or two measured sources; more thermometer-stating sources would firm up those consensus bands
