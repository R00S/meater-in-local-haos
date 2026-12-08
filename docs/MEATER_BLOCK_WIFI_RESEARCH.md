# MEATER Block / WiFi docks — can we read one locally?

> Practical companion for the emulator (setup, GATT tables, payload encodings, app gates, runbook,
> pitfalls and open questions): `docs/MEATER_BLE_EMULATOR.md`.

> **Status: open, but the protocol is now known well enough to write a client.** Re-checked
> 2026-12-08 against three real APKs recovered from APKMirror (2.11.0, 4.3.0, 5.1.0). Earlier
> notes in this repo said the transport was missing from the decompile and that the LAN mode might
> have been dropped. Both were wrong: the old decompile was *partial*, and MEATER Link is present in
> every version checked, including the August 2026 one.

## The question

A MEATER Block, MEATER Pro Duo or MEATER Pro XL charger joins the WiFi network and talks to MEATER
Cloud. Two things could be useful:

1. **Read the dock locally** — HA or an ESP32 talks MEATER Link on the LAN. No cloud, dock keeps its
   display and its WiFi range.
2. **Make the dock report to us instead of the cloud** — needs the cloud endpoint replaced. Nothing
   here supports that; the outbound leg is authenticated TLS and there is no configurable endpoint.

This document is about (1). The owner has no such dock, so nothing here has been run against
hardware.

## Verified: MEATER Link is still in the app

String counts in the dex of each APK (`grep -a` over `classes*.dex`):

| Marker | 2.11.0 | 4.3.0 | 5.1.0 |
| --- | --- | --- | --- |
| `MeaterLinkMessage` | 14 | 21 | 21 |
| `MasterMessage` | 17 | 25 | 25 |
| `SubscriptionMessage` | 23 | 42 | 42 |
| `DatagramSocket` | 1 | 1 | 2 |
| `NanoHTTPD` | 28 | 27 | 27 |
| `ssv6060` (block firmware file) | 1 | 1 | 1 |
| `ML.BroadCast` | 1 | 1 | 1 |
| `a75cc7fc` (MEATER service UUID) | 1 | 1 | 1 |

So the LAN protocol was not removed. An earlier claim that the current app has no trace of it came
from analysing an APK that turned out to be **Aptoide 9.22.5.3**, not MEATER.

`c9e2746c` (the MEATER Pro / 2 Plus service) and `dcbb67ca` (its dock) are **present** in 4.3.0 and
5.1.0 and absent from 2.11.0, which matches the Pro's 2024 launch. An earlier note here said they
appear zero times; that was a case-sensitive search and is withdrawn — the app stores them in upper
case. See the UUID map below.

## Verified: the transport (read from 2.11.0, where these classes are not obfuscated)

The MEATER Link classes sit in package `y2` (protocol) and `k3` (sockets):

- **`y2/k`** — the manager. It holds `const/16 7878` and constructs the socket classes with it, twice
  (init and reconnect). Port **7878**, confirmed as an integer constant, not a string.
- **`k3/g`** — the receiver. `new DatagramSocket(null)`, `setReuseAddress(true)`,
  `setReceiveBufferSize(3000)`, `bind(new InetSocketAddress(7878))`. Each received
  `DatagramPacket` is checked against an expected sender address and handed on as
  `(bytes, MEATERLinkAddress)`.
- **`k3/i`** — the sender, thread name `"ML-UDP-sender"`. Destination is resolved per send:
  `255.255.255.255` first, then, if that fails, the first non-loopback interface's
  `InterfaceAddress.getBroadcast()`, falling back to `255.255.255.255`. So the app **broadcasts on
  7878 and also listens on 7878** — one shared port for the whole house, no ephemeral sockets.
- **`k3/f`** — the runnable that hands a payload plus a `MEATERLinkAddress` to the sender.
- **`y2/n`** — builds `MeaterLinkHeader` (`meaterLinkIdentifier`, `versionMajor`, `versionMinor`,
  `messageNum`, `deviceID`) for both the current and the legacy protobuf set.
- **`y2/l`** — builds `masterStatusMessage` / `masterStatusRequestMessage` envelopes.
- **`y2/m`** — builds `networkSettingsRequestMessage`.
- **`y2/b`** — builds `subscriptionMessage`, in both the current and the `legacyprotobuf` variant.
- **`b3/a`** — wires the service to the sockets.

### Message envelope (`v3protobuf/MeaterLinkMessage.java`)

One required header (tag 1) plus one body, tags 2–15:

| Tag | Message |
| --- | --- |
| 1 | `MeaterLinkHeader` (required) |
| 2 | `SubscriptionMessage` |
| 3 | `MasterMessage` |
| 4 | `SetupMessage` |
| 5 / 6 | `TemperatureHistoryRequestMessage` / `TemperatureHistoryMessage` |
| 7 | `BlockFirmwareUpdateMessage` |
| 8 / 9 | `NetworkSettingsRequestMessage` / `NetworkSettingsMessage` |
| 10 / 11 | `MasterStatusRequestMessage` / `MasterStatusMessage` |
| 12 / 13 / 14 | `OngoingRecipeDiscoveryMessage` / `…SubscriptionMessage` / `…Message` |
| 15 | `PingPongMessage` |

Header defaults in the decompile: `meaterLinkIdentifier = 21578`, `versionMajor = 2`,
`versionMinor = 1`, `messageNumber = 0`, `deviceID = 0`. `ProtocolParameters` in the 2024 decompile
also gives `MEATER_LINK_UDP_PORT = 7878`, `MAX_UDP_MSG_LENGTH = 1500`,
`MEATER_LINK_BROADCAST_ADDR = "ML.BroadCast"` (the name is never resolved in code; the code uses
`255.255.255.255` and `InterfaceAddress.getBroadcast()`).

Serialisation is Square's **Wire** runtime (`ProtoAdapter.encode/decode`), i.e. plain protobuf with
no length prefix of its own — one datagram carries one message, consistent with the 1500-byte
limit.

## What is still unknown

- **Whether a block answers a stranger.** The app sends a `masterStatusRequestMessage` and/or a
  `subscriptionMessage` first; what a block requires in `deviceID` (or in the subscription) before it
  replies is not visible without running it.
- **The initial exchange order** — request first, or wait for the block's `masterMessage` beacon.
- **Framing corner cases** for messages over 1500 bytes (temperature history is the likely one).
- **Pro (`c9e2746c`) addressing**, as noted above.
- **The block's HTTP server** (`ssv6060-main.bin`) is firmware download only; its port comes from an
  obfuscated getter.

## What this means

Reading a WiFi dock locally is a **UDP broadcast client on port 7878 with protobuf payloads** — no
cloud, no emulation, no HTTP server of our own. That is a much smaller job than the emulation
attempt in `halted-udp-server-dev/`, which had to implement the *master* side. Here we only have to
be a client.

Until a real block is available to test against, the practical route for a user remains the BLE
relay face where one exists, or the official MEATER cloud integration. The protocol notes above are
what a KCE-side reader would be built on.

## How this was obtained

APKMirror has the app (`/apk/apption-labs/meater-smart-meat-thermometer/`): 5.1.0 (Aug 2026),
4.3.2 (Jul 2024), 4.3.1, 4.3.0, 4.2.0, 4.1.x, 2.11.0, plus a Wear OS build. The files are ~35–86 MB
and Cloudflare blocks non-browser downloads, so they cannot be fetched from this workspace with
`curl`; the three used here arrived split into 20 MB parts in `upload/` and were reassembled with
`cat upload/*.part-* > meater.tar.gz`.

Analysis was done with `androguard` (pure Python, no JVM) on `classes*.dex`: instruction-level scans
for `DatagramSocket`, for the `7878` constant and for `MeaterLinkMessage` type references. 2.11.0 is
the useful version — its protocol and socket classes keep readable names, unlike 4.x/5.x.

## Not to be confused with

- `halted-ble-server-dev/` — making an ESP32 look like a MEATER to the app. Opposite direction.
- `halted-udp-server-dev/` — making an ESP32 look like a Block to the app (the master side).
- This document — reading a real block. A client, not an emulator.

## Deep dive, second pass (2026-12-08)

A second read of the three APKs answered several of the open questions above and turned up a
protocol nobody had looked at.

### The complete BLE UUID map, from `x5/N` in 5.1.0

The app keeps every UUID it knows in one class initialiser (`x5/N;-><clinit>`), which makes the map
readable without guesswork:

| Constant | UUID | Role |
| --- | --- | --- |
| `a` | `a75cc7fc-c956-488f-ac2a-2dbc08b63a04` | MEATER / MEATER+ service |
| `b` | `0000180a-…` | Device Information service |
| `d` | `7edda774-045e-4bbf-909b-45d1991a2876` | temperature characteristic |
| `e` | `2adb4877-68d8-4884-bd3c-d83853bf27b8` | battery characteristic |
| `i` | `00002a26-…` | firmware revision string |
| `j` | `00002a28-…` | software revision string |
| `l` | `dcbb67ca-64fb-41a3-99d1-5d9fd8cf33ca` | Pro / 2 Plus dock |
| `y` | `c9e2746c-59f1-4e54-a0dd-e1e54555cf8b` | MEATER Pro / 2 Plus probe |
| `c` | `1e5a67e5-63d8-4242-9882-95d9a7f4e114` | not identified |
| `f`,`g`,`h` | `575d3bf1…`, `b3e02c20…`, `caf28e64…` | not identified |
| `k` | `bfdbccad-224b-4cb6-8b89-0473131a970a` | not identified |
| `m`–`x`, `z`–`G` | `097f9db4…`, `9b08c95c…`, `d6fedc54…`, `b904156a…`, `b4663775…`, `53475f12…`, `e03c6ccc…`, `24b299d9…`, `370aabe7…`, `22db81c4…`, `1cbff55e…`, `49141a23…`, `bb9b2404…`, `b7107bbe…`, `9e09e66c…`, `407c0a68…`, `88821f85…`, `7cf05643…` | not identified |

This confirms the three UUIDs KCE's firmware depends on (service, temperature, battery) and shows the
Pro service is a first-class citizen in the app, alongside the dock. The unidentified entries are
candidates for block/plus/amber characteristics; none of them is needed for a local reader today.

### The MEATER Link messages, field by field

From `v3protobuf/` in the 2024 decompile (tags are `@WireField` values; all listed fields are
`REQUIRED` unless noted):

| Message | Fields |
| --- | --- |
| `MeaterLinkHeader` | 1 `meaterLinkIdentifier` uint32, 2 `versionMajor` uint32, 3 `versionMinor` uint32, 4 `messageNumber` uint32, 5 `deviceID` fixed64 |
| `MasterStatusRequestMessage` | 1 `deviceID` fixed64 |
| `SubscriptionMessage` | 1 `desiredDevices` fixed64 packed, 2 `clientType` (MasterType), 3 `emailAddress` string, 4 `deviceInfo` string, 5 `appVersion` string, 6 `osVersion` string |
| `MasterMessage` | 1 `masterType` (required), 2 `cloudConnectionState` (required), 3 `devices` (repeated `MLDevice`) |
| `MasterStatusMessage` | 1 `masterStatus` |
| `MasterStatus` | 1 `deviceID` fixed64, 2 `masterType`, 3 `masterSubType`, 4 uint32, 5 string, 6 string (required), 7 `cloudDisconnectedState` |
| `MLDevice` | 1 `MLProbe`, 2 `MLPlus`, 3 `MLBlock`, 4 `MLAmber`, 5 `deviceID` fixed64, 6 uint32, 7 `chargeState`, 8 string, 9 `connectionState`, 10 `deviceConnectionType`, 11/12 sint32 |
| `MLProbe` | 1 `parentIdentifier` fixed64, 3 `setup` (`CookSetup`), 4 `status` (`CookStatus`) |
| `CookStatus` | 1 `internalTemperature` sint32, 2 `ambientTemperature` sint32, 3 `peakTemperature` sint32, 4 `remainingCookTime` sint32, 5 `elapsedTime` uint32, 6 `totalRemainingTime` sint32, 7 `internalTemperatures` sint32 repeated |

Enums: `MasterType` = `ANDROID`, `IOS`, `BLOCK`, `BLOCK_V`, `PROBE_SIM`. `CloudConnectionState` =
`CONNECTED`, `CONNECTING`, `DISABLED`, `OFFLINE`.

Two consequences: a reader gets tip and ambient from `CookStatus` without touching BLE, and the
`clientType` it announces is a choice between `ANDROID`/`IOS` (pretend to be a phone) and `BLOCK`.
The scale of the `sint32` temperatures is not established — it is probably the probe's raw ADC value,
but that has to be confirmed against a real block.

### A protocol nobody had looked at: the probe simulator (UDP 7887)

`MASTER_TYPE_PROBE_SIM` is not dead code. 5.1.0 still ships `ProbeSimulatorHeader`,
`SimulatedProbeMessage`, `SimulatedFirmwareRevisionCharacteristicUUID`, the constant `7887`, and the
log line `"Received invalid ProbeSim message from %s"`.

- `ProbeSimulatorHeader`: 1 `probeSerialNum` fixed64, 2 `rssi` uint32.
- `SimulatedProbeMessage` is a union with at least `probeAdvertisingMessage` (2),
  `discoverProbeServicesRequest/Response` (6/7), `discoverServiceCharacteristicsRequest/Response`
  (8/9), `notifyStatusResponse` (13), `probeCharacteristicValueUpdated` (14) and
  `probeCharacteristicValueWriteStatus` (15).

That is a BLE-over-UDP simulator: a tool can present a fake probe to the app, including service
discovery and characteristic updates. Two uses for KCE: it is a documented-by-code way to drive the
official app from our own data, and it is a second, cleaner source for the wire format if the
MEATER Link path ever needs cross-checking. Direction (who listens, who sends) is not yet read.

### Also noticed

- Block generation strings: `meaterblockthirdgenerationone`, `meaterblockthirdgenerationtwo`,
  `meaterblockresettypeunpairpro`, `meaterblockblerssichange`, `meaterblockfirmwarefactory`,
  `meaterblockwifinetworkselecti…` — the app models several Block generations explicitly.
- `meaterlinkenabled` and `meaterlink` strings survive in 5.1.0, so the LAN feature still has a
  switch in the app.
- Still open: whether a block answers an unknown `deviceID`; the temperature scale in `CookStatus`;
  messages over 1500 bytes; and the direction of the 7887 simulator traffic.

## Third pass: the transport, the version constants and probe injection

Read from 5.1.0's dex (`Z5/l`, `h6/a`, `T6/g`, `T6/i`) and the 2024 decompile.

### The MEATER Link service, 5.1.0

`Z5/l` is a singleton service. Its `c()` does, in order: log `"Opening socket..."`, construct
`new T6/g(7878, callback)` and start it, take the bound socket, wrap it in `T6/i` (the sender), and
post a 1 ms delayed runnable. Its constructor builds the broadcast target as
`new MEATERLinkAddress("255.255.255.255", 7878)`. `a()` closes the socket and marks every Block's
link state as down. So the port, the shared-port broadcast model and the "app both sends and
receives on 7878" behaviour are confirmed in the current app, not just in 2.11.0.

`x(byte[], address)` is the receive path: `MeaterLinkMessage.ADAPTER.decode(bytes)` straight off the
datagram, then dispatch on which body is present — `subscriptionMessage`, `setupMessage`,
`masterStatusMessage`, temperature log and request, and so on. One protobuf message per datagram,
no framing layer of its own. Log lines are of the form `"REC %s : MASTER-STATUS (msg:%d)"`.

`G(header, address)` validates every v3 header before anything else:

- `meaterLinkIdentifier` must equal `MeaterLinkMajorVersion.MEATER_LINK_ID` = **21578**;
- `versionMajor` must equal `MeaterLinkMajorVersion.MEATER_LINK_MAJOR_LATEST` = **17**;
- otherwise it logs `"Invalid ML header from %s (Got MLID %d, expected %d)"` and drops the packet.

`MeaterLinkMinorVersion.MEATER_LINK_MINOR_LATEST` = **4**. `x()` additionally compares the header's
major against the *v2* set's latest major and routes to the legacy decoder when they match, which is
how one port serves both generations: v3 headers carry major 17, the legacy v2 set carries 2.

### Probe injection on UDP 7887 is a working feature

`h6/a` is the probe-simulator service: `c()` binds `new T6/g(7887, callback)`, starts it and wraps the
socket in a sender, exactly like `Z5/l` does for 7878. Its receive path decodes **`ProbeTestMessage`**,
not `SimulatedProbeMessage`, and then:

1. looks up or creates a probe by `probeSerialNum` and `probeId`,
2. sets its connection method to `DeviceConnectionMethod.PROBE_SIM` and its state to `CONNECTED`,
3. clears its parent device (`setParentDeviceID(0)`) and stamps `lastSeen`,
4. pushes it into the app's device list,
5. applies `ambientTemp` (and the other fields) to the probe model.

It is started from `MeaterLinkService` (`g`, `h`) and from `Z5/f->j`, i.e. it runs alongside MEATER
Link. No debug-build gate was visible on the start path, though whether a user-facing switch exists
was not established.

`ProbeTestMessage` (tags from the 2024 decompile; 1 and 2 are `REQUIRED`):

| Tag | Field | Type |
| --- | --- | --- |
| 1 | `meaterLinkIdentifier` | uint32, must be 21578 |
| 2 | `probeSerialNum` | uint64 |
| 3 | `probeId` | uint32 |
| 4 | `internalTemp` | uint32 |
| 5 | `ambientTemp` | uint32 |
| 6 | `battery` | uint32 |
| 7 | `signalLevel` | uint32 |
| 8 | `chargingState` | bool |

That is a probe the official app will display, built from three mandatory fields and sent as one
datagram to `<phone-ip>:7887`. It needs no probe, no charger and no cloud — the first thing in this
research that can be tried today, and it also gives a way to watch how the app renders values we
choose (which is how the temperature scale question gets answered without a block).

`SimulatedProbeMessage` (the fuller BLE-over-UDP union with advertising, service discovery and
characteristic updates) is a different, richer protocol; the app's 7887 listener does not use it, so
whatever consumes it was not found in this pass.

### Still open

Whether a block answers an unknown `deviceID`; the numeric scale of `CookStatus` and
`ProbeTestMessage` temperatures; datagrams over 1500 bytes; and what consumes `SimulatedProbeMessage`.

## Trying it: feed the app a fake probe

`scripts/meater_probe_sim.py` sends the datagram described above. Pure standard library, no
protobuf dependency, no hardware.

    # see the bytes without sending anything
    python3 scripts/meater_probe_sim.py --host 192.168.1.50 --internal 205 --ambient 250 --dry-run

    # one datagram to a phone
    python3 scripts/meater_probe_sim.py --host 192.168.1.50 --internal 205 --ambient 250

    # keep it alive, values in tenths of a degree
    python3 scripts/meater_probe_sim.py --host 192.168.1.50 --internal 20.5 --ambient 25 --scale 10 --count 0

    # every phone on the LAN
    python3 scripts/meater_probe_sim.py --host 255.255.255.255 --count 0

Run it from any machine that can reach the phone: a laptop on the same WiFi, or the Home Assistant
host. The phone must have the MEATER app running, because the listener belongs to `MeaterLinkService`.

What to watch for, in order:

1. Does a probe appear at all? If not, the datagram never reached the app (phone firewall, wrong
   interface, or the service is not running) — try broadcast and a different sender.
2. Does it show the temperatures? That answers the scale question: send `--internal 205` and read what
   the app prints. 205 could be 20.5 °C (tenths) or something else; `--scale` exists so the same test
   can be repeated with 1, 10, 16 and 32 without editing the script.
3. Does it stay? If the probe disappears, the app probably wants periodic updates; `--count 0` covers
   that, and the interval can be lowered.
4. Do several serials coexist? Run the script twice with different `--serial` and `--probe-id`; the app
   models a limited number of probes, and which ones it accepts is not known here.

If a probe does appear, KCE can mirror any probe it knows about into the official app: the values are
whatever we send, so a probe read over BLE, a simulated cook, or a test fixture all look the same to
the app. That is a one-way display channel, not a replacement for the integration.

### No release, no install

The script is standalone: it is not imported by the integration, so it needs no release, no
`update/install`, no Home Assistant restart. Run it from any machine with Python 3 that can reach the
phone — a laptop on the same WiFi is the easiest.

Without Python, the same datagram can be sent from any bash shell, because bash writes to
`/dev/udp` directly. This is the exact payload for identifier 21578, serial 1, probe id 1, internal
205 and ambient 250:

    printf '\x08\xca\xa8\x01\x10\x01\x18\x01\x20\xcd\x01\x28\xfa\x01' > /dev/udp/<phone-ip>/7887

(Verified byte for byte against the script's output. Change `\x20\xcd\x01` and `\x28\xfa\x01` to send
other values; both are varints.)

### Two interfaces on the HA host

An HAOS box with both WiFi and Ethernet has two routes. A broadcast to `255.255.255.255` leaves by the
default-route interface, which may not be the one the phone is on, so prefer **unicast to the phone's
IP** there. The phone and the sending interface must be on the same subnet; if the phone is on the
WiFi and the host's default route is the Ethernet, the datagram will not arrive even though both
machines "are on the network".

### `probeId` is a device type, not a free id

The handler calls `MEATERDeviceType.getTypeFromProbeNumber(probeId)`, so the value must be one of the
enum's own numbers or `newDevice` returns null and the app logs `"Received simulator message from %s"
`/`"Received invalid ProbeSim message from %s"` and drops the datagram. The numbers, from
`MEATERDeviceType`:

| probeNumber | Type | probeNumber | Type |
| --- | --- | --- | --- |
| 0 | `PROBE` (plain MEATER) | 112 | `SECOND_GENERATION_PLUS` |
| 1–4 | `BLOCK_PROBE_ONE…FOUR` | 128 | `PLUS` |
| 5 / 6 | `THERMOMIX_PROBE` / `TRAEGER_PROBE` | 129 | `PLUS_SE` |
| 8 | `BLOCK` | 144 | `SECOND_GENERATION_TRAEGER_PLUS` |
| 16 | `SECOND_GENERATION_PROBE` | 162 / 164 | second-generation two/four-probe Block |
| 17–20 | `SECOND_GENERATION_BLOCK_PROBE_*` | 177–180 | third-generation probe Blocks |
| 21 / 22 | second-generation Thermomix/Traeger probe | 64 | `AMBER` |

The tool therefore defaults to **0**, the plain probe; anything else describes a different product and
the app will draw it as that product.

### Two gates inside the handler

- `T6/j.b(serial, probeId, PROBE_SIM)` → `MEATERDevice.newDevice(probeId, deviceID)` needs
  `probeId != -1` and `deviceID != 0`, then a class from the table above. An unknown number is the
  "invalid" path.
- After the device is added, `isPaired()` is tested and **the whole temperature/battery block is
  skipped when the probe is not paired**. A freshly injected probe has just been created by
  `newDevice`, which sets device id, probe number and connection method and nothing else, so it is
  unpaired by construction. That is the most likely reason a probe can appear in the list without
  values, and it may well need the probe to be registered through the app's own add-device flow
  first — which is the screen asking what kind of device you are connecting.

Other details: the battery field is divided by 10 before being stored (1000 shows as 100 %), and
`internalTemp`/`ambientTemp` are stored raw, so the unit question can only be settled by reading the
app's own display.

## Running the app in an emulator: what actually happens

The cloud workspace turned out to have `/dev/kvm` (vmx, 4 cores, 7 GB), so the app can be run for
real instead of only read. Recipe, for repeatability on a host without root: Temurin JDK 17 tarball,
`commandlinetools` + `platform-tools` + `emulator` + `system-images;android-33;default;x86_64` into
`/tmp`, `libX11` and `libX11-xcb` plus their X/Qt siblings fetched as `.deb` from the Ubuntu archive
and unpacked with `dpkg-deb -x` (no root needed), then `QT_QPA_PLATFORM=offscreen` and
`-no-window -gpu swiftshader_indirect`. Boot takes about 90 s.

MEATER 5.1.0 installs and runs there, reaches its cloud (it fetched `ssv6060-enc-v-3_0_10_30-live.bin`
and the Pro/Plus OTA images), and shows the normal "Ready to cook?" screen.

**But nothing listens.** `/proc/net/udp` in the guest has no entry for 7878 (`1EC6`) or 7887
(`1ECF`) on a fresh install, and a `ProbeTestMessage` sent to `127.0.0.1:7887` produces no probe and
no log line.

The reason is in the start path, and it corrects an earlier note here that said no gate was visible:

- `Z5/l` (7878) and `h6/a` (7887) are only started from `MeaterLinkService`'s `g()`/`h()`/`onStartCommand`.
- That service is started from `Lv5/g.B()`, which requires `LL6/c.Q()`.
- `LL6/c.Q()` reads a **SharedPreferences boolean, default false** — the app's own MEATER Link switch.
- `Lv5/g.y()`, the other guard, is just `!v5/g.F`, a foreground flag set in `Lv5/g.l`.
- `MeaterLinkService` is `exported=false`, so `adb shell am start-foreground-service` is refused with
  "not exported from uid …". `adb root` is not an option either: it took the emulator down.

So the listener is off until the app's own flow or setting turns it on. Probe injection therefore
remains unverified against a running app; the payload, the header and the device-type numbers are
verified against the code, not against behaviour.

### The switch exists, and turning it on is not enough

Settings → **MEATER Link** is there, with the text "MEATER Link allows other devices on the same
Wi-Fi network to access probe and cook data". Turning it on is confirmed by the accessibility tree
(`checked="true"`), and it survives a cold start — the screenshot is in `meater-emulator/`.

It does not open the sockets. After enabling it, cold-starting the app, and walking the real
add-device flow — My Devices → ADD DEVICE → *Scan for MEATER devices* → One probe → Product
Selection → the onboarding pages → the MEATER Pro / 2 Plus pairing scan — `/proc/net/udp` still has
no entry for 7878 or 7887, and the app never logs "Opening socket". The BLE scan itself does start
(`BtGatt.ScanManager: Start gattClientScanNative …`), ending in "No Device Found", as expected with no
probe in the room.

So the listener belongs to a later stage than the scan screen. `MeaterLinkService` is started from
`Lv5/g.B()`, and `B()` requires `LL6/c.Q()`, which reads the stored **`QSG_PERMISSION_PASSED`**
boolean (not the MEATER Link switch). That flag is written in `MeaterDevicesListActivity.onCreate`
and `v6/O.D` — the older devices list, which the current build does not route through for this flow.

Practical conclusion: with no paired device and without that older screen, MEATER Link's service is
never started, so nothing listens on 7878/7887 and the probe simulator cannot be reached. Whether a
genuinely paired probe would start it is untested — that is inference, not observation.

### Running the emulator yourself

`scripts/meater_emulator.sh` wraps what was done by hand here: `setup` fetches the SDK, an Android 33
image and creates an AVD (about 2 GB, outside the repo), `start` boots it, `install`/`launch` put the
MEATER app in it, `ports` reports whether 7878/7887 are bound, `send` pushes a static 14-byte sender
and fires the probe packet at `127.0.0.1:7887`, and `ui`/`tap` drive the app. The sender lives in the
guest because an adb forward is TCP-only and the guest's `10.0.2.16` is not reachable from the host.

### A virtual probe, found and paired by the app

The emulator never sees real Bluetooth, but its controller is netsim/rootcanal and a Bumble host
stack can join the same virtual radio as a second device. `scripts/meater_ble_peripheral.py` does
that and advertises as a first-generation MEATER. In the emulator the app went all the way through:
scan → **MEATER Probe Found** → **Congratulations. You're ready to go!** → the device listed under
**MY PAIRED PROBES**, and Device Details read our firmware characteristic as `v1.0.4_0`.

What made the difference, and where each piece came from (all of it from
`halted-ble-server-dev/`, the ESP32 attempt, plus the app's own code):

| Piece | Value | Why |
| --- | --- | --- |
| Address | `B8:1F:5E:12:34:56` | Apption Labs OUI; a foreign prefix gets the device greyed out |
| Manufacturer data | `7b 03` + `00` + 8-byte id | 0x037B is Apption Labs; nine bytes after the company id or the app reports "No Device Found" |
| Local name | `MEATER` | probe type 0x00 is the original; 0x80 is MEATER+ |
| Flags | `0x06` | general discoverable, BR/EDR not supported |
| Scan response | `0x180A` + `a75cc7fc-…` | both services a real probe advertises |
| GATT | Device Information (firmware `v1.0.4_0`) + MEATER service with temperature, battery, cook setup `caf28e64-…`, log mode `575d3bf1-…` | the app reads firmware and expects the cook-setup characteristic |

Two things learned by watching it fail:

* Without the manufacturer data the scan ends in "No Device Found" even though a second virtual
  controller on the same radio sees the advertisement perfectly — so the app filters on it.
* Our first temperature value was little-endian and the app answered **WARNING / OVER TEMPERATURE**;
  reading 0x9002 instead of 0x0290 is the giveaway. Big-endian raw values with the app's own
  `(raw + 8) / 32` make the warning disappear, so the characteristic is big-endian int16 pairs.

Still missing: the battery shows `?` in Device Details, no temperature line is visible in the app
yet, and starting a cook from this probe is untested. The peripheral also advertises again after
disconnecting (`auto_restart`), but whether the app then shows it as connected rather than
"Disconnected" has not been rechecked.

### The temperature and battery characteristics, from the source

`halted-ble-server-dev/MEATER_BLE_PROTOCOL.md` already had this analysis, and the decompiled
`Temperature.java` confirms it. The eight bytes of `7edda774-…` are three little-endian pairs plus
two spare bytes:

| Bytes | Field | Meaning |
| --- | --- | --- |
| 0–1 | tip | internal temperature, raw, 1/16 °C |
| 2–3 | ra | ambient slope coefficient |
| 4–5 | oa | ambient offset |
| 6–7 | — | unused here |

raw = `b[1] * 256 + b[0]`; the app doubles the 1/16 value and divides by 32, which is the same as
`raw / 16`. So 20.5 °C is 328 = `0x0148`, sent as `48 01`.

Ambient is not a second temperature but a correction:
`ambient = tip + max(0, (ra - min(48, oa)) * 9424 / 1487)`, in the same raw units. With ra and oa
both zero, ambient equals tip. Filling ra and oa with temperature values does not work: sending
`656, 656, 0` made the app show **Internal 41°** (656/16) and **Ambient 301°**, which is exactly
the formula above with ra = 656.

Battery (`2adb4877-…`) needs at least two bytes — `x5/a0.P` returns immediately on anything shorter,
which is why one byte showed as `?`. The level is `(b[1] * 256 + b[0]) * 10`, so `0A 00` is 100 %.

**Correction:** an earlier paragraph in this document claimed the characteristic is big-endian. That
was wrong; the pairs are little-endian and the noise came from the ambient coefficients.

Verified in the emulator, end to end, with this encoding:

- the probe is found, paired and listed under MY PAIRED PROBES;
- the Cooks card and the live cook screen both show **Internal 20°** — the 41°/301° seen earlier was
  the previous payload still on screen, not a second encoding;
- setting up a cook works: Beef → Roast → Roasting Joint → Oven → target 57° → **Start Cook** puts the
  app into **Estimating Cook Time** with Internal 20° / Target 57° and the cook named on the card;
- Device Details draws the battery icon **full** next to the signal bars and reads firmware `v1.0.4_0`.
  The app shows a battery glyph there, not a percentage, so 100 % cannot be read as a number.

What the app writes: when the cook starts it writes `00` to the log-mode characteristic
(`575d3bf1-…`), which the probe now accepts and remembers instead of failing the write. It does not
write the cook setup (`caf28e64-…`) in this flow — the probe only serves it on read.

### Why ambient showed "-", and what makes it display

`Probe.canDisplayAmbientTemperature()` decides it (`com/apptionlabs/meater_app/model/Probe.java:499`).
Unless the device type carries its own ambient sensor — `PROBE` (type 0), which is what this emulated
probe announces, does not — the app requires

```java
ambientTemperature >= internalTemperature + Temperature.fromCelsius(5)   // fromCelsius is * 32
  && ambientTemperature != -1024 && ambientTemperature >= 1
```

The view puts `"-"` in the circle whenever that is false (`I5/D0.java:214`), and `displayTemperature`
itself also prints `"-"` for the sentinel `-1024`.

With ra and oa both zero the correction is zero, so ambient equalled the internal temperature — a
cold probe on a counter, which the app deliberately refuses to label as ambient. Giving ra a value
lifts it: `ra = 100`, `oa = 0` gives `328 + (100 * 9424 / 1487) = 962`, i.e. 60 °C against 20.5 °C
internal, and both the Cooks card and the live cook screen then show **Ambient 60°**
(`meater-emulator/cooks-ambient-60c.png`, `meater-emulator/live-ambient-60c.png`).

The probe payload is now `48 01 64 00 00 00 00 00`.

### MEATER Plus (type 128): what the app needs, and what now works

`MEATERDeviceType` gives `PLUS` the raw type byte `128` (`PLUS_SE` is `129`), and it keeps the
1/16 °C resolution (`temperatureResolutionForDevice`, case 15), so the eight-byte temperature
payload is unchanged. What differs is the connection: the app routes a Plus through
`x5/C5749W` (MEATERPlusBLEConnection), which lives in the same service as the probe
(`x5/a0.n0` accepts `a75cc7fc`, `C9E2746C` and `49141A23`) and reads five extra characteristics.
Without them it pairs, calls the device MEATER Plus, then throws
`NullPointerException ... getProperties() on a null object reference` in `MEATERBLEReadOperation`
and stays Disconnected.

| Characteristic | Bytes | Meaning |
| --- | --- | --- |
| `E03C6CCC-…` | 1 | probe connection state: 0 connected, 1 disconnected, 2 not paired |
| `1CBFF55E-…` | 24+ | probe info: probe number, 8-byte device id, 15 bytes firmware |
| `370AABE7-…` | 1 | probe RSSI, signed |
| `22DB81C4-…` | 1 | Plus battery, percent |
| `BB9B2404-…` | 2 | chip temperature, int16 little-endian |

Two more gates showed up while testing:

- **Firmware.** Start Cook is refused with *"Your MEATER Plus needs to be updated before it can be
  used for cooking."* `MEATERPlus.needsFirmwareUpdate()` compares the reported firmware with the
  version the app ships, so a Plus has to report something newer than the bundled one. The probe now
  reports `v9.9.9_0` for type 128; a bare probe keeps `v1.0.4_0`.
- **Ambient still comes from `ra`.** The chip temperature characteristic is stored as the ambient
  reading in `x5/C5749W.F0`, but the probe's own temperature notification immediately overwrites it,
  so with `ra = 0` ambient went back to `-` even though the chip said 30 °C. That is consistent with
  the protocol: `meater-plus-probe.yaml` computes ambient from `ra`/`oa` for a real MEATER+ probe,
  so `ra` is the ambient channel, not a fudge.

Verified with `--probe-type 128` in the emulator:

- the app finds it as **MEATER Plus Found** and pairs it;
- My Devices shows **Connected via MEATER Plus**, "Connected to 1 probe"
  (`meater-emulator/plus-connected-cooks.png`);
- the Cooks card and live screen show **Internal 20° / Ambient 60°**
  (`meater-emulator/plus-live-ambient.png`);
- **Start Cook** reaches **Estimating Cook Time** with Target 57° on the named cook
  (`meater-emulator/plus-cook-started.png`).
