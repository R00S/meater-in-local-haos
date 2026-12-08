# Alternative Temperature Probes and Open Source Projects Research

**Created:** 2025-11-30  
**Updated:** 2026-12-08 — Chef iQ (built in since 2026.7), ThermoPro TP90x, Inkbird INT, Typhur Sync and ThermoWorks Cloud added; Combustion now points at the maintained fork (2026-04-29 — KCE compatibility table added; ThermoPro TempSpike added; no-integration section added)  
**Status:** Active reference — hardware research + KCE probe compatibility

This document covers:
1. **KCE Probe Compatibility** — which HA integrations expose sensors that work directly with Kitchen Cooking Engine's "Temperature Probe" appliance type (no code changes required).
2. **Alternative hardware research** — probe hardware options and open-source projects explored during development.

---

## KCE Probe Compatibility

KCE's "Temperature Probe" appliance type subscribes to up to three plain `sensor.*` entities and reads only `state.state` as a numeric temperature (°C or °F) or battery percentage.  
**Any HA integration that exposes a numeric temperature sensor is compatible — no device-class requirements, no attributes, no manufacturer-specific conventions.**

### How to configure

When adding a **Temperature Probe** appliance in **Settings → Devices & Services → Kitchen Cooking Engine**, fill in:

| Field | Description |
|-------|-------------|
| **Tip Temperature Entity** | Required. Any `sensor.*` whose state is a numeric temperature. |
| **Ambient Temperature Entity** | Optional. Used for ETA calculation and the temperature graph. |
| **Battery Level Entity** | Optional. Any `sensor.*` whose state is a numeric percentage. |

### Compatible Home Assistant integrations

#### Built-in HA integrations (zero extra installs)

| Integration | Connection | Tip entity pattern | Ambient entity | Battery entity | Notes |
|-------------|-----------|-------------------|----------------|----------------|-------|
| **[MEATER](https://www.home-assistant.io/integrations/meater/)** | Cloud | `sensor.*_internal` (°C) | `sensor.*_ambient` (°C) | ❌ | Requires MEATER Block/app + MEATER Cloud account |
| **[INKBIRD](https://www.home-assistant.io/integrations/inkbird/)** | Local BLE | `sensor.*_probe_1` … `_probe_N` (°C or °F) | ❌ | ⚠️ model-dependent | IBT-2X, IBT-4XS, IBT-6XS (2/4/6 wired probes) |
| **[ToGrill](https://www.home-assistant.io/integrations/togrill/)** | Local BLE | `sensor.*_temperature` per probe (°C) | ❌ | ✅ `sensor.*_battery` | Rubicson Pro-05 + many OEM/rebrand devices sharing the ToGrill BLE protocol |
| **[Govee BLE](https://www.home-assistant.io/integrations/govee_ble/)** | Local BLE | `sensor.*_probe_N_temperature` (°C) | ❌ | ✅ | H5191, 5181–5185, 5198 (multi-probe wired units) |
| **[ThermoWorks Smoke](https://www.home-assistant.io/integrations/thermoworks_smoke/)** | Cloud (WiFi Gateway) | `sensor.*_probe_1` / `_probe_2` (**°F only**) | ❌ | ❌ | Set KCE Measurement System to US (°F) |
| **[ThermoPro TempSpike](https://www.home-assistant.io/integrations/thermopro/)** | Local BLE | `sensor.*_temperature` (°C) — check exact name in HA device page after discovery | ❌ | ✅ | TP960, TP962 Twin, TP970 TempSpike Plus; auto-discovered when Bluetooth integration is enabled |
| **[Chef iQ](https://www.home-assistant.io/integrations/chef_iq/)** | Local BLE (passive) | `sensor.*_food_temperature` (°C) | `sensor.*_ambient_temperature` (°C) | ✅ `sensor.*_battery` | CQ60 (the config-flow page also lists CQ50); in core since HA 2026.7. Read-only and passive — no target setting, and readings stop when the probe sleeps on its dock |

#### HACS integrations

| Integration | Connection | Tip entity pattern | Ambient entity | Battery | Notes |
|-------------|-----------|-------------------|----------------|---------|-------|
| **[Combustion Inc](https://github.com/raww/homeassistant-combustion)** | Local BLE | `sensor.*_core_temperature` (°C) | `sensor.*_ambient_temperature` (°C) | ❌ binary only | 8-sensor predictive probe; open official BLE protocol. Use this maintained fork, not `legrego`: the upstream release fails to install on HA 2026.3+ (Python 3.14 drops `bitstring`), while the fork also matches passive-only proxies, stops the advertisement parser from freezing HA and adds Grill Gauge, repeater and optional control entities |
| **[ha-thermopro-meat](https://github.com/vitalybibikov/ha-thermopro-meat)** | Local BLE | `sensor.*_temperature` — check exact name in HA device page | ❌ | ✅ | Extends ThermoPro built-in to cover TP902, TP920, TP25W, TP904, and other multi-probe wired models not included in the official integration. One commit, so treat it as a starting point rather than a maintained integration |
| **[ThermoPro TP90X](https://github.com/melounusaty/thermopro-tp90X-home-assistant)** | Local BLE | `sensor.*_probe_1` / `_probe_2` | ❌ | ✅ `sensor.*_battery` | TP902 (confirmed), TP920 (confirmed), TP904 (experimental — packet handling not yet validated on hardware). Also exposes units, audible alarm, per-probe min/max numbers and snooze. Built on `petrkr/thermopro-tp902` plus `dermdaly/thermopro-tp90x`; 78 commits, HACS-ready |
| **[Inkbird INT](https://github.com/zampix1/ha-inkbird-int14)** | Local BLE, optional Tuya LAN, optional read-only cloud history | `sensor.*` per probe channel (meat and ambient) | ✅ | ✅ | In the default HACS catalog. INT-14-BW is the tested baseline (4 probes, 8 temperatures, full local controls); INT-14S-BW and INT-12E-BW are community-validated BLE, INT-11I-B one probe. The earlier IBT-2X/4XS/6XS models stay on the built-in INKBIRD integration |
| **[Typhur Sync](https://github.com/miguelcaravantes/ha-typhur-sync-gold-ble)** | Local BLE | `sensor.*` per probe | ❌ | ✅ | Sync One (WT01), Dual (WT03), Gold Quad (WT04), Gold Dual (WT05), Gold Lite (WT10) — all reported tested. Custom HACS repository. Works without the vendor cloud, which is what makes it possible at all |
| **[ThermoWorks Cloud](https://github.com/a2hill/ha-thermoworks-cloud)** | Cloud (ThermoWorks account) | `sensor.*` per probe | ❌ | ✅ | Smoke, Node, ThermaData and RFX through the `thermoworks-cloud` library. Not local, and the default 1 800 s scan interval must be lowered to 30–60 s. `GizmoGoody/ha-thermoworks-cloud` is an active fork with 0.3.0-dev builds |
| **[ThermoMaven / Auros](https://github.com/kingchddg901/ha-thermomaven)** | Cloud (AWS IoT MQTT) | `sensor.*` per probe and zone | ❌ | ✅ | WT line (P1/WT11 tested). Uses the same cloud API as the vendor app, so a protocol change breaks it; the author calls it a scratch-an-itch project |
| **[Aicooking / "BBQ Star"](https://github.com/PeterSR/homeassistant-aicooking-bbq)** | Local BLE | `sensor.*` per probe | ❌ | ✅ | Cheap unbranded BBQ probes that share the Aicooking firmware; auto-discovered, no MAC hunting |

#### Via ESPHome (ESP32 required as BLE proxy)

| Integration / Component | Devices | Tip entity pattern | Ambient | Battery | Notes |
|------------------------|---------|-------------------|---------|---------|-------|
| **[iGrill / Weber](https://github.com/bendikwa/esphome-igrill)** | iGrill mini, V2, V202, V3; Weber Pulse 1000/2000 | `sensor.*_temp_probe_1` … `_4` (°C or °F) | ❌ | ✅ `sensor.*_battery` | ESP32 bridges the exclusive BLE connection |
| **Generic BLE probes via ESPHome `ble_client`** | Any BLE probe with a community-reversed protocol | Custom sensor name (°C or °F) | Custom sensor name | Optional | Covers no-name and rebrand units: AT-02, generic AliExpress BBQ probes, etc. |
| **[esphome-thermopro90x](https://github.com/dermdaly/esphome-thermopro90x)** | ThermoPro TP901, TP902, TP904 | `sensor.probe_1_temperature` / `_2` | ❌ (probe tip only) | ✅ `sensor.battery` | Plain ESPHome YAML (not an external component), tested on a TP904 with an ESP32-S3. Reproduces the whole device: Target/Range alarms written back to the thermometer, backlight, snooze, unit switch and firmware readout, plus STL files for a printed case. Auto-discovery filters on the advertisement name `TP904`, so other models need that filter and `tp90x_probe_count` adjusted |
| **[inkbird-bw-ble](https://github.com/paul43210/inkbird-bw-ble)** | Inkbird INT-12-BW, INT-14-BW | `sensor.*` per probe (tip and ambient) | ✅ | ✅ | The repo is really three things: a protocol write-up, the reverse-engineered auth handshake (`Idt34Helper`, shared across the INT/IBT/BBQ family) and a working ESPHome bridge. Running in production for weeks, but only one BLE central can connect, so the phone app is locked out during a cook |
| **[Meatmeet-S-Pro-ESPhome](https://github.com/makerwolf/Meatmeet-S-Pro-ESPhome)** | Meatmeet S Pro (6 zones) | `sensor.*_zone_1` … `_5` | ✅ grip/ambient | ✅ | Five zone probes at 0.01 °C plus an integer ambient channel; installs as a remote ESPHome package with only the MAC as a substitution |

### Notes on ToGrill / OEM rebrand devices

The HA `togrill` integration explicitly documents: *"Many ToGrill compatible devices exist from many different vendors."*  
The ToGrill BLE protocol is used by a large number of cheap BBQ thermometers manufactured in China and sold under many brand names (Rubicson being the confirmed tested device).  
If you have an unbranded BBQ thermometer that is not discovered by INKBIRD or Govee BLE, try the ToGrill integration — it covers the widest range of OEM rebrand hardware.

### Notes on unbranded / no-name probes

For any BLE probe whose manufacturer's HA integration does not yet exist, the ESPHome `ble_client` route is the fallback:
1. Flash an ESP32 with an ESPHome firmware that reads your probe's BLE characteristics.
2. The resulting `sensor.*` entity works identically with KCE.
3. Community reverse-engineering projects exist for many popular cheap BBQ probes (AT-02, the ThermoPro TP90x family, and various AliExpress-sold units).

### The ThermoPro TP90x family has two independent routes

`dermdaly/thermopro-tp90x` is a Python BLE library for the TP901/TP902/TP904 family, built on the earlier `petrkr/thermopro-tp902` decode, and the HACS integration above embeds it. `dermdaly/esphome-thermopro90x` is a separate ESPHome YAML that drives the same commands over `ble_client` without Python at all, and it is the more complete of the two — it writes alarms, backlight, snooze and units back to the device, which the HACS integration only partly does.

Their TP904 confidence differs, and the difference is worth knowing before choosing: the ESPHome author developed and tested against a real TP904, while the HACS integration still marks TP904 experimental because its temperature packet handling was never verified on hardware. On a TP902 the opposite is true — that is the HACS integration's confirmed model.

### Probes without a Home Assistant integration

The following brands are commonly searched for but have **no HA integration** as of December 2026. They cannot be used with KCE.

Typhur Sync used to be on this list and is not any more: the vendor still offers no API and took the 2025 `typhur_aio` cloud client down on request, but a local BLE integration now covers five Sync models — see the HACS table above.

| Brand | Status | Notes |
|-------|--------|-------|
| **MeatStick (V)** | ❌ No integration | Manufacturer announced HA integration is in development but nothing has been released as of December 2026. |
| **Weber Connect Smart Grilling Hub** | ❌ No integration | Cloud-only with encrypted traffic, no local API. *(Note: Weber iGrill and Weber Pulse are supported via ESPHome — see table above. The Connect Hub is a different product line.)* |
| **GrillGo** | ❌ No integration found | No HA integration or community component found. If your GrillGo/GrillBot exposes a `sensor.*` entity via another route (MQTT, ESPHome), it would work with KCE — but no direct integration is known. |
| **Nod Smart** | ❌ No integration found | No HA integration or community component found. |

---

## Current Situation (original research context)

> **Important:** MEATER+ temperature data is already flowing into Home Assistant via BLE client. The hardware integration works. What's missing is the **MEATER app functionality** - guided cooking features, protein presets, doneness levels, cooking methods, and notifications.

---

## Executive Summary

Given that MEATER+ → Home Assistant data flow already works, the primary need is **cooking management software** to replicate MEATER app features:

### 🌟 PRIMARY SOLUTION: Grill Buddy + Existing MEATER Data

**Grill Buddy** ([`jeroenterheerdt/grillbuddy`](https://github.com/jeroenterheerdt/grillbuddy)) is a Home Assistant integration that provides MEATER app-like functionality:

- ✅ Works with **existing MEATER+ temperature sensors** in Home Assistant
- ✅ Protein presets with specific cuts (beef, pork, fish, poultry, lamb, game)
- ✅ 6 doneness levels (rare, medium-rare, medium, medium-well, well-done, pulled)
- ✅ Target temperature per probe
- ✅ Time-to-target predictions
- ✅ Goal reached notifications
- ✅ Out-of-range alerts
- ✅ **No additional hardware needed**

### Alternative Hardware Options (If Switching Probes)

1. **Combustion Inc Predictive Thermometer** - Fully open, documented BLE protocol with official SDKs
2. **iGrill/Weber Thermometers** - Working ESPHome integration (`esphome-igrill`)
3. **Inkbird BLE Thermometers** - Native Home Assistant support

---

## Part 1: Alternative BLE Temperature Probes

### 1. Combustion Inc Predictive Thermometer 🌟🌟🌟 (HIGHLY RECOMMENDED)

**Why This is the Best Alternative:**
- **Fully open, officially documented BLE protocol** - No reverse engineering needed!
- **Official SDKs provided** (iOS, Android, Python)
- **Working Home Assistant integration** exists
- **8 temperature sensors** in one probe (internal + surface gradients)
- **Predictive cooking** with machine learning for cook time estimation
- **MeatNet** for extended range via boosters/displays

**Official Documentation & SDKs:**
- **BLE Protocol Spec:** [`combustion-inc/combustion-documentation`](https://github.com/combustion-inc/combustion-documentation)
- **iOS SDK:** [`combustion-inc/combustion-ios-ble`](https://github.com/combustion-inc/combustion-ios-ble)
- **Android SDK:** [`combustion-inc/combustion-android-ble`](https://github.com/combustion-inc/combustion-android-ble)
- **Python SDK:** [`combustion-ble`](https://pypi.org/project/combustion-ble/) (via Bleak library)

**Home Assistant Integration:**
- **GitHub:** [`legrego/homeassistant-combustion`](https://github.com/legrego/homeassistant-combustion)
- **Features:**
  - Temperature sensors for all 8 probe points
  - Battery status
  - Works directly with probe or via MeatNet repeaters
  - Auto-discovery in Home Assistant

**Comparison to MEATER:**

| Feature | MEATER | Combustion Inc |
|---------|--------|----------------|
| BLE Protocol | Proprietary, undocumented | **Open, fully documented** |
| Official SDKs | None | iOS, Android, Python |
| Home Assistant Integration | Cloud-only (official) | **Local BLE integration** |
| Temperature Sensors | 2 (tip + ambient) | **8 (gradient mapping)** |
| Predictive Cooking | Yes | Yes (with ML) |
| Range Extension | Block required | Boosters, Displays |
| Developer-Friendly | No | **Very Yes** |

**Why Choose Combustion Inc:**
This is the most viable alternative because:
1. The manufacturer **wants** developers to integrate their devices
2. No reverse engineering required - protocol is MIT licensed
3. Python SDK works with any platform (Raspberry Pi, ESP32 via MicroPython, etc.)
4. Home Assistant integration already exists and works

---

### 2. iGrill / Weber Thermometers

**Why This is Promising:**
- **Working ESPHome integration exists**: [`bendikwa/esphome-igrill`](https://github.com/bendikwa/esphome-igrill)
- BLE protocol has been reverse-engineered and documented
- Same single-connection limitation as MEATER can be bypassed with ESP32 proxy
- Actively maintained with regular updates

**Supported Models:**
- ✅ iGrill mini
- ✅ iGrill V2
- ✅ iGrill V3
- ✅ Weber Pulse 1000
- ✅ Weber Pulse 2000

**Integration Method:**
```yaml
external_components:
  - source: github://bendikwa/esphome-igrill@v1.2

esp32_ble_tracker:

ble_client:
  - mac_address: 70:91:8F:XX:XX:XX
    id: igrill_device

sensor:
  - platform: igrill
    ble_client_id: igrill_device
    temperature_probe1:
      name: "iGrill temp probe 1"
    battery_level:
      name: "iGrill battery"
```

**Key Insight:** The `esphome-igrill` component shows how to properly implement a BLE client that:
- Handles connection authorization
- Reads multiple temperature probes
- Reports battery level
- Uses ESPHome's `ble_client` platform

This could serve as a reference for improving our MEATER implementation.

---

### 2. Inkbird BLE Thermometers

**Why This is Promising:**
- Multiple open-source projects available
- Protocol is simpler than MEATER
- Direct Home Assistant integration available
- ESP32 solutions already exist

**Available Integrations:**

#### a) `satrik/esp32_ble_inkbird`
- GitHub: https://github.com/satrik/esp32_ble_inkbird
- ESP32 web server for Inkbird BBQ thermometers
- Detects probes, shows battery, web interface
- Actively maintained

#### b) `runningtoy/InkBird_BLE2MQTT`
- ESP32 bridge from Inkbird BLE to MQTT
- Integrates with Home Assistant via MQTT

#### c) `Bluetooth-Devices/inkbird-ble`
- Python library for parsing Inkbird BLE data
- MIT License, actively maintained
- Works with Home Assistant BLE Monitor

**Supported Models:**
- IBT-2X, IBT-4XS, IBT-6XS, IBT-8XS
- IBT-11P-B, IBT-11I-B
- Most BLE-enabled Inkbird models

**Key Insight:** ESPHome natively supports Inkbird IBS-TH1/TH2 sensors. The BBQ thermometer models use similar protocols and have community-developed solutions.

---

### 3. ThermoPro BLE Thermometers

**Models:**
- TempSpike
- TempSpike Pro
- Various Wi-Fi models

**Status:** Less community support than iGrill/Inkbird, but some hobbyist projects exist.

---

### 4. MeatStick

**Status:** Limited open-source support. Protocol is proprietary and less documented than iGrill/Inkbird.

---

## Part 2: Open Source Temperature Monitoring Projects

These projects provide temperature monitoring without needing to reverse-engineer BLE protocols. They use wired probes (thermistors/thermocouples) with open hardware. While many focus on outdoor cooking, they can be adapted for kitchen use.

### 1. HeaterMeter

**GitHub:** https://github.com/HeaterMeter/HeaterMeter  
**Platform:** Raspberry Pi

**Features:**
- Reads temperatures from thermistor/thermocouple probes
- Web interface with logging and graphing
- Alarm notifications via email/SMS
- No third-party cloud dependencies
- Full documentation and kits available

**Why Consider:**
- Proven, mature project (years of development)
- Large community
- Works with any thermocouple/thermistor probes
- Can be integrated with Home Assistant

---

### 2. PiFire

**GitHub:** https://github.com/nebhead/PiFire  
**Platform:** Raspberry Pi  
**Language:** Python/JavaScript

**Features:**
- Smart Wi-Fi enabled controller for pellet smokers
- Wireless control and temperature plotting
- Modern web interface
- Designed for Traeger pellet grills (adaptable)
- Active Discord community

**Topics:** `bootstrap`, `chartjs`, `flask`, `html`, `javascript`, `python`, `raspberry-pi`, `smoker-grill`

---

### 3. PitmasterPi

**GitHub:** https://github.com/justindean/PitmasterPi  
**Platform:** Raspberry Pi  
**Language:** Python

**Features:**
- Automated BBQ temperature controller
- DevOps-style automation for grilling
- Docker support
- Modular code, easily extendable
- Open access for tweaks and integrations

---

### 4. PitmasterIOT

**GitHub:** https://github.com/RyanOC/PitmasterIOT  
**Platform:** ESP32

**Features:**
- IoT-powered grill and food temperature monitoring
- Real-time data with web dashboard
- **MQTT support for Home Assistant integration**
- Fan control for temperature management
- Simple and affordable

**Why Consider:** ESP32-based like our project, uses MQTT for HA integration.

---

### 5. BBQ Buddy

**GitHub:** https://github.com/skyeperry1/BBQ-Buddy

**Features:**
- Multi-probe monitoring
- Web-based visualizations
- Under active development
- Fully open source

---

## Part 3: Cooking Management & Guided Cook Functionality

This section specifically addresses the MEATER app's guided cook functionality and alternatives that provide similar features for setting up cooks with different cooking methods and doneness levels.

### What the MEATER App Provides

The MEATER app offers comprehensive guided cooking with:

| Feature | Description |
|---------|-------------|
| **Meat Selection** | Beef (steak cuts, roasts), Pork (chops, roasts), Chicken (whole, breast, thigh), Fish, Lamb, Game |
| **Cut Selection** | Specific cuts within each meat type (ribeye, sirloin, brisket, pork butt, etc.) |
| **Doneness Levels** | Rare, Medium-Rare, Medium, Medium-Well, Well-Done, Pulled (varies by meat type for food safety) |
| **Cooking Methods** | Oven, Stove-top, Air Fryer, Grill, Smoker, Sous-vide, Pan-sear, Roasting, Braising |
| **Cook Time Estimation** | Predicts when meat will reach target temperature |
| **Rest Time Calculation** | Accounts for carryover cooking during rest |
| **Step-by-Step Guidance** | Real-time instructions during the cook |
| **Master Class Recipes** | Expert-driven cooking tutorials |

---

### Kitchen Cooking Methods Reference

For a complete MEATER-like experience, the system must support these kitchen cooking methods:

| Cooking Method | Description | Typical Use Cases | Temperature Range |
|----------------|-------------|-------------------|-------------------|
| **Oven Roasting** | Dry heat cooking in enclosed oven | Roasts, whole poultry, casseroles | 150-230°C (300-450°F) |
| **Oven Baking** | Gentle dry heat for even cooking | Fish fillets, chicken breasts | 175-200°C (350-400°F) |
| **Stove-top Pan Fry** | Direct heat in pan with oil | Steaks, chops, fish fillets | High heat |
| **Stove-top Pan Sear** | High heat for crust, then finish | Steaks (sear + oven finish) | Very high heat |
| **Stove-top Sauté** | Quick cooking with movement | Vegetables, thin cuts | Medium-high heat |
| **Stove-top Braising** | Slow cooking in liquid | Tough cuts, stews | Low heat, long time |
| **Stove-top Poaching** | Gentle cooking in liquid | Fish, eggs, chicken breast | 70-82°C (160-180°F) |
| **Air Fryer** | Rapid hot air circulation | Chicken, fish, vegetables | 175-200°C (350-400°F) |
| **Sous Vide** | Precision water bath cooking | All proteins, eggs | Precise temp (varies) |
| **Slow Cooker** | Low, slow moist heat | Stews, pulled meats, roasts | Low: 85°C, High: 150°C |
| **Pressure Cooker** | High-pressure steam cooking | Tough cuts, beans, stocks | 115-120°C (240-250°F) |
| **Grill** | Direct radiant heat | Steaks, burgers, vegetables | High heat |
| **Smoker** | Low heat with smoke | Brisket, ribs, pork shoulder | 95-135°C (200-275°F) |

---

### Comprehensive Temperature Reference by Protein and Cut

For any cooking management system to properly replicate MEATER app functionality, it must support the following protein types, cuts, and doneness levels:

#### Beef Cuts and Target Temperatures

| Cut Type | Rare | Medium-Rare | Medium | Medium-Well | Well-Done | Pulled/Braised |
|----------|------|-------------|--------|-------------|-----------|----------------|
| **Steaks (Ribeye, Sirloin, Strip, Filet)** | 49-52°C (120-125°F) | 54-57°C (130-135°F) | 60-63°C (140-145°F) | 66-68°C (150-155°F) | 71°C+ (160°F+) | N/A |
| **Roasts (Prime Rib, Tenderloin)** | 49-52°C | 54-57°C | 60-63°C | 66-68°C | 71°C+ | N/A |
| **Pot Roast (Chuck, Shoulder)** | N/A | N/A | N/A | N/A | N/A | 90-96°C (195-205°F) |
| **Brisket** | N/A | N/A | N/A | N/A | N/A | 90-96°C (195-205°F) |
| **Short Ribs** | N/A | N/A | N/A | N/A | N/A | 90-96°C (195-205°F) |
| **Ground Beef (Burgers)** | ⚠️ | ⚠️ | 71°C (160°F) min | 71°C+ | 71°C+ | N/A |

*⚠️ USDA recommends 160°F minimum for ground beef for food safety*

#### Pork Cuts and Target Temperatures

| Cut Type | Medium | Medium-Well | Well-Done | Pulled/BBQ |
|----------|--------|-------------|-----------|------------|
| **Chops, Tenderloin** | 63°C (145°F) + rest | 66°C (150°F) | 71°C (160°F) | N/A |
| **Loin Roast** | 63°C (145°F) + rest | 66°C (150°F) | 71°C (160°F) | N/A |
| **Pork Shoulder/Butt** | N/A | N/A | N/A | 90-96°C (195-205°F) |
| **Pork Belly** | N/A | N/A | 71°C (160°F) | 90°C (195°F) for tender |
| **Ribs (Baby Back, Spare)** | N/A | N/A | N/A | 90-96°C (195-205°F) |
| **Ham** | N/A | N/A | 63°C (145°F) fresh, 60°C (140°F) pre-cooked | N/A |
| **Ground Pork** | ⚠️ 71°C (160°F) min | 71°C+ | 71°C+ | N/A |

#### Poultry - Chicken & Turkey

| Cut Type | Safe Minimum | Recommended |
|----------|--------------|-------------|
| **Whole Chicken/Turkey** | 74°C (165°F) | 74-77°C (165-170°F) |
| **Breast** | 74°C (165°F) | 74°C (165°F) - avoid overcooking |
| **Thighs, Legs, Wings** | 74°C (165°F) | 77-82°C (170-180°F) for tender texture |
| **Ground Poultry** | 74°C (165°F) | 74°C (165°F) |

*Note: Poultry does not have doneness levels - always cook to safe minimum*

#### Fish & Seafood

| Fish Type | Medium-Rare | Medium | Well-Done/Safe |
|-----------|-------------|--------|----------------|
| **Salmon (fillet, steak)** | 49-52°C (120-125°F) | 54-57°C (130-135°F) | 63°C (145°F) |
| **Tuna (steak)** | 43-49°C (110-120°F) seared | 52-54°C (125-130°F) | 63°C (145°F) |
| **White Fish (Cod, Halibut, Bass)** | N/A | 54-57°C (130-135°F) | 63°C (145°F) |
| **Swordfish** | N/A | 54-57°C (130-135°F) | 63°C (145°F) |
| **Shrimp, Lobster** | N/A | N/A | 63°C (145°F) - until opaque |
| **Shellfish (Mussels, Clams)** | N/A | N/A | Until shells open |

*Note: Sushi-grade fish may be served raw; otherwise USDA recommends 145°F*

#### Lamb Cuts and Target Temperatures

| Cut Type | Rare | Medium-Rare | Medium | Medium-Well | Well-Done |
|----------|------|-------------|--------|-------------|-----------|
| **Leg of Lamb** | 49-52°C | 54-57°C | 60-63°C | 66-68°C | 71°C+ |
| **Rack of Lamb** | 49-52°C | 54-57°C | 60-63°C | 66-68°C | 71°C+ |
| **Lamb Chops** | 49-52°C | 54-57°C | 60-63°C | 66-68°C | 71°C+ |
| **Lamb Shoulder** | N/A | N/A | N/A | N/A | 90-96°C (pulled) |
| **Ground Lamb** | ⚠️ 71°C min | ⚠️ 71°C min | 71°C+ | 71°C+ | 71°C+ |

#### Game Meats

| Meat Type | Medium-Rare | Medium | Well-Done |
|-----------|-------------|--------|-----------|
| **Venison (steaks)** | 54-57°C | 60-63°C | 71°C+ |
| **Venison (roasts)** | 54-57°C | 60-63°C | 71°C+ |
| **Duck Breast** | 54-57°C (pink) | 60-63°C | 71°C+ |
| **Wild Boar** | N/A | 63°C (145°F) min | 71°C+ |

#### Vegetables (Kitchen Cooking)

| Vegetable | Cooking Method | Target Temperature/Time | Notes |
|-----------|----------------|------------------------|-------|
| **Potatoes (baked)** | Oven | 93-98°C (200-210°F) internal | Fork-tender |
| **Potatoes (roasted)** | Oven/Air Fryer | Until golden, 200°C (400°F) oven | 25-35 min |
| **Root Vegetables (carrots, parsnips)** | Oven/Air Fryer | Until tender | 20-30 min at 200°C |
| **Corn on the cob** | Boil/Steam/Grill | Until tender | 10-15 min boil, 15-20 grill |
| **Bell Peppers** | Roast/Sauté | Until softened or charred | 10-15 min |
| **Mushrooms** | Sauté/Roast | Until caramelized | 8-12 min |
| **Zucchini/Squash** | Sauté/Roast/Air Fryer | Until tender | 8-15 min |
| **Asparagus** | Roast/Sauté/Steam | Until tender-crisp | 5-10 min |
| **Broccoli** | Steam/Roast/Air Fryer | Until bright green, tender | 5-8 min steam, 12-15 roast |
| **Brussels Sprouts** | Roast/Air Fryer | Until golden, tender | 20-25 min at 200°C |
| **Cauliflower** | Roast/Steam/Air Fryer | Until tender | 15-20 min |

---

### Doneness Levels Summary

Any guided cook system should support at minimum these doneness levels:

| Level | Description | Typical Temperature Range |
|-------|-------------|---------------------------|
| **Rare** | Cool red center | 49-52°C (120-125°F) |
| **Medium-Rare** | Warm red center | 54-57°C (130-135°F) |
| **Medium** | Warm pink center | 60-63°C (140-145°F) |
| **Medium-Well** | Slightly pink center | 66-68°C (150-155°F) |
| **Well-Done** | No pink, fully cooked | 71°C+ (160°F+) |
| **Pulled/Braised** | Collagen breakdown, shreddable | 90-96°C (195-205°F) |

---

### Cooking Method + Protein Combinations

The MEATER app adjusts timing and guidance based on cooking method. Key combinations:

| Protein | Oven Roast | Pan Sear | Air Fryer | Sous Vide | Braise/Slow Cook |
|---------|------------|----------|-----------|-----------|------------------|
| **Beef Steak** | ✅ | ✅ | ✅ | ✅ | ❌ |
| **Beef Roast** | ✅ | ❌ | ❌ | ✅ | ✅ (pot roast) |
| **Pork Chops** | ✅ | ✅ | ✅ | ✅ | ❌ |
| **Pork Shoulder** | ✅ (slow) | ❌ | ❌ | ✅ | ✅ |
| **Chicken Breast** | ✅ | ✅ | ✅ | ✅ | ❌ |
| **Chicken Thighs** | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Whole Chicken** | ✅ | ❌ | ✅ | ❌ | ❌ |
| **Salmon Fillet** | ✅ | ✅ | ✅ | ✅ | ❌ |
| **White Fish** | ✅ | ✅ | ✅ | ✅ | ❌ |
| **Lamb Chops** | ✅ | ✅ | ✅ | ✅ | ❌ |
| **Lamb Shoulder** | ✅ (slow) | ❌ | ❌ | ✅ | ✅ |

---

### Grill Buddy for Home Assistant 🌟 (Best Alternative for Guided Cooks)

**GitHub:** https://github.com/jeroenterheerdt/grillbuddy  
**Type:** Custom Home Assistant Integration (HACS)

**Current Features:**

| MEATER Feature | Grill Buddy Equivalent |
|----------------|----------------------|
| Meat & Doneness Presets | ✅ Protein presets (beef, pork, chicken, fish) with doneness levels |
| Doneness Levels | ✅ Rare, Medium-Rare, Medium, Medium-Well, Well-Done |
| Specific Cut Selection | ✅ Supports different cuts (ribeye, brisket, chicken breast, etc.) |
| Target Temperature | ✅ Set specific target temperature per probe |
| Cook Time Estimation | ✅ "Time to target" prediction with countdown |
| Goal Reached Notification | ✅ Status changes from "goal_not_reached" to "goal_reached" |
| Temperature Range Monitoring | ✅ Monitor within specific ranges |
| Out-of-Range Alerts | ✅ Notifications when temp falls outside limits |
| Multiple Probes | ✅ Supports multiple probe sensors |

**Presets Available:**
- **Proteins:** Beef, Pork, Chicken, Fish, Lamb, and more
- **Cuts:** Steak (ribeye, sirloin, filet), brisket, pork shoulder, tenderloin, chicken breast/thighs, salmon, etc.
- **Doneness:** Rare, Medium-Rare, Medium, Medium-Well, Well-Done
- **Special modes:** Pulled/BBQ (195-205°F for collagen breakdown)
- **Planned additions:** Hot smoke (52-80°C), Cold smoke (20-30°C), BBQ smoke (102-110°C)

**Setup with Any Probe:**
```yaml
# Example automation for goal reached
alias: Grill Buddy Steak Done
trigger:
  - platform: state
    entity_id: sensor.grill_buddy_steak
    attribute: Status
    from: goal_not_reached
    to: goal_reached
action:
  - service: notify.mobile_app
    data:
      message: "Your steak is ready!"
```

**Installation:**
1. Install via HACS (search "Grill Buddy")
2. Add integration in Home Assistant
3. Configure probes via sidebar panel
4. Select protein type, cut, and doneness
5. Build automations for notifications

---

### Comparison: MEATER App vs Grill Buddy

| Feature | MEATER App | Grill Buddy |
|---------|------------|-------------|
| Meat type selection | ✅ Extensive | ✅ Extensive (beef, pork, chicken, fish, lamb) |
| Specific cut selection | ✅ Yes | ✅ Yes (ribeye, tenderloin, shoulder, etc.) |
| Doneness levels | ✅ 6 levels | ✅ 6 levels (rare, medium-rare, medium, medium-well, well, pulled) |
| Cooking method selection | ✅ Oven/Stove/Air Fryer/Sous Vide | ❌ Not applicable (hardware agnostic) |
| Time estimation | ✅ Yes | ✅ Yes ("Time to target") |
| Rest time calculation | ✅ Yes | ❌ Not yet (can be added via HA automation) |
| Step-by-step guidance | ✅ Yes | ❌ Not yet |
| Multiple probes | ✅ With MEATER Block | ✅ Yes |
| Works with any probe | ❌ MEATER only | ✅ Any HA sensor |
| Fish/Seafood support | ✅ Yes | ✅ Yes (salmon, tuna, white fish) |
| Vegetable support | ❌ Limited | ✅ Can set custom temps |
| Notifications | ✅ Push | ✅ Via HA automations |
| History/logging | ✅ In-app | ✅ Via HA history |
| Price | Included with probe | Free (open source) |

**Key Insight:** Grill Buddy provides ~90% of MEATER app functionality with comprehensive protein types, cuts, and doneness levels. It works with ANY temperature probe connected to Home Assistant, making it ideal for kitchen cooking scenarios.

---

### Other Home Assistant Integrations

#### Native MEATER Integration

Home Assistant has a native MEATER integration that works with MEATER Cloud:

**Documentation:** https://www.home-assistant.io/integrations/meater/

**Features:**
- Track internal and ambient temperatures
- Works via MEATER Cloud account
- Can be combined with Grill Buddy for guided cooks

**Limitation:** Requires MEATER Cloud connectivity (not local-only)

---

#### Native Inkbird Integration

Home Assistant has a native `inkbird` integration that works with supported Inkbird devices.

**Documentation:** https://www.home-assistant.io/integrations/inkbird/

---

## Part 4: Recommended Paths Forward

### Path A: Use Grill Buddy with Existing MEATER+ Data 🌟🌟🌟 (IMMEDIATE SOLUTION)

**Approach:** Install Grill Buddy to add MEATER app-like functionality to existing MEATER+ temperature data

**Why This is the Best Path:**
- **No new hardware needed** - Works with existing MEATER+ probe
- **Temperature data already in Home Assistant** - Just need the cooking management layer
- **Provides MEATER app functionality:**
  - Protein presets with specific cuts
  - 6 doneness levels (rare, medium-rare, medium, medium-well, well-done, pulled)
  - Kitchen cooking methods (oven, stove-top, air fryer, sous vide, etc.)
  - Target temperature per probe
  - Time-to-target predictions
  - Goal reached notifications
  - Out-of-range alerts

**Setup:**
1. Install Grill Buddy via HACS
2. Configure probes using existing MEATER+ temperature sensors
3. Select protein type, cut, doneness, and cooking method
4. Build automations for notifications

**Pros:**
- Uses existing hardware (no purchase needed)
- Immediate solution
- Provides ~90% of MEATER app features
- Open source and customizable

**Cons:**
- Missing some MEATER app features (step-by-step guidance, rest time calculation)
- Requires Home Assistant

**Estimated Effort:** Very Low (hours)

---

### Path B: Pivot to Combustion Inc (Best for New Hardware)

**Approach:** Purchase a Combustion Inc Predictive Thermometer and use existing integration

**Why This Path:**
- **Officially documented BLE protocol** - No reverse engineering needed
- **Official SDKs** (iOS, Android, Python) for custom development
- **Existing Home Assistant integration** ([`homeassistant-combustion`](https://github.com/legrego/homeassistant-combustion))
- **8 temperature sensors** in one probe for gradient mapping
- **Predictive cooking** with machine learning (similar to MEATER)
- **Developer-friendly** company that welcomes integrations

**Setup:**
1. Purchase Combustion Predictive Thermometer (~$150-200)
2. Install `homeassistant-combustion` integration
3. Use Grill Buddy for guided cooking (protein presets, doneness, methods)
4. Full local control, no cloud dependency

**Pros:**
- Open protocol = no roadblocks
- Better than MEATER in many ways (8 sensors vs 2)
- Active community and manufacturer support
- Can build custom ESPHome integration if needed

**Cons:**
- Requires purchasing new hardware
- No MEATER app compatibility (but better alternatives exist)

**Estimated Effort:** Low (days)

---

### Path C: Pivot to iGrill (Alternative Hardware)

**Approach:** Purchase an iGrill V2/V3 and use `esphome-igrill`

**Pros:**
- Working solution already exists
- Well-documented protocol
- Active maintenance

**Cons:**
- Requires different hardware
- No MEATER app compatibility

**Estimated Effort:** Low (days to weeks)

---

### Path D: Use Alternative Open-Source Platform (Different Project)

**Approach:** Build custom hardware using PiFire, HeaterMeter, or similar

**Pros:**
- Full control over hardware and software
- No reverse engineering needed
- Well-documented projects

**Cons:**
- Different hardware required
- Not using existing MEATER probes

**Estimated Effort:** High (months)

---

## Conclusion

Given that **MEATER+ temperature data is already flowing into Home Assistant**, the most pragmatic path forward is:

### 🌟 RECOMMENDED: Path A - Grill Buddy with Existing MEATER+ Data

**Install Grill Buddy** to immediately get MEATER app-like functionality:
- No new hardware purchase needed
- Works with existing MEATER+ temperature sensors
- Provides guided cooking with protein presets, cuts, doneness levels, and cooking methods
- Time-to-target predictions and goal notifications
- Can be set up in hours, not weeks

### Alternative Paths (If Changing Hardware)

1. **Path B:** Combustion Inc thermometer - open protocol, official SDKs, existing HA integration
2. **Path C:** iGrill - proven ESPHome integration available

The MEATER Block protocol remains difficult to reverse-engineer, but **we don't need to solve that problem** to get MEATER app functionality. Grill Buddy provides the cooking management layer that was missing.

---

## References

### GitHub Repositories
- [grillbuddy](https://github.com/jeroenterheerdt/grillbuddy) - **Home Assistant cooking management integration**
- [homeassistant-combustion](https://github.com/legrego/homeassistant-combustion) - Combustion Inc HA integration
- [combustion-documentation](https://github.com/combustion-inc/combustion-documentation) - Open BLE protocol
- [esphome-igrill](https://github.com/bendikwa/esphome-igrill) - ESPHome iGrill integration
- [esp32_ble_inkbird](https://github.com/satrik/esp32_ble_inkbird) - ESP32 Inkbird integration
- [inkbird-ble](https://github.com/Bluetooth-Devices/inkbird-ble) - Python Inkbird parser
- [PiFire](https://github.com/nebhead/PiFire) - Raspberry Pi pellet grill controller
- [PitmasterPi](https://github.com/justindean/PitmasterPi) - BBQ temperature controller
- [PitmasterIOT](https://github.com/RyanOC/PitmasterIOT) - ESP32 IoT grill monitor
- [HeaterMeter](https://github.com/HeaterMeter/HeaterMeter) - Open-source BBQ controller

### Documentation
- [ESPHome Inkbird Sensor](https://esphome.io/components/sensor/inkbird_ibsth1_mini/)
- [Home Assistant Inkbird Integration](https://www.home-assistant.io/integrations/inkbird/)
- [Reverse Engineering BLE Devices Guide](https://reverse-engineering-ble-devices.readthedocs.io/en/latest/)

### Community Resources
- [Home Assistant Community - Inkbird BBQ](https://community.home-assistant.io/t/inkbird-bt-thermometer-ibbq-with-esp32/325825)
- [Home Assistant Community - iGrill](https://www.creatingsmarthome.com/index.php/2022/04/02/home-assistant-weber-igrill-sensors/)
