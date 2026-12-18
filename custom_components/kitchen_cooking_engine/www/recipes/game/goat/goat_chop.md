<!-- KCE:CUT
type: cut
slug: goat_chop
name: Goat Chop
name_sv: Getkotlett
name_da: Gedekotelet
category: game
meat: goat
cut_type: Goat
culinary_groups: [A, B, C]
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- braise
- grill
- oven_broil
- pan_sear
doneness:
- name: medium_rare
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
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
  recommended: true
cooking_methods_researched: 1 # Survey completed 2026-12-18 on fetched pages. Declared + leafed: grill, pan_sear and oven_broil (expanded 2026-12-18; old pan_sear and grill records were retracted 2026-10-26 after failing verification) and braise (opened 2026-12-18 with 2 South Asian chop-specific recipes). Leads searched 2026-12-18: tandoor — only tandoori-marinade grilled chops found, no chop-specific clay-tandoor recipe; smoker — only lamb-chop or goat leg/shoulder smokes found, no goat-chop smoker recipe. Documented searched-negative 2026-12-18: Culinary Group D — no Nordic/Baltic/Slavic goat-chop recipe found. Culinary Group C is now present through two records (Omani-inspired grill, Jamaican curry dry-rub pan sear), both with adaptation/doubt notes.
quality_assessed: 2026-12-18
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 3
-->
# Goat Chop — Cut Overview

## Cut profile

A goat chop is a bone-in slice through the **loin or the rib rack** — the same anatomical position
as a lamb chop, and the same two muscles on either side of the bone: the *longissimus dorsi* eye
and the smaller *psoas*. What differs is scale and fat. A goat loin chop is roughly 100–150 g and
2–3 cm thick, smaller than the lamb equivalent, with a **thin fat layer over the eye and almost no
intramuscular marbling**. Goat also carries a higher proportion of branched-chain fatty acids,
which is where its slightly stronger, more aromatic flavour comes from.

The structural consequence is narrow: this is a **naturally tender, fast-cooking cut** and it is
the wrong cut for the long braises that goat is famous for. One fetched source says it plainly —
using loin and rib chops in a goat curry works but "the meat [is] a little tough", and the same
page lists loin, rib and tenderloin as the cuts for broiling, grilling or a cast-iron sear. Every
record in the three fast leaves (grill, pan sear, oven broil) cooks a chop in **8–17 minutes**;
the fourth leaf, `braise`, adds two South Asian covered-pot recipes that cook the chop whole for
**45–90 minutes**.

That leanness is also why temperature matters more here than for lamb. With no fat to buffer it,
the meat goes from pink to dry across a narrow band, and every source compensates the same way:
season hard and early (a dry brine or an overnight marinade), cook on high heat for a short time,
and **pull below the target** — one record's rule is literally "5 °F under your desired
temperature", and the rest add 3–10 minutes on the board.

**A doneness mismatch is recorded here rather than hidden.** The registry recommends
`well_done` (68–77 °C) and the old profile claimed goat loin is "at its best at medium to
well-done (68–74 °C)". The fetched corpus contradicts both: every source that publishes a number
cooks these chops to **54–63 °C (130–145 °F)**, one explicitly for pinkness and one calling
145 °F "medium-rare"; the two braise records publish no number and cook for 45–90 minutes.
Changing the cut's recommendation is a doneness-system decision, not a recipe-data
edit, so it is queued as this cut's first improvement priority instead of being changed unilaterally.

### Per-method temperature application (researched 2026-10-26, expanded 2026-12-18)

| Method | Leaf | Counted sources | Observed numerical evidence | Applied target | Gate status |
|---|---|---|---|---|---|
| Braise | [braise](./goat_chop-braise.md) | 2 (India, Pakistani/Indian) | No published temperature; covered simmer 45–90 min, ghee/fork cues | none set — no number published | ⚠️ count below 4 |
| Grill | [grill](./goat_chop-grill.md) | 5 (IT, PK, US, VN, Omani-inspired) | **125–130 °F** (Omani-inspired); **130 / 135 °F** (US); finger, fork and nick-the-flesh records | 54–57 °C | ✅ count and distinct traditions met |
| Oven broil | [oven_broil](./goat_chop-oven_broil.md) | 5 (US ×4, Indian-style) | **130 °F** and **145 °F ×2** published; two time-only records | 60 °C / 140 °F | ⚠️ count met; distinct traditions open (all US publications) |
| Pan sear | [pan_sear](./goat_chop-pan_sear.md) | 6 (US ×4 from three sources, PK, IT, Jamaican curry rub) | **130 / 135 °F** pulls; a rack cut to **135 °F** after a 350 °F oven; **145 °F** (US) | 54–57 °C (MR); 63 °C for the 145 °F record | ✅ count met; Group C carries a doubt note |

## Summary

A goat chop is a small, lean rib or loin chop that suits fast, high heat: grill it over a two-zone
fire, sear it in cast iron, or broil it a few inches under a hot element for 6–17 minutes. The
fetched records that publish a temperature pull between **54 and 63 °C (130–145 °F)**, below the
cut's `well_done` recommendation. Four leaves now hold 18 records: grill 5 (Italy, Pakistan, US,
Vietnam, Omani-inspired), pan sear 6 (US ×4 from three sources, Pakistan, Italy, Jamaican curry rub), oven broil 5
(US ×4, Indian-style) and a new braise leaf with 2 South Asian covered-pot recipes that cook the
chop whole for 45–90 minutes and publish no temperature. Culinary Groups A, B and C are present;
Group D is absent. The cut file's `recommended_doneness` (`well_done`) still disagrees with the
fast-method corpus and is recorded as an open gap.

## Temperature consensus

No single consensus range covers all four leaves. The three fast methods publish **54–63 °C
(130–145 °F)**: 125–130 °F in the Omani-inspired grill record, 130–135 °F in the US dry-brine
records, 135 °F in the US rack-cut pan sear, 145 °F in the Indian-style and US broil records and
in the US pan-fry, and 130 °F in the US red-wine-marinated broil. The disagreement is real and is
kept per record, not averaged: 130 °F sits below the USDA whole-cut floor of 145 °F and 145 °F is
labelled "medium-rare" in one record and the safe minimum in another. The braise leaf publishes
no temperature and its 45–90-minute covered simmer cannot share a target with the fast leaves.
Against the cut: all numeric evidence lands in the `medium_rare` to `medium` bands (52–63 °C),
while the cut recommends `well_done` (68–77 °C).

## Styckesprofil

En getkotlett är en benspäckad skiva genom **ryggen eller revbensraden** — samma anatomiska
position som en lammkotlett, med *longissimus dorsi* på ena sidan benet och den mindre *psoas* på
den andra. Det som skiljer är skala och fett: en getkotlett är ungefär 100–150 g och 2–3 cm tjock,
mindre än lammotsvarigheten, med ett **tunt fettlager över ögat och nästan ingen marmorering**.
Get har också en högre andel grenade fettsyror, vilket ger den något starkare, aromatiska smaken.

Strukturellt innebär det en smal sak: det här är ett **naturligt mört snitt för snabb tillagning**,
och fel snitt för de långa bräseringar som get är känd för. En hämtad källa säger det rakt ut — att
använda rygg- och revbenskotletter i en getcurry fungerar men "köttet [blir] lite segt", och samma
sida listar rygg, revben och filé som snitten för grillning, broiling eller stekning i
gjutjärnspanna. Varje recept i de tre snabba bladen (grill, stekning i panna och ugnsbroil) lagar
en kotlett på **8–17 minuter**; det fjärde bladet, bräsering, långkokar kotletten hel i gryta i
**45–90 minuter**.

Magerheten är också skälet till att temperaturen betyder mer här än för lamm: utan fett som buffrar
går köttet från rosa till torrt inom ett smalt band. Innertemperatur: **54–57 °C (130–135 °F)** för
kotletter, **60 °C (140 °F)** för den grövre ugnsbroilade varianten. Bräsering anger ingen
temperatur i källorna. Eftertillagning: 3 °C över 5–10 minuters vila — en källa drar medvetet 3 °C under mål för att
landa rätt. Sond i den tjockaste muskeldelen, borta från benet och från fettkanten.

## Research files by cooking method

- [Braise](./goat_chop-braise.md) — 2 sources (India, Pakistani/Indian); ⚠️ count below 4; Sindhi *sayel* and Pakistani/Indian *champ* curry, no published temperature
- [Grill](./goat_chop-grill.md) — 5 sources (Italy, Pakistan, US, Vietnam, Omani-inspired); gate met; carries the Puglian two-zone fire, the Pakistani steam-then-char, the Vietnamese galangal–lemongrass paste and the Omani-inspired mint–sumac rub
- [Oven Broil](./goat_chop-oven_broil.md) — 5 sources (US ×4, Indian-style); ⚠️ distinct-tradition row open (all US publications)
- [Pan Sear](./goat_chop-pan_sear.md) — 6 sources (US ×4 from three sources, Pakistan, Italy, Jamaican curry rub); gate met; carries the dry-brine rule and the 5 °F-under pull

## Names for this cut in other languages

| Language | Name | What the fetched source says it is |
|---|---|---|
| Vietnamese | **Dê Nướng** | The recipe title on Viet World Kitchen (Andrea Nguyen, fetched 2026-12-12) pairs *Dê Nướng* with "Grilled Goat Chops with Galangal and Lemongrass"; the page notes goat is a special-occasion meat in the Vietnamese repertoire and is paired with galangal (*rieng*). |

Swedish and Danish names sit in the frontmatter (`name_sv: Getkotlett`, `name_da: Gedekotelet`). No Italian, Turkish or Caribbean name for the chop was taken from a fetched page, so none is written here.

| Item | Value |
|---|---|
| Reviewer sign-off | signed off 2026-12-18 (0 items) |

## Open gaps

### Integrity work recorded this pass

Both pre-ToR leaves were **fabricated and mutual copies**: the grill leaf's three records were a
BBC Good Food pulled-shoulder kebab (a different cut), an African Bites link to a **lamb**-chop
recipe, and a Caribbean Pot URL that pointed at the site's homepage; the pan_sear leaf cited an
unresolved Indian Healthy Recipes URL, a Laylita *seco de chivo* stew whose "75–80 °C chop pull"
was invented, and an African Bites *asun* page for a different dish. Every record in both leaves
carried the same **72–74 °C pull**, both leaves' profiles were near-copies of the hub's, and the
hub's own table had already flagged the copying. All of it is retracted; nothing in the three
current leaves is inherited. The hub's claim that goat loin is "best at medium to well-done
(68–74 °C)" was likewise unsourced — the corpus says the opposite and that is now recorded above.

**Uncounted reference:** BillyDoe Meats' grilling guide (450–500 °F grate, 2–3 min/side, pull
135–140 °F medium-rare and 145 °F medium, rest 3 min, two-zone method) — fetched, but a producer
guide without ingredient quantities.

### Improvement priorities

1. **Doneness pass (no number effect, highest value):** both the hub and `cooking_data.py` recommend `well_done` (68–77 °C) while every fetched source that publishes a number cooks to 54–63 °C. The engine currently tells users to ruin this cut. Either the recommendation moves to `medium` with the USDA 145 °F whole-cut floor as its ceiling, or the corpus needs a source that actually cooks goat chops grey — none was found. The two braise records publish no number and cook for 45–90 minutes.
2. Culinary Group C: now present through two records — the Omani-inspired grill record (adapted from a US cookbook) and the Jamaican curry dry-rub pan-sear record (a US farm page) — both with adaptation/doubt notes; no source published from an African or Caribbean kitchen has been fetched yet.
3. Culinary Group D: essentially a Europe-shaped gap — goat chops are not a Nordic/Baltic dish.
4. Count rows: grill (5), pan sear (6) and oven broil (5) now meet the 4–6 floor; the new `braise` leaf has 2 records, and oven broil still fails the distinct-tradition row (all five US publications).
5. Method leads searched 2026-12-18: `braise` opened with two chop-specific South Asian recipes; `tandoor` found only tandoori-marinade grilled chops (no chop-specific clay-tandoor recipe — belongs to grill if pursued); `smoker` found only lamb-chop or goat leg/shoulder smokes, no goat-chop smoker recipe.
