"""Find a MEATER probe's BLE address and put it where the ESP32 firmware reads it.

`ble_client` takes a static `mac_address`, so an ESPHome build needs the address before it
exists — nothing at runtime can fill it in. What Home Assistant *can* do is hear the probe's
advertisements (no connection, no third-party scanner app) and write the chosen address into
the ESPHome `secrets.yaml` that the firmware build reads. That is the whole job of this
module.

Pure Python on purpose: no Home Assistant imports, so the config flow can decide when
Bluetooth is unavailable and the logic is unit-testable without an HA instance.
"""

from __future__ import annotations

import os
import re
import shutil
from pathlib import Path
from typing import Any, Iterable, Mapping

# Apption Labs, the manufacturer of every MEATER. The manufacturer ID rides in the primary
# advertising packet, which is also what a Bluetooth proxy forwards most reliably.
APPTION_LABS_MANUFACTURER_ID = 0x037B

# The service a probe of each family advertises. A probe only reports its own family, and
# the charger advertises itself separately — connecting to the charger is not possible.
MEATER_PLUS_SERVICE = "a75cc7fc-c956-488f-ac2a-2dbc08b63a04"
MEATER_PRO_SERVICE = "c9e2746c-59f1-4e54-a0dd-e1e54555cf8b"
MEATER_DOCK_SERVICE = "dcbb67ca-64fb-41a3-99d1-5d9fd8cf33ca"

# Standard Device Information Service (Bluetooth SIG 0x180A). A MEATER Block or Smart Charger
# relays a docked probe through the same GATT interface as a probe, but advertises this service
# instead of a MEATER one — the MEATER service is a GATT-layer detail there, only visible after
# connecting. So the address is a real target even though the family is not advertised.
DEVICE_INFO_SERVICE = "0000180a-0000-1000-8000-00805f9b34fb"

FAMILY_PLUS = "plus"
FAMILY_PRO = "pro"
FAMILY_RELAY = "relay"
FAMILY_DOCK = "dock"
FAMILY_UNKNOWN = "unknown"
# Not a family a probe advertises: the board that reads a probe and serves it on to the app. The
# address it is given is the same one the plain reader takes, because the relay is what is read.
FAMILY_PRESENTER = "presenter"

# Which secrets key and which YAML file belong to each family.
SECRETS_KEY_BY_FAMILY: dict[str, str] = {
    FAMILY_PLUS: "meater_mac_address",
    FAMILY_PRO: "meater_pro_mac_address",
    FAMILY_PRESENTER: "meater_mac_address",
}
YAML_FILE_BY_FAMILY: dict[str, str] = {
    FAMILY_PLUS: "meater.yaml",
    FAMILY_PRO: "meater-pro.yaml",
    FAMILY_PRESENTER: "meater-presenter.yaml",
}

# The three presenter files, and the product the MEATER app is shown with each. The board, the
# wiring, the secrets key and the sensor names are the same in all three, so the choice is about
# what the app sees, never about what the board reads. The MEATER+ is the default because the app
# accepts it for any probe; the other two exist for one reason each — a plain MEATER is what that
# probe's owner recognises, and a second-generation probe carries its own ambient sensor, so its
# ambient shows before an oven is hot.
PRESENTER_DEVICE_PLUS = "plus"
PRESENTER_DEVICE_PROBE = "probe"
PRESENTER_DEVICE_2PLUS = "2plus"
DEFAULT_PRESENTER_DEVICE = PRESENTER_DEVICE_PLUS
PRESENTER_FILE_BY_DEVICE: dict[str, str] = {
    PRESENTER_DEVICE_PLUS: "meater-presenter.yaml",
    PRESENTER_DEVICE_PROBE: "meater-presenter-probe.yaml",
    PRESENTER_DEVICE_2PLUS: "meater-presenter-2plus.yaml",
}
PRESENTER_DEVICE_LABELS: dict[str, str] = {
    PRESENTER_DEVICE_PLUS: "MEATER+ (works with any probe)",
    PRESENTER_DEVICE_PROBE: "MEATER (plain probe)",
    PRESENTER_DEVICE_2PLUS: "MEATER 2 / Pro (second generation)",
}


def presenter_file(device: str | None = None) -> str:
    """The presenter file that shows the app this product; unknown means the default."""
    return PRESENTER_FILE_BY_DEVICE.get(
        device or "", PRESENTER_FILE_BY_DEVICE[DEFAULT_PRESENTER_DEVICE]
    )


def board_name_for_presenter(device: str | None = None) -> str:
    """The `esphome: name:` of that file — what Home Assistant prefixes its entity ids with."""
    return presenter_file(device).removesuffix(".yaml")


# `esphome: name:` in the bundled files. The board name is what Home Assistant prefixes every
# entity_id of that board with.
BOARD_NAME_BY_FAMILY: dict[str, str] = {
    FAMILY_PLUS: "meater",
    FAMILY_PRO: "meater-pro",
    FAMILY_PRESENTER: "meater-presenter",
}

# Which file to flash for a family's first and second probe. The second probe shares the board
# with the first (`meater-two.yaml` includes the same per-probe blocks twice with idx 1 and 2),
# so the first probe keeps its entities and the second gains its own.
YAML_FILE_BY_SLOT: dict[tuple[str, int], str] = {
    (FAMILY_PLUS, 1): "meater.yaml",
    (FAMILY_PLUS, 2): "meater-two.yaml",
    (FAMILY_PRO, 1): "meater-pro.yaml",
    (FAMILY_PRO, 2): "meater-pro-two.yaml",
    (FAMILY_PRESENTER, 1): "meater-presenter.yaml",
}

# The entities those files create. Home Assistant builds an entity_id from the board name plus
# the sensor's own name with the board's name stripped: the owner's board `bt_proxy_meater`
# publishes its "MEATER tip temperature" sensor as `sensor.bt_proxy_meater_tip_temperature`. The
# second probe's names carry " 2", which lands as `_2` on the end of the same board prefix.
ENTITY_SUFFIX_BY_SLOT: dict[int, str] = {1: "", 2: "_2"}
LABEL_BY_FAMILY: dict[str, str] = {
    FAMILY_PLUS: "MEATER / MEATER+",
    FAMILY_PRO: "MEATER Pro / MEATER 2 Plus",
    FAMILY_RELAY: "MEATER Block / Smart Charger (relay)",
    FAMILY_DOCK: "MEATER charger",
    FAMILY_UNKNOWN: "MEATER (model not reported)",
    FAMILY_PRESENTER: "MEATER+ presenter (this board serves the app)",
}

# Why a probe that was heard still cannot be written, as a translation key. A probe or relay
# whose model was not advertised has no error: its address is certain, so the user picks the
# family. Only the charger has nothing to connect to.
ERROR_KEY_BY_FAMILY: dict[str, str] = {
    FAMILY_DOCK: "probe_is_charger",
}

# The families a heard address can be when the probe's name and service UUID never arrived,
# which a Bluetooth proxy does by dropping the scan response. Order is what the picker shows.
FAMILY_CHOICE_LABELS: dict[str, str] = {
    FAMILY_PRO: LABEL_BY_FAMILY[FAMILY_PRO],
    FAMILY_PLUS: LABEL_BY_FAMILY[FAMILY_PLUS],
}

MAC_RE = re.compile(r"^(?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}$")
DEFAULT_ESPHOME_DIR = "esphome"
DEFAULT_SECRETS_NAME = "secrets.yaml"

# A household buys probes over time, so one family can own several addresses: the first probe
# takes the plain key, the next ones take `_2`, `_3`, … A fixed single key per family would
# silently overwrite the probe that is already flashed and working.
SECRETS_KEY_RE = re.compile(r"^(meater(?:_pro)?_mac_address)(?:_(\d+))?$")
SECRETS_LINE_RE = re.compile(r"^\s*([A-Za-z0-9_]+)\s*:\s*(.*?)\s*$")


def _normalise_uuid(value: str) -> str:
    """Lower-case a UUID and strip the braces some APIs keep around it."""
    return value.strip().lower().strip("{}")


def classify_probe(
    name: str | None,
    service_uuids: Iterable[str] | None = None,
    manufacturer_ids: Iterable[int] | None = None,
) -> dict[str, Any] | None:
    """Describe what a heard advertisement is, or None when it is not a MEATER.

    The family decides both the secrets key and which YAML file reads the probe. A Block or
    Smart Charger is heard too: it is a relay we can read, but it advertises no MEATER service,
    so its family cannot be read off the advertisement and the user picks it. A charger is
    reported so the user is told why it cannot be used instead of silently getting nothing.

    A probe advertises its name and service UUID in the scan response and the manufacturer
    data in the primary packet. A proxy that drops the scan response leaves the address
    certain and the family unstated; that is FAMILY_UNKNOWN, which `needs_family_choice`
    resolves by asking the user rather than by refusing the probe.
    """
    services = {_normalise_uuid(uuid) for uuid in service_uuids or ()}
    manufacturer = {int(entry) for entry in manufacturer_ids or ()}
    lowered_name = (name or "").lower()

    # The probe services are checked first on purpose. A MEATER+ charger takes its probe's
    # connection and re-advertises itself as a MEATER, so an advertisement that carries both the
    # charger service and a probe service is the relay we can actually read — refusing it because
    # the charger UUID is present would hide the one device that works. A charger advertising only
    # its own service is still rejected, because connecting to it answers ATT 0x0e.
    if MEATER_PRO_SERVICE in services:
        family = FAMILY_PRO
    elif MEATER_PLUS_SERVICE in services:
        family = FAMILY_PLUS
    elif MEATER_DOCK_SERVICE in services:
        family = FAMILY_DOCK
    elif "block" in lowered_name or "smart charger" in lowered_name:
        # A Block / Smart Charger relays through the probe's GATT interface and answers a
        # connection, so its address is worth writing — but which family's payload the relay
        # carries is not in the advertisement (the service UUID lives in GATT). Ask.
        family = FAMILY_RELAY
    elif DEVICE_INFO_SERVICE in services and APPTION_LABS_MANUFACTURER_ID in manufacturer:
        # The same relay when its name did not come through: it advertises the standard Device
        # Information service plus the Apption Labs manufacturer ID instead of a MEATER service.
        family = FAMILY_RELAY
    elif APPTION_LABS_MANUFACTURER_ID in manufacturer:
        family = FAMILY_UNKNOWN
    else:
        return None

    secrets_key = SECRETS_KEY_BY_FAMILY.get(family)
    return {
        "family": family,
        "label": LABEL_BY_FAMILY[family],
        "secrets_key": secrets_key,
        "yaml_file": YAML_FILE_BY_FAMILY.get(family),
        "usable": secrets_key is not None,
        "error_key": ERROR_KEY_BY_FAMILY.get(family),
    }


def merge_advertisement(
    probes: dict[str, dict[str, Any]],
    address: str,
    name: str | None = None,
    service_uuids: Iterable[str] | None = None,
    manufacturer_ids: Iterable[int] | None = None,
    rssi: int | None = None,
    service_data: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """Fold one advertisement into the per-address picture of a probe.

    A probe spreads its service UUID, its name and its manufacturer data over different
    packets, and a proxy only forwards some of them, so the family is decided once the
    listening window closes — not per packet.
    """
    key = address.upper()
    entry = probes.setdefault(
        key,
        {
            "address": key,
            "name": "",
            "services": set(),
            "manufacturer_ids": set(),
            "rssi": None,
        },
    )
    if name and not entry["name"]:
        entry["name"] = name
    entry["services"].update(_normalise_uuid(uuid) for uuid in service_uuids or ())
    # A firmware that names its service in a service-data field rather than in the
    # service-UUID list still says the same thing about the family.
    entry["services"].update(_normalise_uuid(uuid) for uuid in service_data or ())
    entry["manufacturer_ids"].update(int(entry_id) for entry_id in manufacturer_ids or ())
    if rssi is not None:
        entry["rssi"] = rssi
    return entry


def describe_probes(probes: Mapping[str, dict[str, Any]]) -> list[dict[str, Any]]:
    """Classify every heard address, usable probes first."""
    described: list[dict[str, Any]] = []
    for entry in probes.values():
        probe = classify_probe(
            entry.get("name"),
            entry.get("services"),
            entry.get("manufacturer_ids"),
        )
        if probe is None:
            continue
        probe["address"] = entry["address"]
        probe["name"] = entry.get("name", "")
        probe["rssi"] = entry.get("rssi")
        described.append(probe)
    described.sort(key=lambda probe: (not probe["usable"], probe["label"], probe["address"]))
    return described


def probe_option_label(probe: Mapping[str, Any]) -> str:
    """One line in the config flow's picker: what it is, then the address."""
    label = f"{probe['label']} · {probe['address']}"
    if probe.get("rssi") is not None:
        label += f" ({probe['rssi']} dBm)"
    if not probe.get("usable"):
        reason = {
            FAMILY_RELAY: "relay for its probe — you pick the probe model on the next screen",
            FAMILY_DOCK: "charger, cannot be connected to",
            FAMILY_UNKNOWN: "model not reported — you pick it on the next screen",
        }.get(probe["family"], "cannot be used")
        label += f" — {reason}"
    return label


def needs_family_choice(probe: Mapping[str, Any]) -> bool:
    """True when the address is good but the family was not advertised, so the user says it.

    Covers a probe whose scan response a proxy dropped, and a Block / Smart Charger relay, whose
    advertisement never names a MEATER service in the first place.
    """
    return probe.get("family") in (FAMILY_UNKNOWN, FAMILY_RELAY)


def family_probe(
    address: str,
    family: str,
    name: str | None = None,
    rssi: int | None = None,
) -> dict[str, Any]:
    """Describe a probe by the family the user chose, not by what it advertised.

    The address came from the probe or relay itself, so the only missing piece was the
    advertisement that names the model. A family that cannot take an address (charger) is refused.
    """
    secrets_key = SECRETS_KEY_BY_FAMILY.get(family)
    if secrets_key is None:
        raise ValueError(f"{family!r} is not a probe family that takes an address")
    return {
        "family": family,
        "label": LABEL_BY_FAMILY[family],
        "secrets_key": secrets_key,
        "yaml_file": YAML_FILE_BY_FAMILY[family],
        "usable": True,
        "error_key": None,
        "address": address.strip().upper(),
        "name": name or "",
        "rssi": rssi,
    }


def _slug(value: str) -> str:
    """The form Home Assistant uses in an entity_id for a board name."""
    return re.sub(r"[^a-z0-9]+", "_", value.strip().lower()).strip("_")


def yaml_file_for_slot(family: str | None, slot: int = 1) -> str | None:
    """The ESPHome file that reads this family's probe number `slot`."""
    if (family, slot) in YAML_FILE_BY_SLOT:
        return YAML_FILE_BY_SLOT[(family, slot)]
    return YAML_FILE_BY_FAMILY.get(family or "")


def entity_candidates(
    family: str | None, slot: int = 1, board: str | None = None
) -> dict[str, list[str]]:
    """Every entity id the bundled board can publish for this probe, most likely first.

    Home Assistant builds an entity_id from the board's name and the sensor's own name, and
    strips the sensor's leading words only when they spell out the whole board name. The
    presenter is called `MEATER Presenter` and its sensors `MEATER tip temperature`, so both
    halves survive and the id carries "meater" twice; a board whose names do line up gets the
    short form. Guessing between the two is what pointed the owner's entry at a sensor that
    never existed, hence the list — the flow resolves it against the running instance and asks
    when neither is there.
    """
    # A presenter file has its own board name (`meater-presenter-probe`, …), so the caller passes
    # the one it will flash; the family default is what the MEATER+ file uses.
    board = board or BOARD_NAME_BY_FAMILY.get(family or "")
    if not board or slot not in ENTITY_SUFFIX_BY_SLOT:
        return {}
    prefix = f"sensor.{_slug(board)}_"
    suffix = ENTITY_SUFFIX_BY_SLOT[slot]
    # The presenter's sensor names start with "MEATER", which the board name does not repeat.
    stems = ["meater_", ""] if family == FAMILY_PRESENTER else ["", "meater_"]
    return {
        "temperature_sensor": [f"{prefix}{stem}tip_temperature{suffix}" for stem in stems],
        "ambient_sensor": [f"{prefix}{stem}ambient_temperature{suffix}" for stem in stems],
        "battery_sensor": [f"{prefix}{stem}battery_level{suffix}" for stem in stems],
    }


def expected_entities(
    family: str | None, slot: int = 1, board: str | None = None
) -> dict[str, str]:
    """The id each of the bundled board's sensors most likely has, or {} if unknown.

    Only a starting point: `entity_candidates` holds the alternatives and the setup flow confirms
    the pick against the entities that actually exist, because a renamed board lands elsewhere
    and a wrong id leaves the entry reading nothing.
    """
    return {
        role: ids[0]
        for role, ids in entity_candidates(family, slot, board).items()
        if ids
    }


def default_secrets_path(config_dir: str) -> str:
    """Where the ESPHome add-on keeps the file its builds read."""
    return str(Path(config_dir) / DEFAULT_ESPHOME_DIR / DEFAULT_SECRETS_NAME)


def read_secrets_text(path: str | os.PathLike[str]) -> str:
    """The user's secrets file as text, or "" when it does not exist yet."""
    target = Path(path)
    return target.read_text(encoding="utf-8") if target.exists() else ""


def read_secrets_values(text: str) -> dict[str, str]:
    """The key/value pairs of a flat secrets file, comments ignored."""
    values: dict[str, str] = {}
    for line in text.splitlines():
        if line.lstrip().startswith("#"):
            continue
        match = SECRETS_LINE_RE.match(line)
        if match:
            values[match.group(1)] = match.group(2).strip().strip('"').strip("'")
    return values


def is_secrets_key(key: str) -> bool:
    """True for a MEATER address key, including its numbered slots."""
    return SECRETS_KEY_RE.match(key) is not None


def secrets_key_slot(key: str) -> int:
    """Which probe of its family a key belongs to: 1 for the plain key, 0 when not ours."""
    match = SECRETS_KEY_RE.match(key)
    return int(match.group(2) or 1) if match else 0


def next_secrets_key(family: str, text: str, address: str) -> str:
    """The key this probe's address belongs under, without disturbing another probe.

    A probe that is already in the file keeps the slot it has, so running the flow twice for
    the same probe updates one line; a probe that is not in the file takes the first free slot
    of its family.
    """
    base = SECRETS_KEY_BY_FAMILY.get(family)
    if base is None:
        raise ValueError(f"{family!r} is not a probe family that takes an address")

    wanted = address.strip().upper()
    values = read_secrets_values(text)
    for key, value in values.items():
        if is_secrets_key(key) and SECRETS_KEY_RE.match(key).group(1) == base:
            if value.upper() == wanted:
                return key

    if base not in values:
        return base
    slot = 2
    while f"{base}_{slot}" in values:
        slot += 1
    return f"{base}_{slot}"


def update_secrets_text(text: str, key: str, value: str) -> str:
    """Return `text` with `key` set to the probe's address, nothing else touched.

    `secrets.yaml` is the user's file: comments, ordering, other keys and CRLF line endings
    survive. An existing key is replaced in place; a missing one is appended under its own
    header so it is findable later.
    """
    if not is_secrets_key(key):
        raise ValueError(f"{key!r} is not a MEATER secrets key")
    if not MAC_RE.match(value):
        raise ValueError(f"{value!r} is not a MAC address")

    key_re = re.compile(rf"^\s*{re.escape(key)}\s*:")
    replaced = False
    output: list[str] = []
    for line in text.splitlines(keepends=True):
        body = line.rstrip("\r\n")
        ending = line[len(body) :]
        is_comment = body.lstrip().startswith("#")
        if not replaced and not is_comment and key_re.match(body):
            output.append(f'{key}: "{value}"' + (ending or "\n"))
            replaced = True
        else:
            output.append(line)

    if replaced:
        return "".join(output)

    if output and not output[-1].endswith("\n"):
        output[-1] += "\n"
    output.append("\n# MEATER probe address, written by Kitchen Cooking Engine\n")
    output.append(f'{key}: "{value}"\n')
    return "".join(output)


def write_secrets_file(path: str | os.PathLike[str], key: str, value: str) -> dict[str, Any]:
    """Write the address into `path`, keeping a `.bak` of the previous file.

    Returns what happened so the config flow can tell the user exactly which file and key
    were touched. Writing an unchanged value is a no-op and takes no backup.
    """
    target = Path(path)
    existing = target.read_text(encoding="utf-8") if target.exists() else ""
    updated = update_secrets_text(existing, key, value)
    result: dict[str, Any] = {"path": str(target), "key": key, "address": value, "changed": False, "backup": None}
    if updated == existing:
        return result

    backup = None
    if target.exists():
        backup = target.with_name(target.name + ".bak")
        shutil.copy2(target, backup)

    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_name(target.name + ".tmp")
    temporary.write_text(updated, encoding="utf-8")
    os.replace(temporary, target)

    result["changed"] = True
    result["backup"] = str(backup) if backup else None
    return result
