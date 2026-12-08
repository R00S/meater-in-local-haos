# MEATER BLE emulator — reference and runbook

This is the practical companion to `docs/MEATER_BLOCK_WIFI_RESEARCH.md`. That document explains what
the app and the devices do; this one explains how the emulator pretends to be a probe, what the app
demands before it believes it, and how to drive the whole thing.

Everything here was established against the MEATER app **5.1.0**, decompiled with jadx into
`com/apptionlabs/meater_app/**` and `x5/**` (the BLE layer). Class names below are the decompiled ones
(`x5/C5749W` is `MEATERPlusBLEConnection`, `x5/a0` is the shared BLE connection, `x5/C5741N` is
`MEATERBLEUUID`).

## What the emulator is

The Android emulator has no radio: its controller is netsim/rootcanal, a virtual radio that accepts
extra controllers over gRPC. A Bumble host stack joins as a second virtual device, so an app running
in the emulator sees a normal BLE peripheral. No hardware, no phone.

Two pieces:

| Piece | File | Role |
| --- | --- | --- |
| Emulator driver | `scripts/meater_emulator.sh` | starts/boots the AVD, installs and launches the app, exposes `ports`, `send`, `ui`, `tap`, `probe` |
| Peripheral | `scripts/meater_ble_peripheral.py` | advertises and serves GATT as a MEATER probe (`--probe-type 0`) or a MEATER+ (`--probe-type 128`) |

The AVD is `kce`, Android 14 with `-feature BluetoothEmulation` and `-packet-streamer-endpoint default`;
the transport is `android-netsim`, whose gRPC port is read from `/tmp/netsim.ini` (`grpc.port=`).

## Setup

```bash
# Android SDK + emulator in this workspace (already provisioned here)
export ANDROID_SDK_ROOT=/tmp/asdk
export PATH=$ANDROID_SDK_ROOT/platform-tools:$PATH
export LD_LIBRARY_PATH=/tmp/xlibs/usr/lib/x86_64-linux-gnu:$ANDROID_SDK_ROOT/emulator/lib64
export QT_QPA_PLATFORM=offscreen

# Bumble with the Android netsim transport
python3 -m venv /tmp/bvenv
/tmp/bvenv/bin/pip install 'bumble[android]'   # 0.0.236 was used here
```

Start the emulator detached so a tool timeout cannot take it down with the shell:

```bash
cd /tmp && setsid nohup $ANDROID_SDK_ROOT/emulator/emulator -avd kce \
  -no-window -no-audio -no-boot-anim -gpu off -no-snapshot \
  -memory 1536 -cores 2 -packet-streamer-endpoint default \
  -feature BluetoothEmulation > /tmp/emu.log 2>&1 < /dev/null & disown
```

`-gpu off` is the stable choice; `-gpu swiftshader_indirect` renders faster but this emulator build
crashes with `Failed to find ColorBuffer ... invalid color buffer` after a while. Either way, give it
four minutes to boot (`sys.boot_completed`).

Then:

```bash
nohup /tmp/bvenv/bin/python scripts/meater_ble_peripheral.py > /tmp/ble.log 2>&1 &
nohup /tmp/bvenv/bin/python scripts/meater_ble_peripheral.py --probe-type 128 > /tmp/bleplus.log 2>&1 &
# only one at a time: one device per run
```

## Advertising contract

The app filters hard before it shows anything, so all of this matters (`Y6`/`W5` scan callbacks,
`halted-ble-server-dev/FIX_NO_DEVICE_FOUND.md`, `MAC_ADDRESS_INVESTIGATION.md`):

| Item | Value |
| --- | --- |
| Address | must carry an Apption Labs OUI: `B8:1F:5E` or `E4:B3:23` |
| Manufacturer data | company id `0x037B` little-endian, then one **probe-type byte**, then 8 bytes of device id; nine bytes after the company id |
| Local name | `MEATER` |
| Scan response | 16-bit service `0x180A` and 128-bit service `a75cc7fc-c956-488f-ac2a-2dbc08b63a04` |

Probe-type byte values (`MEATERDeviceType`): `0` = `PROBE`, `8` = `BLOCK`, `128` = `PLUS`,
`129` = `PLUS_SE`, `16` = `SECOND_GENERATION_PROBE`. The emulator exposes `--probe-type`.

The app reads the type from the advertisement, not from what the user picked in the product picker;
the picker only guides the pairing flow ("Does your charger have a '+' sign?" decides Plus or not).

## GATT table

### Always (type 0 and type 128)

Service `180A` (Device Information):

| Characteristic | Value |
| --- | --- |
| `2A29` manufacturer | `Apption Labs` |
| `2A26` firmware | `v1.0.4_0`, or `v9.9.9_0` for a Plus (see the firmware gate) |

Service `a75cc7fc-c956-488f-ac2a-2dbc08b63a04` (MEATER):

| Characteristic | Props | Payload |
| --- | --- | --- |
| `7edda774-045e-4bbf-909b-45d1991a2876` temperature | READ + NOTIFY | 8 bytes, see below |
| `2adb4877-68d8-4884-bd3c-d83853bf27b8` battery | READ + NOTIFY | 2 bytes: `(b[1]*256 + b[0]) * 10` percent |
| `caf28e64-3b17-4cb4-bb0a-2eaa33c47af7` cook setup | READ + WRITE + WRITE_NO_RSP | see below |
| `575d3bf1-2757-45ad-94d9-875c2f6120d3` log mode | READ + WRITE | app writes `00`, `02`, `C1` in the flows seen |

A write handler is not optional. Without one, the app's writes raise
`AttributeValue has no write function` inside Bumble, the link drops, and pairing/cook start stalls.

### Only for type 128 (MEATER+)

The app's Plus handler `x5/C5749W` uses **the same service** (`x5/a0.n0` accepts `a75cc7fc`,
`C9E2746C` and `49141A23` and keeps one of them) and reads five more characteristics. Missing any of
them gives `NullPointerException ... getProperties() on a null object reference` in
`MEATERBLEReadOperation` and the device stays `Disconnected`:

| Characteristic | Bytes | Content used here |
| --- | --- | --- |
| `e03c6ccc-2aa7-40a4-8a66-c98b599b737a` probe state | 1 | `0` connected, `1` disconnected, `2` not paired |
| `1cbff55e-9a06-4721-a178-1e2d84246dd1` probe info | 24+ | `[0]` probe number, `[1..8]` device id, `[9..23]` firmware, 15 bytes UTF-8 |
| `370aabe7-4837-4bee-aadc-cd1836dbce53` probe RSSI | 1 | signed dBm (`0xC4` = -60) |
| `22db81c4-d125-4e8f-99a4-3609e4c9a017` Plus battery | 1 | percent |
| `bb9b2404-fcfb-4b73-8acd-b1b08da3749d` chip temperature | 2 | int16 little-endian, in the device's resolution |

`bb9b2404` is stored as the ambient reading (`x5/C5749W.F0`), but the probe's own temperature
notification overwrites it on the next packet, so it does not by itself produce an ambient display.

## Payload encodings

### Temperature, 8 bytes (both types; Plus keeps 1/16 °C — `temperatureResolutionForDevice`, case 15)

Little-endian pairs: `tip` (0–1), `ra` (2–3), `oa` (4–5), two spare bytes. Raw values are 1/16 °C;
the app doubles them and divides by 32, i.e. `raw / 16` °C.

```
internal = tip / 16
ambient  = (tip + max(0, (ra - min(48, oa)) * 9424 / 1487)) / 16
```

With `tip = 328` (20.5 °C), `ra = 100`, `oa = 0` the payload is `48 01 64 00 00 00 00 00` and the app
shows Internal 20° / Ambient 60°. `ra` is the ambient channel — the same formula drives
`meater-plus-probe.yaml` for real hardware — so it is not a fudge, but it must be non-zero for ambient
to appear at all (see the ambient gate).

### Cook setup

The app writes a 66-byte cook setup and reads it back; observed payload on a reconnect with a saved
cook:

```
0000000000000000080010001800220408001000421308f0ffffffffffffffff011000181e20002800610000000000000000800100980660
```

The emulator stores whatever arrives and returns it on read.

## Gates the app enforces

| Gate | Where | What it needs |
| --- | --- | --- |
| Discovery | scan filter | Apption Labs OUI + `0x037B` manufacturer data with a known type byte |
| Pairing | cook setup characteristic must exist | a service with `caf28e64` |
| Ambient shown | `Probe.canDisplayAmbientTemperature` (`Probe.java:499`) | for a plain `PROBE`: `ambient >= internal + 5 °C` and `ambient >= 1` and not the `-1024` sentinel; independent-ambient types (second-generation) skip the rule |
| Plus connection | `x5/C5749W` | the five Plus characteristics above |
| Cook start on a Plus | `MEATERPlus.needsFirmwareUpdate` | reported firmware newer than the app's bundled version; `v1.0.4_0` is refused, `v9.9.9_0` passes |

The `-1024` sentinel is what renders as `-`: `Temperature.displayTemperature` returns `"-"` for it.

## Driving the app

Useful coordinates on the 1080×2340 AVD (uiautomator bounds are reliable; the earlier note about a
~10 % offset was wrong — mistaps were my own wrong targets):

| Action | Tap |
| --- | --- |
| Cooks tab | `124,223` (bottom nav) / `152,2010` on older layouts |
| Account/profile | `970,224` |
| My Devices | `353,763` |
| Scan for MEATER devices | `540,507` |
| One probe | `562,916` |
| Product cards | `MEATER Pro / 2 Plus` `421,1646`, `MEATER SE` `955,1646`, `MEATER` `725,1646` after swiping the carousel |
| "+"-question | `YES 799,2022`, `NO 281,2022` |
| `CONTINUE` / permission `ALLOW` | tap by text |
| Cooks card | `540,490` |
| Set Up Cook | `540,1150` |
| Beef / Roast / Roasting Joint / Oven | `169,518` / `540,790` / `158,923` / `285,961` |
| Start Cook | `948,212` |
| "Don't Show This Message Again" | `540,2119` |
| Audio-volume `OK` | `886,1320` |

`uiautomator dump` fails with `could not get idle state` while the Compose UI animates; retry or fall
back to `screencap` and fixed coordinates. A small helper that taps a node by its text is worth
keeping around during a session.

Pairing a fresh install: Cooks → profile → My Devices → Scan for MEATER devices → One probe →
carousel → model card → `YES` → `I AGREE` → three or four `CONTINUE` pages (temperature sensors,
probe charging, "MEATER Plus Pairing") → `CONTINUE` → `ALLOW` (nearby devices) → `SKIP` (do not
disturb) → "MEATER Plus Found" → `CONTINUE` → "Congratulations" → `LET'S GET STARTED`.

`pm clear com.apptionlabs.meater_app` resets the pairing and also the runtime permissions, so the
permission page comes back.

## Verified

| What | Evidence |
| --- | --- |
| Type 0 found, paired, firmware read | `meater-emulator/probe-found.png`, `paired.png`, `probe-details.png` |
| Internal 20° | `meater-emulator/cooks-20c.png`, `live-internal-20c.png` |
| Cook start on type 0 | `meater-emulator/cook-started.png` |
| Ambient 60° on type 0 | `meater-emulator/cooks-ambient-60c.png`, `live-ambient-60c.png` |
| Type 128 found and paired as MEATER Plus | `meater-emulator/plus-found-type-128.png` |
| Type 128 connected ("Connected via MEATER Plus") | `meater-emulator/plus-connected-cooks.png` |
| Type 128 ambient | `meater-emulator/plus-live-ambient.png` |
| Type 128 cook start | `meater-emulator/plus-cook-started.png` |

Not verified: a second probe on one phone, a Block or third-generation device, MEATER Link over WiFi
(no dock, and `MeaterLinkService` is `exported=false`), the temperature log characteristic, and the
OTA path.

## Pitfalls

- **Never kill by pattern.** `pkill -f "qemu-system-x86_64 -avd kce"` also matches the shell that runs
  it and takes the session down. Record PIDs, or select them with `ps -eo pid,cmd | grep "[q]emu"`.
- **Start the emulator with `setsid ... & disown`.** A foreground emulator dies with the tool call's
  timeout, which looks exactly like a crash.
- **The address is not stable, and that is normal.** Android connects from rotating resolvable private
  addresses: 182 connections across sessions came from eight different addresses, none of them the
  peripheral's advertised `B8:1F:5E:12:34:56`. The app tracks the device by its advertisement, so this
  is not an error to fix; do not key anything on the peer address.
- **The app caches the device object.** Changing the reported firmware or the GATT table while the app
  is running may not be picked up; restart the app, and for type changes re-pair.
- **`-gpu off` makes System UI ANR under Compose.** If "System UI isn't responding" appears, the
  emulator is too slow rather than the app being broken; cold-boot with `-gpu off` and give it time.

## Firmware and OTA (from the code, not yet exercised)

The app downloads firmware images itself and pushes them to the device; the image never arrives over
the air to a listener, but the writes to the device can be observed if the peripheral answers the OTA
commands.

- `com/apptionlabs/meater_app/versions`: `FirmwareVersion` holds a `Versions` object with one
  `FirmwareInfo` (version, image) per product: `plus`, `se`, `plusV2`, `pro`, `duo`, `block`,
  `blockV2`, `MK1`, `MK2`, `MG1`, `MG2`. The data comes from `live-version-check.json`
  (`Config.VERSION_CHECK_ASSETS_FILENAME`, cached as `live-version-check.json.2`).
- `u6/C5241G` (Plus, BLE) and `u6/C5258q`/`C5237C` (Block, over MEATER Link/UDP) take a
  `firmwareUrl` plus `firmwareCRC` and stream the image to the device.
- `x5/C5751Y` is the BLE OTA state machine: it writes 11-byte command frames (`y5/d`: status byte,
  short, int, int) and image chunks to the **cook setup characteristic** (`caf28e64`), and reacts to
  the status codes in `EnumC5894b` (`OTA_CMD_START`, `OTA_RESP_ADDRESS`, `OTA_RESP_CRC_PASS`,
  `OTA_RESP_CRC_FAIL`, …). Only a CRC is checked — no signature check is visible in this path.

Consequence: an OTA-capable emulated device could receive an image and save it, which is the cleanest
way to obtain a real firmware image for inspection. Writing a modified image back to real hardware is
a different question (unknown bootloader, unknown CRC scope, risk of bricking) and has not been tried.

## Next steps when implementing

1. Second probe and Block emulation (Block service `097F9DB4`, keep-alive `24B299D9`).
2. Second-generation probe (`--probe-type 16`): 1/32 °C, V2 payload = five int16 internal sensors plus
   an ambient int16, and the independent-ambient path that removes the +5 °C rule.
3. Temperature log characteristic (`575d3bf1` read path) and cook history.
4. An OTA responder to capture and replay firmware images.
5. A timestamped peripheral log (connection times, subscriptions, writes) so reconnect behaviour can be
   measured instead of eyeballed.

## A presenter instead: the same probe, served to the app

The emulator answers "what does the app accept". The presenter is that answer as firmware:
[`meater-presenter.yaml`](../meater-presenter.yaml) reads the probe through its block (or through a
charger that re-advertises itself as one) and serves the same probe as a MEATER+, so the app
connects to the board while Home Assistant gets the same reading.

It is built on ESPHome's own `esp32_ble_server` rather than on hand-written NimBLE. Two reasons:
this ESP32-C3 runs Bluedroid, where `<host/ble_hs.h>` is not on the include path at all, and the
server component already provides services, characteristics, notifications, manufacturer data and
the Device Information service with its firmware string. A first attempt as a custom NimBLE
component did not compile here (`host/ble_hs.h: No such file or directory`); the YAML below does,
against ESPHome 2026.11.2, and it is the only version that has been built.

```
probe ──BLE──> block or charger ──BLE──> our board ──BLE──> MEATER app
                                            └──ESPHome API──> Home Assistant
```

Why it is not optional: a MEATER Block takes one BLE client. Once a board holds it, the phone cannot
have it, so the fork has to happen on the board. That is also why the app must pair with the board
once — the flow says so in its own step.

### Which file for which probe

| File | The app sees | Evidence |
| --- | --- | --- |
| `meater-presenter.yaml` | MEATER+ (type 128) | measured in the emulator, and flashed: the owner's app connects and starts a cook |
| `meater-presenter-probe.yaml` | plain MEATER (type 0) | measured in the emulator (found, paired, firmware, internal + ambient, cook started); compiled here, not flashed |
| `meater-presenter-2plus.yaml` | MEATER 2 / Pro (type 16) | device side from Emkraan's notes and our own Pro reader; **the app side is not measured** |

Presenting a different product than the probe the board reads is allowed and is the point: the board
serves a reading, and the app only needs a product it accepts. A Plus owner therefore needs no other
file, whatever probe they own. The second-generation file earns its place for one reason: that family
has its own ambient sensor, so the app skips the rule that hides ambient until it is 5 °C above the
tip — ambient shows from the first packet instead of only in a hot oven.

Not written, and why: a **Block presenter** (the app drives a Block as a base station over MEATER
Link with protobuf frames, and its BLE service `097F9DB4` is unidentified in our map, so there is
nothing to conform to yet) and a **Plus SE** file (type 129 on service `49141A23`; it adds nothing
over the Plus file, because the app accepts type 128 for any probe).

### The gate set it implements

Everything below was measured here, and the presenter is only a port of it:

| Gate | Presenter |
| --- | --- |
| Address OUI | `esp_base_mac_addr_set()` at boot: `B8:1F:5E` followed by the chip's own last three bytes. The server advertises the public address and hard-codes that address type, so the base MAC is the only lever. Verified on the owner's board: the app lists it |
| Manufacturer data | `7B 03` + `0x80` + eight-byte `device_id` (nine bytes after the company id) |
| Local name and services | `esp32_ble: name: MEATER` for the name (ESPHome would otherwise send the board's own); the MEATER service is advertised with `advertise: true` |
| Pairing gate | cook setup `caf28e64` present, readable and writable |
| Plus characteristics | `E03C6CCC`, `1CBFF55E`, `370AABE7`, `22DB81C4`, `BB9B2404` |
| Firmware gate | `probe_firmware`, default `v9.9.9_0` — newer than the app's bundled version |
| Ambient | `ra` computed from the ambient the board already publishes, `oa` left at 0 |

The first two gates are what the owner's board failed on in December 2026: it read the block and
published every sensor to Home Assistant, yet the app's scan never listed it. Both are advertisement
details, not GATT ones — no characteristic, however complete, is reached until the scan filter passes.

```yaml
esphome:
  on_boot:
    - priority: 400   # ahead of esp32_ble, whose setup priority is 350
      then:
        - lambda: |-
            std::string own = get_mac_address();
            auto nibble = [](char c) -> uint8_t { /* hex digit */ };
            uint8_t advertised[6] = {0xB8, 0x1F, 0x5E, /* last three bytes of own */};
            esphome::set_mac_address(advertised);

esp32_ble:
  name: MEATER
```

Two details worth keeping: `#include <esp_mac.h>` inside a lambda does **not** compile (Bluedroid's
header opens an `extern "C"` block, which is illegal inside a function body), and ESPHome already
exposes `esphome::set_mac_address()` from `esphome/core/helpers.h`, declared and available in any
lambda. The address is derived from the chip's own last three bytes so two boards do not collide.

There is an earlier, independent confirmation in this repo: the hand-written Bluedroid build in
`halted-ble-server-dev/` advertised an Apption Labs address, the name `MEATER` and nine bytes of
manufacturer data after the company id, and the app listed it. Its `FIX_NO_DEVICE_FOUND.md` records
that a shorter payload was the "No Device Found" cause and `MAC_ADDRESS_INVESTIGATION.md` that an
ESP32 OUI makes the entry greyed out — so the scan wants all three, and the presenter now sends all
three.

Both halves are recognisable in the boot log (`Advertising as B8:1F:5E:…`). The address costs the
board its own Wi-Fi MAC, so Home Assistant sees a **new ESPHome device** on the first boot after it
is added — the old device stays behind, and a DHCP reservation keyed on the MAC has to be renewed.
Removing the block and the `name:` line returns the board to its own identity, and the app then
never lists it.

### A reused board keeps its entity ids

The presenter's sensors are named "MEATER tip temperature" and so on, but the entity ids depend on
which device Home Assistant saw first. The owner's board was a plain reader before it became the
presenter: the same chip kept its identity, and its sensors are still
`sensor.bt_proxy_meater_tip_temperature` even though the device is now called "MEATER Presenter".
Any setup flow that *computes* ids from the file (`meater_presenter_tip_temperature`) therefore points
at sensors that do not exist, and the entry stays empty during a cook. That is why the flow resolves
the ids against the running instance — bundled ids first, then the sensor names — and asks with a
picker, instead of naming them.

The temperature characteristic is filled from the same lambda that publishes the sensor, so the app
and Home Assistant cannot drift apart. `ra` is derived rather than copied:
`ra = (ambient_raw - tip_raw) * 1487 / 9424`, which is the inverse of the app's own
`ambient = tip + (ra - min(48, oa)) * 9424 / 1487`.

### What the app writes

Not acted on, only surfaced. Writes to the cook setup and log-mode characteristics are accepted (a
characteristic without a write handler breaks the app's exchange), published as raw hex on
`sensor.*_cook_setup_raw` and `sensor.*_log_mode_raw`, and a `cook active` binary sensor follows the
log-mode byte (`0x00` at Start Cook, `0x02` when the cook is over, as observed here).

The **target temperature is not decoded**. In the emulator run that carried a whole cook the app
never wrote the cook setup frame — it read it and computed the estimate itself — so there is no
sample to decode. The raw sensor exists to catch the first real frame from a real phone; the
presenter publishes it unchanged rather than guessing a field order.

### One board per probe, and never a self-read

Every board advertises as a MEATER+, so nothing may select a probe by name or service. The
`ble_client` is pinned to the block's address, and each board has its own `device_id` in the
manufacturer data and its own board name. Two boards sharing a `meater_mac_address` would both try
to hold the same block, so each needs its own key.

As a backstop the YAML compares the block address with the board's own at boot
(`get_mac_address()` against the `source_mac` substitution) and logs an error when they match:
reading itself would hand the app its own echo — a healthy-looking probe with a value that never
moves.

### A connected app that called the probe disconnected

The first flashed board was listed by the app as a MEATER+ and could be added, then sat at
*Disconnected* with no firmware and no cook; the log showed the phone connecting and dropping the
link again after about eighteen seconds, three times in a row, without writing a single
characteristic. Two details differed from the emulator build that carried a whole cook. Both were
fixed, and the app then connected and started a cook:

- **`E03C6CCC` said 1 (probe disconnected).** The presenter set it from the app's own link, so it
  read *disconnected* for the first seconds of every connection — exactly when the app reads it.
  It now follows `meater_link_up`, the block's link, and is published the moment that link changes
  and again when the app connects, instead of only on a five-second tick.
- **The five Plus characteristics had no `notify`.** The emulator served `READ + NOTIFY` on all of
  them and the app subscribes to them; the presenter served read-only, with no CCCD to subscribe
  to. They all carry `notify` now, and the values are pushed when they change.

Neither one is visible in `esphome config`, and only a phone shows whether they were the whole
cause.

### The integration and the app at the same time

This is the reason the files exist, and it is what the hardware does not allow on its own: a MEATER
Block or charger takes one BLE client, so before the presenter a household had to choose between
Home Assistant and the app. The board now holds the block's single connection and serves the app
itself, so both see the same probe from one reading — a fork of the reading, not a copy, because
the characteristic is written from the same lambda that publishes the sensor. The app pairs with
the board once and then reconnects to it as it used to with the block.

### What a flashed board showed

`esphome config` and `esphome compile` pass (ESPHome 2026.11.2, ESP-IDF 5.5.6, `esp32-c3`), and the
owner's board is flashed and in use. Three questions this document used to leave open are answered:

- **The advertised address.** The base-MAC block and `esp32_ble: name: MEATER` are what the app's
  scan filter wants, and the board appears in the app as a MEATER+ and can be added there. The run
  that failed had the chip's own address and the name `meater-presenter`.
- **The `ble_client` + server combination on one radio.** It holds: the board reads the block and
  serves the app at the same time, and a cook starts. The links do touch at the edge — the block
  link dropped once (`reason 0x08`) just as the phone connected, and came back on its own — so a
  gapless reading of the block during an app session is not guaranteed.
- **Which identity the app is happy with.** `device_id`, `probe_index` and `v9.9.9_0` are accepted
  from a board whose address the app had never seen.

Still open: the plain and second-generation presenter files are compiled but not flashed, the
second-generation file has never met the app, and a Block presenter has not been written.
