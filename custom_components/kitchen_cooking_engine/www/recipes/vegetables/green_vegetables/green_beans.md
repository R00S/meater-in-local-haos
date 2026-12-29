<!-- KCE:CUT
type: cut
slug: green_beans
name: Green Beans
name_sv: Haricots verts
name_da: Grønne bønner
category: vegetables
meat: green_vegetables
cut_type: Green Vegetables
methods:
- air_fryer
- boil
- grill
- oven_roast
- saute
- steam
doneness:
- name: crisp_tender
  target_c: 85
  target_f: 185
  min_c: 80
  min_f: 175
  max_c: 90
  max_f: 195
  usda_safe: true
- name: tender
  target_c: 95
  target_f: 203
  min_c: 90
  min_f: 195
  max_c: 100
  max_f: 212
  usda_safe: true
  recommended: true
cooking_methods_researched: 1 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-12-29
rest_time_min: 0
rest_time_max: 1
carryover_temp_c: 1
culinary_groups: [A, B, C, D]
-->
# Green Beans — Cut Overview

## Cut profile

Green beans (*Phaseolus vulgaris* and *Vigna unguiculata* — runner beans, French haricots verts, yard-long beans) boiled is the classic preparation in French haute cuisine, American home cooking, and the base technique in almost every global kitchen that uses fresh green beans. The target for boiled green beans is bright-green and tender-crisp: 78–82 °C (172–180 °F) inside the bean. Overcooked beans turn army-green, drab and mushy at 88+ °C. The classic French technique is to boil rapidly in a large quantity of salted water (blanching) for 3–5 minutes, then shock in ice water (*refresh*) to stop cooking and fix the bright green. MEATER probe: insert horizontally through the side of the longest/thickest bean at the mid-point; the probe must be in the water and not reading ambient air.

## Styckesprofil

Haricots verts är den späda, gröna brytbönan som i svensk butik säljs färsk i påse, fryst och ibland som bredare vaxbönor; den är en omogen balja av *Phaseolus vulgaris* med tunna, ätbara skal och små bönor inuti. Bönorna är fasta och knapriga råa och mjuknar snabbt av värme — de ska koka eller ångas kort och vara genomvarma men fortfarande spänstiga, annars tappar de både färg och tuggmotstånd. I svenskt kök kokas de till stekt kött och till högtidsbord, steks i smör med vitlök eller rostas i ugn med olja och salt. Skölj dem i kallt vatten efter kokning om de ska serveras senare, så stannar den gröna färgen och krispigheten.

## Temperature evidence

The cut holds 31 records across six leaves on 31 distinct citations: 16 HEAD cookbook citations kept as written and 15 new records with a full URL (all fetched on 2026-12-29; 14 `https://` and 1 `http://`); the HEAD `saute` r2 line also carries the bare URL `https://hot-thai-kitchen.com`, kept verbatim. Every printed thermal figure is recorded as printed, with both °F and °C where the source prints both. **Numeric pull figures: 16** — `boil` r1–r4 (4, 78–88 °C), `oven_roast` r1–r4 (4, all 82–86 °C), `saute` r1–r4 (4, 78–84 °C) and `steam` r1–r4 (4, all 78–82 °C). **Pull-only comparators: 2** — `steam` r1 and r3 print a pull figure but serve the beans at room temperature, so they count as pull figures without a numeric serving pair. **Numeric pull-and-serving pairs: 14** (`boil` r1–r4, `oven_roast` r1–r4, `saute` r1–r4, `steam` r2 and r4). **Medium figures: 8** — `oven_roast` r5 (190 °C) and r6 (225 °C fan), `grill` r1 (400–450 °F, no °C printed) and r2 (375–450 °F / 190–230 °C), `air_fryer` r1 (375 °F, no °C printed), r2 (375 °F / 190 °C), r3 (380 °F, no °C printed) and r4 (200 °C). **Records with no printed degree at all: 7** — `boil` r5–r6, `saute` r5–r6, `steam` r5, `grill` r3–r4. **One figure per record:** each record is counted once even where the page prints both scales. **Flagged records: 8** (the medium settings, see below). **Consensus leaves: 4** (`boil`, `oven_roast`, `saute`, `steam`; `grill` and `air_fryer` do not meet the 3-source gate).

**Convention and ceiling.** The cut's HEAD `doneness` blocks are kept byte-identical: `crisp_tender` (target 85 °C / 185 °F, band 80–90 °C / 175–195 °F, `usda_safe: true`) and `tender` (target 95 °C / 203 °F, band 90–100 °C / 195–212 °F, `usda_safe: true`, `recommended: true`). The cut's highest declared ceiling is 100 °C (the `tender` band). The 16 printed probe figures (78–88 °C) sit below it: the highest, 88 °C, is 12 °C below the ceiling, so **no probe record is flagged as a proximity flag**. The figure that best fits the `crisp_tender` band (80–90 °C) is the 78–88 °C range; the `recommended: true` key on the cut remains `tender`. **Medium settings sit above the 100 °C declared ceiling:** the two oven settings (`oven_roast` r5 at 190 °C, r6 at 225 °C fan), the two grill settings (`grill` r1 at 400–450 °F, r2 at 375–450 °F / 190–230 °C) and the four air-fryer settings (`air_fryer` r1 at 375 °F, r2 at 375 °F / 190 °C, r3 at 380 °F, r4 at 200 °C) are oven, grill or air-fryer settings, not probe readings; the cut declares no medium band, so all 8 are flagged for visibility and not as probe breaches. No regulator (USDA or Livsmedelsverket) sets an internal-temperature safety floor for green beans; the `usda_safe` flags on the bands are the HEAD values. **Flagged records: 8** (`oven_roast` r5, r6; `grill` r1, r2; `air_fryer` r1–r4; medium settings above the declared 100 °C ceiling, not probe readings).

| Source | Leaf | Country / tradition | Figure (as printed) | Method |
|---|---|---|---|---|
| Julia Child, Bertholle & Beck (HEAD) | `boil` r1 | FR / French | 78–82 °C (172–180 °F) pull and served (numeric pair) | blanch 5–7 min + butter toss |
| Fuchsia Dunlop (HEAD) | `boil` r2 | CN / Chinese | 78–82 °C (172–180 °F) pull; served slightly warm to room temperature (pull-only) | blanch 4–5 min, dressed |
| Claudia Roden (HEAD) | `boil` r3 | North African / Eastern Mediterranean | 84–88 °C (183–190 °F) pull and served (numeric pair) | simmer covered 15–18 min |
| Madhur Jaffrey (HEAD) | `boil` r4 | IN / Indian | 78–82 °C (172–180 °F) pull and served (numeric pair) | boil 5–7 min + tadka |
| Henrik Mattsson | `boil` r5 | SE / Swedish | no figure | boil up, stand off heat 3 min |
| ICA | `boil` r6 | SE / Swedish | no figure | boil about 4 min + butter toss |
| Yotam Ottolenghi (HEAD) | `oven_roast` r1 | Levantine–European (with doubt) | 82–86 °C (180–187 °F) pull and served (numeric pair) | oven 220 °C, 18–20 + 3 min |
| Madhur Jaffrey (HEAD) | `oven_roast` r2 | IN / Indian | 82–86 °C (180–187 °F) pull and served (numeric pair) | oven 220 °C, 20–22 min |
| Marcella Hazan (HEAD) | `oven_roast` r3 | IT / Italian | 82–86 °C (180–187 °F) pull and served (numeric pair) | oven 210 °C, 17–18 + 2–3 min |
| Deborah Madison (HEAD) | `oven_roast` r4 | US / American | 82–86 °C (180–187 °F) pull and served (numeric pair) | oven 220 °C, 20–22 min |
| Kevser Demir Turkdogan | `oven_roast` r5 | TR / Turkish | no core figure; oven 190 °C printed (flagged) | bake at 190 °C until potato browned |
| Lari Salminen | `oven_roast` r6 | SE / Swedish | no core figure; oven 225 °C fan printed (flagged) | bake about 20 min |
| Fuchsia Dunlop (HEAD) | `saute` r1 | CN / Chinese | 80–84 °C (176–183 °F) pull and served (numeric pair) | dry-fry 5–6 min + toss |
| Pailin Chongchitnant (HEAD) | `saute` r2 | TH / Thai | 78–82 °C (172–180 °F) pull and served (numeric pair) | wok stir-fry 4–5 min |
| Madhur Jaffrey (HEAD) | `saute` r3 | IN / Indian | 80–84 °C (176–183 °F) pull and served (numeric pair) | sauté 6–7 + 3–4 min |
| Julia Child (HEAD) | `saute` r4 | FR / French | 78–82 °C (172–180 °F) pull and served (numeric pair) | sauté 3–4 min after blanch |
| Selin Hıdır | `saute` r5 | TR / Turkish | no figure | toss high heat, covered 25–30 min |
| ICA | `saute` r6 | SE / Swedish | no figure | fry high heat about 5 + 1 min |
| Harumi Kurihara (HEAD) | `steam` r1 | JP / Japanese | 78–82 °C (172–180 °F) pull; served room temperature (pull-only) | steam 5–7 min |
| Madhur Jaffrey (HEAD) | `steam` r2 | IN / Indian | 78–82 °C (172–180 °F) pull and served (numeric pair) | steam 5–7 min + tadka |
| Fuchsia Dunlop (HEAD) | `steam` r3 | CN / Chinese | 78–82 °C (172–180 °F) pull; served room temperature (pull-only) | steam 7–9 min |
| Julia Child, Bertholle & Beck (HEAD) | `steam` r4 | FR / French | 78–82 °C (172–180 °F) pull and served (numeric pair) | steam 5–7 min + butter toss |
| Line Felholt | `steam` r5 | SE / Swedish | no figure | steam in shallow water 6–8 min |
| Erin Jensen | `grill` r1 | US / American | no core figure; grill 400–450 °F printed (flagged) | foil tray, 9–12 min |
| Ben Isham-Smith | `grill` r2 | American-style barbecue | no core figure; grill 375–450 °F / 190–230 °C printed (flagged) | griddle, about 10 min |
| Tarla Dalal | `grill` r3 | IN / Indian | no figure | griller pan 3–4 min |
| Paul Svensson | `grill` r4 | Nordic (Swedish-speaking Finland) | no figure | ember grill in a sieve |
| Kristina Vänni | `air_fryer` r1 | US / American | no core figure; air-fryer 375 °F printed (flagged) | air-fry 8–10 min |
| Lisa Bryan | `air_fryer` r2 | US / American | no core figure; air-fryer 375 °F / 190 °C printed (flagged) | air-fry 7–8 min |
| Meeta Arora | `air_fryer` r3 | IN / Indian (Chinese-style) | no core figure; air-fryer 380 °F printed (flagged) | air-fry 6–8 min |
| Airfryer Receptbok | `air_fryer` r4 | SE / Swedish | no core figure; air-fryer 200 °C printed (flagged) | air-fry 8 min |

The printed pull figures span 78 °C to 88 °C (172 °F to 190 °F): `steam` 78–82 °C, `saute` 78–84 °C, `oven_roast` 82–86 °C and `boil` 78–88 °C (the 84–88 °C record is the soft North African tomato-simmered endpoint). The cut's HEAD bands are unchanged (`crisp_tender`: target 85 °C / 185 °F, band 80–90 °C / 175–195 °F; `tender`: target 95 °C / 203 °F, band 90–100 °C / 195–212 °F, `recommended: true`). The leaves record the pull figures and the medium settings as printed and do not convert or average them. Four leaves meet the 3-source gate; the medium records and the no-figure records are excluded from the ranges, and `grill` and `air_fryer` have no numeric source.

## Names for this cut in other languages

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| B | English | green beans / haricots verts / string beans | Cut frontmatter `name: Green Beans`; HEAD records and fetched English pages (The Kitchn, Downshiftology, The Wooden Skillet, TheOnlineGrill, Tarla Dalal) use "green beans"; Receptfavoriter says "gröna bönor, brytbönor, haricots verts eller vaxbönor" | this cut |
| B | French | haricots verts | Cut frontmatter `name_sv: Haricots verts`; HEAD boil profile and Julia Child records; fetched LCHF-arkivet and Airfryer Receptbok cards use "haricots verts" | this cut |
| D | Swedish | haricots verts / gröna bönor / brytbönor / vaxbönor | Cut frontmatter `name_sv: Haricots verts`; fetched Receptfavoriter, ICA and Airfryer Receptbok cards use all four terms | this cut |
| D | Danish | grønne bønner | Cut frontmatter `name_da: Grønne bønner` | this cut |
| C | Turkish | taze fasulye | Fetched Lezzet (`saute` r5) title "Taze Fasulye Kavurması" and body "taze fasulye"; fetched Turkish Style Cooking (`oven_roast` r5) title "Baked Green Beans" for the Turkish green bean | this cut |
| A | Chinese | dòu jiǎo (豆角) / sìjìdòu (四季豆) | HEAD `boil` r2 names *dòu jiǎo*, 豆角 (yard-long beans); HEAD `saute` r1 title "Gān Biān Sìjìdòu (干煸四季豆)" | this cut |
| B | Italian | fagiolini | HEAD `oven_roast` r3 title "Fagiolini al Forno con Aglio" | this cut |
| A | Thai | tua fak yao | HEAD `saute` r2 title "Pad Tua Fak Yao (Thai Stir-Fried Yard-Long Beans)" | this cut |

All eight rows rest on the cut's own frontmatter and records; no other language name is claimed, because Japanese, Hindi, German, Polish and Russian names for green beans were not looked up in a fetched source for this cut.

## Prominent recipes

### Baking tray green beans with potato and red pepper (Kevser Demir Turkdogan, Turkish)
**Source**: turkishstylecooking.com; https://turkishstylecooking.com/baked-green-beans-recipe.html (published 21 August 2023; fetched 2026-12-29) · **Serves** 2
Green beans, diced potato and red pepper are tossed with olive oil, paprika and salt and baked at 190 °C until the potatoes are lightly browned; served hot, warm or cold with a yoghurt-tahini-garlic sauce. Stored as `oven_roast` r5.

### Taze Fasulye Kavurması (Selin Hıdır, Turkish)
**Source**: lezzet.com.tr; https://www.lezzet.com.tr/yemek-tarifleri/sebze-yemekleri/zeytinyaglilar/taze-fasulye-kavurmasi-tarifi (published 8 June 2026; updated 26 November 2026; fetched 2026-12-29) · **Serves** 4
Green beans are turned in olive oil with onion, green pepper, tomato, tomato paste and a piece of sugar over high heat, then covered and simmered 25–30 minutes until completely soft; served warm or lukewarm. Stored as `saute` r5.

### Gröna bönor i airfryer (Redaktionen, Airfryer Receptbok, Swedish)
**Source**: airfryer-receptbok.se; https://airfryer-receptbok.se/grona-bonor-i-airfryer (published 15 March 2025; updated 7 October 2026; fetched 2026-12-29) · **Serves** 4
Haricots verts tossed with olive oil, salt, garlic powder and chilli flakes and air-fried at 200 °C for 8 minutes, shaken after 4 minutes, finished with flaky salt. Stored as `air_fryer` r4.

### Grilled Green Beans in Foil (Erin Jensen, American)
**Source**: thewoodenskillet.com; https://thewoodenskillet.com/grilled-green-beans (published 14 August 2023; updated 24 April 2026; fetched 2026-12-29) · **Serves** 8
Beans oiled, salted and peppered, cooked 9–12 minutes in a foil tray on a covered grill at 400–450 °F with occasional tossing. Stored as `grill` r1.

### Kolgrillad sparris med bönor och gremolata (Paul Svensson, Strömsö / Svenska Yle, Nordic)
**Source**: yle.fi; https://yle.fi/a/7-10098553 (published 27 May 2026; fetched 2026-12-29) · **Serves** not stated
Green beans, wax beans and asparagus grilled in a sieve directly in the embers, then tossed warm with a ramp, lemon-zest and parsley gremolata. Stored as `grill` r4.

## Research files by cooking method

| Method | Leaf | Records | Traditions | Groups | Numeric sources | Status |
|---|---|---|---|---|---|---|
| Air Fryer | [Air Fryer](./green_beans-air_fryer.md) | 4 | US ×2, IN (Chinese-style), SE | A, B, D | 0 numeric; 4 medium (all flagged) | complete; no consensus; new leaf this pass; no Group C (honest negative) |
| Boil | [Boil](./green_beans-boil.md) | 6 | FR, CN, North African/E. Med., IN, SE ×2 | A, B, C, D | 4 numeric pairs (HEAD); 0 medium; 2 no figure | complete; consensus opened (78–88 °C); two fetched Swedish records added |
| Grill | [Grill](./green_beans-grill.md) | 4 | US, US-style BBQ, IN, Nordic | A, B, D | 0 numeric; 2 medium (flagged); 2 no figure | complete; no consensus; new leaf this pass; no Group C (honest negative) |
| Oven Roast | [Oven Roast](./green_beans-oven_roast.md) | 6 | Levantine–European (with doubt), IN, IT, US, TR, SE | A, B, C, D | 4 numeric pairs (HEAD); 2 medium (flagged); 0 no figure | complete; consensus opened (82–86 °C); two fetched records added |
| Sauté | [Sauté](./green_beans-saute.md) | 6 | CN, TH, IN, FR, TR, SE | A, B, C, D | 4 numeric pairs (HEAD); 0 medium; 2 no figure | complete; consensus opened (78–84 °C); two fetched records added |
| Steam | [Steam](./green_beans-steam.md) | 5 | JP, IN, CN, FR, SE | A, B, D | 4 pull figures (HEAD: 2 pairs + 2 pull-only); 0 medium; 1 no figure | complete; consensus opened (78–82 °C); one fetched Swedish record added; no Group C (honest negative) |

All six declared methods have a leaf file and every leaf meets the 4–6-source collection floor (`boil`, `oven_roast` and `saute` hold six, `steam` holds five, `grill` and `air_fryer` hold four). `methods:` equals the leaves exactly: `air_fryer`, `boil`, `grill`, `oven_roast`, `saute`, `steam`. The method sweep on 2026-12-29 added two new method leaves and examined others that did **not** become leaves:

- `air_fryer` — **registered and given a leaf this pass** (`green_beans-air_fryer.md`, four records, Groups A, B, D). Qualifying named-author cards exist for air-fried green beans in the US (The Kitchn, Downshiftology), Indian Chinese-style air-fried beans (Meeta Arora / Piping Pot Curry) and a Swedish air-fryer publication card (Airfryer Receptbok). No Group C air-fryer card was found.
- `grill` — **registered and given a leaf this pass** (`green_beans-grill.md`, four records, Groups A, B, D). Qualifying cards exist for US foil-tray and griddle beans (Erin Jensen / The Wooden Skillet; Ben Isham-Smith / TheOnlineGrill), Indian griller-pan beans (Tarla Dalal) and a Nordic chef's ember-grilled bean and asparagus salad (Paul Svensson / Strömsö, Svenska Yle). No Group C grill card with a named author was found.
- `braise` — examined and not registered: Turkish *taze fasulye* cards (Give Recipe, Cooking Gorgeous, Foolproof Living, Vidar Bergum, Yemek.com) and a Turkish covered-simmer *taze fasulye kavurması* exist, but `saute` r5 already records the named-author Turkish covered-simmer card and no separate 4–6-source braise-only leaf with named authors was built this pass; logged in Open gaps.
- `pan_fry` — examined and not registered: the Swedish fried-bean cards sit in `saute` (ICA *Vitlöksstekta vaxbönor*, Receptfavoriter *Gröna bönor med vitlök, rödlök och olivolja*); no 4–6-source leaf with non-overlapping records was built.
- `microwave` — examined and not registered: Receptfavoriter (`boil` r5) and iFORM (`steam` r5) give microwave routes alongside boiling/steaming; no microwave-only leaf was built.
- `deep_fry` — examined and not registered: iFORM's "bönpommes" (oven) and English fried green bean cards without a named author on a fetch were examined; no qualifying 4–6-source named-author leaf was built.
- `charcoal_grill` — covered inside `grill` (Paul Svensson ember-grill card in `grill` r4).
- `stir_fry` — kept in `saute` (Chinese dry-fry, Thai wok and Indian tadka records).
- `pan_sear`, `smoker`, `poach`, `sous_vide`, `oven_broil`, `confit`, `salt_bake` — not registered and not searched separately this pass. Dishes such as salads, gratins, casseroles and soups are dishes, not method leaves.

No empty leaf was created and no method without a qualifying 4–6-source leaf was added to `methods:`.

## Open gaps

### State of the cut — 2026-12-29 (first full pass)

Six leaves, six methods (`methods:` equals the leaves exactly). This pass rebuilt the four old leaves in the current format while keeping their HEAD records verbatim (one added `**Tradition**` line each) and their `## Cut profile` and `## Styckesprofil` byte-identical, added `culinary_groups` to the cut and all leaves, added `Tree position` tables to all six leaves and corrected the stale `docs/recipe_research/` path, created the new `air_fryer` and `grill` leaves, added `culinary_groups: [A, B, C, D]` to the cut, `quality_assessed` → 2026-12-29, and the temperature evidence table, language index, Prominent recipes, Research files table, method sweep and cross-cut declaration:

1. `boil` went from four records to six: Henrik Mattsson / Receptfavoriter (Swedish, **Group D**) and ICA (Swedish, **Group D**). Records 1–4 kept verbatim (each with one `**Tradition**` line added). **`## Temperature consensus` opened** on the four numeric HEAD records (range 78–88 °C).
2. `oven_roast` went from four records to six: Kevser Demir Turkdogan / Turkish Style Cooking (Turkish, **Group C**) and Lari Salminen / LCHF-arkivet (Swedish, **Group D**). Records 1–4 kept verbatim (each with one `**Tradition**` line added). **`## Temperature consensus` opened** on the four numeric HEAD records (range 82–86 °C).
3. `saute` went from four records to six: Selin Hıdır / Lezzet (Turkish, **Group C**) and ICA (Swedish, **Group D**). Records 1–4 kept verbatim (each with one `**Tradition**` line added). **`## Temperature consensus` opened** on the four numeric HEAD records (range 78–84 °C).
4. `steam` went from four records to five: Line Felholt / iFORM (Swedish, **Group D**). Records 1–4 kept verbatim (each with one `**Tradition**` line added). **`## Temperature consensus` opened** on the four numeric HEAD records (range 78–82 °C).
5. `air_fryer` is a **new leaf** with four fetched records, all dated 2026-12-29: Kristina Vänni / The Kitchn (American, **Group B**), Lisa Bryan / Downshiftology (American, **Group B**), Meeta Arora / Piping Pot Curry (Indian, Chinese-style, **Group A**) and Airfryer Receptbok (Swedish, **Group D**). No record prints a degree; all four print air-fryer settings (flagged medium). The leaf has no Group C record.
6. `grill` is a **new leaf** with four fetched records, all dated 2026-12-29: Erin Jensen / The Wooden Skillet (American, **Group B**), Ben Isham-Smith / TheOnlineGrill (American-style barbecue, **Group B**), Tarla Dalal (Indian, **Group A**) and Paul Svensson / Strömsö, Svenska Yle (Nordic, **Group D**). R1 and R2 print grill settings (flagged medium); r3 and r4 print no degree. The leaf has no Group C record.

Still open, as search results rather than assertions:

1. **Group gaps in individual leaves**: `steam`, `air_fryer` and `grill` have **no Group C record** (steam A3 B1 D1; air_fryer A1 B2 D1; grill A1 B2 D1). `boil`, `oven_roast` and `saute` cover all four groups A–D. On the cut as a whole: A ×11, B ×9, C ×4, D ×7 = 31 records.
2. **Numeric gaps**: four leaves have a consensus table (3+ numeric sources each): `boil` (4 numeric, 78–88 °C), `oven_roast` (4 numeric, 82–86 °C), `saute` (4 numeric, 78–84 °C) and `steam` (4 pull figures: 2 pairs + 2 pull-only, 78–82 °C). `air_fryer` has none (0 numeric; 4 medium settings) and `grill` has none (0 numeric; 2 medium settings and 2 no-figure records). **No record fetched on 2026-12-29 prints an internal temperature or probe step** — all 15 new cards print oven, grill or air-fryer settings, or no degree, and judge doneness by colour, bite, a skewer or time. All numeric probe figures are HEAD cookbook records and were kept verbatim; the HEAD records' probe steps and temperatures are accepted as written, not verified against the books this pass.
3. **Medium-setting flags**: the cut declares no medium band. The 8 medium settings (oven 190 °C in `oven_roast` r5 and 225 °C fan in r6; grill 400–450 °F in `grill` r1 and 375–450 °F / 190–230 °C in r2; air-fryer 375 °F in `air_fryer` r1, 375 °F / 190 °C in r2, 380 °F in r3 and 200 °C in r4) are above the declared 100 °C ceiling and are all flagged for visibility, not as probe breaches. The 16 probe figures run 78–88 °C: the highest, 88 °C, is 12 °C below the ceiling, so no probe record is flagged. **Flagged records: 8.** No regulator (USDA or Livsmedelsverket) sets an internal-temperature safety floor for green beans.
4. **Frozen-prose mismatch**: the cut's HEAD `## Cut profile` describes boiling and the frozen `## Styckesprofil` speaks of green beans generally; the cut now carries six leaves including air-frying, grilling, oven-roasting, sautéing and steaming. Both are kept byte-identical this pass as the rules require; rewriting the cut profile for the six-method cut needs an explicit decision outside this pass.
5. **Boundary and byline caveats in new records**: `boil` r5 (Henrik Mattsson / Receptfavoriter) is a 2-serving Swedish card that steeps the beans 3 minutes off the heat and gives a microwave route; r6 (ICA) is a 2008 editorial card that boils 4 minutes then finishes the beans in butter with shallot and garlic (a boil-then-sauté finish). `oven_roast` r5 (Kevser Demir Turkdogan / Turkish Style Cooking) mixes green beans with potato and red pepper and prints no bake time, only 190 °C until the potatoes brown; r6 (Lari Salminen / LCHF-arkivet) tops the beans with feta and bakes at 225 °C fan, using frozen beans in the writer's own test. `saute` r5 (Selin Hıdır / Lezzet) starts as a high-heat toss and finishes covered 25–30 minutes, the Turkish *kavurma*–*taze fasulye* boundary, and prints no °C; r6 (ICA) is an editorial card from *Buffé* no. 5, 2019 that fries bare wax beans or haricots verts with garlic at the end. `steam` r5 (Line Felholt / iFORM) is titled "Kokta gröna bönor" but steams in a shallow layer of water in the saucepan; the bean is partly boiled and partly steamed. `air_fryer` r1 (The Kitchn) prints 375 °F without °C; r2 (Downshiftology) is a named cookbook author's card with no preheat; r3 (Meeta Arora / Piping Pot Curry) is an Indian recipe developer's Chinese-style recipe that prints 380 °F without °C and cites US restaurant chains as inspiration; r4 (Airfryer Receptbok) is signed *Redaktionen* (editorial team, no named human author) and preheats 3 minutes. `grill` r1 (The Wooden Skillet) prints 400–450 °F without °C; r2 (TheOnlineGrill) is a BBQ site card printing 375–450 °F / 190–230 °C; r3 (Tarla Dalal) is a 2-serving mixed grilled-vegetable snack on a griller pan with pre-blanched beans; r4 (Paul Svensson / Strömsö, Svenska Yle) mixes green beans, wax beans and asparagus, is grilled in a sieve in the embers, and prints no servings, times or degrees.
6. **Method leads not opened**: `braise` (Turkish *taze fasulye* cards from Give Recipe, Cooking Gorgeous, Foolproof Living, Vidar Bergum, Yemek.com exist but were not built into a separate 4–6-source leaf; `saute` r5 already records one covered-simmer Turkish card); `pan_fry` (Swedish fried-bean cards sit in `saute`); `microwave` (routes inside `boil` r5 and `steam` r5); `deep_fry` (not built; no named-author fetch); `charcoal_grill` covered inside `grill`; `stir_fry` kept in `saute`; `smoker`, `poach`, `sous_vide`, `oven_broil`, `confit`, `salt_bake` not searched separately; soups, gratins, casseroles and salads that do not cook the beans as a standalone method are dishes, not method leaves. Held and rejected pages are listed in each leaf's search log.

### Cross-cut URL overlap

All 15 full URLs cited across the six leaves were checked tree-wide in `recipes/`:

- `boil`: receptfavoriter.se/recept/kokta-grona-bonor; ica.se/recept/smorsvangda-gula-och-grona-bonor-644031
- `oven_roast`: turkishstylecooking.com/baked-green-beans-recipe.html; lchfarkivet.se/recept/haricots-verts-i-ugn-med-fetaost
- `saute`: lezzet.com.tr/yemek-tarifleri/sebze-yemekleri/zeytinyaglilar/taze-fasulye-kavurmasi-tarifi; ica.se/recept/vitloksstekta-vaxbonor-725624
- `steam`: iform.se/nyttig-mat/gronabonor
- `air_fryer`: thekitchn.com/air-fryer-green-beans-recipe-23199186; downshiftology.com/recipes/air-fryer-green-beans; pipingpotcurry.com/air-fryer-green-beans-chinese; airfryer-receptbok.se/grona-bonor-i-airfryer
- `grill`: thewoodenskillet.com/grilled-green-beans; theonlinegrill.com/grilled-green-beans; tarladalal.com/grilled-sweet-potatoes-green-beans-and-cherry-tomatoes-42334r; yle.fi/a/7-10098553

None of the 15 new URLs is shared with another cut file (**0 cross-cut URL overlaps for the new URLs**) and none repeats inside this cut (**0 intra-cut duplicates**). The 16 HEAD cookbook records carry book citations; the HEAD `saute` r2 line additionally carries the bare URL `https://hot-thai-kitchen.com`, kept verbatim from HEAD, and that bare domain also appears in `cabbage`, `corn_on_cob` and `roasted_tomatoes` (it is not a new URL from this pass). Domains that also appear on other cuts with different URLs include allrecipes.com, cookieandkate.com, downshiftology.com, eatingwell.com, epicurious.com, foodnetwork.com, giverecipe.com, ica.se, koket.se, lchfarkivet.se, lezzet.com.tr, recipetineats.com, receptfavoriter.se, seriouseats.com, thekitchn.com and tarladalal.com. None of those other pages is the same URL.
