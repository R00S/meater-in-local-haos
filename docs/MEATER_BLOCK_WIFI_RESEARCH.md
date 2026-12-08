# MEATER Block / WiFi docks — can we read one locally?

> **Status: open, and smaller than it looked.** Re-checked 2026-12-08 against the old
> non-obfuscated decompile (`meater_app`, recovered from git commit `23a28b4c^`). Two things
> changed: the old "HTTP-only" conclusion was based on a wrong premise, and the LAN protocol
> turns out to be UDP with a fully readable protobuf schema. What is still missing is the
> transport code, which is not in this decompile at all.

## The question

A MEATER Block, MEATER Pro Duo or MEATER Pro XL charger joins the WiFi network and talks to
MEATER Cloud. Two different things could be useful to us:

1. **Read the dock locally** (HA or ESP32 subscribes to it on the LAN) — no cloud, dock keeps
   its display and its WiFi range.
2. **Make the dock report to us instead of the cloud** — this is the one that needs the cloud
   endpoint replaced, and nothing below supports it.

The owner owns no such dock (only a MEATER+), so nothing here can be measured at home.

## What was believed before, and what is wrong with it

`halted-udp-server-dev/HTTP_DISCOVERY_PROTOCOL.md` (2025-11-21) concluded that a Block needs
"UDP discovery **and** an HTTP server", and ruled local work out on that basis. Re-reading the
decompile shows the HTTP part is narrower than that:

- the app's only HTTP use toward a block is **firmware download**:
  `BlockFirmwareUpdateActivity.java:635` builds
  `http://%d.%d.%d.%d:%d/ssv6060-main.bin` from the block's IP and a port getter. NanoHTTPD is
  bundled for that server side (and general client work), not as the cook-data channel.
- cook data does not travel over HTTP. The MEATER Link messages carry it.

So the earlier note's premise ("app discovers via UDP, then reads data over HTTP") is not
supported by this decompile and is corrected here.

## What the decompile does establish

### Transport constants (`data/ProtocolParameters.java`)

| Constant | Value | Meaning |
| --- | --- | --- |
| `MEATER_LINK_UDP_PORT` | `7878` | MEATER Link port |
| `MEATER_LINK_BROADCAST_ADDR` | `"ML.BroadCast"` | declared, **never referenced** elsewhere in this decompile |
| `MAX_UDP_MSG_LENGTH` | `1500` | one datagram per message, most likely |
| `MEATER_PROBE_SIM_UDP_PORT` | `7887` | a separate probe-simulator port |

### Message envelope (`v3protobuf/MeaterLinkMessage.java`)

One required header (tag 1) plus exactly one message body, tags 2–15:

| Tag | Message | Direction (inferred) |
| --- | --- | --- |
| 1 | `MeaterLinkHeader` (required) | both |
| 2 | `SubscriptionMessage` | client → master |
| 3 | `MasterMessage` | master → client (presence beacon) |
| 4 | `SetupMessage` | both |
| 5 | `TemperatureHistoryRequestMessage` | client → master |
| 6 | `TemperatureHistoryMessage` | master → client |
| 7 | `BlockFirmwareUpdateMessage` | master → client |
| 8 | `NetworkSettingsRequestMessage` | client → master |
| 9 | `NetworkSettingsMessage` | master → client |
| 10 | `MasterStatusRequestMessage` | client → master |
| 11 | `MasterStatusMessage` | master → client |
| 12 | `OngoingRecipeDiscoveryMessage` | master → client |
| 13 | `OngoingRecipeSubscriptionMessage` | client → master |
| 14 | `OngoingRecipeMessage` | master → client |
| 15 | `PingPongMessage` | both |

### Header (`v3protobuf/MeaterLinkHeader.java`)

`meaterLinkIdentifier = 21578`, `versionMajor = 2`, `versionMinor = 1`,
`messageNumber = 0`, `deviceId = 0` — i.e. the wire format identifies itself and carries a
sequence number, which is what a reader would use to drop duplicates and detect loss.

The v1 and v2 variants are present too (`v1protobuf/`, `v2protobuf/`), so the version field is
meaningful and old blocks may speak 1.x.

## What the decompile does NOT establish

- **The transport code is absent.** Classes referenced by the readable code (`k`, `x`, `t6`,
  `g`, `c6`, `e6`, `f8`, `j6`, `l6`, `s6`, `t5`, `y5`) are not in the tree, and a search for
  `DatagramSocket`, `DatagramChannel`, `MulticastSocket`, `InetSocketAddress` or
  `NetworkInterface` finds only NanoHTTPD and two activities. So the code that opens port 7878
  was never decompiled. This is a **partial** decompile, which the old notes did not say.
- **Framing is unknown.** One protobuf message per datagram is likely (`MAX_UDP_MSG_LENGTH`
  1500) but not proven; multiplexing or a length prefix would change any implementation.
- **Whether a block accepts an arbitrary client** is unknown: `SubscriptionMessage` exists,
  which suggests a subscribe model, but what it must contain (probe ids? device id? auth?) is
  in the missing code.
- **The cloud endpoint** is not configurable anywhere in what we have. The outbound leg is
  authenticated TLS to MEATER's servers; redirecting it would need DNS/TLS interception with a
  certificate the dock trusts, and nothing suggests that is possible.
- **The HTTP port** on a block: `BlockFirmwareUpdateActivity` reads it from an obfuscated
  getter (`this.f9223a0.F()`), so the firmware server's port number is not visible here.

## What would settle it, cheapest first

1. **Complete the decompile.** The missing obfuscated packages are in the same APK; a jadx run
   that keeps every package (`--no-res`, `--show-bad-code`) would expose the UDP transport. No
   hardware needed. This is the recommended next step.
2. **A capture from a real block** — `tcpdump -i any -n udp port 7878` while the app talks to
   it. Confirms framing and whether a third-party client is answered. Needs hardware the owner
   does not have.
3. **Community evidence** — someone else's MEATER Link capture. Only worth using if it lands in
   this repo with its provenance.

Until one of those exists, KCE supports a WiFi dock through its **BLE relay face** (the
MEATER Pro dock has none) or through the official MEATER cloud integration. Both are documented
in the README.

## Not to be confused with

- `halted-ble-server-dev/` — making an ESP32 *look like* a MEATER to the app. Opposite direction.
- `halted-udp-server-dev/` — making an ESP32 *look like a Block* to the app. Also opposite
  direction, and the harder one (it needs the whole master side).
- This document — reading a real block. A client, not an emulator, which is why it is a much
  smaller job if the framing is ever confirmed.
