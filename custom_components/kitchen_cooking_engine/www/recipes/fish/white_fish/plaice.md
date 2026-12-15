<!-- KCE:CUT
type: cut
slug: plaice
name: Plaice
name_sv: Rödspätta
name_da: Rødspætte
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
- steam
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
improvement_potential: 1678
cooking_methods_researched: 5
quality_assessed: 2026-05-31
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 1
-->
# Plaice — Cut Overview

## Cut profile

European plaice (*Pleuronectes platessa*, Swedish: rödspätta / spätta, German: Scholle, Danish: rødspætte, Dutch: schol) is a premium flatfish of the family Pleuronectidae and one of the most commercially important and widely consumed fish in Northern Europe, particularly in the UK, Denmark, Germany, and the Netherlands. It is distinguishable by the bright orange-red spots on its dark upper side. Fat content is low (1–2 g per 100 g) and the white flesh is very mild, slightly sweet, and delicate — considered finer than flounder. Plaice is sold whole or as fillets (typically 4 per fish); because the fillets are thin (8–15 mm) cooking time is very short. Pan-frying is the dominant preparation: whole plaice or fillets are coated in flour and pan-fried in butter (*Scholle nach Finkenwerder Art* in Hamburg — the classic German version with bacon and shrimp). Oven-baking is also common. Grilling whole over moderate heat is traditional in Denmark and the Netherlands. Hot smoking whole plaice or large fillets in a stovetop box smoker (*røgekasse*, *abu-röken*) is practised in Scandinavia and Germany. Commercially smoked plaice (*Räucherscholle*) is sold throughout Germany and Scandinavia. Probe placement: insert from the thickest edge into the top fillet, clear of the central bone.

## Styckesprofil

Rödspätta (*Pleuronectes platessa*) är en plattfisk och en av de mest köpta fiskarna i Nordeuropa, lätt att känna igen på de orange-röda fläckarna på ovansidan. Fetthalten är låg (1–2 g fett per 100 g) och köttet vitt, milt och fast med en fin, söt smak. I svensk fiskdisk säljs den hel eller som filé, och klassikern är panerad och stekt rödspätta med remouladsås, citron och kokt potatis; den är också vanlig rökt och inlagd. Rödspättan är klar när köttet lättar från benet och ytan är gyllene, och den blir torr av för lång tid i pannan. Sonden sätts i den tjockaste delen ovanför ryggraden.

## Research files by cooking method

- [Pan Fry](./plaice-pan_fry.md)
- [Oven Bake](./plaice-oven_bake.md)
- [Grill](./plaice-grill.md)
- [Smoker](./plaice-smoker.md) *(1 of 4 sources — gate open)*
- [Steam](./plaice-steam.md)

## Improvement potential

**1678** — the base for this category is 3350.
The improvement potential falls as the file gains data, so a lower number means less is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 392 leaves, 576 records (eighteen), 192 culinary groups,
160 method descriptions, 128 numeric temperature sections, 64 cut temperatures, 32 safe temperature,
0 behaviour.

The cut is now the best-covered flatfish in the tree: five leaves, five methods, eighteen fetched records.
What it is not is diverse. Seventeen of the eighteen records are Group B — Swedish, Danish, German, British,
Norwegian — and the only other is the German record in the steam leaf. Groups A, C and D have nothing except
the steam leaf's Asian records. `smoker` is the weak method: one record, and every German guide that names
plaice as smokeable puts it below the fatty species.

### Improvement priorities

1. `plaice-smoker.md` — three records owed for the gate. Leads not yet read: a German *Räucherscholle*
   smokehouse page, a Danish *røget rødspætte* fish-shop page, a Swedish *rökt rödspätta*.
2. `groups_a_c_d_absent` — one Group C (African, Arabic, Caribbean) and one Group D (Finnish, Baltic, Slavic)
   record across any leaf. Plaice is fished in the Baltic; a Finnish or Polish record should exist.
3. `well_done_unsupported` — the cut recommends 63 °C, the grill leaf's only probe record pulls at 55 °C and
   rests to 60 °C, and the oven leaf's records top out at 52 °C. Nothing in this cut evidences 63 °C.
4. `duplicate_tradition` (oven_bake) — four of four Nordic; the pan_fry and grill leaves now carry German
   and British material the oven leaf could borrow a structure from, but no new oven record was found.
5. `leaf_without_any_temperature` (steam) — still unread this pass.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*

## Data state and gaps

<!-- ledger-state: leaves=5 sources=18 silent=0 silent_leaves=0 methods=pan_fry,oven_bake,grill,smoker,steam -->

State on 2026-12-12: five leaves, eighteen source records, three of them naming an internal temperature
(55 °C in the grill leaf, and the oven leaf's 50–52 °C figures), and sixteen of the eighteen Group B. The cut
declares five methods and has a leaf for each.

| gap | status | evidence | effort | yield |
|---|---|---|---|---|
| `leaf_below_gate:smoker` | open | `plaice-smoker.md` carries 1 fetched record (Küchengötter wok smoke, 90 °C falling, 30 min) | M | three more; German commercial *Räucherscholle* is the likeliest next find |
| `groups_a_c_d_absent` | open | 17 of 18 records Group B | L | one Group C and one Group D record across any leaf |
| `well_done_unsupported` | open | hub recommends 63 °C; the grill probe pulls at 55 °C and rests to 60 °C, oven records top out at 52 °C | M | a doneness decision for flatfish generally, not just plaice |
| `duplicate_tradition` (oven_bake) | open | `plaice-oven_bake.md` — four of four records Nordic (SE ×3, DK ×1) | S | a German *Scholle*, Dutch *schol* or British plaice oven record with a temperature |
| `leaf_without_any_temperature` (steam) | unverified | `plaice-steam.md` was not re-read this pass | S | read it and record its state, or leave the gap open knowingly |
