# Kitchen Cooking Engine — User Guide

> **Version:** 0.11.11 · Home Assistant 2024.1.0+
>
> This guide covers every feature of the Kitchen Cooking Engine from first installation
> through advanced use. Use the table of contents to jump to the section you need.

---

## Table of Contents

1. [What is Kitchen Cooking Engine?](#1-what-is-kitchen-cooking-engine)
2. [Installation](#2-installation)
3. [Adding Appliances (First-Time Setup)](#3-adding-appliances-first-time-setup)
   - 3.1 [Temperature Probe (MEATER, INKBIRD, Govee, Combustion Inc, iGrill, and more)](#31-temperature-probe)
   - 3.2 [Ninja Combi SFP700EU](#32-ninja-combi-sfp700eu)
   - 3.3 [De'Longhi MultiFry FH1394](#33-delonghi-multifry-fh1394)
   - 3.4 [Standard Oven](#34-standard-oven)
   - 3.5 [Stovetop](#35-stovetop)
   - 3.6 [Microwave Oven](#36-microwave-oven)
   - 3.7 [Custom Appliance](#37-custom-appliance)
4. [The Main Panel](#4-the-main-panel)
   - 4.1 [Welcome Screen](#41-welcome-screen)
   - 4.2 [Settings Cards](#42-settings-cards)
5. [MEATER Probe Cooking](#5-meater-probe-cooking)
   - 5.1 [Starting a Cook](#51-starting-a-cook)
   - 5.2 [Selecting Protein, Cut, and Doneness](#52-selecting-protein-cut-and-doneness)
   - 5.2.1 [Ordering the cuts by a cuisine](#521-ordering-the-cuts-by-a-cuisine)
   - 5.3 [Temperature Data Sources](#53-temperature-data-sources)
   - 5.4 [Custom Temperature Cook](#54-custom-temperature-cook)
   - 5.5 [Monitoring an Active Cook](#55-monitoring-an-active-cook)
   - 5.6 [Resting and Completing a Cook](#56-resting-and-completing-a-cook)
   - 5.7 [Recent MEATER Cooks](#57-recent-meater-cooks)
   - 5.8 [MEATER+ — Safety Indicators](#58-meater--safety-indicators)
   - 5.9 [MEATER+ — Cut Profile & Recipe Links](#59-meater--cut-profile--recipe-links)
   - 5.10 [Contributing Recipe Files](#510-contributing-recipe-files)
6. [Ninja Combi Cooking](#6-ninja-combi-cooking)
   - 6.1 [Built-in Recipes](#61-built-in-recipes)
   - 6.2 [Recipe Builder](#62-recipe-builder)
   - 6.3 [Using the MEATER+ Probe with Ninja Combi](#63-using-the-meater-probe-with-ninja-combi)
   - 6.4 [Recent Ninja Cooks](#64-recent-ninja-cooks)
7. [AI Recipe Builder](#7-ai-recipe-builder)
   - 7.1 [Setting Up an AI Agent](#71-setting-up-an-ai-agent)
   - 7.2 [Selecting Ingredients](#72-selecting-ingredients)
   - 7.3 [Choosing a Cooking Style](#73-choosing-a-cooking-style)
   - 7.3.1 [Cut, dish and already-researched shortcuts](#731-cut-dish-and-already-researched-shortcuts)
   - 7.4 [Reading AI Recipe Suggestions](#74-reading-ai-recipe-suggestions)
   - 7.5 [Starting an AI Recipe Cook](#75-starting-an-ai-recipe-cook)
8. [Recipe Cook Flow](#8-recipe-cook-flow)
   - 8.1 [Overview Page](#81-overview-page)
   - 8.2 [Adjusting Serving Size](#82-adjusting-serving-size)
   - 8.3 [Step-by-Step Guide](#83-step-by-step-guide)
   - 8.4 [MEATER Probe as a Recipe Subprocess](#84-meater-probe-as-a-recipe-subprocess)
   - 8.5 [Rating a Cook](#85-rating-a-cook)
   - 8.6 [Running Multiple Parallel Cooks](#86-running-multiple-parallel-cooks)
9. [Shelf Management](#9-shelf-management)
   - 9.1 [Enabling Shelf Management](#91-enabling-shelf-management)
   - 9.2 [Adding and Removing Items](#92-adding-and-removing-items)
   - 9.3 [Shelf Locations](#93-shelf-locations)
   - 9.4 [Cooking Modes (A / B / C)](#94-cooking-modes-a--b--c)
   - 9.5 [Post-Cook Shelf Update](#95-post-cook-shelf-update)
10. [Shopping List](#10-shopping-list)
    - 10.1 [Adding Items](#101-adding-items)
    - 10.2 [Checking Off Items](#102-checking-off-items)
    - 10.3 [Exporting to HA Shopping List](#103-exporting-to-ha-shopping-list)
11. [Cooked and Saved Recipes](#11-cooked-and-saved-recipes)
    - 11.1 [Viewing Past Cooks](#111-viewing-past-cooks)
    - 11.2 [Saving a Recipe for Later](#112-saving-a-recipe-for-later)
    - 11.3 [Filtering the List](#113-filtering-the-list)
    - 11.4 [Restarting a Previous Cook](#114-restarting-a-previous-cook)
    - 11.5 [Editing Notes](#115-editing-notes)
    - 11.6 [Deleting a Cook](#116-deleting-a-cook)
12. [Language and Measurement Settings](#12-language-and-measurement-settings)
13. [Developer Services Reference](#13-developer-services-reference)
14. [Troubleshooting](#14-troubleshooting)
15. [Standalone Android App (Alpha)](#15-standalone-android-app-alpha)

---

## 1. What is Kitchen Cooking Engine?

Kitchen Cooking Engine (KCE) is a Home Assistant custom integration that turns your HA
dashboard into a full kitchen assistant. It combines:

- **Temperature-guided cooking** — connect your MEATER+ wireless probe and get live
  temperature readings, dynamic ETA, resting timers, and mobile notifications, all inside
  Home Assistant.
- **Step-by-step recipe guides** — follow Ninja Combi programmes or AI-generated recipes
  with ingredient-aware step instructions, elapsed timers, and in-cook serving scaling.
- **Ingredient shelf tracking** — know what you have, use AI to cook only from your shelf,
  and keep a shopping list that syncs to the HA native shopping list.
- **Multi-appliance support** — one dashboard tile can manage a MEATER probe, a Ninja Combi,
  a De'Longhi MultiFry, a standard oven, a stovetop, a microwave, or any custom appliance.
- **Cook history** — every session is saved with temperature data, ratings, and notes so you
  can restart, learn, and improve.

KCE runs entirely locally. No cloud account is needed except for optional AI recipe
generation, which uses whichever conversation agent you have configured in Home Assistant
(e.g. OpenAI, Ollama, Google Generative AI).

---

## 2. Installation

### Via the Marketplace (Home Assistant 2026.11 and newer, recommended)

[![Open your Home Assistant instance and open a repository in the Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=R00S&repository=meater-in-local-haos&category=integration)

If the badge does not open the repository because your Marketplace does not list it yet, use **Add from link** below, then select **Install**.

1. Go to **Settings → Marketplace**. The first time, accept the community-content notice.
2. Search for **Kitchen Cooking Engine** and select **Install** if it is listed.
3. If it is not listed, select **Add from link** in the upper-right corner, enter
   `https://github.com/R00S/meater-in-local-haos`, and select **Add**. This needs a GitHub
   connection; the Marketplace walks you through GitHub device sign-in the first time.
4. Open the **Kitchen Cooking Engine** repository and select **Install**.
5. When Home Assistant can load the integration immediately, its setup page opens. Otherwise
   restart Home Assistant — a repair under **Settings → System → Repairs** offers to do it —
   then go to **Settings → Devices & Services → Add Integration**.

Updates appear under **Settings → Updates**. Restart Home Assistant after installing one.

### Via HACS (Home Assistant 2026.10 and older)

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=R00S&repository=meater-in-local-haos&category=integration)

Home Assistant 2026.11 replaced HACS with the built-in Marketplace. On 2026.10 and older:

1. In HACS, go to **Integrations** → **⋮ menu** → **Custom repositories**.
2. Add `https://github.com/R00S/meater-in-local-haos` with category **Integration**.
3. Find **Kitchen Cooking Engine** in HACS and click **Download**.
4. Restart Home Assistant.

### Manual installation

1. Copy the `custom_components/kitchen_cooking_engine` folder into
   `<config>/custom_components/`.
2. Restart Home Assistant.

### First run

After the integration is installed (and Home Assistant restarted, if it asked for one), go to
**Settings → Devices & Services → Add Integration** and search for **Kitchen Cooking Engine**. Add at least one appliance (see [Section 3](#3-adding-appliances-first-time-setup)).

The panel is automatically registered in the HA sidebar as **Kitchen Cooking Engine**.
The JS resource is also auto-registered as a Lovelace module, so you can embed the panel
in any dashboard view with a single card:

```yaml
type: custom:kitchen-cooking-card
```

No manual resource configuration is required.

---

## 3. Adding Appliances (First-Time Setup)

Each "appliance" in KCE is a configuration entry. You can add the same appliance type
multiple times (e.g., two ovens). Go to **Settings → Devices & Services → Add Integration →
Kitchen Cooking Engine** to add an appliance.

### 3.1 Temperature Probe

Select **Temperature Probe** when you have any wireless meat thermometer whose sensor entities are already available in Home Assistant. The appliance type is **not limited to MEATER+** — it works with any HA integration that exposes a numeric temperature sensor.

#### Compatible probe integrations

| Probe / Brand | How it connects to HA | Tip entity (enter this) | Ambient entity | Battery entity |
|--------------|----------------------|------------------------|----------------|----------------|
| **MEATER / MEATER+** | [MEATER](https://www.home-assistant.io/integrations/meater/) integration (cloud) | `sensor.*_internal` | `sensor.*_ambient` | ❌ |
| **MEATER / MEATER+ (local BLE)** | [homeassistant-meater](https://github.com/Emkraan/homeassistant-meater) Marketplace/HACS (local BLE) | `sensor.*_tip_temp` | `sensor.*_ambient_temp` | ✅ `sensor.*_battery` |
| **INKBIRD IBT-2X / 4XS / 6XS** | [INKBIRD](https://www.home-assistant.io/integrations/inkbird/) integration (local BLE) | `sensor.*_probe_1` … `_probe_N` | ❌ | ⚠️ model-dependent |
| **Rubicson / ToGrill OEM rebrands** | [ToGrill](https://www.home-assistant.io/integrations/togrill/) integration (local BLE) | `sensor.*_temperature` | ❌ | ✅ `sensor.*_battery` |
| **Govee H5191 / 5181–5198** | [Govee BLE](https://www.home-assistant.io/integrations/govee_ble/) integration (local BLE) | `sensor.*_probe_N_temperature` | ❌ | ✅ |
| **ThermoWorks Smoke** | [ThermoWorks Smoke](https://www.home-assistant.io/integrations/thermoworks_smoke/) (WiFi, °F only) | `sensor.*_probe_1/2` | ❌ | ❌ |
| **ThermoPro TempSpike (TP960 / TP962 / TP970)** | [ThermoPro](https://www.home-assistant.io/integrations/thermopro/) integration (local BLE) | `sensor.*_temperature` — check HA device page after discovery | ❌ | ✅ |
| **Chef iQ CQ50 / CQ60** | [Chef iQ](https://www.home-assistant.io/integrations/chef_iq/) integration (local BLE, HA 2026.7+) | `sensor.*_food_temperature` | `sensor.*_ambient_temperature` | ✅ `sensor.*_battery` |
| **ThermoPro TP902 / TP904 / TP920** | [thermopro-tp90X-home-assistant](https://github.com/melounusaty/thermopro-tp90X-home-assistant) HACS (local BLE) | `sensor.*_probe_1` / `_probe_2` | ❌ | ✅ `sensor.*_battery` |
| **Inkbird INT-14-BW / INT-14S-BW / INT-12E-BW** | [Inkbird INT](https://github.com/zampix1/ha-inkbird-int14) HACS (local BLE) | `sensor.*` per probe channel | ✅ `sensor.*_ambient` | ✅ |
| **Combustion Inc** | [homeassistant-combustion (raww fork)](https://github.com/raww/homeassistant-combustion) HACS (local BLE) | `sensor.*_core_temperature` | `sensor.*_ambient_temperature` | ❌ binary |
| **iGrill / Weber Pulse** | [esphome-igrill](https://github.com/bendikwa/esphome-igrill) via ESP32 | `sensor.*_temp_probe_1` … `_4` | ❌ | ✅ `sensor.*_battery` |
| **Unbranded / generic BLE probes** | ESPHome `ble_client` via ESP32 | Custom sensor name | Custom sensor name | Optional |

> **ToGrill covers many no-name rebrands.** The ToGrill BLE protocol is used by a large number of cheap BBQ thermometers sold under different brand names. If your probe is not discovered by INKBIRD or Govee BLE, try the ToGrill integration.

> **ThermoWorks Smoke note.** This integration only exposes °F values. Set the KCE **Measurement System** to **US (°F)** before configuring this probe type.

#### MEATER / MEATER+ through an ESP32 presenter

A MEATER block takes one Bluetooth connection, so it cannot serve Home Assistant and the phone app
at the same time. The ESP32 presenter in this repository reads the block and serves the same probe
to the app, so one reading reaches both. The setup flow offers this path: select **Temperature
Probe**, then the MEATER option. The flow asks which MEATER product the app should see, and names
the file to flash: **MEATER+** (accepted for any probe), **MEATER** (a plain probe) or
**MEATER 2 / Pro** (a second-generation probe with its own ambient sensor). All three read the same
block and serve the same probe, so Home Assistant and the MEATER app work **at the same time**, with
no swapping and no choosing between them: the board holds the block's one connection, and the app
pairs with the board instead. The file names and the flash steps are in the README. After the board is online the flow finds its sensors by name and
shows them in a picker, because the entity ids depend on which device Home Assistant saw first (a
board that used to be a plain reader keeps `sensor.<old_name>_tip_temperature`). The app pairs with
the board once and then shows the same probe. The target temperature you set in the app does not
reach the board: only the cook start and the cook end arrive.

#### Configuration fields

Configuration fields:
| Field | Description |
|-------|-------------|
| **Name** | Display name shown on the welcome screen (e.g. "Backyard MEATER") |
| **Tip Temperature Entity** | Required. The `sensor.*` entity for the internal/tip temperature |
| **Ambient Temperature Entity** | Optional. Used for ETA calculation and the temperature graph |
| **Battery Level Entity** | Optional. `sensor.*` whose state is a numeric battery percentage |

The probe appliance creates a `sensor.kitchen_cooking_engine_*_cooking_session` entity in HA. KCE reads `current_temp`, `ambient_temp`, `target_temp_c`, `eta_minutes`, `battery_level`, and `progress` attributes from this entity during an active cook.

### 3.2 Ninja Combi SFP700EU

Select **Ninja Combi SFP700EU**. No extra configuration is needed. KCE includes a database
of 32 built-in Ninja Combi programmes as well as a recipe builder and AI integration.

### 3.3 De'Longhi MultiFry FH1394

Select **De'Longhi MultiFry FH1394** and enter a display name. The MultiFry uses air-fry
and steam modes; KCE adapts cooking time calculations accordingly.

### 3.4 Standard Oven

Select **Standard Oven**. Optional configuration:
| Field | Description |
|-------|-------------|
| **Has convection** | Enables convection-adjusted time estimates |
| **Has steam injection** | Enables steam-mode recipe compatibility |
| **Has broiler / grill** | Shows grill-mode recipes |

### 3.5 Stovetop

Select **Stovetop** and enter a display name. Supports pan-sear, pan-fry, sauté, braise,
poach, simmer, and boil methods.

### 3.6 Microwave Oven

Select **Microwave Oven**. Optional configuration:
| Field | Description |
|-------|-------------|
| **Has convection** | Enables convection microwave programmes |
| **Has grill** | Enables grill/crisp programmes |

### 3.7 Custom Appliance

Select **Custom Appliance** and enter:
| Field | Description |
|-------|-------------|
| **Name** | Anything you like (e.g. "Instant Pot", "Outdoor Kamado") |
| **Description** | Brief note about the appliance used to tune AI recipes |

Custom appliances support all cooking methods. The AI uses the description to tailor
programme steps and temperatures.

---

## 4. The Main Panel

### 4.1 Welcome Screen

The welcome screen is the home base. From here you can:

- **Select an appliance** — tap any configured appliance card to open its cooking path.
- **See ongoing cooks** — active recipe cooks show live badges. Tap a badge to return to that
  cook's step-by-step guide.
- **Open a cook started on another device** — if someone else started a cook on a different
  browser/tablet, it appears under "Started on another device" and can be adopted.
- **Access Cooked and Saved Recipes** — full cook history for all cook types: temperature-based MEATER
  cooks, Ninja Combi recipe cooks, and AI recipe cooks, plus recipes saved for later.

### 4.2 Settings Cards

At the bottom of the welcome screen are three persistent settings cards:

| Card | What it controls |
|------|-----------------|
| **🌐 Language** | Switch between English, Swedish, and Danish. Changes take effect immediately. |
| **🌍 Temperature Data Source** | International (USDA) or Swedish (Livsmedelsverket / Stekguiden.se). |
| **📏 Measurement System** | US (cups, °F), UK (ml, dl, g, °C), Swedish (krm, tsk, msk, dl, °C), or Danish (ml, tsk, spsk, dl, °C). |

---

## 5. MEATER Probe Cooking

Tap your **MEATER+ probe** appliance card to enter the MEATER+ cooking path.

### 5.1 Starting a Cook

Two entry points appear:

- **🍳 Start MEATER Cooking** — guided protein-selection flow.
- **📋 Recent MEATER Cooks** — restart or review past cooks.

Tap **Start MEATER Cooking** to begin.

### 5.2 Selecting Protein, Cut, and Doneness

The setup form has five steps:

**1️⃣ Select Category**
| Category | Examples |
|----------|---------|
| Beef | Steak, roast, brisket |
| Pork | Chop, tenderloin, shoulder |
| Poultry | Chicken, turkey, duck, quail, pheasant |
| Fish | Salmon, tuna, white fish (cod, haddock, perch, pike, pikeperch, arctic char, whitefish, flounder, plaice, pollock, turbot, sole, redfish, monkfish, gilt head bream, and more), oily fish (herring, Baltic herring, mackerel, eel), shellfish (langoustine, scallops, shrimp) |
| Lamb | Rack, leg, shoulder |
| Game | Venison, roe deer, wild boar, bison |
| Vegetables | Root veg, green veg, alliums |

There is also **🎯 Custom Temperature Cook** (see [Section 5.4](#54-custom-temperature-cook)).

**2️⃣ Select Cut Type** — broad category, e.g. "Steaks" or "Roasts".

**3️⃣ Select Cut** — specific cut, e.g. "Ribeye" (shown as buttons; ⭐ marks the recommended cut for this cut type). Target temperature ranges are pre-filled
from USDA or Livsmedelsverket data depending on your data source setting.

**4️⃣ Select Doneness**
| Doneness | Typical range (beef steak) |
|----------|---------------------------|
| Rare | 49–54 °C / 120–130 °F |
| Medium-Rare | 55–57 °C / 131–134 °F |
| Medium | 60–63 °C / 140–145 °F |
| Medium-Well | 65–68 °C / 149–155 °F |
| Well-Done | 71+ °C / 160+ °F |
| Pulled | 88–96 °C / 190–205 °F |

⚠️ Doneness values shown for beef steaks as an example. Each cut has its own calibrated
ranges from the selected data source. A cut only offers the doneness levels its research
file defines, and **57 of the 192 cuts define a single one** — mackerel is Well-Done only,
shanks and brisket are Pulled only — so the selector shows just that one button. Where a cut
offers several, the level its research file marks as preferred is preselected and carries
the ⭐. The ranges are not comparable across cuts: 63 °C is Well-Done for mackerel and
Medium for a beef steak.

**5️⃣ Cooking Method**
| Method | Description |
|--------|-------------|
| Oven Roast | Low-and-slow dry heat |
| Oven Bake | Standard bake (bread, casseroles) |
| Pan Sear | High-heat stovetop |
| Pan Fry | Medium stovetop |
| Grill | Outdoor/indoor grill |
| Charcoal Grill | Charcoal with smoke ⚠️ outdoor only |
| Smoker | Low-and-slow with wood smoke |
| Air Fryer | Circulating hot air |
| Sous Vide | Precision water bath |
| Slow Cooker | 8–12 h moist heat |
| Braise | Covered pot with liquid |
| Steam | Moist direct steam |
| Poach | Gentle submerged cooking (65–85 °C liquid) |
| Simmer | Submerged cooking just below a boil |
| Boil | Rolling boil, for stocks and cured cuts |
| Oven Broil | Top-element/grill-element heat |
| Sauté | Quick stovetop tossing in a little fat |
| Pressure Cooker | Sealed high-pressure steam (electric or stovetop) |
| Whole Roast | Roast the bird or joint whole on the bone |

The methods offered for a given cut are limited to those listed in that cut's research file,
so most cuts show only a handful of the rows above.

After selecting all five, a **Review and Start** summary appears. Confirm to begin monitoring.

### 5.2.1 Ordering the cuts by a cuisine

Above the cut buttons there is an optional **Order the cuts by a cuisine** selector. Pick
*Svensk* and the cuts are re-ordered by what that kitchen actually cooks — the cuisine's
signature proteins first — with the cuisine's own description underneath. With no cuisine
selected the catalogue order is untouched, and nothing about the steps changes.

The catalogue holds 107 kitchens. The Latvian one is new in 0.11.0.2 — **Lettiskt** in Swedish
and **Lettisk** in Danish, with 105 ingredient rows. Every row has a Swedish name, so the badges
read in Swedish too.

### 5.3 Temperature Data Sources

The MEATER+ path always uses the international temperature dataset (USDA / culinary research).
Temperature data for each cut and doneness level is sourced from the cut's research file
(`<!-- KCE:CUT … -->` tag) — the same files used for the cut profiles and recipe links in § 5.9.

> The Swedish temperature tree (Livsmedelsverket / Stekguiden.se) that was available in
> earlier versions has been retired. Swedish **language** support (UI labels, cut names,
> doneness names, cut-profile text) remains fully functional and is controlled by the
> **Language** setting on the welcome screen.

### 5.4 Custom Temperature Cook

Tap **🎯 Custom Temperature Cook** on the category screen to skip protein selection and
enter a target directly:

| Field | Description |
|-------|-------------|
| **Session Name** | Friendly name (e.g. "Duck confit") |
| **Target Temperature** | 30–100 °C |

This creates a lightweight probe session without cut/doneness data. Useful for vegetables,
fish preparations, or any food not in the database.

### 5.5 Monitoring an Active Cook

Once a cook is started:

```
┌─────────────────────────────────────────────────┐
│  🔥 Cooking                       [🏠] [⏹]      │
│                                                  │
│  Ribeye  •  medium-rare                          │
│                                                  │
│   Tip Temp        Target           Ambient       │
│   54 °C           57 °C            185 °C        │
│                                                  │
│  ████████████░░░░░░░░  68%                       │
│  ETA: ~8 min                                     │
│                                                  │
│  🔋 85%                                          │
└─────────────────────────────────────────────────┘
```

- **Tip Temp** — internal meat temperature at the probe tip.
- **Target** — your selected doneness temperature.
- **Ambient** — oven/grill environment temperature.
- **Progress bar** — relative progress toward target.
- **ETA** — dynamically recalculated based on the temperature curve.
- **🏠** — minimise to welcome screen (cook keeps running in the background).
- **⏹** — stop the cook without completing or saving.

**Surviving a Home Assistant restart**

An active probe cook is restored when Home Assistant restarts: the session, start time,
target, notes, temperature history and a running rest timer all come back. Home Assistant
saves this data at shutdown and every 15 minutes, so a graceful restart resumes exactly,
while a hard crash can lose up to 15 minutes of session timing.

**Adjust Temperature on the Fly**

Tap **Adjust Temperature** below the temperature display to change the target mid-cook.
Enter a temperature between 30 °C and 100 °C and tap **Set Target**.

**Notes**

Tap **Add Notes** / **Edit Notes** to record observations, seasoning tweaks, or timings.
Notes are saved with the cook history.

### 5.6 Resting and Completing a Cook

When the probe tip reaches the target temperature the status changes to **Goal Reached 🎉**.

- Tap **⏱️ Start Rest** to enter the resting phase. The timer counts down the recommended
  rest time for the cut. Carryover cooking continues during rest.
- Once rest is complete (or at any time), tap **✅ Complete** to save the session to history
  and return to the welcome screen.

### 5.7 Recent MEATER Cooks

Tap **Recent MEATER Cooks** on the MEATER path to browse past sessions. Each card shows:

- Protein, cut, doneness
- Target, peak, after-rest, and final temperatures
- Cook duration and cooking method
- Your ease and result ratings (if recorded)
- Notes

Tap **🔄 Restart This Cook** to pre-fill the setup form with the same settings and start a
new session. Tap **✏️ Edit Notes** to add or change notes. Tap **🗑️ Delete** to remove the
record.

### 5.8 MEATER+ — Safety Indicators

The MEATER+ path adds **colour-coded food-safety indicators** to every doneness option so you
can see at a glance whether a temperature meets official guidelines.

> **Safe to use.** It calls the same `start_cook` and `start_simple_probe_cook` services as
> all other cook paths. The active cook display is identical.

#### How it works

The cook flow follows these steps:

1. **Select category** — Beef / Pork / Poultry / Fish / Game / Vegetables / Custom
2. **Select meat & cut type** — e.g. Beef → Steaks
3. **Select cut** — e.g. Ribeye Steak
4. **Select doneness** — each option shows a safety-level dot:

| Dot colour | Meaning |
|------------|---------|
| 🟢 Green (safe) | Meets USDA minimum safe temperatures |
| 🟠 Orange (caution) | Below the official minimum but widely practised for this cut with proper sourcing |
| 🔴 Red (unsafe) | Not recommended; displayed for informational purposes only |

A legend line — **🟢 safe · 🟠 caution (widely practised) · 🔴 below guidelines** — is shown
directly below the Doneness Level heading so you can read it without hovering over any dot.

5. **Fine-tune temperature** (optional). When your selected doneness temperature is below the
USDA safe minimum for that cut, a highlighted note appears automatically:

> ⚠️ **Culinary preferred:** 54 °C / 130 °F  
> 🛡️ **USDA safe minimum for this cut:** 63 °C / 145 °F  
> Consuming undercooked meat carries food safety risk.

All temperatures in the note follow your **Measurement System** setting — the values above
are examples for SE/UK (°C); US users see °F. The underlying target is always stored in °C.

This note only appears when there is a genuine discrepancy between the culinary pull temp and
the cut's official safe minimum — it is absent for vegetables and for any doneness that already
meets the safe minimum.

6. **Choose cooking method** — only the methods supported by the selected cut are shown
(derived from the cut's research file).
7. **Start** — same `start_cook` service call.

#### Custom Temperature mode

Select **🎯 Custom** in Step 1 to enter any temperature between 30 °C and 100 °C with an
optional session name — see [Section 5.4](#54-custom-temperature-cook).

---

### 5.9 MEATER+ — Cut Profile & Recipe Links

When you select a cut in the **MEATER+** path, a **📖 Cut Profile** card
appears immediately below the cut selector — before you choose a doneness level.

#### What it shows

**Cut Profile text** — a brief description of the cut: where on the animal it comes from,
its connective-tissue and fat content, why the selected cooking method suits it, and what
internal temperature behaviour to expect.

**Culinary groups** — the card shows the A–D culinary groups covered by the cut and its
method leaves, read from the `culinary_groups` frontmatter field in the cut and leaf files.
A method's own groups also appear when you open that method's research card.

**🌍 Common in these cuisines** — up to six cuisine chips under the profile text. A cuisine
appears when its own protein research names this cut, or lists the cut's protein group
(beef, pork, poultry, fish, lamb, game) as a signature or bulk ingredient. A row whose
research note names the cut ranks first, then the cut-specific match, then the protein
group; grade and rating break the remaining ties. Nothing is hand-mapped: the join runs on
the cuisine data the generator already emits, so a cuisine appears only because its file
says so, and cuisines without a match are simply not shown.

**📄 Cut Overview** — a toggle button that opens the cut's overview research file. After
opening, the file's **description paragraph** is shown, followed by a list of **individual
recipe titles** as clickable buttons. Tapping a recipe title opens just that recipe in a
readable card with ingredients, method steps, and pull-temperature guidance. A **← Back to
recipes** button returns to the list, and **✕ Close** closes the viewer.

**📚 Method Research** — a row of pill-shaped buttons, one per cooking method that has an
associated research file. Tapping a method pill opens that file the same way: description
paragraph first, then individual recipe title buttons, then a single-recipe view on tap.

A complete research file holds 4–6 source recipes drawn from globally diverse published
cookbooks and food websites, with non-Western sources actively prioritised. Files that have
not yet reached that gate say so in their closing line (`⚠️ PARTIAL RESEARCH`) and present
fewer recipes; their temperature analysis is provisional. Traditions
represented include Thai, Vietnamese, Indian, West African, Nigerian/Caribbean, Egyptian,
Turkish, Greek, Japanese, Chinese, Persian, Middle Eastern, Korean, and Australian
alongside European traditions. Each file lists:
- The cut-method description (from `## Cut profile`)
- Ingredients with quantities
- Step-by-step method
- MEATER probe placement instructions
- Pull temperature guidance

Most published recipes do not state an internal temperature — fish, poultry and vegetable
sources in particular — so a file says so plainly when none of its sources do, and the
temperature you cook to comes from the cut's doneness setting instead. Treat a file's
recipe list as evidence of what the dish looks like, not as a second temperature source.

The white-fish cuts — monkfish, flounder, pike, redfish, gilt head bream and pollock — were
researched this way in 0.11.0.1. Each cooking method now has its own file, and a method with no
credible recipe says so plainly instead of showing a thin list.

Fifteen more cuts were researched the same way in 0.11.0.3 to 0.11.0.5 — pheasant leg, roe deer
haunch, eel, pork tenderloin, ground lamb, goat chop, quail, hake, sea bass, herring, pikeperch,
flank steak, arctic char, swordfish and pork loin steak. Every recipe that was added names the page
it came from, and each of those cut files now carries its own research notes, so the next round of
work starts where the evidence is thinnest. A page that could not be read is written down as a
lead, never counted as a recipe.

Twenty more cuts followed in 0.11.0.6 to 0.11.0.9, and five more in 0.11.0.10 — beef burger, cod
fillet, goat shank, pork cheek and rack of lamb. Those five each gained the cooking method their cut
file already named but the tree did not hold: charcoal grill, oven roast, slow cooker, slow cooker and
grill. The same version also added the three method files for pork loin roast and lamb shoulder that
had been named in their cut files without a file behind them.

In 0.11.0.12 five more cuts were opened, and this time each one owed two or three method files rather
than one: perch (grill, oven bake and smoker), whitefish (pan fry, grill and smoker), trout (grill and
oven roast), rump roast (braise and slow cooker) and lamb brisket (oven roast and slow cooker). Nine of
the ten files were written from four fetched sources each, so every declared method now has research
behind it except the lamb brisket slow cooker file, which stands at three sources and says so at the
top of the page. Several of the new pages publish a real internal temperature, and where a page states
none the file says that instead of printing a number.

In 0.11.0.13 three of the flat white fish were finished the same way — burbot, plaice and sole — and each
gained the method files its cut page already listed. Burbot now has oven bake, braise and a smoker page that
says plainly that no smoked-burbot recipe could be found in Finnish, Swedish, German or Russian, rather than
borrowing a trout recipe. Plaice has pan fry, grill and smoker, and the grill page is the first in that cut to
quote a temperature from a page: 55 °C at the end of the grill and 60 °C after a ten-minute rest. Sole has
pan sear, oven bake and grill, and its grill page is the first sole record in the tree that names 63 °C, which
is the figure the cut page recommends. A file that is still short of four sources says so in a box at the top
of the page, and 123 cut files still carry no research rating.

In 0.11.0.14 the five chicken cuts were worked through in the same way, and the chicken chapter now has a
file for every cooking method its cut pages list. Chicken thigh gained braise and pan fry, whole chicken an
air-fryer page and a grill page, chicken leg an air-fryer and a grill page, bone-in breast an air-fryer and a
grill page, and chicken breast an oven-roast page and a sous-vide page. Two of the new pages are useful for a
practical reason: the bone-in breast grill page shows a breast pulled at 160 °F and carried to 165 °F by the
rest, and the sous-vide page shows a range of 63–66 °C, which is well below the 74 °C the cut page recommends.
Both disagreements are written down rather than smoothed over, and 118 cut files still carry no research
rating.

0.11.0.15 continued down the queue with five cuts from three different categories: turkey thigh, pork jowl,
roasted tomatoes, mahi mahi and turbot. Each gained the two research pages its cut page already listed. Two of
the new pages are worth knowing about if you cook these cuts. The pork jowl pages finally bring the Thai and
Korean traditions into a cut that had only Western records. The turbot grill page carries a 55 °C pull from a
live-fire kitchen, and the turbot sous-vide page cooks at the same 55 °C, which is eight degrees below the 63 °C
the cut page recommends. That disagreement is written down, not hidden. 113 cut files still carry no research
rating.

0.11.0.16 took five more cuts: langoustine, chuck roast, brisket, top round roast and rump. Two results from this
pass are worth a note. Chuck roast now has its two finishes written down side by side: the oven pot roast pulls at
145 °F for slices and the slow cooker reaches 195–205 °F for shreds, and both are correct for a different plate.
Top round roast shows the same thing more sharply, from 129 °F pink roast beef to 205 °F fork-tender braised beef,
with the difference being hours in liquid rather than heat. 108 cut files still carry no research rating.

0.11.0.17 added seven pages for five more cuts: round roast, wild boar shoulder, sirloin tip roast, salmon steak and
haddock. The useful result is what the pages do not say. Four slow-cooker round roast records and five wild boar
shoulder records test with a fork and never with a thermometer, so the app's own pull temperatures for those cuts
have no source. The new salmon grill page shows the opposite problem: five real pages, and a pull that ranges from
110 °F to 145 °F with nothing to decide between them. 103 cut files still carry no research rating.

0.11.0.18 added two pages and gave nine older pages the labels and temperature discussions they were missing, for
beef shank, ground beef, meatloaf, beef liver and beef tongue. The two new pages are the interesting ones. Beef
shank now has a pressure-cooker page: five real pages, five times from 30 to 45 minutes, and not one of them uses a
thermometer — every one lifts the lid and tests with a fork. Ground beef now has a grill page, where four traditions
agree within three degrees, 160 °F to 165 °F, and all of them say the number is a floor rather than a target. The
liver file also now says out loud what was already true: its recipes quote 60–66 °C while its own table states that
no source prints a figure. 98 cut files still carry no research rating.

0.11.0.19 went back to three of those cuts — meatloaf, beef liver and beef tongue — because they had been given a
reading without any new research. They now have six new pages and thirty fetched records between them.
Meatloaf gained a smoker page and a slow-cooker page, and both are American from first record to last: the smoker
splits 160 °F against 165 °F, and the slow cooker lets a test kitchen pull at 155 °F while a home blog waits for
170 °F. Beef liver gained a grill page, which is the first page in that cut where a source prints a probe figure
at all — 58–62 °C in Germany and the Netherlands, 71 °C in the United States, for the same slice. It also gained
an air-fryer page, where the same 11 °C split appears. Beef tongue gained a pressure-cooker page, where five cooks
give 20 to 90 minutes for tongues of the same weight and four of the five never use a thermometer, and a grill
page that turned out to hold two different dishes: raw Japanese slices grilled for two minutes, and a simmered
Mexican tongue finished at 160 °F or 203 °F. All three cuts name the one method the survey found and did not
write, so their method-research flag stays 0 on purpose. 98 cut files still carry no research rating.

0.11.0.20 wrote those three owed pages, so meatloaf, beef liver and beef tongue now have every method their survey
found and their method-research flag is 1. Air-fryer meatloaf has six pages: the basket runs 350–375 °F, the six
pages pull at 160–165 °F or in two stages to it, and only one of them states minutes per loaf weight — 25–27 for a
1 lb loaf against 40–47 for 2 lb. Boiled liver has five pages from Polish, Russian, Swedish and Greek kitchens, and
they put the liver in water for 8 to 40 minutes, always under a hard boil; the useful finding is that not one of them
prints a core temperature for the liver itself, only 68–70 °C for the sausage it becomes and 80 °C for a baked
pastej. Smoked tongue has five pages and the widest spread in the whole beef tree: 150 °F for a tongue simmered
three hours and smoked for slicing, 190–205 °F for taco tongue, and 97–98 °C for a German page that wraps and
holds it. Two of the three new pages are single-group, which is written down instead of hidden. 98 cut files still
carry no research rating.

0.11.0.21 gave five more beef cuts a rating and nine fetched pages. Tenderloin roast now has seven pages from four
traditions: the two new ones are Swedish, and both cook the fillet in a low oven to an internal temperature rather
than by the clock — ICA names 55–57 °C for medium-rare and 40 minutes for a 1.5 kg fillet, Arla 56–58 °C and a
15-minute rest, and ICA's own test kitchen explains in the recipe comments that a low oven is what keeps the meat
from climbing after it comes out. Sirloin roast closed both gaps it had carried: a Japanese page roasts a 1.4 kg
loin block and tests it with a skewer instead of a thermometer, asking only that the centre be warmer than your
skin, and a Swedish page gives the four-step scale. Prime rib gained its first Turkish page, a whole ribeye at
200 °C for 45 minutes, and that page prints no core temperature at all, which the file says instead of filling in.
Roasting joint's Group A gap was looked at again and left open with the reason written down: Japanese and Turkish
kitchens do roast large beef pieces, but each under its own cut name, and "roasting joint" is a British and
Australian shopping word. Filet mignon's pan-fry page gained two Swedish records, one of them the meat industry's
own guidance, which prints both a thermometer scale and a juice-reading scale for the same steak. 93 cut files
still carry no research rating.

0.11.0.22 wrote the grill leaf for beef tenderloin roast and gave five more beef cuts a rating. A whole fillet on a
barbecue is cooked in two heats, and the five pages show both orders: direct heat first and then the cooler side of
the grate, or a low indirect roast followed by a last hard sear. ICA cuts the fillet into 3 cm slices before it goes
on the grill and takes them to 58 °C, which leaves nothing to carry over; Hank's True BBQ cooks a 3 kg fillet whole
at 110–130 °C, pulls it at 56 °C and says the rest adds 2–3 °C; Tasman Butchers pulls at 56–58 °C and takes it to
62–65 °C while it rests. The leaf records that Weber's 40–44 °C is a pull for a sear and not a serving temperature,
because reading it as one would put it 15 °C below every other page. Of the five older cuts, hanger steak had two
method texts that were copies of another file and now describes what charcoal and a butter pan do to it; New York
strip gained its first Korean page, which prints a whole pull table in Celsius; picanha and skirt steak gained their
first Swedish pages, both under the Swedish cut names *rostlock med kappa* and *mellangärde*; and sirloin steak
gained ICA's 125 °C oven scale. The four hanger leaves and all the leaves of the other four cuts still carry no
conclusions section, so they are counted as unfinished and their readings are high because of it. 88 cut files
still carry no research rating.
0.11.0.23 gave those 26 method pages the two sections they were missing, so the count of unfinished pages in those
five cuts is now zero. Each page now has a temperature consensus table built from its own records — pull figure, served
figure and the doneness name the page uses — and a paragraph on what its cooking method does to that cut. The tables are
worth reading for the disagreements they expose: hanger steak's Korean pan-sear record cooks to 57–60 °C while the French
records pull at 50–52 °C, and skirt steak's pan-fry page spans 55–65 °C because one record is a wok dish and another is a
comal. The five cuts were then re-rated: hanger steak 1535, New York strip 415, picanha 1535, sirloin steak 319 and skirt
steak 1471. Five more cuts got a rating. T-bone, salmon fillet and lobster tail had their pages closed the same way; Baltic
herring was rated as it stood, since all six of its pages were already finished; whole salmon was measured only, and its
2878 is a statement that its work is still ahead of it, not that the fish is bad. 83 cut files still carried no research rating.

0.11.0.24 gave five more cuts a rating. Scallops gained a grill page built on four fetched Swedish and Nordic pages — a
skewer brushed with oil and turned after a minute, the same muscle returned to its shell under parmesan and chilli, and a
kamado skewer shared with prawns — and its pan-sear page gained two fetched Swedish recipes that fry 30 seconds a side.
None of the grill pages prints an internal temperature, so that page's consensus is a time-and-heat one and says so.
Shrimp's pan-fry page gained a Swedish chilli-garlic-oil recipe and a Thai-spiced wok recipe; five traditions there agree
on 60–62 °C, the tightest agreement of the batch. Tuna steak is the opposite case: eight records span 31–60 °C, from ICA's
raw-core serving figure to Grillfürst's 60 °C for well done, and the pages now keep both clusters and name them instead
of averaging them. Halibut fillet's grill page gained four measured American records at 135–140 °F, which closes the
temperature gap that page had carried since October; no Nordic halibut source has been found yet. Bison burger's pan-fry
page gained four fetched records at 130–140 °F, and its grill page's profile now describes the grate rather than repeating
the cut. The readings are scallops 2310, shrimp 2630, tuna steak 2102, halibut fillet 1294 and bison burger 2271.
78 cut files still carry no research rating.

0.11.0.25 gave five more cuts a rating, all of them game cuts, from eleven fetched pages. Bison roast's oven-roast
page gained four Canadian recipes: a 475 °F sear then a covered 275 °F roast pulled at 140–145 °F, a Saskatchewan
association page that prints its whole temperature table, a Canadian Bison Association roast cooked in a 150 °C
convection oven to a 60 °C core, and a sage-rubbed inside round taken to 140 °F for "rare" and 165 °F for "medium".
That last figure is the one number in the page no other source allows, and it is recorded rather than used. Bison
steak's pan-sear page gained three American records, and with five verifiable rows it can now say why its sources
disagree: the low pulls of 46–49 °C plus the stated 5 °F carryover land exactly on the 135–145 °F band the higher
sources print. Buffalo burger's pan-fry page gained Eric Ripert's water-buffalo burger from the Northern Territory —
thin patties, two hot pans, no thermometer — the first water buffalo in that cut. Buffalo roast's oven-roast page
gained a Canadian brined roast that pulls at 45–50 °C, the lowest figure in that cut, and a British topside that
publishes no temperature at all; together they clear the tradition row that failed in October. Buffalo steak gained
one Canadian gas-barbecue record, and both of its pages are still unfinished, so its high number is honest room left
rather than a finished cut. The readings are bison roast 2751, bison steak 1471, buffalo burger 1695, buffalo roast
2111 and buffalo steak 2767.
73 cut files still carry no research rating.

0.11.0.26 gave five more game cuts a rating, from seventeen fetched pages, and wrote four new method pages. Goat shoulder
now has seven oven-roast records, among them a Caribbean shoulder roasted 200 → 140 → 220 °C under foil, a Lebanese-spiced
roast at 325 °F, and the only fetched page on that cut that publishes an oven figure — 180 °F, which is 11 °C below the
temperature the same cut asks for when it is pulled. Its braise page was rewritten to describe braising rather than repeat
the cut, and two methods were added: sous vide, at 83 °C for sixteen hours, and grill, where an indirect shoulder comes off
at 155 °F. Kangaroo steak can now show its Australian numbers instead of one citation: pull at 52 °C with 55 °C as the
ceiling, or 65 °C if you follow the barbecue company that calls that medium. A sous vide page for kangaroo holds the steak
at 48 to 55 °C, the lowest figures in that cut. Minced moose keeps its four finished pages and its rating, because the
search for a moose-mince recipe outside the Nordic and North American kitchens it already covers found nothing citable.
Moose roast gained the slow-cooker page it owed — four Canadian and US records, one of which names 195–205 °F as the
collagen range — and its smoker placeholder became a real page with one record: 275 °F pit, 135 °F pull. Ostrich steak was
the weakest of the five: four fetched pages replaced citations that could not be checked, the German oven-finished steak
moved to its own page, and a sous vide page was added at 55 °C. The readings are goat shoulder 1487, kangaroo steak 2167,
minced moose 1695, moose roast 1879 and ostrich steak 2095. Five of the new pages carried one source each.

0.11.0.27 filled four of those five pages. The goat grill page now has four records — a Big Green Egg pomegranate raan
cooked indirect at 130–150 °C, a UK barbecue-magazine shoulder wrapped at 75 °C, and a German 130 °C shoulder — and only
one of the four publishes an internal figure, 155 °F. The goat sous vide page has four, and they split into two bands:
57 °C and 61 °C for a shoulder you slice, 82 °C and 83 °C for one that shreds. The kangaroo sous vide page went from three
records to six and now spans 48–63 °C, with TAFE NSW at 54 °C and a restaurant at 60 °C; the UK cook who tried 63 °C called
that overdone. The moose smoker page has five records and no longer needs its short-leaf notice: four North American roasts
at 200–275 °F, pulling between 125 °F and 150 °F, and one Swedish roast smoked at 90–110 °C, pulled at 58 °C and rested
without foil. The ostrich sous vide page has four, from 52 °C to 59 °C. The four cuts were re-rated: goat shoulder 1023,
kangaroo steak 1983, moose roast 1567, ostrich steak 1847. One fetched record was rejected on the way: a US butcher sets
kangaroo sous vide to 105 °F, below body temperature, and the page records it rather than counting it.
0.11.0.28 rated five more game cuts and closed four short recipe pages. Rabbit legs now has four braising records, and the first
one from a Chinese kitchen: a wok stew with oyster sauce and ginger that finishes in the oven. Its braise page also explains what
a covered pot does to a lean leg, which it had not done before. The oven-roast page has four records too, and they do not agree:
the British, German and Danish pages pull the leg at 74 °C, while a Swedish page roasts a whole rabbit at 250 °C and takes it out
at 57 °C. Rabbit saddle was rated as it stands; all eight of its records come from Western kitchens. Reindeer roast gained a
Finnish page that pulls small 250 g rump roasts at 54 °C and a Gwich'in community recipe from Old Crow in the Yukon that covers a
2.3 kg caribou roast and cooks it at 250 °F for three to four hours with strips of rump fat on top. A third page was checked and
left out, because nothing on it showed who wrote it. Reindeer steak now has four grilling records and four pan-frying records.
Venison loin's oven page was two records short; it now has four, among them a Swedish oven at 110 °C and a Swiss oven at 80 °C
with a table that calls anything over 62 °C grey and dry. The five cuts were re-rated: rabbit legs 2367, rabbit saddle 2431,
reindeer roast 2711, reindeer steak 2399, venison loin 2367.
0.11.0.29 rated five more cuts and wrote three new recipe pages. Venison roast now has a braising page and a smoking page.
The braising page holds four records from German and Swedish kitchens, and they disagree about what the dish is: one says the
centre is pink at 58–62 °C, another says a braised haunch is cooked through at 70 °C for two minutes. The smoking page holds four
American records whose pull temperatures run from 120 °F to 190 °F, because two of them want slices and two want pulled meat.
Venison steak gained a charcoal page with four North American records at 120–130 °F, and its pan-searing page gained a Japanese
record that holds the centre at 75 °C for one minute — the first Asian record for that cut, and 18 °C above every European figure
in the same page. Wild boar chop gained two grilling and two pan-frying records, including a Polish breaded cutlet, and its
grilling page now explains why an American page pulls at 63 °C while the European pages pull at 70 °C: farmed meat against
wild-shot meat. Lamb chops gained a 500 °F grilling record and two pan-frying records, one of them Swedish. Lamb cutlet was rated
as it stands. The five cuts were re-rated: venison roast 1951, venison steak 1759, wild boar chop 2239, lamb chops 2175,
lamb cutlet 2143.
58 cut files still carry no research rating.
0.11.0.30 rated five more lamb cuts and wrote six new recipe pages. Lamb burger gained a pan-frying page with five records
from all four group regions — an Anglo-Indian spiced burger, two North American pages, a Turkish pan and a Swedish ICA pan —
and its grilling page gained a Swedish charcoal record and an Indian grill-pan record. Two of the ten records publish 160 °F;
the others give a time only. Kofta gained an oven page with four records, two Indian seekh kebabs and two Turkish tray bakes,
where Nik Sharma prints 160 °F / 70 °C; its grilling page gained a Russian lyulya kebab and a Greek bifteki patty, and a
pan-frying stub was opened on one Turkish shallow-fried köfte. Mutton leg's oven page was rewritten to describe what the oven
does to the joint instead of repeating the cut, gained two Middle Eastern and Turkish records including Amira's Pantry's
135–170 °F doneness table, and has a pressure-cooker stub. Mutton shoulder's braising page was rewritten to the pot, and a
pressure-cooker stub was opened on two Indian mutton-curry leads. Lamb loin roast gained a fourth record, D'Artagnan's
French persillade at 425 °F pulled at 135 °F. The five cuts were re-rated: lamb burger 2143, kofta 2231, mutton leg 2551,
mutton shoulder 1815, lamb loin roast 2655.
0.11.0.31 rated five more lamb cuts and wrote three new recipe pages. Lamb loin chops gained a grilling page with four records from American, Greek, Turkish and Danish kitchens whose pulls run from 49 to 57 °C, and a fourth pan-searing record from a Turkish kitchen; both of its profiles now describe the method rather than the cut. Lamb neck's slow-cooker page was rebuilt from four real slow-cooker neck recipes after the older page turned out to be other dishes rewritten for the pot; its braising page gained a Chettinad curry, and its braising and oven pages now describe their own methods. Lamb rib gained a grilling page with four records across all four group regions, none of which publishes a core temperature, and its oven page was rewritten on four unique records after a duplicate was removed. Lamb shank gained a pressure-cooker page with four records, and the pressure cooker is now a registered method for that cut; its braising page gained an Anglo-Indian nalli gosht. Leg of lamb registered the smoker with a short page holding one Greek-style record pulled at 140 °F, gained a fourth Greek grilling record and an Indian mutton raan in its oven page, and lost a duplicated oven record. The five cuts were re-rated: lamb loin chops 2207, lamb neck 1791, lamb rib 2143, lamb shank 1311, leg of lamb 2231.
0.11.0.32 added the missing Asian records to a lamb chop cut and a lamb neck cut and raised both readings. Lamb loin chops gained a Korean-American grilled record from a Korean BBQ book, with sixteen loin chops on a direct medium grill at 350–375 °F, and an Indian tandoori pan-seared record that names best end or loin chops and gives 57–60 °C / 135–140 °F for medium; both of its recipe pages now cover all four group regions. Lamb neck gained an Indian oven record: neck fillets seared and finished on a hot tray at 180 °C for 8–10 minutes and served pink, which shows that the boneless fillet is cooked like a steak while the bone-in neck braises to fall apart. No Asian slow-cooker recipe using lamb neck itself was found; the slow-cooker page now names the six pages checked and why each was left out. Lamb loin chops is re-rated at 2079 and lamb neck at 1727.
48 cut files still carry no research rating.
0.11.0.33 rated five more pork cuts. Pork chop gained a full smoker page on four fetched US records, all at a low indirect pit, pulling around 140–145 °F; pork shoulder steak gained a fourth sous-vide record at 54 °C for 4 h while its oven-broil page remains a short two-record page. Secreto gained a fourth record in each of four pages: a Spanish braise, a Spanish charcoal grill at 62–65 °C, a Spanish oven roast at 63–65 °C, and a Danish sous vide at 60 °C. Ground pork gained a fourth pan-fry record and two new pages, grill and steam, on four records each; grill and steam are now registered methods, though the method survey is still partial. Pork sausage gained two more grill records, a fourth pan-fry record and a new oven-roast page on four records; oven roast is now registered, with the method survey still partial. The five cuts were re-rated: pork chop 863, pork shoulder steak 471, secreto 767, ground pork 1503, pork sausage 1823.
43 cut files still carry no research rating.
0.11.0.34 rated five more pork cuts. Cured ham gained a fourth smoker record from Canada and a new slow-cooker page on four US recipes, with slow cooker registered. Fresh ham's oven-roast page was rewritten on four fetched recipes and a new smoker page was added on four US recipes, with smoker registered. Cheek's braising page was rewritten on four fetched recipes and a new slow-cooker page was added; neither page's sources publish a core temperature, so both rely on time and tenderness. Liver was improved on both duplicate cut files: liver_pork gained four fetched pages (pan fry, pan sear, braise and oven bake), while pork_liver's two existing pan pages gained one fetched record each and two new pages (braise and oven bake). The five cuts were re-rated: cured ham 1919, fresh ham 2271, cheek 2271, liver 1407, pork liver 1343.
0.11.0.35 rated five more poultry cuts. Duck leg confit's oven-confit leaf was rebuilt on five fetched records and its derived pull temperatures were removed. Whole goose gained Chinese-American and Russian records and lost a duplicated paragraph. Goose breast lost two fabricated records per leaf and gained three real oven and two real pan-sear records, but both leaves remain short. Goose leg's two leaves were rebuilt on real goose-leg recipes, and goose thigh's eight existing records were rated with corrected group labels. The five cuts were re-rated: duck leg confit 2662, whole goose 2598, goose breast 2566, goose leg 2382, goose thigh 2230.
0.11.0.36 rated three more poultry cuts, ham and pork tongue. Turkey leg's smoker page was rebuilt on three fetched records and remains one short. Turkey burger gained an Indian masala air-fryer record and a method-specific grill profile. Ground chicken gained a Chinese braise and a US pan-fried patty. Ham was rated on its three full leaves. Pork tongue gained a Mexican slow-cooker record and a method-specific braise profile. The five cuts were re-rated: turkey leg 2286, turkey burger 1926, ground chicken 2198, ham 1855, pork tongue 2559.
0.11.0.37 rated pork shoulder, baby back ribs, spare ribs, pork belly and corn on the cob. Pork shoulder and baby back ribs gained extra sources; spare ribs gained the missing grill leaf and a rebuilt smoker leaf; pork belly gained sources for four short leaves; corn gained six real air-fryer records and a fetched oven record. Readings: pork shoulder 1695, baby back ribs 1375, spare ribs 1951, pork belly −353, corn on the cob 1178.
0.11.0.38 rated acorn squash, butternut squash, spaghetti squash, zucchini and eggplant. Five copied method profiles were rewritten. Eggplant's air-fryer leaf was rebuilt on six fetched recipes. Readings: acorn squash 2258, butternut squash 1986, spaghetti squash 2322, zucchini 1682, eggplant 970.
0.11.0.39 rated baked potato, roasted potatoes, roasted sweet potato, roasted beets and roasted parsnips. Four adapted air-fryer leaves were rebuilt on fetched UK, US and Canadian recipes, and the oven-roast potato leaf replaced one adapted record. Readings: baked potato 2146, roasted potatoes 2146, roasted sweet potato 1898, roasted beets 2658, roasted parsnips 2226.
0.11.0.40 rated asparagus, broccoli, Brussels sprouts, green beans and spinach. The broccoli and Brussels-sprouts air-fryer leaves were rebuilt on six fetched recipes each, and two adapted records were replaced. Readings: asparagus 1714, broccoli 1626, Brussels sprouts 1594, green beans 1602, spinach 2258.
0.11.0.41 rated caramelized onions, roasted onion, roasted garlic, leeks and portobello mushrooms. The portobello air-fryer leaf was rebuilt on six fetched US recipes, two fetched sautéed-onion recipes replaced one adapted record, and four copied English profiles were rewritten. Readings: caramelized onions 2162, roasted onion 1834, roasted garlic 2562, leeks 1842, portobello mushrooms 1538.
0.11.0.42 rated bell peppers, cabbage and cauliflower. The bell-pepper and cauliflower air-fryer leaves were rebuilt on six fetched recipes each, two fetched sautéed-pepper recipes replaced one adapted record, and three copied English profiles were rewritten. Readings: bell peppers 1450, cabbage 1698, cauliflower 1290.
0.11.0.43 improved the six cuts with the highest improvement potential under the new system and registered the cooking methods the research discovered. Lamb neck filet 1975: braise, pan sear and slow cooker were brought to four sources each and oven roast was added. Reindeer loin 2063: oven roast and pan sear were brought to four numeric sources with temperature consensus, and grill and sous vide were added. Ostrich fillet 2127: grill and pan sear were completed, the unsourced profile figures were removed, and oven roast was added. Whole salmon 2286: oven bake and grill were rebuilt, the smoker stub became a real whole-fish leaf, and poach, steam and salt bake were added. Kangaroo fillet 2295: pan sear and grill were completed and sous vide was added. Venison shoulder 2127: braise and oven roast were completed, slow cooker was rebuilt, and smoker was added. The improvement potential values are lamb neck filet 1975, reindeer loin 2063, ostrich fillet 2127, whole salmon 2286, kangaroo fillet 2295, venison shoulder 2127. These values measure missing evidence, not quality, and they are not targets.
0.11.1.0 removes the research rating and improvement-potential number. The next cut is the one that has waited longest since its last update, listed by `python3 scripts/oldest_cuts.py`. Cut and leaf files now carry `culinary_groups` (A–D) in frontmatter, and the cut card shows the groups covered by the cut and its method leaves. The research flow uses fixed Top, Planner, Researcher and Reviewer role files in `RESEARCH_ROLES/` and `RESEARCH_PROTOCOL_V2.md`. Better cut files from the protocol tests were salvaged into the tree: roasted beets, short ribs, monkfish, beef shank, pork sausage, roasting joint, goose leg and roasted carrots. Release notes now include a real What's new summary from the version history.
0.11.1.1 registers appliance_power_off and appliance_start, so the services advertised in services.yaml can be called from automations and the panel. It also adds a regression test that checks every advertised service is registered.
0.11.1.2 researches four beef cuts chosen by oldest-updated order: beef shank, brisket, chuck roast and short ribs. Each cut and its leaves were improved with the fixed Planner, Researcher and Reviewer protocol, Reviewer sign-off and zero Swedish-profile errors. Short ribs gained a new grill leaf (43 records across 8 methods); chuck roast gained a smoker leaf and Group D sources; brisket and beef shank gained new records and groups. `cooking_methods_researched` remains 0 where method sweeps are still open.
0.11.1.3 runs a second IMPROVE_CUT_FILES pass on beef shank, brisket and chuck roast with fresh Planner, Researcher and Reviewer agents in relay mode and Reviewer sign-off. Beef shank gained a steam leaf and new records; brisket gained new records and corrected citations; chuck roast gained records across all four leaves, aligned cut_type and profile ranges, and recorded appliance, contradiction and waiver notes. `cooking_methods_researched` remains 0 where method sweeps are still open.
0.11.1.4 runs a third IMPROVE_CUT_FILES pass on beef_burger and ground_beef with fresh Planner, Researcher and Reviewer agents in relay mode and Reviewer sign-off. Beef burger gained a rewritten air-fryer record and a new air-fryer record, Group C and D charcoal-grill and pan-fry records, an aligned grill leaf and updated counts (22 records). Ground beef gained oven_bake, air_fryer and smoker leaves (32 records across six methods), Group D grill records, all analysis sections, and a structured cut file; non-recipe source rows were removed on review. `cooking_methods_researched` remains 0 where method sweeps are still open; no User Guide heading used by a GUI help anchor changed.
0.11.1.5 continues the IMPROVE_CUT_FILES passes on the oldest-updated cuts across lamb, game, pork, beef, fish, poultry and vegetables, ending with whole_chicken (22 method leaves, 243 records). Sparse leaves were rebuilt to at least four fetched records and new methods were registered. The fish tree is split into salmonids, gadoids, flatfish, other sea fish, freshwater fish, oily fish, tuna and shellfish; trout is named Brown Trout (Öring), rainbow_trout is a new cut, and the Swedish salmonids label is Ädelfiskar. The panel Fahrenheit range conversion is fixed, LitElement is bundled locally so the panel works offline, and the integration registers once and unregisters on the last unload. Hassfest and test CI workflows were added. No User Guide heading used by a GUI help anchor changed.
0.11.11 runs an IMPROVE_CUT_FILES pass on roasted_sweet_potato. The cut now has 21 records across four leaves (air_fryer 6, oven_bake 5, oven_roast 6, new pressure_cooker 4); `culinary_groups` is set on the cut and all leaves (A-D on the cut, oven_bake and oven_roast; A/B on air_fryer and pressure_cooker), the oven-bake and oven-roast Temperature consensus tables open over four numeric records each, new Korean air-fryer, Danish oven-bake, Italian and Turkish oven-roast records fill gaps, and the cut gains a Summary, Collection status and a language index; Groups C/D in air_fryer, Groups C/D in pressure_cooker, the steam sweep and 0 numeric sources in the new leaf remain open. No User Guide heading used by a GUI help anchor changed.
0.11.8 runs an IMPROVE_CUT_FILES pass on roasted_potatoes. The cut now has 17 records across three leaves (air_fryer 6, oven_roast 7, new boil 4); `culinary_groups` is set on the cut and all leaves (A-D on the cut and oven_roast, B/D on air_fryer, B/C/D on boil), the oven-roast Temperature consensus opens over its three numeric records, new Turkish and Danish oven-roast, Danish air-fryer and four boil records fill gaps, and the cut gains a Summary, Collection status and a language index; Group A/C in air_fryer and the method sweep remain open. No User Guide heading used by a GUI help anchor changed.
0.11.7 runs an IMPROVE_CUT_FILES pass on roasted_parsnips with fresh Planner, Researcher and Reviewer agents and Reviewer sign-off. The cut now has 10 records across two leaves (air_fryer 6, oven_roast 4); `culinary_groups` is set on the cut and both leaves, the oven-roast Temperature consensus opens over its four numeric records, the air-fryer leaf gains a comparator table, and the cut gains a Summary, Collection status and a language index; Group C and the method sweep remain open. No User Guide heading used by a GUI help anchor changed.
0.11.6 runs an IMPROVE_CUT_FILES pass on roasted_carrots with fresh Planner, Researcher and Reviewer agents and Reviewer sign-off, adding a fetched Japanese Delish Kitchen simmer record (Group A), a Summary and Collection status block, and dated negative temperature searches in five leaves; the roasted_beets boil leaf also gains a fourth fetched Japanese Delish Kitchen record, closing its 4-record floor gap. No User Guide heading used by a GUI help anchor changed.
0.11.5 runs an IMPROVE_CUT_FILES pass on roasted_beets with fresh Planner, Researcher and Reviewer agents and Reviewer sign-off. The cut now has 9 records across two leaves (oven_roast 6, new boil 3); the boil leaf adds three fetched Turkish, Swedish and Polish records, the cut `culinary_groups` is set to A–D, and the internal-temperature gap and the method sweep remain open. No User Guide heading used by a GUI help anchor changed.
0.11.4 runs an IMPROVE_CUT_FILES pass on baked_potato with fresh Planner, Researcher and Reviewer agents and Reviewer sign-off. The cut now has 14 records across its two leaves (oven_bake 6, air_fryer 8), four new fetched Turkish and Swedish records, `culinary_groups` A–D, a temperature evidence table and a language index; two 10000recipe user cards were removed on review and the method sweep remains open. No User Guide heading used by a GUI help anchor changed.
0.11.1.6 fixes four issues in the standalone Android app (APK 0.10.1.10, versionCode 29): changing the cut in the WebView cut-selection path now replaces the active cook instead of racing the BLE updates; a running cook is owned by a connectedDevice foreground service with an ongoing notification, an indefinite reconnect loop and persisted session state, so it keeps going when the user opens another app or turns the screen off; "Done adjusting" keeps the adjusted target temperature, the cut-selection draft survives rotation and leaving the cut screen, and the cook starts at the adjusted temperature; the root content applies status-bar, navigation-bar and IME window insets so buttons stay visible above gesture and 3-button navigation bars and the keyboard. No User Guide heading used by a GUI help anchor changed.


#### Example

After selecting **Lamb Shank** in the Lamb → Roasts category, the Cut Profile card shows
a short description of the shank (collagen content, typical fall-off-the-bone target
85–90 °C) and three method research buttons:

| Button | Opens |
|--------|-------|
| Braise | `lamb_shank-braise.md` — description + 4 individual recipes (Mediterranean, Turkish, German, Danish) |
| Slow Cooker | `lamb_shank-slow_cooker.md` — description + 5 recipes (Turkish, German, Greek, Italian, Danish) |
| Oven Roast | `lamb_shank-oven_roast.md` — description + 4 recipes (Turkish, Greek, Italian, Danish) |

Tapping **Braise** shows the cut-method description and a list of four recipe names. Tapping
any name opens just that recipe, showing ingredients and method steps. The ← Back button
returns to the recipe list; ✕ Close dismisses the viewer entirely.

> **Measurement system in recipes.** When a recipe file is opened in the viewer, all
> temperatures and ingredient amounts are automatically converted to your selected measurement
> system (SE/UK °C · g/dl, or US °F · oz/cup) — the same conversion that applies to
> AI-generated recipes.

#### Language support

The MEATER+ path localizes structured selector labels for **🇸🇪 Svenska** and
**🇩🇰 Dansk**. Danish short-label coverage includes every live category, meat group,
cut-type heading, cut, doneness option, and cooking method:

| Element | Localization source |
|---------|---------------------|
| Category, meat, and cut-type names | `catalog_metadata.json` (labels, icons and colours only — no cooking data) |
| Cut names | `name_sv:` / `name_da:` fields in the cut's `<!-- KCE:CUT … -->` tag |
| Doneness names | Swedish names and bands in the cut files; Danish display names in `catalog_metadata.json` |
| UI labels (headings, buttons, messages) | Loaded from `i18n/<language>.json` |
| Swedish cut-profile body text | `## Styckesprofil` in the cut overview (falls back to English if absent) |
| Danish cut-profile body text | English fallback until Danish profile content is added |
| Method descriptions | Localized profile section when available, otherwise English |

As of v0.10.7.4, **all 193 MEATER+ cut overview files** carry a `## Styckesprofil` section, so Swedish users see a Swedish cut description for every cut. Method files fall back to English where no `## Styckesprofil` has been added yet.

Every live category, meat group and cut-type heading carries a Swedish name, including the
game species (Vilt → Älg, Rådjur, Vildsvin …), so a Swedish tree never shows an English
group heading above a Swedish cut name.

Any cut without a localized name field falls back to its English name.

The recipe library lives under `custom_components/kitchen_cooking_engine/www/recipes/` and is the only source for cut and
cooking-method data: the integration and the panel read the cut lists, methods and doneness levels from these files, so
no separate Python table needs editing. Each file carries a `<!-- KCE:CUT … -->` or `<!-- KCE:CUT_METHOD … -->` tag that
describes its position in the meat hierarchy, cooking temperatures, and supported methods.
A `## Cut profile` body section provides the English cut description; a sibling
`## Styckesprofil` section provides the Swedish translation shown when the UI is set to Svenska.
The panel JavaScript itself is generated from these files when Home Assistant starts (and by the
release workflow), so it is a build artifact and is not stored in the repository.

At release time the **create-test-release** GitHub Actions workflow automatically runs
`generate_frontend_data.py`, which scans the recipe library and bakes `RECIPE_INDEX`,
`EXP_TREE`, `CUT_PROFILES`, `CUT_PROFILES_SV`, `CUT_METHOD_PROFILES`, and
`RECIPE_TITLES_INDEX` into `kitchen-cooking-panel.js`. This happens on the CI runner —
the developer does not need to run the generator locally before creating a release.

To add a new cut:

1. Create `custom_components/kitchen_cooking_engine/www/recipes/<category>/<cut_type>/{slug}.md` with a `<!-- KCE:CUT … -->` tag.
2. Optionally add `{slug}-{method}.md` files in the same directory for each cooking method.
3. Push the files and trigger a test release — the generator runs automatically.

To add a new cooking method to an **existing** cut (including entirely new methods not yet
known to the system):

1. Add the method slug to the cut's `<!-- KCE:CUT … -->` `methods:` list.
2. Optionally create `{slug}-{method}.md` research file for that method.
3. Add the method's label to `cooking_methods` in `i18n/en.json`, `i18n/sv.json` and
   `i18n/da.json` when the slug is new to the whole library (existing slugs such as
   `grill` or `steam` are already there). Skipping this does not break the panel: the
   button still appears, but in the Svenska and Dansk interfaces it shows the de-slugged
   English name (`Poach`, `Simmer`) instead of a translation. `tests/test_catalog_localization.py`
   fails on a missing label, so the gap is caught before release.
4. No Python data file needs changing for the MEATER+ path; it is driven by the
   cut files in `www/recipes/`. Only the AI recipe builder's cooking-style mapping lives in the panel.

#### Getting AI recipe suggestions for a cut

When an [AI agent is configured](#71-setting-up-an-ai-agent), a **🤖 Get AI Recipe
Suggestions** section appears below the Cooking Method card after you have selected a cut
and doneness level. This lets you jump directly from the MEATER cooking setup to the AI
Recipe Builder's suggestions stage.

**How to use it:**

1. Select your protein, cut type, cut, doneness, and cooking method as usual.
2. The **🤖 Get AI Recipe Suggestions** card appears below the method selector.
3. Optionally enter a **weight** (e.g. `500g` or `1.2 lbs`) in the text box — this is passed
   to the AI as part of the request so it can tailor cooking times and quantities.
4. Tap **🤖 Get AI Recipe Suggestions**.
5. KCE navigates to the AI Recipe Builder and immediately requests recipe suggestions with
   the cut name, weight, and cooking method pre-filled as ingredients. The cooking style is
   chosen automatically from the cooking method:

   | Method | Cooking style |
   |--------|---------------|
   | Oven Roast, Oven Bake, Whole Roast | Comfort Food |
   | Grill, Charcoal Grill, Smoker | Barbeque |
   | Pan Sear, Pan Fry, Sauté, Air Fryer, Oven Broil | Quick And Easy |
   | Slow Cooker, Braise | Slow Cook |
   | Sous Vide | Gourmet |
   | Steam, Poach | Healthy |
   | Simmer, Boil, Pressure Cooker | One Pot |

   Every method a cut can offer is covered; you can still change the style by hand on the
   suggestions screen.
6. Up to three recipe suggestions appear. Tap **Start Cooking This Recipe** to load the full
   recipe, or **💾 Save for Later** on the overview page to store it for later.

Tap the back button on the suggestions screen to return to the MEATER cut selection.

---

### 5.9.1 Occasions and related cuts on the cut card

Under the cuisine chips the card lists **other cuts from these cuisines** — the cuts those same
kitchens actually cook. Each one opens that cut's own research overview, so you can read before
you switch. When a cuisine keeps a fixed-date occasion and today is inside its window the card
also shows it — *Midsommar · Svensk* in late June, *Kräftskiva* in August, *Jul* in December.
The cuisine file decides that it keeps the occasion; `catalog_metadata.json` holds only the
label and the dates. Moveable feasts (Ramadan, Eid, Easter) are deliberately not included.

When a cuisine that the cut belongs to keeps a fixed-date occasion and today is inside its
window, the cut card shows it — *Midsommar · Svensk* in late June, *Kräftskiva* in August,
*Jul* in December. The cuisine file decides that it keeps the occasion; `catalog_metadata.json`
holds only the label and the dates. Moveable feasts (Ramadan, Eid, Easter) are deliberately
not included.

### 5.10 Contributing Recipe Files

Anyone can contribute cut profiles and recipe research files — no Python knowledge required.
All you need is a text editor and a GitHub account.

#### Suggesting a cut or recipe via a GitHub issue

If you don't want to write the files yourself, open a GitHub issue at
[github.com/R00S/meater-in-local-haos/issues](https://github.com/R00S/meater-in-local-haos/issues)
with the label **recipe-request** and include:

- The protein and cut name (e.g. *Pork — Secreto*)
- Which cooking methods you'd like covered
- Any trusted sources or cookbooks you recommend

A maintainer will pick it up.

#### Writing a cut overview file (`{slug}.md`)

Place the file at:
```
custom_components/kitchen_cooking_engine/www/recipes/<category>/<cut_type>/{slug}.md
```

The file must start with a `<!-- KCE:CUT … -->` YAML block. Example for a new cut:

```markdown
<!-- KCE:CUT
type: cut
slug: my_cut_slug
name: My Cut Name
name_sv: Min styckningsdetalj
category: beef
meat: beef
cut_type: Steaks
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- pan_sear
- grill
doneness:
- name: medium_rare
  name_sv: Medium rare
  target_c: 57
  target_f: 135
  min_c: 54
  min_f: 130
  max_c: 60
  max_f: 140
  usda_safe: false
  recommended: true
- name: well_done
  name_sv: Genomstekt
  target_c: 71
  target_f: 160
  min_c: 68
  min_f: 155
  max_c: 77
  max_f: 170
  usda_safe: true
-->
# My Cut Name — Cut Overview

## Cut profile

A short paragraph describing the cut in English: where on the animal it comes from, fat and
connective-tissue content, flavour characteristics, and the ideal internal temperature
range. Mention the pull temperature and expected rise after resting.

## Styckesprofil

En kort beskrivning av styckningsdetaljen på svenska: varifrån på djuret den kommer,
bindväv- och fettinnehåll, smakkaraktär samt lämplig innertemperatur. Nämn pull-temperaturen
och förväntad stegring efter vila.

## Research files by cooking method

- [Pan Sear](./my_cut_slug-pan_sear.md)
- Grill — no research file yet
```

A method listed under `methods:` but not yet researched is written as plain text
(`- Grill — no research file yet`) instead of a link, so the overview never points at a file
that does not exist. The method itself stays in `methods:` — the panel offers it and uses the
cut's doneness temperatures for it.

The `## Styckesprofil` section is optional on a cut overview but strongly recommended — without it, English text is shown to Swedish users. Both sections are lifted straight into the panel by `generate_frontend_data.py`, so write real, method-specific descriptions at the moment the file is created, before any recipe collection; never let a placeholder or a copied sibling description stand in for them. In a method research file, `## Cut profile` and `## Styckesprofil` are both required.

**Required `KCE:CUT` fields**

| Field | Description |
|-------|-------------|
| `slug` | Lowercase, underscores, unique within the category. |
| `name` | Human-readable name shown in the GUI (English). |
| `name_sv` | *(optional)* Swedish name shown when UI language is Swedish. Falls back to `name` if omitted. |
| `name_da` | *(optional)* Danish name shown when UI language is Danish. Falls back to `name` if omitted. |
| `category` | One of: `beef`, `pork`, `poultry`, `fish`, `lamb`, `game`, `vegetables`. |
| `meat` | Animal name in lowercase (e.g. `beef`, `salmon`, `chicken`). |
| `cut_type` | Sub-category label shown in the GUI (e.g. `Steaks`, `Roasts`). |
| `usda_safe_c` / `usda_safe_f` | USDA minimum safe temperature (°C and °F). |
| `recommended_doneness` | The `name` value of the preferred doneness level. |
| `methods` | List of cooking method slugs supported by this cut. |
| `doneness` | At least one doneness entry (see below). |
| `rest_time_min` | *(optional)* Minimum resting time in minutes for this cut (integer). |
| `rest_time_max` | *(optional)* Maximum resting time in minutes for this cut (integer). |
| `carryover_temp_c` | *(optional)* Expected carryover rise in °C after pulling from heat (number). |

Each `doneness` entry needs: `name`, `target_c`, `target_f`, `min_c`, `min_f`, `max_c`, `max_f`, `usda_safe` (true/false). Add `recommended: true` to the entry whose `name` matches `recommended_doneness` — that is the level the panel preselects and marks with a ⭐ — and only to that entry, plus optionally to further entries that are `usda_safe: true` (poultry legs and goose are flagged both `safe` and an `…_optimal` band). Standard Danish doneness slugs use built-in global labels; add new slugs to the generator's Danish doneness map.

Use these Swedish culinary terms for standard doneness names (per Stekguiden.se / Gårdssällskapet):

| `name` (English slug) | `name_sv` |
|----------------------|-----------|
| `rare` | `Blodig` |
| `medium_rare` | `Medium rare` |
| `medium` | `Medium` |
| `medium_well` | `Nästan genomstekt` |
| `well_done` | `Genomstekt` |
| `pulled` | `Långkokt` |

For non-standard doneness slugs (e.g. fish or vegetables) choose a descriptive Swedish phrase that matches the culinary context.

#### Writing a cooking method research file (`{slug}-{method}.md`)

Place the file at:
```
custom_components/kitchen_cooking_engine/www/recipes/<category>/<cut_type>/{slug}-{method}.md
```

For example, a hake leaf belongs in `fish/gadoids/`, while a bone-in chicken thigh leaf belongs in `poultry/chicken/`. The parent cut overview lists its method leaves under **Research files by cooking method**.

The file must start with a `<!-- KCE:CUT_METHOD … -->` YAML block:

```markdown
<!-- KCE:CUT_METHOD
type: cut_method
slug: my_cut_slug
method: pan_sear
name: My Cut Name × Pan Sear
category: beef
meat: beef
cut_type: Steaks
-->
```

The required fields (`type`, `slug`, `method`, `name`, `category`, `meat`, `cut_type`) mirror the parent cut overview. Three optional fields let you override the cut-level resting values for this specific cooking method:

| Field | Description |
|-------|-------------|
| `rest_time_min` | *(optional)* Minimum resting time in minutes for this method (overrides the cut default). |
| `rest_time_max` | *(optional)* Maximum resting time in minutes for this method (overrides the cut default). |
| `carryover_temp_c` | *(optional)* Expected carryover rise in °C for this method (e.g. braising has less carryover than high-heat pan sear). |
| `doneness` | *(optional)* Doneness levels where **this method** differs from the cut (sparse overlay, same fields as the cut's `doneness:` list). Anything omitted is inherited from the cut file. |

For example, a braise file might set `rest_time_min: 0` and `carryover_temp_c: 1` because slow-cooked meat rests in the braising liquid and carries over very little. A hot pan-sear might set `carryover_temp_c: 4`.

Doneness bands follow the same inheritance rule. The cut file states the served target and its
min/max band per level; a method leaf only lists the levels where that method differs — typically
a pull temperature, because the cut's target is what is served after carryover. For example:

```markdown
doneness:
  - name: medium_rare
    target_c: 52
    target_f: 126
```

The panel and the Android app merge that over the cut's own `medium_rare` band, so the values the
leaf does not restate keep the cut's numbers. HA's `start_cook` service does the same.

The remaining file structure:

```markdown
# My Cut Name × Pan Sear — Recipe Temperature Research

## Cut profile

Write 3–6 sentences explaining the cut’s anatomy and why this cooking method suits or challenges it. Describe the cut-specific physical result and carryover behavior; keep source-derived temperature conclusions in the consensus section below.

## Styckesprofil

Skriv 3–6 meningar om styckets anatomi och hur tillagningsmetoden passar eller utmanar det. Beskriv metodens fysiska resultat och eftervärme; lägg källbelagda temperaturresultat i konsensusavsnittet nedan.

## Source recipes

### 1. Author / Publication — Recipe title
**Inspired by**: https://example.com/recipe-page (fetched YYYY-MM-DD)
**Serves**: 2 · **Prep**: 10 min · **Cook**: 20 min · **Rest**: 5 min

**Ingredients**
- ...

**Method**
1. ...
2. If the source publishes a probe temperature, quote it accurately; otherwise write **Pull temperature: not stated by source.** and preserve its actual doneness cue in that step. Do not add a source-absent probe step and never invent a number.
3. Record the source’s rest time or note that it is not stated. Do not invent pull temperatures or final temperatures.

---

### 2. ...

## Temperature consensus

| Tradition | Preferred doneness name | Final serving temp |
|-----------|------------------------|--------------------|
| … | … | … |

Follow with 2–4 sentences stating the source-reported temperature range (or that none is reported), mapping any observed values to the cut’s doneness options, explaining variation, and identifying the best-supported recommendation. Do not draw consensus conclusions until the collection gate below passes. **Analysis opens only when the leaf holds at least 3 numeric sources** — fewer than 3 numeric sources and the analysis sections stay unwritten. Sources that state no temperature still count toward the 4–6 collection requirement and toward source diversity; they are never converted or estimated into a number, they are excluded from the range, and they are listed under a `### Non-numeric comparators` block beneath the table in the source’s own words.

## What makes this method special

After the collection gate passes, write 3–6 sentences on the physics and flavour chemistry of this method applied to this cut.

## Summary

After the collection gate passes, write 2–4 plain-language sentences explaining the result and whether the method suits the cut.

> ✅ **CONFORMS TO TOR** — Verified YYYY-MM-DD. Use only after the 4–6-source collection is complete, the leaf holds at least 3 numeric sources, and all required checks pass.
> ⚠️ **PARTIAL RESEARCH — NOT CONFORMS TO TOR.** State the verified source count and what remains missing. Keep analysis conclusions provisional or omit them until the gate passes.
```

**Recipe sourcing rules — please read before contributing**

- **Cite real, verifiable sources.** Every recipe entry must include the publication name, a URL, and the date you accessed it (or the book title, author, and page number for print sources).
- **Do not fabricate.** Do not invent recipes, temperatures, or sources. If you cannot find a real source for a method, omit that entry. A page you cannot fetch is a lead, not a source — record it as such or drop it.
- **Diversity is valued.** Collect 4–6 fully verified recipes per file from distinct national or regional culinary traditions. If fewer than 4 qualifying sources are verified, label the file `⚠️ PARTIAL RESEARCH`; do not pad the collection or present analysis as complete.
- **Temperature data must come from the source.** Record the pull temperature and resting target as stated in the recipe, not what you think is correct. **If a source states no internal temperature, write exactly that** — never convert a visual cue ("opaque throughout", "juices run clear") into an estimated figure. A source with no temperature is still a valid source: save it in full, mark it `**Pull temperature: not stated by source.**`, and count it toward the 4–6 collection — it just carries no number into the range.
- **Search in the language the cuisine is written in.** English queries return westernised, diaspora-facing versions of a tradition. Decide the language first, translate the cut and method terms from a real lookup, and check the fetched page is actually in that language. Record the language and terms used in the leaf's search log, and never claim a culinary group is absent after searching only in English.
- **Record cross-language cut names.** Every name the research turns up for this cut in another language goes into the cut file's language index — looked up in a real source, never guessed, each row carrying what the source says the name is. That index is what the next pass searches from.
- **One cut × one method per file.** If a recipe combines methods (sear-then-braise, steam-then-grill), file it under its dominant stage and note the rest explicitly.
- **Probe placement note.** Give a method/cut-specific MEATER placement note when useful; do not imply the source instructed probing if it did not.

The full collection and analysis standards live in
`custom_components/kitchen_cooking_engine/www/recipes/RECIPE_COLLECTION_TOR.md` and
`RECIPE_ANALYSIS_TOR.md`. The cut-file research flow is described in `CUT_FILE_RESEARCH_TOR.md`
(a session-start gate plus per-cut sub-steps), its hub is `IMPROVE_CUT_FILES.md`, and
source-integrity rules are in `SOURCE_SURVEY.md` — all in the same directory. There is no score
or improvement-potential number; the next cut is the one that has waited longest since its last
update.

---

## 6. Ninja Combi Cooking

Tap your **Ninja Combi** appliance card to enter the Ninja Combi path.

### 6.1 Built-in Recipes

Tap **📖 Built-in Recipes** to browse 32 pre-configured Ninja Combi programmes. Each card shows:

- Recipe name and description
- Serving size, prep time, and cook time
- Difficulty level
- Required ingredients (summary)
- Ninja Combi mode, temperature (except STEAM, which is time-only), and time
- Whether steam is enabled
- Optional MEATER+ probe target (see [Section 6.3](#63-using-the-meater-probe-with-ninja-combi))

Tap **🍳 Start Cooking** to enter the step-by-step recipe cook flow (see
[Section 8](#8-recipe-cook-flow)).

You can also tap **🛠️ Modify in Builder** to open the recipe in the Recipe Builder with
pre-filled settings.

Filter by keyword using the search bar at the top.

The **Kåldolmar (Swedish Cabbage Rolls)** programme shows the multi-phase pattern:
STEAM is time-only — there is no temperature setting on that mode — Combi-Crisp browns
one side, and a gentle **150 °C** bake finishes the rolls in a cabbage-stem jus. Steam
15 minutes if the leaves are loosened first, or 45–60 minutes for a whole head, checking
as the outer leaves soften.

### 6.2 Recipe Builder

Tap **🔨 Recipe Builder** to create a custom Ninja Combi recipe. Four steps:

**1️⃣ Select Base (Required)**
Choose a starchy base: white rice, brown rice, pasta, quinoa, couscous, etc. The builder
calculates water volume, steam requirements, and timing from this choice.

**2️⃣ Select Protein (Required)**
Choose from chicken, beef, pork, fish, tofu, etc. The builder calculates the Combi mode,
temperature, and cook time from the protein and base combination.

**3️⃣ Add Vegetables (Optional)**
Add up to two vegetable groups. The builder places tender vegetables with the base (gentle
heat) and crispy vegetables with the protein (high heat).

**4️⃣ MEATER+ Probe (Optional)**
Toggle on to add probe temperature monitoring. The probe target is calculated from the
selected protein.

Tap **✨ Build Custom Recipe** to see the calculated parameters:

| Parameter | Description |
|-----------|-------------|
| Temperature | Ninja Combi oven temperature |
| Cook Time | Total programme time |
| Water | Water volume for steam reservoir |
| Mode | Ninja Combi programme mode |
| Probe Target | Internal temperature target (if probe enabled) |

Tap **🚀 Start Recipe** to start the cook.

### 6.3 Using the MEATER+ Probe with Ninja Combi

Any Ninja Combi recipe that includes a probe target shows a **🌡️ Start MEATER+ Probe**
button on relevant recipe steps (see [Section 8.4](#84-meater-probe-as-a-recipe-subprocess)).
This starts a lightweight probe monitoring session as a subprocess of the recipe cook — you
can watch the live tip temperature in the recipe footer without leaving the step guide.

### 6.4 Recent Ninja Cooks

Tap **📋 Recent Cooks** to see previous Ninja Combi recipe sessions. Tap a card to view
details or tap **🔄 Restart** to cook it again.

---

## 7. AI Recipe Builder

Tap your appliance card and then **🤖 Create AI Recipe** (or select the AI Recipe Builder
from the welcome screen) to generate recipes with an AI agent.

### 7.1 Setting Up an AI Agent

KCE generates recipes by calling a Home Assistant conversation agent. Before using the AI
Recipe Builder:

1. Set up a conversation integration in HA (OpenAI, Ollama, Google Generative AI, etc.).
2. In the AI Recipe Builder, tap **⚙️ AI Settings**.
3. Enter your **AI Agent ID** — find it in **Developer Tools → States** by searching for
   entities starting with `conversation.`.
4. Optionally enter a **Backup Agent ID** used when the primary is overloaded.
5. Tap **Save Settings**.

The agent has to answer with plain text and complete JSON: KCE sends long prompts and
expects the whole recipe back. A model that reasons before answering can spend the answer
budget on its own thinking and return a truncated recipe — if that happens, choose a model
that does not reason by default, or one whose token limit you can raise.

**Free OpenAI-compatible endpoints.** Home Assistant's core `litellm` integration asks for
a base URL and an API key and then reads the model list *from that endpoint*, so a service
such as Groq (`https://api.groq.com/openai/v1`) can be used without installing anything
extra: add it under Settings → Devices & services, enter the URL, the key and a
conversation agent, then use the resulting `conversation.…` entity as the AI Agent ID.

### 7.2 Selecting Ingredients

**Step 1️⃣: Select Ingredients**

The ingredient screen has several sections:

- **Cuisine / Region filter** — optionally choose one or more cuisine regions to narrow
  ingredient suggestions. Selecting multiple regions creates fusion combinations. Over 100
  cuisines are available. When a cuisine is selected, a short description of that cuisine
  is shown above the ingredient grid. Region headings, cuisine names, and descriptions are
  localized in English, Swedish, and Danish. Danish cuisine ingredient names currently fall
  back to English.
- **From Your Shelf** *(shown only when Shelf is enabled and has items)* — a highlighted
  section at the top of the ingredient grid shows items currently in your shelf (fridge,
  freezer, larder, spices). Tap any chip to instantly add that item as a selected
  ingredient. Items already selected are hidden from this section.
- **Ingredient grid** — ingredients are grouped by category (Proteins, Vegetables, Grains,
  Dairy & Oils, Spices). Each category shows a curated base set by default — up to the
  top items per ingredient grade ranked by rating (signature: 3, bulk: 2, local: 3 — 8 total
  before **More**). Tap **More (+N)** to expand to the full set; tap **Show less** to collapse.
  When a cuisine is selected, only that cuisine's ingredients are shown.
- **Protein drill-down** — the Proteins category has a row of sub-group tabs (🐄 Beef,
  🐷 Pork, 🍗 Poultry, 🐟 Fish, 🐑 Lamb, 🦌 Game). Tap a tab to show specific cuts
  from the recipe library for that protein group instead of the general protein list.
  Tap the active tab again to close the drill-down.
  - When a cuisine is selected, sub-group tabs whose proteins appear in that cuisine are
    **highlighted green** — dark green for signature or locally-produced proteins,
    light green for high-consumption (bulk) proteins.
  - Cuisine proteins that map to a protein group are shown as highlighted buttons on the
    protein row (not as individual ingredient chips) — the group button represents them.
    The remaining cuisine proteins that don't map to a group appear as chips below the
    protein tabs.
  - Inside the drill-down, specific cuts that match the cuisine's proteins are
    **★ starred** and tinted blue, so you can instantly spot the most cuisine-appropriate cuts.
- **Custom ingredient** — type any ingredient in the text field and tap **＋ Add** to add
  it, even if it's not in the list.
- **Compulsory ingredients** — after adding an ingredient, tap its badge to mark it as
  ⭐ Compulsory. The AI is instructed that it *must* use that ingredient. Tap again to
  toggle back to optional. Tap **×** to remove.
- **Ingredient tooltips** — hover over any ingredient chip (desktop) or long-press it
  (touch/mobile) to see a brief note about that ingredient — for example its flavour
  profile, typical use in the cuisine, or a usage tip. The tooltip appears after a
  short delay and disappears when you move away or release. The tooltip shows the
  research note from the cuisine file; a Swedish note (`notes_sv`) is used when that
  file supplies one, otherwise the file's note is shown as it is written (research
  notes are English by convention).
  - Swedish ingredient names are read from the cuisine file that lists the ingredient
    (`name_sv`), so they always agree with the cuisine data; the same names are used for
    the shared ingredient list shown without a cuisine filter.

Staple ingredients (salt, pepper, oil, etc.) are assumed available and listed below the grid
for reference.

Tap **Next: Choose Cooking Style** when you have at least 2 ingredients selected.

### 7.3 Choosing a Cooking Style

**Step 2️⃣: Choose Cooking Style**

Select a cooking style from the grid (e.g., Quick & Easy, Comfort Food, Healthy, Gourmet).
The style influences recipe complexity, technique, and calorie profile.

Adjust the three sliders:

| Slider | Range | Effect |
|--------|-------|--------|
| 📊 Complexity | 1–5 | 1 = very simple; 5 = chef-level techniques |
| 🍽️ Portions | 1–12 | Number of people; ingredients are pre-scaled accordingly |
| ⏱️ Max Time | No limit – 60 min | Filters out recipes that take too long |

Tap **Generate Recipes 🤖** to submit to the AI.

### 7.3.1 Cut, dish and already-researched shortcuts

Three optional aids sit between the style and the four suggestions. The ingredient chips and
tooltips are in Swedish or Danish wherever the cuisine file states a Swedish note or a Danish
name — currently the ten biggest cuisines' signature ingredients, and growing cuisine by
cuisine; elsewhere the research note is shown as written.

- **Cut (optional)** — pick the actual cut (entrecôte, fläskkotlett, laxfilé …) and the recipe
  is generated against that cut's own probe temperature, doneness levels and cooking methods.
  Leave it empty and the AI chooses freely.
- **Dish from this cuisine** — one tap seeds the request with a named dish from the cuisines you
  selected (*Köttbullar*, *Gravad lax*, *Inlagd sill* …). The dish steers the name and the
  ingredients; compulsory ingredients and dietary rules still win. Tap it again to clear it.
- **Already researched** — above the model's four cards, the cut's own researched recipes appear
  as chips with the method they were researched for. They open in the normal recipe viewer and
  cost no AI call. This is research, not generation, which is why it is styled apart.

### 7.4 Reading AI Recipe Suggestions

KCE sends your selection to the AI agent and returns up to three recipe suggestions. Each
card shows:

- Recipe name with a **📖 Classic** or **🤖 Original** badge
- Description
- Cook time, serving size (editable — see [Section 8.2](#82-adjusting-serving-size)), difficulty
- Key ingredients
- A **Start Cooking This Recipe** button

If generation fails (AI busy, timeout, etc.) the panel retries automatically and shows a
live status message. You can cancel at any time.

Tap **🔄 Generate Different Recipes** to try a fresh set with the same settings.

### 7.5 Starting an AI Recipe Cook

When the recipe was generated for a cut, **the probe cook uses that cut's own band**: the
session starts with the cut, the doneness and the validated method, exactly like the MEATER
path, so the target is the cut file's number (63 °C for a medium pork chop, 54 °C for a
medium-rare entrecôte) rather than a number the model invented. A recipe without a cut still
starts a simple probe cook at the recipe's own target.



Tap **Start Cooking This Recipe** on any suggestion card. KCE fetches the full recipe
detail from the AI (instructions, step-by-step ingredients, tips, total time, probe
target if applicable). A progress dialog shows while this loads (usually 10–30 seconds).

Once loaded, the step-by-step recipe cook flow begins (see [Section 8](#8-recipe-cook-flow)).

On the **overview page** you can tap **💾 Save for Later** to store the recipe without
cooking it yet. The recipe is saved to [Cooked and Saved Recipes](#11-cooked-and-saved-recipes)
with a "Saved, not yet cooked" note. You can restart it at any time.

---

## 8. Recipe Cook Flow

Any recipe — Ninja built-in, Ninja builder, or AI-generated — uses the same cook flow.

### 8.1 Overview Page

The first page is a read-before-cooking overview:

- Recipe description
- Total time
- Full ingredients list (scaled to serving size if adjusted)
- Numbered step summary with estimated time per step

Navigate with the **→** button (top left) or tap **→** to advance to Step 1.

For **AI-generated recipes**, a **💾 Save for Later** button appears at the bottom of the
overview page. Tap it to store the recipe in
[Cooked and Saved Recipes](#11-cooked-and-saved-recipes) without cooking it now.
No ratings are required — the recipe is saved immediately and you can restart it later.

When the recipe uses a MEATER probe (this is always the case for recipes generated via
the [MEATER AI shortcut](#getting-ai-recipe-suggestions-for-a-cut)), a
**🌡️ Start MEATER Probe** card also appears on the overview page — before any step has
started. Tapping it starts the probe session immediately so the probe is already tracking
temperature when you begin cooking. The target temperature comes from your MEATER doneness
selection (the AI's value is used if provided, otherwise the temperature from the cut's
doneness data is used).

The probe card also appears on every subsequent step that requires temperature monitoring.
Once the probe is running, a live temperature badge is shown in the footer instead.

### 8.2 Adjusting Serving Size

On AI recipe suggestion cards, a **Servings** number input appears. Change it before
tapping "Start Cooking" to scale the ingredient amounts. The scaled recipe is passed
directly into the cook flow so both the overview page and each step use the adjusted
quantities.

Ingredient scaling uses intelligent rounding:

| Amount range | Rounding |
|-------------|---------|
| ≥ 50 | nearest 5 |
| 10 – 49 | nearest integer |
| 2 – 9 | nearest 0.5 |
| < 2 | nearest 0.25 |

Fractions like "1/2" in AI recipe text are parsed before scaling.

### 8.3 Step-by-Step Guide

The step header shows **Step N of M** and an estimated time for the step.

Ingredients are colour-coded on each step:

- 🟢 **Green** — ingredients introduced for the first time in this step.
- ⚫ **Black** — ingredients used in this step that appeared earlier.
- 🔘 **Grey (two columns)** — remaining ingredients not needed in this step.

Below the ingredient lists, the step instruction text and any tip notes are displayed.

Navigate with **←** (previous step) and **→** (next step). Press 🏠 to minimise the cook to
the welcome screen badge — the timer keeps running.

### 8.4 MEATER Probe as a Recipe Subprocess

If an AI recipe (or Ninja built-in recipe) includes a temperature target (`use_probe: true`
and a `target_temp_c`), a probe card appears on each relevant step:

```
┌────────────────────────────────────────────────┐
│  🌡️ Start MEATER Probe                         │
│  Target: 75 °C                                 │
│                              [Start MEATER Probe] │
└────────────────────────────────────────────────┘
```

Tap **Start MEATER Probe** to:

1. KCE finds the first available `cooking_session` entity (MEATER preferred).
2. Calls `kitchen_cooking_engine.start_simple_probe_cook` with the recipe target.
3. A live temperature badge appears in the recipe footer:
   `🌡️ 54 °C   75 °C target  [×]`

The probe session is a **subprocess of the recipe cook** — it is not a separate MEATER
probe cook. Temperature data is saved as part of the recipe cook history.

Tap **×** in the footer to detach the probe display (the probe session continues running
independently).

### 8.5 Rating a Cook

The final page asks for two ratings:

| Rating | Stars | Description |
|--------|-------|-------------|
| 😊 Ease | 1–5 | How easy was this recipe to follow? |
| 😋 Result | 1–5 | How good was the result? |

Both ratings must be filled in before you can save. Add any notes in the text field, then
tap the **✓** save button to store the cook in history and return to the welcome screen.

### 8.6 Running Multiple Parallel Cooks

You can start a second recipe cook while the first is in progress. The welcome screen shows
a badge for each active cook. Tap a badge to switch to that cook's step guide. All cook
timers run simultaneously.

---

## 9. Shelf Management

Shelf Management lets you track what you have at home so the AI can suggest recipes based
on your actual inventory.

### 9.1 Enabling Shelf Management

On the welcome screen, find the **🗄️ Shelf Management** settings card and toggle
**Enable Shelf Management** on. Once enabled, the cooking mode selector appears in the AI
Recipe Builder (see [Section 9.4](#94-cooking-modes-a--b--c)).

### 9.2 Adding and Removing Items

1. From the welcome screen go to an appliance → **AI Recipe Builder** →
   on the welcome card, tap **🗄️ Shelf** (or navigate directly if a shortcut is configured).
2. Tap **＋ Add Item**.
3. Enter an **Item name** (required) and optional **Quantity** (e.g. "500 g", "3 cans").
4. Select a **Location** (see [Section 9.3](#93-shelf-locations)).
5. Tap **Save**.

To remove an item, tap **Remove** next to it.

### 9.3 Shelf Locations

Items are grouped by location for easy scanning:

| Icon | Location |
|------|---------|
| 🧊 | Fridge |
| 🏺 | Larder / Pantry |
| ❄️ | Freezer |
| 🧂 | Spices & Seasonings |

### 9.4 Cooking Modes (A / B / C)

When shelf management is enabled, the AI Recipe Builder shows a cooking mode selector
before generating recipes:

| Mode | Label | Behaviour |
|------|-------|-----------|
| **A** | Ignore Shelf | Generate freely from selected ingredients (shelf not considered) |
| **B** | Cook Now | Use **only** what you currently have on your shelf + selected ingredients; AI avoids requiring anything you don't have |
| **C** | Cook Later | Generate the best recipe; missing ingredients are listed in a **Step 0 — Shopping & Preparation List** prepended to the instructions |

> **Tip:** Mode C is useful for meal planning. You get the recipe you want and an automatic
> shopping list for the missing items.

### 9.5 Post-Cook Shelf Update

After saving a recipe cook (on the rating page), KCE checks whether any recipe ingredients
match items on your shelf and offers a quick update:

1. A checklist of matching items appears. Check the items you used up.
2. Tap **Update Shelf** to remove the checked items from your shelf.
3. Tap **🛒 Add Depleted to Shopping List** to move un-checked items (things you're running
   low on but didn't check off) to the Shopping List and also push them to the HA native
   Shopping List.
4. Tap **Skip** to dismiss without changes.

---

## 10. Shopping List

The Shopping List is KCE's built-in list for tracking ingredients you need to buy.

### 10.1 Adding Items

Items are added automatically in two ways:

- **Mode C recipe generation** — missing ingredients are added as a Step 0 shopping list.
- **Post-cook shelf update** — tapping "Add Depleted to Shopping List" (see
  [Section 9.5](#95-post-cook-shelf-update)).

You can also add items manually via the Shopping List screen's add-item form (accessible
from the Shelf Management screen via **🛒 Shopping List**).

### 10.2 Checking Off Items

Each list item has a checkbox. Tap it to toggle between:

- **Need it** — item not yet purchased.
- **Got it** — item in your basket; item is shown with strikethrough and faded.

Tap **Clear Checked** to remove all checked items in one step.

### 10.3 Exporting to HA Shopping List

Tap **📤 Export to HA Shopping List** (shown when the list has unchecked items) to push
all unchecked items to your Home Assistant native `todo.shopping_list` entity via the
`todo.add_item` service.

- KCE looks for `todo.shopping_list` first; if absent it uses the first `todo.*` entity found.
- A toast shows how many items were pushed.
- If no HA todo entity is found, items remain in the KCE list with a notice.

This lets you share the shopping list with other HA users, view it in the HA mobile app,
or use a HA automation to send it to a messaging platform.

---

## 11. Cooked and Saved Recipes

### 11.1 Viewing Past Cooks

Tap **Cooked and Saved Recipes** on the welcome screen to open the history. Each card shows:

- Cook type (temperature-based, recipe, Ninja Combi, AI recipe)
- Date and duration
- Protein, cut, doneness (for temperature cooks)
- Recipe name (for recipe cooks)
- Temperature data: target, peak, after-rest, final
- Cooking method
- Ease and result ratings (⭐ 1–5)
- Notes
- **💾 Saved** badge on recipes saved for later without cooking

### 11.2 Saving a Recipe for Later

On the **fully generated recipe overview page** (step −1 of the recipe cook flow), tap
**💾 Save for Later**. The recipe is stored in Cooked and Saved Recipes with the note
*"Saved, not yet cooked"*. No ratings are required. You can restart it at any time.

### 11.3 Filtering the List

Use the two toggle buttons at the top of the Cooked and Saved Recipes screen:

- **Hide saved** — hide recipes that were saved for later but never cooked.
- **Hide cooked** — hide completed cooking sessions, showing only saved recipes.

Tap the button again to reveal that group.

### 11.4 Restarting a Previous Cook

Tap **🔄 Restart This Cook** (or **Starta om tillagning**) on any history card to restart:

- For **temperature cooks** — the same protein, cut, doneness, method, and data source are
  sent directly to the `start_cook` service. You are taken straight to the active cook view.
- For **recipe cooks** — restart the same recipe cook flow from the overview page.

### 11.5 Editing Notes

Tap **✏️ Edit Notes** on any history card to add or update notes. Changes save immediately.

### 11.6 Deleting a Cook

Tap **🗑️ Delete** and confirm to permanently remove the cook record.

---

## 12. Language and Measurement Settings

All settings are on the welcome screen in the bottom settings cards.

**Language**

| Option | Description |
|--------|-------------|
| 🇬🇧 English | All UI text in English |
| 🇸🇪 Svenska | All UI text in Swedish |
| 🇩🇰 Dansk | Panel UI, short catalog labels, and AI-generated recipe text in Danish |

Language changes apply immediately without a page reload. Danish uses the international
temperature-data tree unless you explicitly select the Swedish source. Long-form Danish
cut profiles and recipe research continue to fall back to English.

**Temperature Data Source**

| Option | Standard | Language |
|--------|----------|---------|
| 🇺🇸 International | USDA / FDA / Professional culinary | English doneness names |
| 🇸🇪 Svenska | Livsmedelsverket / Stekguiden.se | Swedish doneness names |

Both data trees are always available. The selected source determines which recommended
temperature ranges are shown as default.

**Measurement System**

| System | Volume | Weight | Temp |
|--------|--------|--------|------|
| 🇺🇸 US | tsp, tbsp, cup, fl oz | oz, lb | °F |
| 🇬🇧 UK | tsp, tbsp, ml, dl, L | g, kg | °C |
| 🇸🇪 Swedish | krm, tsk, msk, cl, dl, L | g, hg, kg | °C |
| 🇩🇰 Danish | ml, tsk, spsk, cl, dl, L | g, kg | °C |

All ingredient amounts in AI-generated recipes and on-screen displays are automatically
converted to the selected measurement system. This includes temperatures and ingredient
quantities in the **MEATER+** cut profile viewer, all target temperature
displays throughout the MEATER+ setup form, and doneness temperature hints.

---

## 13. Developer Services Reference

KCE registers the following HA services that can be called from automations, scripts, or
Developer Tools:

### `kitchen_cooking_engine.start_cook`

Start a temperature-monitored cook session.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `entity_id` | string | ✅ | Target cooking session sensor entity |
| `cut_id` | string | ✅ | EXP_TREE slug (e.g. `ribeye_steak`) |
| `doneness` | string | ✅ | e.g. `medium_rare`, `well_done`, `pulled` |
| `cooking_method` | string | ✅ | e.g. `oven_roast`, `pan_sear`, `grill` |
| `data_source` | string | | `international` (default) or `swedish` |

### `kitchen_cooking_engine.stop_cook`

Stop an active cook session.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `entity_id` | string | ✅ | Target entity |

### `kitchen_cooking_engine.start_rest`

Transition an active cook to the resting phase.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `entity_id` | string | ✅ | Target entity |

### `kitchen_cooking_engine.complete`

Mark a cook as complete and save to history.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `entity_id` | string | ✅ | Target entity |

### `kitchen_cooking_engine.set_notes`

Add or update notes for the active cook.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `entity_id` | string | ✅ | Target entity |
| `notes` | string | ✅ | Note text |

### `kitchen_cooking_engine.set_target`

Adjust the target temperature mid-cook.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `entity_id` | string | ✅ | Target entity |
| `target_temp` | integer | ✅ | New target in °C (30–100) |

### `kitchen_cooking_engine.start_simple_probe_cook`

Start a lightweight probe session (temperature-only, no protein/doneness selection).
Used internally by recipe cook subprocesses; also available for automations.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `entity_id` | string | ✅ | Target cooking session entity |
| `target_temp_c` | integer | ✅ | Target internal temperature in °C |
| `session_name` | string | | Display name (default: "Simple Probe Cook") |

### `kitchen_cooking_engine.start_multi_appliance_cook`

Start a cook session that spans multiple appliance entities simultaneously.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `entity_id` | list | ✅ | List of entity IDs |
| `recipe_id` | string or integer | ✅ | Recipe ID |
| `doneness` | string | ✅ | Doneness level |
| `cooking_method` | string | ✅ | Cooking method |

---

## 14. Troubleshooting

### Panel is blank or shows a white screen after navigating to `/kitchen-cooking`

This means the JS module failed to load or a JavaScript error crashed the LitElement render.
Steps to fix:

1. **Hard-reload** — Ctrl+Shift+R (Windows/Linux) or Cmd+Shift+R (Mac) to clear the browser cache.
2. **Restart Home Assistant** — a Marketplace or HACS update may not have applied fully.
3. **Check browser console** (F12 → Console) for error messages and report them as a GitHub issue.
4. **Clear site data** — DevTools → Application → Storage → Clear site data (clears `sessionStorage`).

### `type: custom:kitchen-cooking-card` shows "Custom element doesn't exist"

This card is registered automatically when the integration loads — no manual Lovelace resource
configuration is needed. If the error appears:

1. **Restart Home Assistant** — the JS module must be loaded at least once after installation.
2. **Hard-reload the browser** — the old (unregistered) element name may be cached.
3. Confirm the integration is installed and appears in **Settings → Devices & Services**.

### Panel shows "Reloading Kitchen Cooking Engine…" in a loop

This usually means a JavaScript error crashed the LitElement render. Check the browser
console (F12) for error messages. Common causes:

- Stale cache — hard-reload with Ctrl+Shift+R / Cmd+Shift+R.
- Marketplace/HACS update not fully applied — restart Home Assistant.
- Corrupt `sessionStorage` — open browser DevTools → Application → Storage → Clear site data.

### No appliances shown on the welcome screen

Go to **Settings → Devices & Services** and confirm at least one Kitchen Cooking Engine
entry exists. If not, add one (see [Section 3](#3-adding-appliances-first-time-setup)).

### The entry says "Retrying" or "Failed to set up"

Home Assistant retries a failed start on its own, and the entry card now gives the reason
instead of a generic failure. What the message means:

- **Panel asset is missing** — the panel file could not be regenerated, usually because a
  Marketplace or HACS update was interrupted. Reinstall the integration, then restart Home
  Assistant; the entry loads again on the next retry.
- **Panel registration failed** or **frontend data could not be regenerated** — normally
  temporary during startup. Let the retry run; if it persists, restart Home Assistant once
  and check the log line named in the message.
- **Unsupported appliance type** — this version cannot create the appliance the entry
  records. Remove the entry and add the appliance again.

### A service call fails with "Unknown cut_id" or "Cooking method … is not available"

`start_cook` validates what it is given and answers with the reason instead of quietly doing
nothing:

- **Unknown cut_id** — the slug must exist in the recipe library, for example `ribeye_steak`.
- **Cooking method … is not available** — the message lists the methods that cut supports;
  pass one of them (they come from the cut's own recipe file).
- **No cooking session sensor found** — the `entity_id` must be a Kitchen Cooking Engine
  cooking-session sensor; check the entity you target from the automation.

Correct the value and call the service again. A valid call returns success and the session
entity changes to `cooking`.

### MEATER probe shows `--` temperature (no reading)

- Take the probe out of its charger — the MEATER probe only transmits when out of the dock.
- Confirm the MEATER Bluetooth proxy is active and the `sensor.*_cooking_session` entity
  exists in HA Developer Tools.
- Ensure a cook has been started — the probe only reports temperature during an active session.

### AI recipe generation fails or hangs

- Confirm your conversation agent is properly configured in HA (test it in Developer Tools
  → Assist).
- Check the AI Agent ID in **AI Settings** — it should start with `conversation.`.
- If the primary agent is overloaded, set a **Backup Agent ID** in settings.
- The AI may rate-limit for heavy usage; the panel retries automatically.

### "No HA Shopping List found" when exporting

KCE requires a `todo.*` entity. Add the native **Shopping List** integration via
**Settings → Devices & Services → Add Integration → Shopping List**.

### Shelf items / shopping list disappeared after restart

Shelf and shopping list data is stored in `<config>/.storage/kitchen_cooking_engine_*.json`.
Check that the HA config directory is writable and not running out of disk space.

### Services not available in automations

Reload the integration: **Settings → Devices & Services → Kitchen Cooking Engine →
⋮ → Reload**. If services still don't appear, restart Home Assistant.

### Measurement conversions look wrong

Ensure the **Measurement System** setting matches your recipe source. US recipes use cups and
°F, Swedish recipes use `dl`/`msk`, and Danish recipes use `dl`/`spsk`. Changing the system
converts all displayed amounts in real time.


## 15. Standalone Android App (Alpha)

The `android/` directory contains the standalone MEATER Kitchen APK project
described in `docs/ANDROID_APP_TOR.md`.

### What is implemented

- **BLE scanning — all devices** — the scan shows every nearby BLE device. The MEATER+
  Block advertises as `"MEATER+"` and appears in the list with that name. Tap it, then press
  **Connect**. (No filtering needed — this is the same approach used by open-source BLE scanner
  apps such as `grgcmz/BLEScanner` and `santansarah/ble-scanner`, MIT-licensed.)
- **Known devices** — the app remembers each MEATER+ Block once you connect. On the next
  launch a **"Known devices"** section appears at the top with a direct **Connect** button
  (no scan required). A **Forget** button removes the entry.
- **Connect by MAC address** — fallback power-user field: type a full `XX:XX:XX:XX:XX:XX`
  address and connect directly without scanning.
- **Language switching (EN / SV)** — tap the **SV / EN** button on the main screen to toggle
  between English and Swedish. All native UI labels switch immediately: protein categories, cut
  names, doneness names, and every dashboard label (Tip / Spets, Ambient / Omgivning,
  Battery / Batteri, ETA / Beräknad tid, state names, etc.). Cut names and doneness names are
  bilingual in the cut files and pulled from `EXP_TREE` / `EXP_DONENESS_OPTIONS` — no separate
  translation table needed. Both names are stored when a cook is started so the probe card
  always shows the correct language even if you toggle mid-cook.
- **Cut selection and cook start (WebView panel)** — tap **Välj styckdel & starta tillagning** /
  **Select cut & start cook** on a probe card to open the full KCE cooking path. The app runs
  the **exact same `kitchen-cooking-panel.js`** that runs in Home Assistant — no HA server is
  needed. A mock `hass` object is injected so all API calls resolve silently and `callService`
  routes cook commands back to the native app via the `KceAndroid` JS bridge.
  The panel is served offline via `WebViewAssetLoader` (no CDN, no network) with LitElement
  bundled locally as `lit-element-bundle.js`. The panel opens directly at the MEATER cook path —
  no welcome or appliance screen is shown. On confirming a cook the bridge receives
  `cut_id / doneness / cooking_method / data_source` and hands off to the cooking engine.
- **Version label** — app version shown on the main screen for easier debug identification
- **GATT connect/disconnect** — connects to the MEATER+ Block (not cloud-connected)
- **Multi-probe support** — enumerates all MEATER service instances the Block exposes
  (up to 4 probe slots); each probe gets its own dashboard card
- **Temperature decode** — tip and ambient using verified formulas from ToR §4.1
- **Battery level** per probe
- **Cooking engine** — full port of the KCE ETA algorithm from `sensor.py`:
  - rate-based ETA using last 5 minutes of temperature history
  - acknowledgement-aware state machine: Idle → Cooking → Approaching → Ready to rest →
    Resting → Ready to serve → Done
  - if the user does not acknowledge the cook→rest or rest→done transition immediately, the
    APK falls back to ambient + inner-temperature heuristics to auto-advance safely
- **Background cooking** — a running cook is owned by a foreground service with an ongoing
  notification (cut, tip → target, state, ETA, reconnect status). The service owns the BLE link
  and reconnect loop, retries indefinitely, persists the session and shows the running cook again
  when the app returns. Manual Disconnect still clears the session and returns to the scan screen.
- **Adjusted target temperature** — fine-tune the target temperature and tap **Done adjusting**:
  the adjusted value stays on screen and is used by Start cook. The cut-selection draft survives
  screen rotation and leaving and reopening the cut screen.
- **Window insets** — the app draws edge-to-edge and pads its content below the status bar, above
  the navigation bar (gesture or 3-button) and above the keyboard. The WebView screens sit inside
  the same padded area, so buttons such as Start cook stay visible.
- **Android notifications** at key milestones per probe:
  - Cooking started
  - 5 minutes remaining (ETA-based)
  - Target reached / acknowledge start of rest
  - Rest complete / acknowledge done
  - notifications request Android notification permission and use sound + vibration on the phone
- **Cook history** — local JSON storage of completed sessions with notes
- **Multi-probe dashboard** — Compose UI with one card per active probe
- **In-app visual alerts** — the dashboard shows a prominent alert card for the latest cook event,
  and probe cards expose persistent **Acknowledge rest** / **Acknowledge done** actions while
  those transitions are pending

### What is not yet implemented (alpha gaps)

This is an **alpha-stage** app. All core ToR items are implemented; the following items
remain before a stable release:

- Runtime permission UX: permission screen is implemented; a system rationale dialog
  (shown when the user denies once) is not yet customised.
- Signed release APK: the CI workflow currently builds a debug APK only.
  Signed release builds require keystore setup (see `android/KEYSTORE_SETUP.md` for
  instructions when you're ready to publish to the Play Store or distribute signed APKs).
- End-to-end testing on a real device with a live MEATER+ Block: WebView cook path
  UI flow and BLE connect/read cycle have not been verified on real hardware in this
  branch.

### Build

```bash
cd android
./gradlew :app:assembleDebug
```

APKs are built on demand via the `build-apk` workflow (`workflow_dispatch` in GitHub Actions) and stored in the repo at `android/apk/`. Download the latest via the link in the main README.


---

*Kitchen Cooking Engine is open-source and community-supported. Found a bug or want a feature?
Open an issue at [github.com/R00S/meater-in-local-haos/issues](https://github.com/R00S/meater-in-local-haos/issues).*
