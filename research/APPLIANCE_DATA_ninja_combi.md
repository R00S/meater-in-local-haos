# Appliance data: Ninja Combi SFP700EU / SFP700UK / SFP701

- **Date:** 2026-12-30
- **Purpose:** Appliance data bank, first entry. Facts about the machine, accessories, panel words, modes, levels and how it cooks, for KCE and combi-cookbook work.
- **Rule used:** Facts only. Each fact has a source key. Where the manual is silent, the entry says `UNKNOWN`. No panel word is guessed.
- **Repo saved in:** `R00S/meater-in-local-haos`, file added only. Existing code files were not changed in this turn.

Source keys used inline:

| Key | Source |
| --- | --- |
| `UK-IB` | UK `SFP700 Series` Instruction booklet, `SFP700UK_Series_IB_MP_240301_Mv1`, 8 pages (PDF, ninjakitchen.co.uk). |
| `US-IG` | US `SFP700 Series` Inspiration Guide, `SFP700Series_IG_QSG_REV_Mv4`, © 2023 SharkNinja (PDF in repo `docs/`). |
| `IN-IB` | India `SFP701IN` Instruction booklet, `SFP701IN_IB_MP_Mv7`, © 2025 (PDF). Used only for shared/parallel wording. |
| `EU-PHOTO` | Roos reference photo `combi-cookbook/work/ref_uc/ninja_combi_sfp700eu.webp` (SFP700EU front panel). |
| `EU-SE` | SharkNinja Sweden product page for SFP700EU. |
| `EU-NL` | SharkNinja Netherlands product page for SFP700EU. |
| `CR-MODELS` | combirecipes.com/models/ (model comparison, published 11 Oct 2026, updated 1 Dec 2026). |
| `CR-UK` | combirecipes.com/models/sfp700uk/ (published 17 Nov 2026, updated 10 Dec 2026). |
| `CR-701` | combirecipes.com/models/sfp701/ (published 17 Nov 2026, updated 10 Dec 2026). |
| `MANUA-EU` | manua.ls page for Ninja SFP700EU manual (metadata only, 91 pages, multi-language; page text not read). |
| `MANUA-UK` | manua.ls / manuals.co.uk page for Ninja Combi SFP700UK manual (8 pages, English). |

## 1. The machine

### 1.1 Models sold in EU, UK and US

| Model | Market | Functions | Source |
| --- | --- | --- | --- |
| **SFP700EU** | EU (Germany, France, Netherlands, Sweden and other EU markets) | 12-in-1 | `CR-MODELS`, `EU-SE`, `EU-NL`, `EU-PHOTO` |
| **SFP700UK** | UK. The model exists. Sold as Ninja Combi 12-in-1 Multi-Cooker, Oven & Air Fryer | 12-in-1 | `CR-MODELS`, `CR-UK`, `UK-IB` |
| **SFP701** | US 14-in-1 (sold in the United States; not an EU/UK model in `CR-MODELS`) | 14-in-1 | `CR-MODELS`, `CR-701`, `US-IG` |
| **SFP701UKQ** | UK 14-in-1 with a 20 cm brownie tin | 14-in-1 | `CR-MODELS`, `CR-UK` (mentioned as another UK model) |
| **SFP701IN** | India 14-in-1 | 14-in-1 | `CR-MODELS`, `IN-IB` |
| **SFP701C** | Canada | 14-in-1 | `CR-MODELS` |

`SFP700UK` exists. The task asked "SFP700UK if it exists": it does. `SFP700EU` and `SFP700UK` are both 12-function models. `SFP701` is the US 14-function model. The EU version is described as the EU version of the UK 12-in-1 (`CR-UK`).

### 1.2 What is in the box

| Model | Box contents | Source |
| --- | --- | --- |
| **SFP700EU** | Main unit; combi pan; bake tray; crisper plate; recipe guide. Swedish page wording: "kombipanna, bakplåt, krispningsplatta och receptguide". Dutch page wording: "combipan, bakplaat, crispplaat en receptengids". | `EU-SE`, `EU-NL` |
| **SFP700UK** | Combi Cooker Bake Tray; Combi Cooker Pan; Crisper Tray; Instruction Booklet; Inspiration Guide. | `CR-UK` (quoting SharkNinja UK product page); `UK-IB` p5 lists Crisper Tray, Combi Cooker Pan, Bake Tray |
| **SFP700 Series (US guide)** | Included accessories: Bake Tray, Combi Cooker Pan, Crisper Plate. | `US-IG` p5 (printed page 5, PDF page 3) |

Not in the box (any model read): **probe** (no probe is listed; the guide recipes use an external thermometer), **steam rack**, **wire rack**, **drip tray**, **water tank**. These are not in the accessory lists (`US-IG` p5, `UK-IB` p5, `EU-SE`, `EU-NL`, `CR-UK`). The US guide's 2023 cookbook recipe notes use an "external thermometer" (`US-IG` p28-29 beef roast).

### 1.3 Accessories: names, shapes, purpose, level

| Accessory | Names in sources | Shape | What it is for | Level |
| --- | --- | --- | --- | --- |
| **Combi Cooker Pan** | UK/EU: `Combi Cooker Pan` (short form `Combi Pan` also printed). US: `Combi Cooker Pan`. | Deep, high-walled rectangular nonstick pan with two side handles; doubles as a serving dish. | Required for all Combi Cooker functions ("ADD POT" error if missing). Holds water in its bottom to make steam. Food cooks directly in it for Rice/Pasta, Slow Cook, Sear/Sauté (and Toast/Sous Vide on models with them). | **Level 1 (bottom position)**. `UK-IB` p5, p7-12; `US-IG` p5, p61; `IN-IB` p9-11 |
| **Crisper Tray** / **Crisper Plate** | UK/EU manuals: `Crisper Tray`. US guide: `Crisper Plate`. | Flat rectangular insert with raised rim and perforated/slotted surface; fits inside the Combi Cooker Pan. Nonstick and dishwasher safe (`US-IG` p5). | All-around crisping. Used inside the Combi Cooker Pan for Steam, Prove, Air Fry; on/under food for Combi Crisp and Combi Bake. Remove it for Sear/Sauté, Slow Cook and Sous Vide (`US-IG` p7). | **Level 1**, inside the Combi Cooker Pan. `UK-IB` p8-10; `US-IG` p5, p49, p61; `IN-IB` p9-10 |
| **Bake Tray** | UK/EU: `Bake Tray`. US: `Bake Tray`. UK box list also says "Combi Cooker Bake Tray". | Flat rectangular tray with raised rim and two handles. | Use alone or pair with the Combi Cooker Pan for 3-part meals (`US-IG` p5). Carries the protein/crispy vegetables in Combi Meals, food in the Combi Crisp and Combi Bake diagrams, and food for Grill/Broil. | **Level 2 (top position)**. `UK-IB` p6, p10; `US-IG` p5, p27, p41, p49; `IN-IB` p9 |

The manuals name **three** accessories only: Combi Cooker Pan, Crisper Tray/Plate, Bake Tray (`US-IG` p5; `UK-IB` p5; `EU-SE`; `EU-NL`). There is no `steam rack`, `wire rack`, `drip tray` or `water tank` in any list read. If a recipe or image needs one of those, it is not a Ninja Combi supplied accessory.

### 1.4 Levels

- **Level 1:** bottom position. Holds the Combi Cooker Pan (`UK-IB` p6 "Slide the Combi Cooker Pan into level 1 (bottom position)").
- **Level 2:** top position. Holds the Bake Tray (`UK-IB` p6 "the bake tray into level 2 (top position)").
- **Level 3:** **does not exist in any manual read.** `UK-IB`, `US-IG` and `IN-IB` use Level 1 and Level 2 only. Sear/Sauté uses the Combi Cooker Pan at **Level 1**, not Level 3 (`UK-IB` p11; `US-IG` p61).
- For Combi Meals: Combi Cooker Pan Level 1, Bake Tray Level 2 (`UK-IB` p6; `CR-MODELS`).
- For Combi Crisp and Combi Bake: the guide diagrams show the Combi Cooker Pan with water at Level 1 and the food accessory at Level 2 (`US-IG` p27, p41). The Combi Bake step text also says to place ingredients on the Crisper Plate or a baking accessory on top of the Crisper Plate in the Combi Cooker Pan (`US-IG` p41). Exact level for the Crisper Plate variant in those two modes is not labelled on the diagram: see UNKNOWN list.
- For Air Fry: Combi Cooker Pan + Crisper Plate at Level 1 (`US-IG` p49; `UK-IB` p10).
- For Grill: Bake Tray at Level 2 (`UK-IB` p10).
- For Sear/Sauté and Slow Cook: Combi Cooker Pan at Level 1, without Crisper Tray (`UK-IB` p11-12; `US-IG` p61).

## 2. Panel and display words

### 2.1 Panel words by model

| Model | SmartSwitch words | Function words printed | Source |
| --- | --- | --- | --- |
| **SFP700EU** | `COMBI COOKER` / `AIR FRY / COOKER` (as read in the reference photo; the UK manual says `AIR FRY/HOB`) | Left column: `COMBI MEALS`, `COMBI CRISP`, `COMBI BAKE`, `STEAM`, `RICE / PASTA`, `PROVE`. Right column: `GRILL`, `AIR FRY`, `BAKE`, `REHEAT`, `SLOW COOK`, `SEAR / SAUTÉ`. Other printed controls: `TEMP`, `TIME`, `FUNCTION`. | `EU-PHOTO` |
| **SFP700UK** | `COMBI COOKER` / `AIR FRY/HOB` | `COMBI MEALS`, `COMBI CRISP`, `COMBI BAKE`, `STEAM`, `RICE/PASTA`, `GRILL`, `AIR FRY`, `BAKE`, `PROVE`, `SEAR/SAUTÉ`, `SLOW COOK`, `REHEAT` (Reheat appears on page 11). Controls: `SMARTSWITCH`, `FUNCTION`, `TEMP`, `TIME`, `START/STOP`, power and light buttons. | `UK-IB` p5-6, p11 |
| **SFP701 (US)** | `COMBI COOKER` / `AIR FRY/STOVETOP` | `COMBI MEALS`, `COMBI CRISP`, `COMBI BAKE`, `STEAM`, `RICE/PASTA`, `PROOF`, `SEAR/SAUTÉ`, `AIR FRY`, `BAKE`, `BROIL`, `PIZZA`, `TOAST`, `SLOW COOK`, `SOUS VIDE`. The same guide's function switch list also prints `BAKE/ROAST`; the function section uses `BAKE`. | `US-IG` p5-7; `CR-701` |

Notes and conflicts:
- The EU photo has 12 printed functions, in English, and shows `PROVE`, `BAKE`, `REHEAT`, `GRILL`, `SEAR / SAUTÉ` (`EU-PHOTO`). It has no `COMBI ROAST`, `COMBI STEAM`, `STEAM MEALS`, `DEHYDRATE`, `PIZZA`, `TOAST` or `SOUS VIDE`.
- UK 12-in-1: `UK-IB` page 6 lists `PROVE`, but the Prove instruction on page 9 says "use the FUNCTION arrows to select PROOF". The same booklet uses `PROVE` in the function list. `CR-UK` says the UK dial name is `Prove`. This is a printed conflict inside the UK booklet; see UNKNOWN list.
- EU Spanish/French/German/etc. manual prints exist (`MANUA-EU` lists multi-language title pages: DE, EN, ES, FR, IT, NL, SE, DK, etc.), but this note only read the English panel words from the reference photo. The Swedish product page gives Swedish marketing names for the 12 functions: `Combi Meals`, `Combi Crisp`, `Combi Bake`, `Ris/Pasta`, `Bryn/Sautera`, `Ånga`, `Slow Cook`, `Jäsning`, `Ugnsbaka`, `Återuppvärm`, `Luftfritera`, `Grilla` (`EU-SE`). Those are product-page words, not confirmed as printed panel words.
- US 14-in-1: `Proof` = EU/UK `Prove`; `Broil` = EU/UK `Grill`; `Air Fry/Stovetop` = UK `Air Fry/Hob` (`CR-MODELS`).
- `Combi Roast`, `Combi Steam`, `Steam Meals`, `Dehydrate`: **not printed on any panel or manual read**. `Dehydrate` appears only in an auto-generated manua.ls description of the SFP700EU (`MANUA-EU`), not in the official panel, product pages or manuals read. Treat as not present / UNKNOWN.

### 2.2 Display words

| Display text / element | When it shows | Source |
| --- | --- | --- |
| Temperature value (e.g. `200C` in the EU photo; `390F` in the US guide photo) | Setting / cooking display | `EU-PHOTO`; `US-IG` p3 |
| Time value | Setting / cooking display | `UK-IB` p6-12 |
| Progress bars | Unit is building steam; timer starts after this stage | `UK-IB` p7-8; `UK-IB` p13 |
| `End` | Cook time reaches zero | `UK-IB` p7-8, p10-11 |
| `PRE` | Preheat display (US guide recipe: "will preheat for 3 minutes and display PRE") | `US-IG` recipe p44-45 (loaded deep-dish pizza) |
| `ADD POT` | Combi Cooker Pan is not inside the base | `UK-IB` p13 |
| `ERR` | Appliance fault | `UK-IB` p13 |
| Circulating bars | Rice/Pasta is cooking | `UK-IB` p9 |
| Count-up timer / Keep Warm | Rice/Pasta done; Slow Cook done | `UK-IB` p9, p12 |
| `RICE` / `PASTA` | Rice/Pasta selection | `UK-IB` p9 |
| `Lo1`, `2`, `3`, `4`, `Hi5` | Sear/Sauté power levels | `UK-IB` p11 |
| `Hi`, `Lo` | Slow Cook setting; Slow Cook times LO 6-12 h, HI 4-12 h | `UK-IB` p12 |
| `PROOF` (recipe page) | Proofing function name on the US guide | `US-IG` p6, p30 |

No other per-mode display words were found. Display wording not listed above is `UNKNOWN`.

## 3. Modes, levels and door position

| Function (EU/UK 12-in-1) | Other-model name | Switch side | Level / accessory | Liquid | Settings (EU/UK manual) | Door | Before countdown | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Combi Meals** | Combi Meals (US/India) | Combi Cooker | Combi Cooker Pan Level 1 (base, liquid); Bake Tray Level 2 (protein / crispy veg) | Water in pan | 150-240 °C; time to 60 min in 1-min steps; over 200 °C only 30 min | Closed | Progress bars while building steam; timer starts at steam level. US guide note: 5-10 min. | `UK-IB` p7; `US-IG` p10, p12-13 |
| **Combi Crisp** | Combi Crisp | Combi Cooker | Combi Cooker Pan Level 1 with water; guide diagram: food accessory Level 2 (Bake Tray). Crisper Plate configurations also listed. | 1/2 cup (veg), 1 cup (fresh protein), 2 cups (frozen protein) | 150-240 °C; 1-45 min in 1-min steps | Closed; do not open while steam builds | Progress bars; timer starts when steam is up. US guide: 5-10 min typical; beef roast recipe: approx. 6 min. | `UK-IB` p7; `US-IG` p27, p34-39 |
| **Combi Bake** | Combi Bake | Combi Cooker | Combi Cooker Pan with water; Crisper Plate / baking accessory on top of it; guide diagram: food accessory Level 2, water pan Level 1 | Water in pan: 1/2 cup for 15 min and under; 1 cup above 15 min unless recipe says otherwise | 105-210 °C | Closed; do not open while steam builds | Progress bars; UK and US guides: about 20 minutes | `UK-IB` p7; `US-IG` p41 |
| **Steam** | Steam | Combi Cooker | Combi Cooker Pan Level 1 with water; Crisper Tray inside pan; food on top | Water in pan | No temperature adjustment; time 1 min to 1 h 15 min | Closed (recipe and deep-clean steps say close door) | Preheats to boil; progress bars; timer starts when preheating completes | `UK-IB` p8, p13; `US-IG` p6 |
| **Rice/Pasta** | Rice/Pasta | Combi Cooker | Combi Cooker Pan Level 1 with liquid + rice or pasta | Liquid with rice/pasta | Automatic; choose RICE or PASTA; no temperature setting printed | UNKNOWN (not printed in this section; general steps use closed door) | Circulating bars; count-up / Keep Warm when done | `UK-IB` p9 |
| **Prove** | Proof (US) | Combi Cooker | Crisper Tray in Combi Cooker Pan | No water mentioned | 20-35 °C in 5 °C steps; 15 min to 4 h in 5-min steps | Closed (US proof recipe says "open the door" when proofing is complete) | Not stated | `UK-IB` p9; `US-IG` p30 |
| **Air Fry** | Air Fry | Air Fry/Hob | Combi Cooker Pan + Crisper Tray at Level 1 | None | 150-240 °C; time adjustable (no max printed in UK booklet; `CR-MODELS` says up to 1 h from India booklet). UK note: add 5 min to suggested time for preheat. | Closed during cook; may open to shake/toss with silicone-tipped tongs | Preheat; add 5 min | `UK-IB` p10; `US-IG` p49; `CR-MODELS` |
| **Bake** | Bake (US guide switch list says Bake/Roast) | Air Fry/Hob | Guide: Level 1 or Level 2, with accessory | None | 120-210 °C; up to 4 h in 1-min steps; preheats 3 min before timer | Closed | Preheat 3 min | `UK-IB` p11; `US-IG` p49 |
| **Grill** | Broil (US) | Air Fry/Hob | Bake Tray at Level 2 | None | Temperature adjustable; range not printed in UK booklet; `CR-MODELS` says range not printed | Closed (not explicitly printed for Grill) | Not stated | `UK-IB` p10; `CR-MODELS` |
| **Reheat** | Not on US SFP701 | Air Fry/Hob | UK booklet says "Cook & Crisp tray in the bottom of the pot" (legacy/other-basket wording; exact accessory mapping UNKNOWN; normally Combi Cooker Pan Level 1) | None | Temperature and time adjustable | UNKNOWN (not printed) | Not stated | `UK-IB` p11 |
| **Slow Cook** | Slow Cook | Air Fry/Hob | Combi Cooker Pan only, no Crisper Tray, Level 1 | Food and liquid required (never use empty) | Hi/Lo; LO 6-12 h, HI 4-12 h (both adjustable; UK note gives those ranges); Keep Warm at end. Temperature in °C not printed. | Must stay closed: "ALWAYS keep the door closed" | Not stated | `UK-IB` p12, safety #22/#31; `US-IG` p61 |
| **Sear/Sauté** | Sear/Sauté | Air Fry/Hob | Combi Cooker Pan only, no Crisper Tray, **Level 1** | None required | Levels `Lo1`, `2`, `3`, `4`, `Hi5`; no time adjustment; auto off after 1 h on 4/Hi5, 4 h on LO1/2/3. US guide: preheat pan 2-5 min. | **Door must stay open at all times**; not ajar. | Preheat pan 2-5 min | `UK-IB` p11; `US-IG` p61; `EU-SE` ("med öppen lucka") |
| **Sous Vide** | SFP701 only | Air Fry/Stovetop | Combi Cooker Pan Level 1, water bath, remove Crisper Plate | 6-8 cups room-temperature water | `US-IG` p61-64 chart | Closed | Not stated | `US-IG` p61-64 |
| **Pizza** | SFP701 / India only | Air Fry/Stovetop | Level 1 | None | Preheats 3 min; bottom level | Closed | Preheat 3 min | `US-IG` p49; `IN-IB` p12 |
| **Toast** | SFP701 / India only | Air Fry/Stovetop | Combi Cooker Pan Level 1, bread directly in pan | None | Slice count and shade (lite/med/dark); no flip | Closed | Not stated | `US-IG` p49; `IN-IB` p12 |
| **Combi Roast**, **Combi Steam**, **Steam Meals**, **Dehydrate** | — | — | — | — | **Not present** on SFP700EU, SFP700UK or SFP701 function lists (`EU-PHOTO`, `UK-IB`, `US-IG`, `CR-MODELS`). | — | — | `EU-PHOTO`, `UK-IB`, `US-IG`, `CR-MODELS` |

## 4. How it cooks (what is known)

- **Steam generation:** Water is poured into the bottom of the Combi Cooker Pan, not into a separate water tank. Steam is produced from that water (`UK-IB` p7-8; `US-IG` p27, p41; `EU-SE`/`EU-NL` box lists have no tank).
- **Steam before countdown:** On COMBI COOKER functions the display shows progress bars while the unit builds steam. The timer starts only when the required steam level/preheat is reached (`UK-IB` p7-8, p13; EU manual summary `autolib`/`MANUA-EU` says the same: "The countdown starts once this stage ends").
  - Combi Meals / Combi Crisp: no fixed time printed in `UK-IB`. `US-IG` note says 5-10 minutes typical for Combi Crisp / Combi Meals; the Sirloin/Beef Roast Combi Crisp recipe says "approx. 6 minutes before crisping" (`US-IG` p27 note, p28-29; p10 note).
  - Combi Bake: "about 20 minutes" (`UK-IB` p7; `US-IG` p41).
  - Steam: unit preheats to bring the liquid to a boil; progress bars; timer starts when preheating completes (`UK-IB` p8). No fixed number printed.
- **Browning:** Comes from rapid cyclonic air. Combi Cooker technology is described as HyperSteam (super-heated steam) plus Air Fry (rapid cyclonic air) (`US-IG` p6-9). Combi Bake uses "steam and rapid cyclonic air" for rise and even crust (`US-IG` p9).
  - For even browning: arrange ingredients in one even layer with no overlap; shake halfway through if overlapping (`UK-IB` p13).
  - Air Fry: open door to toss ingredients with silicone-tipped tongs for even browning, then close door (`UK-IB` p10).
- **Where heat comes from:** HyperSteam plus rapid cyclonic air (`US-IG` p6-9); Grill uses "high heat from above" (`UK-IB` p6); Stovetop/Sear/Sauté use "even and continuous bottom heat" (`US-IG` p60); the cleaning note says the Combi Cooker Pan and the **bottom heater** get very hot (`UK-IB` p13); Bake uses dry heat only (`US-IG` p7).
- **When the door opens:** The manual never shows an automatic door opening. The door is opened by the user to add/check/toss food and at the end (`UK-IB` p10, p12; `US-IG` p27, p41). The door stays closed during normal Combi Cooker/air-side cooking, except:
  - **Sear/Sauté: door must stay open at all times**; "You can only use this function with the door open" (`UK-IB` p11; `US-IG` p61; `EU-SE` says use Combi with door open for searing and sautéing).
  - **Slow Cook: door always closed** (`UK-IB` safety #31).
  - **Combi Crisp / Combi Bake: do not open while steam builds** (`US-IG` p27, p41 notes).
  - Door ajar: not described in any manual read -> `UNKNOWN`.
- **Where steam vents:** Hot steam releases through the "air socket vent" during cooking; this is normal (`UK-IB` safety #30; troubleshooting p13). Do not cover the side air socket vent or rear air socket vent while the lid is closed (`UK-IB` safety #16). Do not use under cabinets (steam damage) (`UK-IB` safety #20). Keep at least 15 cm free above and on all sides (`UK-IB` before first use). The exact internal steam path and the top silver lid/vent function are not named in the manuals read -> `UNKNOWN`.
- **Probe:** No probe is included (`EU-SE`, `EU-NL`, `CR-UK`, `US-IG` p5). The beef roast recipe uses an external thermometer (`US-IG` p28-29). MEATER/probe compatibility is not stated in the manuals read -> `UNKNOWN`.

## 5. What the repo already holds

No existing file was edited in this turn. Paths below are in `R00S/meater-in-local-haos` at `main`/origin main `af7586a3`.

### 5.1 Ninja Combi code and docs

| File | What it holds |
| --- | --- |
| `custom_components/kitchen_cooking_engine/ninja_combi_data.py` | `NinjaCombiMode` enum (12 modes), `TrayPosition` enum (UPPER=3, MIDDLE=2, LOWER=1, DRIP=0), `NINJA_COMBI_MODES` info dict, `NINJA_COMBI_RECIPES` list with 32 built-in recipes (IDs 1001-1032), plus 5 converted Speedi recipes (IDs 2001-2005) appended from `speedi_to_combi_converter.py`. |
| `custom_components/kitchen_cooking_engine/ninja_combi_helper.py` | Helper functions over `ninja_combi_data.py` (search, filter, print, summaries, water-tank check). Inherits the data errors below. |
| `custom_components/kitchen_cooking_engine/ninja_combi_recipe_builder.py` | Combi Meals builder (base, protein, vegetables). Header says based on SFP700EU manual page 7. Uses Level 1 Combi Cooker Pan and Level 2 Bake Tray (`UK-IB` p6 confirms); uses °F values and "Cook & Crisp"/"Crisper Tray" wording from the US/Speedi side. |
| `custom_components/kitchen_cooking_engine/speedi_to_combi_converter.py` | Translates 5 Speedi recipes to Combi (`2001` Lamb Steaks with Pasta, `2002` Teriyaki Chicken and Rice Bowl, `2003` Honey Garlic Salmon with Quinoa, `2004` BBQ Pulled Pork Pasta, `2005` Mediterranean Chickpea Bowl with Couscous). Maps `Speedi Meals -> Combi-Meal`, `Steam Air Fry -> Combi-Crisp`, `Steam & Bake -> Combi-Bake`; maps Cook & Crisp Tray -> Crisper Tray; Combi Cooker Pan -> Combi Pan. |
| `custom_components/kitchen_cooking_engine/appliances/ninja_combi.py` | `NinjaCombi` appliance class. Capabilities claim 3 rack positions, water tank, crisper tray, steamer tray, drip tray, 12 modes including Combi-Roast. Uses `NINJA_RECIPES` import name (the data file defines `NINJA_COMBI_RECIPES`). |
| `docs/NINJA_COMBI_GUIDE.md` | Guide text with 12 modes including Combi-Roast, Combi-Meal, water tank, steamer tray, upper rack position 3, drip tray, air fry no preheat. Source description: "official manual and recipe book" + Ninja Crispi + adaptations. |
| `docs/NINJA_COMBI_QUICK_REF.md` | Quick reference; repeats Combi-Roast, Combi-Meal, water tank symbol, 32 recipes stats. |
| `docs/NINJA_SPEEDI_COMPATIBILITY.md`, `docs/NINJA_MEAL_BUILDER_UI_SPEC.md` | Speedi compatibility and UI spec documents (not checked line by line here). |
| `docs/SFP700Series_IG_QSG_REV_Mv4.pdf` | Official US SFP700 Series Inspiration Guide (2023). Reliable for its US scope: 14-function list with Proof/Broil, 3 accessories, Level 1/2, water in Combi Cooker Pan. |
| `docs/examples/ninja_combi_example.py`, `docs/examples/ninja_combi_recipe_builder_demo.py`, `docs/examples/ninja_combi_simple_demo.py` | Example and demo scripts over the data/builder. |
| `custom_components/kitchen_cooking_engine/www/recipes/**/*.md` | KCE cut/method recipe research (beef, fish, game, lamb, pork, poultry, vegetables). No Ninja Combi appliance profile or `combi` method leaf found; leaves use generic methods such as `air_fryer`, `grill`, `oven_roast`, `slow_cooker`, `steam`. |

### 5.2 Fact check of existing repo data against the manual/guide

Status key: `CONFIRMED` = matches manual/guide; `CONTRADICTED` = manual/guide says something different; `UNKNOWN` = manual/guide does not state it.

| Fact in repo | Status | Evidence and what is wrong |
| --- | --- | --- |
| Mode list includes `CONVECTION` ("Convection Oven") | **CONTRADICTED** | No `Convection` function on EU/UK 12-in-1 panel (`EU-PHOTO`, `UK-IB` p6). Closest function is `BAKE` (120-210 °C, dry heat, preheats 3 min) (`UK-IB` p11; `US-IG` p7). |
| Mode list includes `COMBI_ROAST` ("Combi-Roast") | **CONTRADICTED** | Not on SFP700EU, SFP700UK or SFP701 panel/function lists (`EU-PHOTO`, `UK-IB`, `US-IG`, `CR-MODELS`). |
| Mode names `Combi-Crisp`, `Combi-Bake`, `Combi-Meal` (hyphenated) | **CONTRADICTED** (spelling) / concept confirmed | Printed panel words are `COMBI CRISP`, `COMBI BAKE`, `COMBI MEALS` (`EU-PHOTO`, `UK-IB`). |
| Missing `REHEAT` (EU/UK 12-in-1) | **CONTRADICTED** (missing) | `REHEAT` is on the EU/UK 12-function list (`EU-PHOTO`, `UK-IB` p11). |
| Missing US SFP701 functions `PIZZA`, `TOAST`, `SOUS VIDE`, and `BROIL`/`PROOF` names | **CONTRADICTED** (missing for SFP701) | `US-IG` p5-7, `CR-701`, `CR-MODELS`. |
| `TrayPosition.UPPER = 3`, `MIDDLE = 2`, `LOWER = 1`, `DRIP = 0` | **CONTRADICTED** | Manuals use Level 1 (bottom) and Level 2 (top) only; no Level 3, no drip tray (`UK-IB` p6, p11; `US-IG` p5, p49, p61; `CR-MODELS`). |
| "Upper rack position 3 for Grill" | **CONTRADICTED** | Grill uses Bake Tray at Level 2 (`UK-IB` p10). |
| "Sear/Sauté on Level 3" | **CONTRADICTED** | Sear/Sauté uses Combi Cooker Pan at Level 1 (`UK-IB` p11; `US-IG` p61). |
| "Sear/Sauté door open" | **CONFIRMED** | Door must stay open at all times (`UK-IB` p11; `US-IG` p61). |
| "Water tank required" for Steam/Combi modes; `has_water_tank: True` | **CONTRADICTED** | No water tank in box or manual. Water goes in the Combi Cooker Pan (`UK-IB` p7-8; `US-IG` p27, p41; `EU-SE`, `EU-NL`). |
| "Steamer tray" / `has_steamer_tray: True` | **CONTRADICTED** | No accessory with that name. Steam uses Crisper Tray inside Combi Cooker Pan (`UK-IB` p8). |
| "Drip tray" / `has_drip_tray: True` | **CONTRADICTED** | Not in included accessories (`US-IG` p5; `UK-IB` p5; `EU-SE`, `EU-NL`). |
| `has_crisper_tray: True`, Bake Tray, Combi Cooker Pan | **CONFIRMED** | All three are included (`US-IG` p5; `UK-IB` p5; `EU-SE`, `EU-NL`). Name differs: Crisper Tray (UK/EU) vs Crisper Plate (US). |
| `rack_positions: 3` / `simultaneous_trays: 3` | **CONTRADICTED** | Two levels only: Level 1 Combi Cooker Pan + Level 2 Bake Tray (`UK-IB` p6; `CR-MODELS`). |
| `cooking_modes: 12` | **CONFIRMED** for SFP700EU/SFP700UK; 14 for SFP701 | `EU-PHOTO`, `UK-IB`, `US-IG`, `CR-MODELS`. |
| `min_temperature_c: 30` | **CONTRADICTED** | Prove goes down to 20 °C (`UK-IB` p9). |
| `max_temperature_c: 260` | **UNKNOWN / CONTRADICTED** | Printed Combi Crisp/Combi Meals/Air Fry max is 240 °C; no 260 °C source in manuals read (`UK-IB` p7, p10). |
| `Combi-Crisp` programmed as "Steam 100 °C 10-15 min, then Air Fry 200 °C 8-12 min" | **CONTRADICTED** | Combi Crisp is a single function: 150-240 °C, 1-45 min; steam builds first, then countdown runs (`UK-IB` p7). No user-programmed two-phase split in manual. |
| `Combi-Bake` as Steam+Bake phases 180-220 °C / preheat true | **CONTRADICTED** | Combi Bake: 105-210 °C, water in pan, builds steam about 20 min before countdown (`UK-IB` p7; `US-IG` p41). No phase split. |
| `Combi-Meal` "multi-phase program; protein middle, vegetables upper, grains lower" | **CONTRADICTED** | Combi Meals: base (grain/pasta) in Combi Cooker Pan Level 1; protein on Bake Tray Level 2; veggies in pan or Bake Tray. No Level 3/upper. (`UK-IB` p6-7; `US-IG` p10-13). |
| `Air Fry` `preheat_required: False` | **CONTRADICTED** | UK IB: "When using Air Fry, add 5 minutes to the suggested cook time for the unit to preheat before you add ingredients" (`UK-IB` p10; `US-IG` tip p56). |
| `Air Fry` typical 175-200 °C | **CONTRADICTED** (range too narrow) | Air Fry setting range 150-240 °C (`UK-IB` p10). |
| `Air Fry` tray position LOWER (1) / Crisper Tray | **CONFIRMED** | Combi Cooker Pan + Crisper Tray at Level 1 (`UK-IB` p10; `US-IG` p49). |
| `Steam` 100 °C | **CONTRADICTED** | "There is no temperature adjustment when using the STEAM function" (`UK-IB` p8). |
| `Prove` 30-40 °C | **CONTRADICTED** | Prove range 20-35 °C in 5 °C steps (`UK-IB` p9). |
| `Prove` middle rack | **CONTRADICTED** | Crisper Tray placed in Combi Cooker Pan (Level 1) (`UK-IB` p9). |
| `Sear/Sauté` 230-260 °C, preheat 5 min | **CONTRADICTED** | Sear/Sauté uses levels `Lo1`, `2`, `3`, `4`, `Hi5`; no temperature in °C and no time adjustment. US guide preheat 2-5 min (`UK-IB` p11; `US-IG` p61). |
| `Grill` 230-260 °C, upper/3 | **CONTRADICTED** (level); **UNKNOWN** (temp range) | Grill uses Bake Tray Level 2; temperature adjustable, range not printed (`UK-IB` p10; `CR-MODELS`). |
| `Slow Cook` 85-95 °C, 4-8 h | **UNKNOWN** (temp); **CONTRADICTED** (time) | Manual has Hi/Lo only, no °C. LO 6-12 h, HI 4-12 h (`UK-IB` p12). |
| `Rice/Pasta` 100 °C, sealed pot with lid | **CONTRADICTED / UNKNOWN** | No temperature setting, no lid instruction; liquid + rice/pasta in Combi Cooker Pan (`UK-IB` p9). |
| `use_probe` / `compatible_with_meater: True` | **UNKNOWN** | No probe or MEATER statement in manuals read; probe not in box (`US-IG` p5; `EU-SE`, `EU-NL`). |
| 32 built-in recipes exist (IDs 1001-1032) + 5 converted (2001-2005) | **CONFIRMED** (count in code) | Counted in `ninja_combi_data.py` and `speedi_to_combi_converter.py`. Recipe contents are not all verified against the manual. |
| Recipes 1004 `Combi-Roast Whole Chicken`, 1005 `Combi-Roast Pork Loin` | **CONTRADICTED** | Use non-existent mode Combi-Roast and middle tray. |
| Recipes using `CONVECTION` mode (1003, 1004, 1005, 1028, 1029, 1030, 1032) | **CONTRADICTED** (mode name) | Manual function is `BAKE`, not `CONVECTION` (`EU-PHOTO`, `UK-IB`). |
| Recipes using `TrayPosition.UPPER` (1010, 1011) or `MIDDLE` (1003-1006, 1008, 1010, 1011, 1017, 1023-1026) | **CONTRADICTED** (tray naming) | Manual has Level 1 and Level 2 only; UPPER/MIDDLE/LOWER are not manual names (`UK-IB` p6). |
| Recipes 1018-1031 attributed to "Ninja Combi User Manual" pages | **CHECKED 2027-01-02; many were CONTRADICTED** | Several recipes did not match the manual/guide (for example quiche was Combi Bake 177 °C 25 min, but the UK guide says Combi Meals 175 °C 30 min). All 32 recipes were checked and fixed or marked; see section 9. |
| Converted Speedi recipes 2001-2005 | **UNKNOWN** | Generated from Speedi recipes, not from Ninja Combi manual. Conversion names (`Combi-Meal`, `Combi-Crisp`) differ from panel words. |

### 5.3 Existing Ninja Combi recipe list in `ninja_combi_data.py`

All 32 built-in recipes and their code mode / tray position (code values only; machine fact status follows section 5.2):

| ID | Name | Code mode | Code tray |
| --- | --- | --- | --- |
| 1001 | Combi-Crisp Chicken Thighs | COMBI_CRISP | LOWER |
| 1002 | Combi-Crisp Root Vegetables | COMBI_CRISP | LOWER |
| 1003 | Combi-Bake Artisan Bread | COMBI_BAKE | MIDDLE |
| 1004 | Combi-Roast Whole Chicken | COMBI_ROAST | MIDDLE |
| 1005 | Combi-Roast Pork Loin | COMBI_ROAST | MIDDLE |
| 1006 | Combi-Meal: Salmon with Vegetables and Rice | COMBI_MEAL | MIDDLE |
| 1007 | Air Fryer Chicken Wings | AIR_FRY | LOWER |
| 1008 | Steam Broccoli and Carrots | STEAM | MIDDLE |
| 1009 | Oven-Seared Ribeye Steak | SEAR | LOWER |
| 1010 | Grilled Vegetable Platter | GRILL | UPPER |
| 1011 | Grilled Lamb Chops | GRILL | UPPER |
| 1012 | Perfect Japanese Rice | RICE_PASTA | MIDDLE |
| 1013 | One-Pot Pasta Primavera | RICE_PASTA | MIDDLE |
| 1014 | Slow-Cooked Beef Stew | SLOW_COOK | LOWER |
| 1015 | Slow-Cooked Pulled Pork | SLOW_COOK | LOWER |
| 1016 | Combi-Crisp Roasted Potatoes | COMBI_CRISP | LOWER |
| 1017 | Soft Dinner Rolls | PROVE | MIDDLE |
| 1018 | Spinach & Cheddar Quiche | COMBI_BAKE | MIDDLE |
| 1019 | "Fried" Rice | SEAR | LOWER |
| 1020 | Bacon-Wrapped Pork Chops with Brussels Sprouts & Couscous | COMBI_MEAL | MIDDLE |
| 1021 | Beef Roast with Root Vegetables & Red Wine Pan Sauce | COMBI_CRISP | LOWER |
| 1022 | Garlic & Herb Focaccia | COMBI_CRISP | LOWER |
| 1023 | Twice-Baked Loaded Potatoes | COMBI_CRISP | MIDDLE |
| 1024 | Flakey Chocolate Croissants | COMBI_BAKE | MIDDLE |
| 1025 | Apple Tart | COMBI_BAKE | LOWER |
| 1026 | Chocolate Cheesecake | COMBI_BAKE | LOWER |
| 1027 | Crispy Parmesan Brussels Sprouts | AIR_FRY | LOWER |
| 1028 | Chicken Pot "Pie" with Biscuits | CONVECTION | MIDDLE |
| 1029 | Classic Mac & Cheese Bake | CONVECTION | LOWER |
| 1030 | Loaded Deep-Dish Pizza | CONVECTION | LOWER |
| 1031 | Slow-Cooked Bolognese Sauce | SLOW_COOK | LOWER |
| 1032 | Kåldolmar (Swedish Cabbage Rolls) | COMBI_CRISP | LOWER |

Converted (in `speedi_to_combi_converter.py`, appended to the same list): 2001 Lamb Steaks with Pasta; 2002 Teriyaki Chicken and Rice Bowl; 2003 Honey Garlic Salmon with Quinoa; 2004 BBQ Pulled Pork Pasta; 2005 Mediterranean Chickpea Bowl with Couscous.

## 6. Sources

All read on **2026-12-30**.

| URL / file | What it supports |
| --- | --- |
| `docs/SFP700Series_IG_QSG_REV_Mv4.pdf` (repo copy; © 2023 SharkNinja; SFP700Series Inspiration Guide, ninjakitchen.com) | US SFP700 Series functions (Combi Meals/Crisp/Bake, Steam, Rice/Pasta, Proof, Sear/Sauté, Air Fry, Broil, Bake/Roast, Pizza, Toast, Slow Cook, Sous Vide), 3 accessories and shapes, Level 1/2, water in pan, Combi Crisp/Combi Bake/Combi Meals steps, steam build and preheat notes, Air Fry setup, Stovetop/Sear levels, vent/steam notes. |
| `https://m.media-amazon.com/images/I/A1TRUhIvlGL.pdf` (UK SFP700 Series Instruction booklet, `SFP700UK_Series_IB_MP_240301_Mv1`, © 2024 SharkNinja; ninjakitchen.co.uk; 8 pages) | UK function names, panel words, SmartSwitch `COMBI COOKER`/`AIR FRY/HOB`, settings and ranges, Level 1/2, door rules (Sear/Sauté door open, Slow Cook door closed), steam build/preheat, display words, vent and clearance, accessories list. |
| `https://www.manua.ls/ninja/combi-sfp700uk/manual` and `https://www.manuals.co.uk/ninja/combi-sfp700uk/manual` | Confirm UK booklet identity/filename `SFP700UK_Series_IB_MP_240301_Mv1`, 8 pages, safety/vent wording. |
| `https://cdn.shopify.com/s/files/1/0693/6503/9243/files/SFP701IN_IB_MP_Mv7_LR.pdf` (`SFP701IN_IB_MP_Mv7`, © 2025 SharkNinja India) | Supporting parallel wording for shared functions/levels and SFP701IN Pizza/Toast (Level 1, preheat 3 min). |
| `combi-cookbook/work/ref_uc/ninja_combi_sfp700eu.webp` (Roos reference photo, read at `/home/roos/src/freebuff/combi-cookbook/...`) | SFP700EU control panel: 12 printed function words, `COMBI COOKER` / `AIR FRY / COOKER`, `TEMP`/`TIME`/`FUNCTION`, display `200C`, top lid and door shape. |
| `https://www.sharkninja.se/ninja-combi-12-i-1-multikokare-ugn-och-fritos-sfp700eu/SFP700EU.html` | SFP700EU sold in Sweden; box contents (kombipanna, bakplåt, krispningsplatta, receptguide); 12 Swedish function names; open-door searing statement. |
| `https://www.sharkninja.nl/ninja-combi-12-in-1-multicooker-oven-en-airfryer-125-liter/SFP700EU.html` | SFP700EU sold in NL; box contents (combipan, bakplaat, crispplaat, receptengids); 12 Dutch function names. |
| `https://www.manua.ls/ninja/sfp700eu/manual` | SFP700EU manual metadata (91 pages, multi-language title pages); not used for page text. |
| `https://www.autolib.net/en/manuals/ninja-sfp700eu/` (EU/Ukrainian SFP700EU summary) | Supports countdown starting only after steam stage ends, ADD POT/ERR, steam clean cycle. Used as secondary summary. |
| `https://www.sharkninja.co.uk/ninja-combi-12-in-1-multi-cooker-oven-air-fryer-sfp700uk/SFP700UK.html` | UK product page URL and model SFP700UK (page reached via search result; body text blocked by cookie notice in fetch; box list quoted via `CR-UK`). |
| `https://combirecipes.com/models/` (published 11 Oct 2026, updated 1 Dec 2026) | Model comparison SFP701/SFP700UK/SFP701IN/SFP700EU; 12 vs 14 functions; name mapping (Broil=Grill, Proof=Prove, Air Fry/Stovetop=Air Fry/Hob); official ranges quoted from India booklet; Level 1/2 definitions. |
| `https://combirecipes.com/models/sfp700uk/` (published 17 Nov 2026, updated 10 Dec 2026) | SFP700UK 12 function names, box contents quote from SharkNinja UK product page, UK support/manual links. |
| `https://combirecipes.com/models/sfp701/` (published 17 Nov 2026, updated 10 Dec 2026) | SFP701 14 function names, US support/manual links, differences from UK model. |

## 7. UNKNOWN list and decisions for Roos

### 7.1 Every UNKNOWN found

- **EU instruction booklet PDF text not read.** Only the reference photo, EU product pages (SE/NL), EU manual metadata and secondary summary were read. Exact EU-manual page wording beyond the photo is `UNKNOWN`.
- **EU SmartSwitch right-hand label:** photo reads `AIR FRY / COOKER`; UK booklet reads `AIR FRY/HOB`. Exact official EU manual wording is `UNKNOWN`.
- **UK printed label for Prove:** `UK-IB` page 6 says `PROVE`, page 9 step says `PROOF`. Which word is physically printed on the UK panel is `UNKNOWN` without a UK panel photo or correction.
- **Combi Crisp / Combi Bake Crisper Plate level:** guide diagram shows water pan Level 1 and food accessory Level 2; Combi Bake text also says ingredients on Crisper Plate in Combi Cooker Pan. Exact level for the Crisper Plate variant is `UNKNOWN`.
- **Reheat accessory:** `UK-IB` p11 says "Cook & Crisp tray" — not one of the Ninja Combi accessory names. The exact accessory meant is `UNKNOWN`.
- **Door position for Rice/Pasta, Prove, Grill and Reheat:** not explicitly printed in those sections. Closed is implied by general instructions, but strict explicit source is `UNKNOWN`.
- **Sear/Sauté ajar:** `UNKNOWN`; manual only says door open at all times.
- **Steam vent exact location/path:** manual names side and rear `air socket vent` and says steam releases through the vent; top lid/vent function is `UNKNOWN`.
- **Slow Cook temperature in °C:** `UNKNOWN` (manual only Hi/Lo).
- **Grill temperature range:** `UNKNOWN` (manual says adjustable, range not printed).
- **Fixed steam-build time for Combi Meals/Combi Crisp:** no fixed manual value. US guide says 5-10 min typical and 6 min for one Combi Crisp beef roast; general fixed spec `UNKNOWN`.
- **Dehydrate / Combi Roast / Combi Steam / Steam Meals:** not on any panel or manual read. Presence on any other model variant is `UNKNOWN`; treat as not present on SFP700EU/UK/701.
- **Probe/MEATER compatibility:** not stated in manuals read; `UNKNOWN`.
- **Exact English names of EU box accessories:** EU pages give Swedish/Dutch names; English EU manual box list not read; UK/EU manual shared `SFP700 Series` wording suggests Crisper Tray/Bake Tray/Combi Cooker Pan, but EU-specific English box wording is `UNKNOWN`.
- **Local panel language:** EU reference panel is English. If another EU market has a translated panel, that wording is `UNKNOWN` (product pages give translated function names only).

### 7.2 Decisions for Roos

1. **Fix or retire `ninja_combi_data.py` machine data.** It has a non-existent `Combi-Roast` mode, `CONVECTION` instead of `BAKE`, a 3-level/drip-tray scheme, a water tank and steamer tray, missing `REHEAT`, and wrong levels/ranges for several modes. Decide whether to correct the data file, or mark the affected recipes as legacy/unverified.
2. **Pick the canonical accessory name for KCE/docs.** UK/EU manual says `Crisper Tray`; US guide says `Crisper Plate`. Also `Bake Tray` vs `Combi Cooker Bake Tray`.
3. **Pick the target model set.** EU/UK 12-function list includes `Reheat`; US SFP701 14-function list has `Pizza`, `Toast`, `Sous Vide`, `Broil`, `Proof` and no `Reheat`. KCE and the cookbook should say whether they support only SFP700EU/SFP700UK or also SFP701.
4. **Remove Level 3 from the cookbook machine facts.** `combi-cookbook/data/combi/ninja-combi-models.yaml` says Sear/Sauté uses Level 3; the manual/guide say Level 1. The same file also says steam functions need liquid and countdown waits for steam — that part is confirmed.
5. **Decide how to show Combi Crisp/Combi Bake level when the guide diagram and the step text differ** (Level 2 food accessory vs Crisper Plate in pan).
6. **Check the UK `PROVE`/`PROOF` print on a real UK unit or corrected manual** before printing UK panel words.
7. **Decide whether to add the EU instruction booklet PDF to `docs/`** so future notes can cite EU-manual page text directly.

## 8. Decisions and changes (2027-01-02)

- **Decision 1 (fix KCE data): done.** `ninja_combi_data.py` now has the 12 EU/UK functions only, Level 1 / Level 2 only, no water tank/steamer tray/drip tray, Crisper Tray naming, Prove naming, correct ranges and settings for the modes, and water in the Combi Cooker Pan. `appliances/ninja_combi.py`, `config_flow.py`, `ninja_combi_helper.py`, `ninja_combi_recipe_builder.py`, `speedi_to_combi_converter.py`, the panel template and the Ninja Combi docs were aligned. Recipes 1001-1032 and 2001-2005 remain legacy, unverified adaptations.
- **Decision 2 (accessory name): Crisper Tray.** Used in KCE code and docs and in the cookbook machine facts. US `Crisper Plate` is noted only as the US name.
- **Decision 3 (scope): 12-function EU/UK first.** KCE appliance data, config defaults and docs use the 12 EU/UK functions. US SFP701 additions are not exposed yet.
- **Decision 4 (cookbook Level 3): removed.** `combi-cookbook/data/combi/ninja-combi-models.yaml` and the review `machine-facts.yaml` copies now list Level 1 and Level 2 only; Sear/Sauté note says Level 1 with door open. Air-side names changed to Grill and Prove for the 12-function scope; accessory name changed to crisper tray.
- **Decision 5 (Crisper Plate level): explained in section 7.1 and below.** Both cases are valid: Crisper Tray inside the pan is Level 1; food on Bake Tray above the water pan is Level 2. The manual is not explicit for every Crisper Tray variant, so this stays an UNKNOWN.
- **Decision 6 (Prove): `PROVE`.** Used as the KCE function name. The UK booklet page 9 `PROOF` text remains noted as a manual wording conflict.
- **Decision 7 (copyright check): do not add the EU manual PDF to the public repo without permission.** The manuals read carry SharkNinja copyright notices (UK booklet `© 2024 SharkNinja Operating LLC`, India booklet `© 2025 SharkNinja Operating LLC`, US guide `© 2023 SharkNinja`). The repo BSD license covers code only, not third-party manuals. Existing tracked third-party PDFs are `docs/SFP700Series_IG_QSG_REV_Mv4.pdf` and `docs/delongi_multifry.pdf`; the EU manual was not added. Keep manual links in the sources list and, if needed, keep the PDF local only until SharkNinja permission is confirmed.

## 9. Recipe check (2027-01-02)

All 32 built-in recipes (IDs 1001-1032) in `ninja_combi_data.py` were checked against two official sources:

- `UK-IG`: UK `SFP700 Series` Inspiration Guide, `SFP700UK_IG_QSG_MP_240321_Mv1`, © 2024 SharkNinja, 12-function SFP700UK (functions Grill, Prove, no Pizza). Read from `https://www.hbh-woolacotts.co.uk/rpfiles/SFP700UK-QS.pdf` on 2027-01-02. PDF not added to the repo.
- `EU-RB`: official EU recipe book for SFP700EU, 12-function, SharkNinja France, 2024. Read from `https://res.cloudinary.com/sharkninja/image/upload/v1728406400/France/Ninja/Products/SFP700EU/Livret%20de%20recettes/Livre_de_recettes_Ninja_-_Combi_SFP700EU_1.pdf` on 2027-01-02. PDF not added to the repo.
- `US-IG`: US `docs/SFP700Series_IG_QSG_REV_Mv4.pdf` (2023), used only where the UK guide has no same recipe (US recipe mapped to EU/UK names).

Result: 21 recipes verified against a Ninja source; 11 recipes are not official Ninja recipes and are marked `verified=False` with an `UNVERIFIED` note. Each recipe now has `verified` (bool) and `source` (text) fields.

Main fixes: Combi Crisp recipes now use one Combi Crisp phase (not Steam + Air Fry phases); Steam, Sear/Sauté, Slow Cook, Rice/Pasta and Grill phases no longer show a made-up °C value; Slow Cook uses HI/LO only; EU/UK temperatures use the UK guide values (for example Quiche is Combi Meals 175°C 30 min, not Combi Bake 177°C 25 min; Focaccia Combi Crisp is 175°C; Cheesecake is 175°C 10 min; Mac & Cheese is 200°C 20 min; Deep-Dish Pizza uses BAKE 205°C because the EU/UK model has no PIZZA function); recipe 1019 is the official UK Sweet & Sour Prawns with "Fried" Rice.

| ID | Name | Result | Source |
| --- | --- | --- | --- |
| 1001 | Combi Crisp Chicken Thighs | Fixed (205°C, 12-15 min, Bake Tray L2, 240 ml water) | `UK-IG` p36 |
| 1002 | Combi Crisp Root Vegetables | Fixed (205°C, 20 min, Bake Tray L2, 120 ml water) | `UK-IG` p34-35 |
| 1003 | Combi Bake Artisan Bread | Fixed (Combi Bake 180°C, 20 min, 500 ml water) | `EU-RB` p97 |
| 1004 | Combi Crisp Whole Chicken | Fixed (200°C, 35-40 min, 2-2.3 kg, 240 ml water) | `UK-IG` p30, p36 |
| 1005 | Combi Crisp Pork Loin | UNVERIFIED (no official recipe; 180°C 45 min) | none |
| 1006 | Combi Meals: Salmon with Vegetables and Rice | Fixed (Combi Meals 175°C, 15 min; broccoli last 5-7 min) | `UK-IG` p13 |
| 1007 | Air Fryer Chicken Wings | Fixed (200°C, 24-28 min, flip halfway; add 5 min preheat) | `UK-IG` p58; UK booklet p10 |
| 1008 | Steam Broccoli and Carrots | UNVERIFIED time; Steam has no temperature setting | none |
| 1009 | Oven-Seared Ribeye Steak | UNVERIFIED time; Sear/Sauté has no °C or time setting | none |
| 1010 | Grilled Vegetable Platter | UNVERIFIED; Grill temperature range not printed | none |
| 1011 | Grilled Lamb Chops | UNVERIFIED; Grill temperature range not printed | none |
| 1012 | Perfect Japanese Rice | UNVERIFIED time; RICE is automatic; ratio fixed | `UK-IG` p16 (ratio only) |
| 1013 | One-Pot Pasta Primavera | UNVERIFIED time; PASTA is automatic | none |
| 1014 | Slow-Cooked Beef Stew | UNVERIFIED; Slow Cook HI, 5 h (no °C) | none |
| 1015 | Slow-Cooked Pulled Pork | UNVERIFIED; Slow Cook HI, 6 h (no °C) | none |
| 1016 | Combi Crisp Roasted Potatoes | Fixed (205°C, 15-20 min, 120 ml water) | `UK-IG` p34 |
| 1017 | Soft Dinner Rolls | UNVERIFIED; Prove 35°C, Bake 180°C are in range | none |
| 1018 | Spinach & Cheddar Quiche with Garlic Baby Potatoes | Fixed (Combi Meals 175°C, 30 min; rewritten to UK recipe) | `UK-IG` p22 |
| 1019 | Sweet & Sour Prawns with "Fried" Rice | Fixed (rewritten to UK recipe; Combi Meals 175°C, 15 min) | `UK-IG` p24 |
| 1020 | Bacon-Wrapped Pork Chops with Brussels Sprouts & Couscous | Fixed (Combi Meals 175°C, 22 min; probe target 70°C) | `US-IG` p25 |
| 1021 | Beef Roast with Root Vegetables & Red Wine Pan Sauce | Checked (Combi Crisp 182°C, 65 min; steam about 6 min) | `US-IG` p28-29 |
| 1022 | Garlic & Herb Focaccia | Fixed (Prove 35°C 40 min; Combi Crisp 175°C 20 min) | `UK-IG` p30 |
| 1023 | Twice-Baked Loaded Potatoes | Fixed (Combi Crisp 205°C 30 min, 400 ml water; Grill 10 min) | `UK-IG` p31 |
| 1024 | Flakey Chocolate Croissants | Fixed (Combi Bake 180°C, 12 min) | `UK-IG` p42 |
| 1025 | Apple Tart | Checked (Combi Bake 177°C, 17 min); UK guide has Apple Cake instead | `US-IG` p44 |
| 1026 | Chocolate Cheesecake | Fixed (Combi Bake 175°C, 10 min; 180 ml water) | `UK-IG` p45 |
| 1027 | Crispy Parmesan Brussels Sprouts | Fixed (Air Fry 200°C, 5 min preheat + 15 min cook) | `US-IG` p50; `UK-IG` p58 |
| 1028 | Chicken Pot "Pie" with Biscuits | Fixed (Sear/Sauté HI, then Bake 175°C, 12 min) | `US-IG` p53 |
| 1029 | Classic Mac & Cheese Bake | Fixed (Bake 200°C, 20 min; Grill 4 min; UK quantities) | `UK-IG` p51 |
| 1030 | Loaded Deep-Dish Pizza | Fixed (Prove 35°C 40 min; Bake 205°C, 18 min; no PIZZA on EU/UK) | `UK-IG` p54 |
| 1031 | Slow-Cooked Bolognese Sauce | Fixed (Sear/Sauté HI, then Slow Cook HI 4 h; UK quantities) | `UK-IG` p63 |
| 1032 | Kåldolmar (Swedish Cabbage Rolls) | UNVERIFIED (home recipe; Steam has no temperature setting) | none |

Converted recipes 2001-2005 were not changed; they stay unverified.
