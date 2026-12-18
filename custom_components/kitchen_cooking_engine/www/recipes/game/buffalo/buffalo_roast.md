<!-- KCE:CUT
type: cut
slug: buffalo_roast
name: Buffalo Roast
name_sv: Buffelstek
name_da: Bøffelsteg
category: game
meat: buffalo
cut_type: Buffalo
culinary_groups: []
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- braise
- oven_roast
- smoker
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
cooking_methods_researched: 0 # Method survey open: the 2026-12-18 pass kept the three declared leafed methods (braise, oven_roast, smoker) and added no new leaf. Queued leads: slow_cooker and reverse_sear have fetched evidence inside leaves but no 4–6-source set; pressure_cooker (beckandbulow page) and sous_vide (Bison Ridge Farms link, recipe not fetched) are open leads outside the counted leaves. No full sweep yet.
quality_assessed: 2026-12-18
rest_time_min: 10
rest_time_max: 20
carryover_temp_c: 5
-->
# Buffalo Roast — Cut Overview

## Cut profile

A bison roast is a whole-muscle piece from the shoulder/chuck, sirloin tip, round or rib, weighing
roughly 1–2 kg, and it differs from its beef equivalent in one decisive structural fact: **there
is almost no intramuscular fat**. Bison carries about 2.4 g of fat per 100 g of cooked meat
against 10 g or more for comparable beef cuts, and the external fat layer is thin or absent. The
buildup that solves this in beef — marbling that renders from within, a fat cap that bastes the
surface — does not exist here. What the cut does have is **collagen**: dense, well-used shoulder
and round muscles are wrapped in connective-tissue sheaths, and the two great methods for this
cut are defined by what they do to it. A hot, dry oven leaves the collagen contracted and the
lean fibres squeezing out water; a long, moist braise or a wrapped smoke converts it to gelatine
and makes the roast fork-tender.

That gives the cut a genuine methodological fork, and the corpus follows it:

- **Premium sub-cuts** (rib, sirloin tip) and oven-cooked rounds are treated like a lean steak
  writ large — a low oven (225–275 °F), a short high-heat burst for crust, and probe targets from
  **45–50 °C** (a brined round pulled and rested to 52–55 °C) up to **60–63 °C** for thin-sliced
  round. This is the only part of the cut where the engine's doneness bands apply.
- **Working sub-cuts** (chuck, braised round) are cooked **past** every doneness band in the
  registry to **91–99 °C (195–210 °F)**, either braised at 180–325 °F or smoked and wrapped at
  145–165 °F. The probe here measures progress, not preference; the real signal is a fork.
- **Smoke also serves a third intent** (added 2026-12-18): a lean water-buffalo roast beef smoked
  at 70–90 °C to a 60 °C core and an unwrapped chuck smoked at 200 °F to 130–140 °F, both sliced
  pink. So `smoker` is not only a collapse-to-91–99 °C method.

Carryover is the largest in this cut's corpus and is measured rather than assumed: one recorded
roast pulls at **125 °F and rests to 135 °F** (a 5 °C rise over 20 minutes), another states a rise
from **115–120 °F to 125–130 °F** (a +7 °C range), and a third is run at two oven stages
specifically so the final climb happens in the oven. Resting is 10–30 minutes. The old profile cited a
National Bison Association producer convention of 145 °F for "medium rare"; it is not the cut's
target. The fetched recipe corpus pulls premium roasts at 52–54 °C, while rounds span 45–63 °C (a
brined round at 45–50 °C, thin-sliced rounds at 60–63 °C).

The cut's corpus is **bison-led**, with water buffalo in two oven-roast records (Reverent Acres,
Eating British) and one smoker record (Büffel Bill, roast beef cut). All three leaves hold
records from **Culinary Group B only**; Groups A, C and D are absent and the searches are logged
in each leaf.

## Styckesprofil

Buffelstek är en hel muskel från bog, bringa eller bakdel av vattenbuffel, oftast 1–2 kg, och den är magrare än nötstek: fettet sitter i tunna hinnor snarare än som marmorering, och bindväven är tätare. Premiumdelar som revben och rostlock behandlas som en mager biff i storformat — låg ugn, kort hög värme i slutet och en måltemperatur i det lägre registret. Arbetsdelar från bog och bringa blir bara möra om de får gå förbi alla biffgrader och bräseras länge, tills bindväven lösts upp och köttet faller isär. Eftervärmningen är den största i snittets material: räkna med omkring 5 °C och vila 10–30 minuter.

## Scope and names

This cut covers **buffalo roast / bison roast**: a whole-muscle roast of American bison (*Bison
bison*) or water buffalo, from chuck/shoulder, sirloin tip, round or rib, sold as bison roast,
buffalo roast, chuck roast, sirloin tip, prime rib or eye of round. Water-buffalo records and
roast-beef/loin cuts are flagged in their leaves. Not this cut: bison steak, bison burger, brisket,
shank, short ribs.

- English: **buffalo roast**, **bison roast**, **bison chuck roast**, **bison pot roast** (fetched records in all three leaves).
- Swedish: **buffelstek** (frontmatter `name_sv` only, unverified by a fetched recipe page).
- Danish: **bøffelsteg** (frontmatter `name_da` only, unverified by a fetched recipe page).
- German: **Büffel Roastbeef** (fetched Büffel Bill smoker record in `smoker`); **Bison-Braten**, **Büffelbraten** from search listings of a rejected German oven-roast page, unverified as recipe names.

## Research files by cooking method

- [Braise](./buffalo_roast-braise.md) — 6 records (1 numeric): JH Buffalo / *A Taste of Wyoming* (US, no temperature), Food Network (US, no temperature), Red Cliff / Sean Sherman (Indigenous North American, no temperature), Buy BC / Chef Heat Laliberte (Canada, no temperature), Wild Idea Buffalo (US, no temperature) and Buck Wild Bison (US, 200–205 °F / 93–96 °C). Group B only (US ×4 plus one Indigenous North American record, Canada ×1); count and distinct-tradition gates met
- [Oven Roast](./buffalo_roast-oven_roast.md) — 6 records (5 numeric): Bison Basics (US, 115–135 °F), JH Buffalo reverse-seared prime rib (US, 130 °F / 54 °C), Back in Time Bison Ranch (US, 140 °F tip / 145 °F round), Reverent Acres (Canada, 115–120 °F pull rising to 125–130 °F), Eating British (UK, no temperature) and Rangeland Bison (Canada, 140–145 °F / 60–63 °C). Group B only (US ×3, Canada ×2, UK ×1); count and distinct-tradition gates met
- [Smoker](./buffalo_roast-smoker.md) — 5 records (5 numeric): Benjamin Lee Bison (US, 165 → 205 °F), Roaming Bison Ranch (US, 145 → 195/205–210 °F), Taste of Montana (US, 165 → 195 °F), Umami (US, 130–140 °F / 54–60 °C) and Büffel Bill (Germany, 60 °C / 140 °F). Group B only (US ×4, Germany ×1); count and distinct-tradition gates met

## Summary

Buffalo roast is a lean whole-muscle cut with almost no marbling, and its three leaves hold
**17 records**: 6 in `braise`, 6 in `oven_roast` and 5 in `smoker`. **Eleven of 17 records
state an internal temperature**: 1 of 6 in `braise`, 5 of 6 in `oven_roast` and 5 of 5 in
`smoker`. The 2026-12-18 pass added 6 fetched records: Buy BC / Chef Heat Laliberte (Canada),
Wild Idea Buffalo (US) and Buck Wild Bison (US) to `braise`; Rangeland Bison (Canada) to
`oven_roast`; and Umami (US) and Büffel Bill (Germany) to `smoker`. All three leaves now meet
the 4–6-record count gate and the distinct-tradition gate (braise US ×4 plus one Indigenous
North American record + Canada ×1; oven_roast US ×3 + Canada ×2 + UK ×1; smoker US ×4 +
Germany ×1), but every leaf is **Group B only**; Groups A, C and D are absent. The corpus splits
by sub-cut and intent: premium roasts are pulled at 52–54 °C and rested, rounds span 45–63 °C (a
brined round at 45–50 °C, thin-sliced rounds at 60–63 °C), and braised or barbecue-smoked chuck is cooked to fork-tender at 91–99 °C, while two
smoker records slice pink at 54–60 °C. Carryover is the largest in this cut (5–7 °C measured).
`cooking_methods_researched` is reset from 1 to 0 because the method survey is open: four queued
leads remain unbuilt.

## Collection status and per-leaf table

| Method | Leaf file | Records | Numeric | Groups | Status |
|---|---|---|---|---|---|
| Braise | [buffalo_roast-braise.md](./buffalo_roast-braise.md) | 6 | 1 | B | ⚠️ Count and distinct-tradition gates met; Groups A, C, D absent; 5 of 6 records publish no internal temperature |
| Oven Roast | [buffalo_roast-oven_roast.md](./buffalo_roast-oven_roast.md) | 6 | 5 | B | ⚠️ Count and distinct-tradition gates met; Groups A, C, D absent; one non-numeric record; two reverse-sear/two-stage records |
| Smoker | [buffalo_roast-smoker.md](./buffalo_roast-smoker.md) | 5 | 5 | B | ⚠️ Count and distinct-tradition gates met; Groups A, C, D absent; two intents (91–99 °C collapse and 54–60 °C pink slice) |
| **Total** | **3 leaves** | **17** | **11** | **B** | 3 of 3 declared leaves present; Group A, C and D absent |

Counts read from the three leaf files after the 2026-12-18 pass: **17 records**, **11 numeric
sources** (braise 1, oven_roast 5, smoker 5) and **6 non-numeric comparators** (braise 5,
oven_roast 1). The pass added 6 fetched records, added `culinary_groups` to all three leaves
(braise [B], oven_roast [B], smoker [B]) and `culinary_groups: []` to the cut, standardized
Tradition/Group lines on every record, added Collection status and search log, Limits and Tree
position to all three leaves, fixed the stale oven_roast counts and wording in the cut, and reset
`cooking_methods_researched` from 1 to 0 because the method survey is open.

| Item | Value |
|---|---|
| Reviewer sign-off | signed off 2026-12-18 (0 items) |

## Names for this cut in other languages — reference index

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| B | English | buffalo roast, bison roast, bison chuck roast, bison pot roast | fetched records in all three leaves (*Simple Braised Buffalo Pot Roast*, *Roast Bison Sirloin Tip*, *Büffel Roastbeef aus dem Smoker* and others) and frontmatter `name` | this cut |
| D | Swedish | buffelstek | frontmatter `name_sv` only; no fetched Swedish page | this cut; unverified |
| D | Danish | bøffelsteg | frontmatter `name_da` only; no fetched Danish page | this cut; unverified |
| B | German | Büffel Roastbeef; Bison-Braten, Büffelbraten | fetched Büffel Bill smoker record (*Büffel Roastbeef aus dem Smoker*); the other two names come from search listings of a rejected German oven-roast page | Büffel Roastbeef this cut; others unverified |

## Method survey

`cooking_methods_researched: 0` records that the survey is open. The 2026-12-18 pass kept the
three declared leafed methods (`braise`, `oven_roast`, `smoker`) and added no new method leaf.
**Slow_cooker** is a lead: Food Network's braise gives an 8-hour low slow-cooker option, Wild
Idea Buffalo's page comments confirm a crock-pot route (8–10 hours) and Buck Wild Bison gives an
8–9-hour low option, all inside `braise`, and no standalone slow-cooker bison-roast recipe has
been fetched. **Pressure_cooker** is a lead: beckandbulow publishes a full Instant Pot bison pot
roast (1 hour high pressure) but a second source is needed for a leaf. **Sous_vide** is a lead:
Bison Ridge Farms states it is its preferred method and links to a separate recipe not yet
fetched. **Reverse_sear** is a finish inside `oven_roast` (JH Buffalo's 225 → 450 °F prime rib), not a
separate leaf. Group A, C and D searches in
Indonesian *rendang daging kerbau*, Indian/Pakistani *nihari*, French, German, Swedish, Danish,
Norwegian and Canadian English found no fetchable qualifying non-Group-B roast recipe; all
negatives are logged in the leaves.

## Limits

- Group A, C and D are absent from all three leaves; every leaf is Group B only. Searches in
  English, German, Swedish, Danish, Norwegian, French and Indonesian on 2026-12-18 found no
  qualifying non-Group-B record with quantities and numbered steps.
- `braise` holds six records but only one publishes an internal temperature (Buck Wild Bison,
  200–205 °F / 93–96 °C); the other five finish on fork tenderness, so the house 93 °C figure is
  marked as house guidance in their rows. Wild Idea Buffalo gives no rest time; Buck Wild names no
  individual author; the Buy BC header says "40 mins" while its method states a 3–3.5-hour braise.
- `oven_roast` holds six records; Eating British publishes no temperature, Back in Time's
  quantities are loose, and three give no serving count (Bison Basics, Eating British, Rangeland
  Bison). Rangeland Bison tests an eye of round (its 60–63 °C figure belongs to that sub-cut). Two records are reverse-sear or two-stage cooks.
- `smoker` holds five records with two different intents: the three chuck-roast barbecue records
  finish at 91–99 °C, while Umami (unwrapped chuck) and Büffel Bill (roast beef, not chuck) pull
  at 54–60 °C for a pink slice. Both ends are kept and not averaged; Büffel Bill names a
  commercial rub and Umami gives no wood quantity or wrap.
- The oven-roast spread (45–63 °C at removal) is explained mainly by sub-cut and treatment, not
  by disagreement about bison; the pulls are recorded as written, not averaged.
- Braised roasts and barbecue-smoked chuck finish at 91–99 °C, which no existing doneness band
  covers; the cut stays at `medium_rare` and the leaves record the house 93 °C figure.
- Earlier records were accepted as written and not re-fetched; only the six accepted pages fetched on
  2026-12-18 were read into records this pass.

## Open gaps

1. **Groups A, C and D are absent from all three leaves.** Indonesian *rendang daging kerbau*,
   Indian/Pakistani *nihari*, Levantine/Persian braises, African stews and Nordic/Baltic/Slavic
   roasts returned no fetchable recipe with full quantities and numbered steps; Group A and C
   `nihari`/tagine-style buffalo chuck recipes remain the realistic routes.
2. **Braise numeric evidence is thin:** only 1 of 6 records publishes a finish temperature
   (200–205 °F / 93–96 °C). More numeric braise sources are needed.
3. **Queued method leads are unbuilt:** `slow_cooker` (options inside three braise records, no
   standalone fetched recipe), `pressure_cooker` (beckandbulow's Instant Pot roast needs one more
   source), `sous_vide` (Bison Ridge Farms recipe unfetched) and `reverse_sear` (a finish inside
   `oven_roast`, not a separate leaf). `cooking_methods_researched` stays 0 until a full sweep is
   done.
4. **Uncounted and boundary records:** the Canadian Bison Association pot roast (one paragraph,
   no author), FIRE&FOOD's German indirect-grill roast beef (grill/roast boundary), TheOnlineGrill
   smoked bison roast (no country given) and three fetched-but-uncounted braise recipes (High
   Plains Bison, Food for Hunters, Great Range Bison) are logged in the leaves and not counted.
5. **Data gap for a future schema pass:** braised roasts and barbecue-smoked chuck finish at
   91–99 °C, which no existing doneness band covers; the leaves record the house 93 °C figure and
   the engine cannot yet express it.
6. **Doneness stays at `medium_rare`** for premium oven-roast sub-cuts; round roasts reach
   60–63 °C and braised/smoked chuck goes far past every band, recorded per leaf and not averaged
   into the cut.

## Tree position

| Field | Value |
|-------|-------|
| Category | `game` |
| Cut type folder | `buffalo/` |
| Cut slug | `buffalo_roast` |
| File | `buffalo_roast.md` |
| Full path | `www/recipes/game/buffalo/buffalo_roast.md` |
| Leaves | `buffalo_roast-braise.md`, `buffalo_roast-oven_roast.md`, `buffalo_roast-smoker.md` |
