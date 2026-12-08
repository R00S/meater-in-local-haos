#!/usr/bin/env python3
"""Send a MEATER ProbeTestMessage to the official MEATER app over UDP 7887.

Why this exists
---------------
The MEATER app runs a probe simulator: `h6/a` in the 5.1.0 dex binds UDP 7887 and decodes a
`ProbeTestMessage`, then creates a probe with connection method PROBE_SIM, marks it CONNECTED and
adds it to the device list (see docs/MEATER_BLOCK_WIFI_RESEARCH.md). Nothing about that path is
gated on a debug build, and it needs no probe, charger or cloud - only that this machine can reach
the phone.

Message layout (v3protobuf/ProbeTestMessage, tags 1 and 2 are REQUIRED):

    1  meaterLinkIdentifier  uint32   must be 21578
    2  probeSerialNum        uint64
    3  probeId               uint32   a DEVICE TYPE, not a free id (see PROBE_TYPES)
    4  internalTemp          uint32
    5  ambientTemp           uint32
    6  battery               uint32
    7  signalLevel           uint32
    8  chargingState         bool

Every field is a plain varint, so this needs no protobuf library.

probeId is looked up with MEATERDeviceType.getTypeFromProbeNumber, so it has to be one of the
enum's own numbers or the app logs "Received invalid ProbeSim message" and drops the packet. 0 is
the plain MEATER probe, 128 is the MEATER+, 112 the second-generation probe. The app divides the
battery value by 10, so 1000 reads as 100%.

The temperature scale is NOT established. Pass raw values, or use --scale to convert from degrees:
the app's own model is suspected to hold tenths of a degree or raw probe units, so try 1, 10, 16
and 32 and watch what the app shows. That experiment is the point of the tool.

Examples
--------
    # one datagram, raw values, printed first
    python3 scripts/meater_probe_sim.py --host 192.168.1.50 --internal 200 --ambient 250 --dry-run

    # keep a probe alive, 20.5 C tip and 25 C ambient in tenths of a degree
    python3 scripts/meater_probe_sim.py --host 192.168.1.50 \
        --internal 20.5 --ambient 25 --scale 10 --count 0

    # every phone on the LAN
    python3 scripts/meater_probe_sim.py --host 255.255.255.255 --count 0

This is a development tool. It is not imported by the integration.
"""

from __future__ import annotations

import argparse
import socket
import sys
import time

MEATER_LINK_ID = 21578
DEFAULT_PORT = 7887
DEFAULT_SERIAL = 0x0000000000000001


def _varint(value: int) -> bytes:
    """Encode an unsigned integer as a protobuf varint."""
    if value < 0:
        raise ValueError("varint fields are unsigned")
    out = bytearray()
    while True:
        chunk = value & 0x7F
        value >>= 7
        if value:
            out.append(chunk | 0x80)
        else:
            out.append(chunk)
            return bytes(out)


def _read_varint(data: bytes, index: int) -> tuple[int, int]:
    """Read one varint, returning (value, next index)."""
    value = 0
    shift = 0
    while True:
        if index >= len(data):
            raise ValueError("truncated varint")
        byte = data[index]
        index += 1
        value |= (byte & 0x7F) << shift
        if not byte & 0x80:
            return value, index
        shift += 7


def _field(number: int, value: int) -> bytes:
    """Encode one varint field (wire type 0)."""
    return _varint((number << 3) | 0) + _varint(value)


def encode_probe_test(
    *,
    serial: int,
    probe_id: int | None = None,
    internal: int | None = None,
    ambient: int | None = None,
    battery: int | None = None,
    signal_level: int | None = None,
    charging: bool | None = None,
    identifier: int = MEATER_LINK_ID,
) -> bytes:
    """Build a ProbeTestMessage datagram payload."""
    payload = _field(1, identifier) + _field(2, serial)
    for number, value in (
        (3, probe_id),
        (4, internal),
        (5, ambient),
        (6, battery),
        (7, signal_level),
    ):
        if value is not None:
            payload += _field(number, value)
    if charging is not None:
        payload += _field(8, 1 if charging else 0)
    return payload


_NAMES = {
    1: "meaterLinkIdentifier",
    2: "probeSerialNum",
    3: "probeId",
    4: "internalTemp",
    5: "ambientTemp",
    6: "battery",
    7: "signalLevel",
    8: "chargingState",
}


def decode_probe_test(data: bytes) -> dict[int, int]:
    """Decode a payload back, used by --dry-run to prove the encoding round-trips."""
    fields: dict[int, int] = {}
    index = 0
    while index < len(data):
        key, index = _read_varint(data, index)
        number, wire_type = key >> 3, key & 0x7
        if wire_type != 0:
            raise ValueError(f"field {number} has wire type {wire_type}, expected 0")
        fields[number], index = _read_varint(data, index)
    return fields


def _scaled(value: float | None, scale: float) -> int | None:
    if value is None:
        return None
    return int(round(value * scale))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Send a MEATER ProbeTestMessage (probe simulator) to the official app on UDP 7887.",
    )
    parser.add_argument("--host", required=True, help="phone IP, or 255.255.255.255 for broadcast")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help=f"UDP port (default {DEFAULT_PORT})")
    parser.add_argument(
        "--serial",
        default=hex(DEFAULT_SERIAL),
        help="probe serial as an integer (0x... accepted); keep it stable per simulated probe",
    )
    parser.add_argument(
        "--probe-id",
        type=int,
        default=0,
        help="device type number: 0 MEATER probe (default), 1-4 block probes, 8 Block, "
        "16 second-generation probe, 112 second-generation plus, 128 MEATER+, 129 Plus SE",
    )
    parser.add_argument("--internal", type=float, help="internal (tip) temperature")
    parser.add_argument("--ambient", type=float, help="ambient temperature")
    parser.add_argument("--battery", type=int, help="battery level; the app divides by 10, so 1000 = 100%%")
    parser.add_argument("--signal", type=int, help="signal level")
    parser.add_argument("--charging", action="store_true", help="report the probe as charging")
    parser.add_argument(
        "--scale",
        type=float,
        default=0.0,
        help="multiply the temperatures by this before sending (0 = send them as raw integers)",
    )
    parser.add_argument("--interval", type=float, default=1.0, help="seconds between datagrams")
    parser.add_argument("--count", type=int, default=1, help="datagrams to send; 0 = until interrupted")
    parser.add_argument("--dry-run", action="store_true", help="print the payload and exit")
    args = parser.parse_args(argv)

    try:
        serial = int(args.serial, 0)
    except ValueError:
        print(f"--serial must be an integer or 0x... value, got {args.serial!r}", file=sys.stderr)
        return 2

    scale = args.scale
    payload = encode_probe_test(
        serial=serial,
        probe_id=args.probe_id,
        internal=_scaled(args.internal, scale) if scale else (int(args.internal) if args.internal is not None else None),
        ambient=_scaled(args.ambient, scale) if scale else (int(args.ambient) if args.ambient is not None else None),
        battery=args.battery,
        signal_level=args.signal,
        charging=True if args.charging else None,
    )

    decoded = decode_probe_test(payload)
    print(f"payload: {len(payload)} bytes, {payload.hex()}")
    print("fields : " + ", ".join(f"{_NAMES.get(k, k)}={v}" for k, v in sorted(decoded.items())))
    if args.internal is not None and scale == 0:
        print("note   : raw temperature values; the app's scale is unknown, try --scale 1/10/16/32")

    if args.dry_run:
        print("dry run: nothing sent")
        return 0

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    if args.host.endswith(".255") or args.host == "255.255.255.255":
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)

    sent = 0
    try:
        while args.count == 0 or sent < args.count:
            try:
                sock.sendto(payload, (args.host, args.port))
            except OSError as error:
                print(f"send failed: {error}", file=sys.stderr)
                return 1
            sent += 1
            print(f"{time.strftime('%H:%M:%S')} sent #{sent} to {args.host}:{args.port}")
            if args.count == 0 or sent < args.count:
                time.sleep(args.interval)
    except KeyboardInterrupt:
        print("\ninterrupted")
    finally:
        sock.close()

    print(f"done: {sent} datagram(s). The app should list the probe; if not, check the phone's firewall.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
