<!-- KCE:CUT
type: cut
slug: bison_burger
name: Bison Burger
name_sv: Bisonburgare
name_da: Bisonburger
category: game
meat: bison
cut_type: Bison
usda_safe_c: 71
usda_safe_f: 160
recommended_doneness: well_done
methods:
- grill
- pan_fry
doneness:
- name: well_done
  target_c: 71
  target_f: 160
  min_c: 68
  min_f: 155
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
improvement_potential: 2271
cooking_methods_researched: 0 # Both declared methods were re-surveyed this pass (four fetched pan-fry records and a grill profile rewrite) but no method survey for missing methods was done, so the field stays 0.
quality_assessed: 2026-04-26
rest_time_min: 2
rest_time_max: 5
carryover_temp_c: 2
-->
# Bison Burger — Cut Overview

## Cut profile

Bison burger patties are made from ground bison meat, typically sourced from the shoulder, chuck, or round — the same primal cuts used for beef hamburgers. Bison is notably leaner than beef, often containing only 2–7% fat depending on the grind, compared to 15–20% in a typical beef burger blend. This leanness is both the appeal and the challenge: bison has a clean, slightly sweet, mineral-forward flavour but is prone to drying out if overcooked or if insufficient fat is present.

Because ground bison is so lean, fat management is critical. Many cooks either blend pure ground bison with a fattier cut (e.g., bison back fat or beef suet) to reach roughly 10–15% total fat, or they compensate with binding ingredients such as egg, mustard, and ketchup that add moisture and help hold the patty together. Cooking over high direct heat — whether on charcoal, a gas grill, or a cast-iron pan — is the preferred method, as it quickly builds a crust that seals in juices before the lean meat has time to dry out.

Food safety regulations in most countries classify ground meat as a high-risk product requiring thorough cooking: the USDA standard for ground meat is 71 °C / 160 °F internal temperature. BBC Good Food echoes this at 70 °C. However, gourmet and restaurant preparations for trusted-source ground bison sometimes target 63–65 °C for a medium result with a pink centre. The appropriate pull temperature depends on the intended doneness, the diners' preferences, and local food safety guidelines.

A MEATER probe inserted sideways into a patty gives reliable internal readings even for thin cuts, provided it is placed horizontally through the thickest part of the patty, keeping the tip and ambient sensor both clear of the grill grates.

**Swedish practice**: Livsmedelsverket requires ground meat to reach 70 °C core temperature before it is considered cooked through, because grinding distributes surface bacteria through the whole mass ([köttfärs](https://www.livsmedelsverket.se/matvanor-halsa--miljo/matsvinn/svinnkoll/kottfars)); the USDA figure for ground meat is 71 °C.

## Styckesprofil

Bisonburgare mals av bisonkött från bog, bringa eller bakdel och är lika mager som den låter: mellan 2 och 7 procent fett beroende på malning, mot 15–25 procent i vanlig nötfärs. Den magra färsen binder sämre, så den torkar ut och faller lätt sönder — blanda in ägg, ströbröd, riven lök eller lite fläskfett och håll biffarna 1,5–2 cm tjocka med en grop i mitten. Malet kött ska vara genomstekt: Livsmedelsverket anger 70 °C för köttfärs, eftersom malningen fördelar ytans bakterier genom hela massan. Eftervärmningen är liten, omkring 2 °C, eftersom en tunn biff överför värme snabbt — stek på het yta, vänd en gång och ta av biffen i tid, för bison blir torr om den får ligga kvar.

## Research files by cooking method

- [Grill](./bison_burger-grill.md) — four fetched records (BBC Good Food, RecipeTin Eats and two others); consensus table present.
- [Pan Fry](./bison_burger-pan_fry.md) — eight records: four book sources at 60–62 °C plus four fetched web records at 130–140 °F.
## Improvement potential

**2271** — the base for this category is 3455. The improvement potential falls as the file gains data, so a lower number means less
is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 192 leaves (two finished), 384 records (four and eight, tiered at the eight-record
threshold), 96 culinary groups (one in the grill leaf, two in the pan-fry leaf), 64 cut temperatures, 32 safe
temperature, 96 cut behaviour (the profile reasons from a 63–65 °C gourmet centre to the 71 °C ground-meat figure),
192 leaf certificate rows, 0 leaf method descriptions for the grill leaf (its profile is not yet method-specific in
the sense the row asks for — it describes the cut, not the grate).

What is open, and where the next pass would gain most:

1. Culinary Group A and C: bison is North American, and no treatment from either group has been found; the wall is recorded rather than guessed at.
2. Every figure in both leaves is below the 71 °C / 160 °F ground-meat standard, and no source in either leaf cooks to it — the safety end of the band is unrepresented.
3. `cooking_methods_researched` is still 0; smoked bison and bison chilli were not surveyed.
