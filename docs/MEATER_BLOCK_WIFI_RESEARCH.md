# MEATER Block / WiFi docks — can we read one locally?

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

`c9e2746c` (the MEATER Pro / 2 Plus service) appears **zero** times in all three. The app therefore
does not carry the Pro service UUID as a literal; how it addresses Pro probes is not established
here. `a75cc7fc` does appear.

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
