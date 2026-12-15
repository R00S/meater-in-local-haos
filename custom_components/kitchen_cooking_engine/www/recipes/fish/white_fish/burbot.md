<!-- KCE:CUT
type: cut
slug: burbot
name: Burbot
name_sv: Lake
name_da: Knude
category: fish
meat: white_fish
cut_type: White Fish
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- pan_fry
- oven_bake
- smoker
- braise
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
improvement_potential: 2398
cooking_methods_researched: 4
quality_assessed: 2026-05-31
rest_time_min: 0
rest_time_max: 3
carryover_temp_c: 2
-->
# Burbot — Cut Overview

## Cut profile

Burbot (*Lota lota*, Swedish: lake, German: Trüsche / Aalraupe, French: lote / lotte de rivière, Finnish: made) is the only freshwater member of the cod family (Gadiformes) and the only gadiform fish that lives entirely in freshwater and brackish water. It is widely distributed across northern Europe (Scandinavia, Finland, Russia, Germany, Alpine lakes), Canada, and northern North America. Burbot is sometimes called "freshwater cod" or "freshwater ling". The body has a distinctive structure: thick, rounded loins above the ribcage (20–30 mm) that transition into a thin, eel-like tapering tail (5–10 mm) — these two sections cook at very different rates and are treated separately in practice. The flesh is extremely lean (under 1 g fat per 100 g), brilliantly white, firm, and very cod-like in texture and flavour — many consider it superior to saltwater cod. The liver is exceptionally large and rich in Vitamin D (comparable to cod liver oil); it is a delicacy in Scandinavia, Finland, and Russia. The skin is tough and scaleless; the traditional preparation is "stocking removal" — score around the head and pull the skin off in one piece with pliers before filleting. Burbot is most active and best-tasting in winter (under ice). Common preparations include pan-frying fillets in butter (thick loins fry like cod; thin tail is best deep-fried or used in fish cakes), oven-baking, braising, and making burbot soup (*lakelohi* in Finnish, *Trüschensuppe* in German). Hot smoking in a stovetop box smoker (*abu-röken*, *savustuslaatikko*) is used in Scandinavia and Finland. Probe placement: insert into the thickest part of the loin, from the thick side, parallel to the spine, clear of the backbone.

## Styckesprofil

Lake (*Lota lota*) är den enda sötvattensmedlemmen i torskfamiljen och finns i norra Europa, Finland, Ryssland och Nordamerika — i Sverige främst i Norrland och Dalarna, ofta fiskad på vintern under isen. Kroppen är tydligt tvådelad: tjocka runda ländstycken ovanför revbenen (20–30 mm) som övergår i en tunn, ålliknande svans (5–10 mm), och delarna tillagas olika snabbt — länden steker du som torsk, den tunna svansen passar till fritering eller fiskbiffar. Köttet är kritvitt, mycket magert (under 1 g fett per 100 g), fast och torsklikt i smaken. Skinnet är segt och fjällfritt och dras av som en strumpa efter ett snitt runt huvudet. Levern är stor och rik på D-vitamin och räknas som en delikat i Skandinavien och Finland, där lake också äts i soppa och varmrökt i röklåda. Lägg sonden i den tjockaste delen av länden, från tjocksidan och parallellt med ryggraden.

## Research files by cooking method

- [Pan Fry](./burbot-pan_fry.md)
- [Oven Bake](./burbot-oven_bake.md)
- [Smoker](./burbot-smoker.md) *(searched negative — no source recipe yet)*
- [Braise](./burbot-braise.md) *(3 of 4 sources — gate open)*

## Improvement potential

**2398** — the base for this category is 3350.
The improvement potential falls as the file gains data, so a lower number means less is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 120 leaves (oven_bake 96, pan_fry and braise 8 each below the gate,
smoker a searched negative at 8), 320 records (ten), 160 culinary groups (D in three leaves, B with D in
pan_fry and braise), 96 method descriptions, 32 numeric temperature sections (pan_fry only), 64 cut
temperatures, 32 safe temperature, 0 behaviour.

The deduction is small for a cut with four leaves because three of them are thin. Every method is declared
and every method now has a file, but only `oven_bake` reaches the four-source gate. The oven leaf is the
strong one: four fetched pages, Finnish and Russian, 180–200 °C, 20–40 minutes by weight. `braise` has three
(German, Russian, Finnish) and records that no page states a temperature at all. `smoker` is a searched
negative: German and Finnish species pages say the fish can be smoked and none gives a method. `pan_fry`
still has three records.

Groups A and C absent — burbot is a circumpolar northern fish with no culinary tradition in tropical East
Asian or African/Caribbean/Arabic cuisines. No verified Japanese, Chinese, Korean, African, or Arabic burbot
recipe was found in any pass. Recorded as debt, not as a verified zero: no source was searched in those
languages this pass either.

### Improvement priorities

1. `burbot-braise.md` — one more fetched braised, stewed or poached burbot page to close the gate. The
   German *Rutte* roulade and the Russian *налим в горшочках* (pot-braised) are the leads not yet read.
2. `burbot-smoker.md` — the gate is untouched. Four fetched smoking records are owed, ideally a Finnish
   box-smoke page, a Swedish smokehouse, a German *Tischräucherofen* recipe and a Russian hot-smoke.
3. `burbot-pan_fry.md` — one more verified record for the gate, Group B or D; the four that are owed one
   source for the gate is the cheapest repair in the cut.
4. `well_done_unsupported` — the cut recommends 63 °C and no burbot page in any leaf states an internal
   temperature. The 63 °C is USDA's figure, carried in the frontmatter, not a reading from a source.
5. Missing Culinary Group A and C traditions — Amur basin and any African, Arabic or Persian context. Debt,
   not a to-do with a named lead.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*

## Data state and gaps

<!-- ledger-state: leaves=4 sources=10 silent=0 silent_leaves=0 methods=pan_fry,oven_bake,smoker,braise -->

State on 2026-12-12: four leaves, ten source records, none of them naming an internal temperature, and all
of them Group B or D. The cut declares four methods and now has a file for each.

| gap | status | evidence | effort | yield |
|---|---|---|---|---|
| `leaf_below_gate:braise` | open | `burbot-braise.md` carries 3 fetched records (DE, RU, FI) | S | one German or Russian pot-braise closes it |
| `leaf_searched_negative:smoker` | open | `burbot-smoker.md` carries 0 records; four languages searched, species pages name smoking without a method | L | uncertain; the fish is smokeable but no written recipe was found |
| `leaf_below_gate:pan_fry` | open | `burbot-pan_fry.md` carries 3 records | S | one more Group B or D record |
| `well_done_unsupported` | open | hub recommends 63 °C; no burbot record in any leaf states a temperature | M | a doneness decision for lean freshwater white fish generally |
| `groups_a_c_absent` | open | all ten records are Group B or D | L | no verified recipe in those traditions was found in any pass |
