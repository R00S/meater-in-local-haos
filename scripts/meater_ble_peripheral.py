#!/usr/bin/env python3
"""Advertise a virtual MEATER probe over the Android emulator's Bluetooth.

The emulator has no real Bluetooth: its controller is netsim/rootcanal, and a
Bumble host stack can join the same virtual radio as a second device. This script
makes that second device look like a first-generation MEATER probe, so the app's
"Add device" scan can find it.

Everything here comes from the app's own code and from a real probe capture, both
written up in docs/MEATER_BLOCK_WIFI_RESEARCH.md and halted-ble-server-dev/:

  * the address must use an Apption Labs OUI (B8:1F:5E or E4:B3:23), or the app
    greys the device out             (halted-ble-server-dev/MAC_ADDRESS_INVESTIGATION.md)
  * the advertisement needs the 0x037B manufacturer data with nine bytes after the
    company id, or the app reports "No Device Found"
                                     (halted-ble-server-dev/FIX_NO_DEVICE_FOUND.md)
  * services advertised: 0x180A and a75cc7fc-c956-488f-ac2a-2dbc08b63a04
  * pairing is gated on the cook-setup characteristic
    caf28e64-3b17-4cb4-bb0a-2eaa33c47af7 being present
                                     (halted-ble-server-dev/GROUND_TRUTH_VERIFICATION.md)

    pip install 'bumble[android]'
    scripts/meater_emulator.sh start
    python3 scripts/meater_ble_peripheral.py

The temperature and battery bytes are placeholders: they make the GATT table
readable, they are not a verified encoding of a real probe's readings.
"""

import argparse
import asyncio
import logging
import sys

from bumble.core import UUID, AdvertisingData
from bumble.device import Device, DeviceConfiguration
from bumble.gatt import (
    Characteristic,
    CharacteristicValue,
    Service,
    GATT_FIRMWARE_REVISION_STRING_CHARACTERISTIC,
    GATT_MANUFACTURER_NAME_STRING_CHARACTERISTIC,
)
from bumble.hci import Address
from bumble.transport import open_transport

# From the app's own UUID map, x5/N;-><clinit> in 5.1.0.
MEATER_SERVICE = UUID("a75cc7fc-c956-488f-ac2a-2dbc08b63a04")
TEMPERATURE_CHARACTERISTIC = UUID("7edda774-045e-4bbf-909b-45d1991a2876")
BATTERY_CHARACTERISTIC = UUID("2adb4877-68d8-4884-bd3c-d83853bf27b8")
COOK_SETUP_CHARACTERISTIC = UUID("caf28e64-3b17-4cb4-bb0a-2eaa33c47af7")
LOG_MODE_CHARACTERISTIC = UUID("575d3bf1-2757-45ad-94d9-875c2f6120d3")
DEVICE_INFORMATION_SERVICE = UUID("180a")

APPTION_LABS_COMPANY_ID = 0x037B  # written little-endian into the advertisement


def advertisement_data(name: str, device_id: bytes, probe_type: int) -> bytes:
    """Flags + local name + Apption Labs manufacturer data, 24 bytes."""
    manufacturer = (
        APPTION_LABS_COMPANY_ID.to_bytes(2, "little")
        + bytes([probe_type])
        + device_id
    )
    return bytes(
        AdvertisingData(
            [
                (
                    AdvertisingData.FLAGS,
                    bytes(
                        [
                            AdvertisingData.LE_GENERAL_DISCOVERABLE_MODE_FLAG
                            | AdvertisingData.BR_EDR_NOT_SUPPORTED_FLAG
                        ]
                    ),
                ),
                (AdvertisingData.COMPLETE_LOCAL_NAME, name.encode()),
                (AdvertisingData.MANUFACTURER_SPECIFIC_DATA, manufacturer),
            ]
        )
    )


def scan_response_data() -> bytes:
    """The two services a real probe advertises: 0x180A and the MEATER service."""
    return bytes(
        AdvertisingData(
            [
                (
                    AdvertisingData.COMPLETE_LIST_OF_16_BIT_SERVICE_CLASS_UUIDS,
                    DEVICE_INFORMATION_SERVICE.to_bytes(),
                ),
                (
                    AdvertisingData.COMPLETE_LIST_OF_128_BIT_SERVICE_CLASS_UUIDS,
                    MEATER_SERVICE.to_bytes(force_128=True),
                ),
            ]
        )
    )


def build_services():
    """The two services, plus the characteristics worth notifying on."""
    # The app writes the cook setup (a long write, so it lands via prepare/execute) and then
    # reads it back; a characteristic without a write function breaks that exchange.
    written = {"cook_setup": bytes(8), "log_mode": bytes([0x00])}

    def remember(name):
        def handler(connection, value):
            written[name] = bytes(value)
            print(f"skrev {name}: {bytes(value).hex()}", flush=True)

        return handler

    # Big-endian: the app read our little-endian 656 as 36866 and shouted OVER TEMPERATURE.
    # 656 raw is 20.5 C by the app's own (raw + 8) / 32.
    # Temperature.V1, little-endian pairs: internal = getSignedInternalTemp(b[1], b[0]),
    # then a slope coefficient (b[3], b[2]) and an ambient offset (b[5], b[4]).
    # V1 raw is 1/16 C and the app doubles it, so 328 is 20.5 C. The two coefficients are
    # NOT temperatures: ambient = internal + max(0, (ra - min(48, oa)) * 9424 / 1487), so
    # filling them with 656 made the app shout OVER TEMPERATURE. ra = 0, oa = 48 keeps
    # ambient equal to internal.
    # halted-ble-server-dev/MEATER_BLE_PROTOCOL.md: bytes 1-2 tip, 3-4 ra, 5-6 oa, 7-8 aux,
    # each pair little-endian, raw in 1/16 C. 328 is 20.5 C (the app doubles it and divides
    # by 32). The app only shows ambient when it is at least 5 C above the internal reading
    # (Probe.canDisplayAmbientTemperature), so ra carries a correction of about 40 C:
    # ambient = tip + max(0, (ra - min(48, oa)) * 9424 / 1487) = 328 + 634 = 962 -> 60 C.
    temperature_value = bytes([0x48, 0x01, 0x64, 0x00, 0x00, 0x00, 0x00, 0x00])
    # Battery: fewer than two bytes is ignored; two bytes give value[1] * 256 + value[0] * 10.
    battery_value = bytes([0x0A, 0x00])  # 10 * 10 = 100%

    temperature_characteristic = Characteristic(
        TEMPERATURE_CHARACTERISTIC,
        Characteristic.Properties.READ | Characteristic.Properties.NOTIFY,
        Characteristic.Permissions.READABLE,
        CharacteristicValue(read=lambda _: temperature_value),
    )
    battery_characteristic = Characteristic(
        BATTERY_CHARACTERISTIC,
        Characteristic.Properties.READ | Characteristic.Properties.NOTIFY,
        Characteristic.Permissions.READABLE,
        CharacteristicValue(read=lambda _: battery_value),
    )

    services = [
        Service(
            DEVICE_INFORMATION_SERVICE,
            [
                Characteristic(
                    GATT_MANUFACTURER_NAME_STRING_CHARACTERISTIC,
                    Characteristic.Properties.READ,
                    Characteristic.Permissions.READABLE,
                    CharacteristicValue(read=lambda _: b"Apption Labs"),
                ),
                Characteristic(
                    GATT_FIRMWARE_REVISION_STRING_CHARACTERISTIC,
                    Characteristic.Properties.READ,
                    Characteristic.Permissions.READABLE,
                    CharacteristicValue(read=lambda _: b"v1.0.4_0"),
                ),
            ],
        ),
        Service(
            MEATER_SERVICE,
            [
                temperature_characteristic,
                battery_characteristic,
                Characteristic(
                    COOK_SETUP_CHARACTERISTIC,
                    Characteristic.Properties.READ
                    | Characteristic.Properties.WRITE
                    | Characteristic.Properties.WRITE_WITHOUT_RESPONSE,
                    Characteristic.Permissions.READABLE | Characteristic.Permissions.WRITEABLE,
                    CharacteristicValue(
                        read=lambda _: written["cook_setup"],
                        write=remember("cook_setup"),
                    ),
                ),
                Characteristic(
                    LOG_MODE_CHARACTERISTIC,
                    Characteristic.Properties.READ | Characteristic.Properties.WRITE,
                    Characteristic.Permissions.READABLE | Characteristic.Permissions.WRITEABLE,
                    CharacteristicValue(
                        read=lambda _: written["log_mode"],
                        write=remember("log_mode"),
                    ),
                ),
            ],
        ),
    ]
    return services, temperature_characteristic, battery_characteristic, temperature_value, battery_value


async def run(args):
    async with await open_transport(args.transport) as (hci_source, hci_sink):
        device = Device.from_config_with_hci(
            DeviceConfiguration(
                name=args.name,
                address=Address(args.address, Address.PUBLIC_DEVICE_ADDRESS),
                advertising_interval_min=100.0,
                advertising_interval_max=150.0,
            ),
            hci_source,
            hci_sink,
        )
        await device.power_on()
        (
            services,
            temperature_characteristic,
            battery_characteristic,
            temperature_value,
            battery_value,
        ) = build_services()
        device.add_services(services)

        device.on(
            "connection",
            lambda connection: print(f"anslutning från {connection.peer_address}", flush=True),
        )

        async def heartbeat():
            """A probe that never notifies looks dead in the app; send readings every 2 s."""
            while True:
                await asyncio.sleep(2)
                if device.connections:
                    try:
                        await device.notify_subscribers(
                            temperature_characteristic, temperature_value
                        )
                        await device.notify_subscribers(battery_characteristic, battery_value)
                    except Exception:  # noqa: BLE001 - a dropped link must not end the run
                        pass

        asyncio.create_task(heartbeat())

        adv = advertisement_data(args.name, bytes.fromhex(args.device_id), args.probe_type)
        scan_rsp = scan_response_data()
        # auto_restart matters: the app disconnects after pairing, and a probe that stops
        # advertising then is stuck showing "Disconnected" in My Devices.
        await device.start_advertising(
            advertising_data=adv, scan_response_data=scan_rsp, auto_restart=True
        )
        print(
            f"annonserar {args.name!r} som {args.address} med Apption Labs-data "
            f"({len(adv)} byte annons + {len(scan_rsp)} byte scan response). Ctrl+C avslutar.",
            flush=True,
        )
        await asyncio.Event().wait()


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--name", default="MEATER")
    parser.add_argument("--address", default="B8:1F:5E:12:34:56", help="must use an Apption Labs OUI")
    parser.add_argument("--device-id", default="4c0b823523a398ea", help="8 bytes, hex")
    parser.add_argument("--probe-type", type=int, default=0, help="0 = MEATER, 0x80 = MEATER+")
    parser.add_argument("--transport", default="android-netsim")
    parser.add_argument("-v", "--verbose", action="store_true")
    args = parser.parse_args()

    if len(bytes.fromhex(args.device_id)) != 8:
        parser.error("--device-id must be exactly 8 bytes of hex")

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(asctime)s %(levelname)-8s %(name)s: %(message)s",
    )
    try:
        asyncio.run(run(args))
    except KeyboardInterrupt:
        return 0
    except Exception as error:  # noqa: BLE001 - transport errors are what matter here
        print(f"fel: {type(error).__name__}: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
