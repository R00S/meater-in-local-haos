#pragma once

// Serves a MEATER+ (probe type 128) over BLE so the phone's MEATER app can connect to this board
// while the board itself holds the real probe's connection (through a MEATER Block or a charger
// that re-advertises as one). The values are not invented: every setter is called from the same
// lambda that publishes the value to Home Assistant, so app and HA see one reading.
//
// The gate set below is what the app demands before it believes a device is a MEATER+, all of it
// measured in the Android emulator (docs/MEATER_BLE_EMULATOR.md):
//   * an Apption Labs OUI in the address (B8:1F:5E or E4:B3:23), or the row is greyed out
//   * manufacturer data 0x037B with nine bytes after the company id, probe type 0x80
//   * the MEATER service plus the cook-setup characteristic caf28e64 (pairing gate)
//   * the five Plus characteristics -- without them the Plus handler throws and leaves the app
//     at Disconnected
//   * a firmware string the app does not consider outdated (it compares against its own copy)

#include "esphome/core/component.h"
#include "esphome/core/log.h"
#include "esphome/components/binary_sensor/binary_sensor.h"
#include "esphome/components/text_sensor/text_sensor.h"

#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>

#ifdef USE_ESP32
#include <host/ble_hs.h>
#include <host/util/util.h>
#include <nimble/nimble_port.h>
#include <services/gap/ble_svc_gap.h>
#include <services/gatt/ble_svc_gatt.h>

namespace esphome {
namespace meater_presenter {

static const char *const TAG = "meater_presenter";

// 128-bit UUIDs are written little-endian, i.e. reversed, as NimBLE expects them.
// a75cc7fc-c956-488f-ac2a-2dbc08b63a04 -- the MEATER service
static const ble_uuid128_t MEATER_SERVICE_UUID = BLE_UUID128_INIT(
    0x04, 0x3a, 0xb6, 0x08, 0xbc, 0x2d, 0x2a, 0xac, 0x8f, 0x48, 0x56, 0xc9, 0xfc, 0xc7, 0x5c, 0xa7);
// 7edda774-045e-4bbf-909b-45d1991a2876 -- temperature: tip, ra, oa as little-endian pairs
static const ble_uuid128_t TEMPERATURE_UUID = BLE_UUID128_INIT(
    0x76, 0x28, 0x1a, 0x99, 0xd1, 0x45, 0x9b, 0x90, 0xbf, 0x4b, 0x5e, 0x04, 0x74, 0xa7, 0xdd, 0x7e);
// 2adb4877-68d8-4884-bd3c-d83853bf27b8 -- battery: two bytes, level * 10
static const ble_uuid128_t BATTERY_UUID = BLE_UUID128_INIT(
    0xb8, 0x27, 0xbf, 0x53, 0xd8, 0x83, 0x3c, 0xbd, 0x84, 0x48, 0xd8, 0x68, 0x77, 0x48, 0xdb, 0x2a);
// caf28e64-3b17-4cb4-bb0a-2eaa33c47af7 -- cook setup; the app will not pair without it
static const ble_uuid128_t COOK_SETUP_UUID = BLE_UUID128_INIT(
    0xf7, 0x7a, 0xc4, 0x33, 0xaa, 0x2e, 0x0a, 0xbb, 0xb4, 0x4c, 0x17, 0x3b, 0x64, 0x8e, 0xf2, 0xca);
// 575d3bf1-2757-45ad-94d9-875c2f6120d3 -- log mode; the app writes 0x00 when a cook starts
static const ble_uuid128_t LOG_MODE_UUID = BLE_UUID128_INIT(
    0xd3, 0x20, 0x61, 0x2f, 0x5c, 0x87, 0xd9, 0x94, 0xad, 0x45, 0x57, 0x27, 0xf1, 0x3b, 0x5d, 0x57);
// e03c6ccc-2aa7-40a4-8a66-c98b599b737a -- Plus: probe connection state, 0 = connected
static const ble_uuid128_t PLUS_STATE_UUID = BLE_UUID128_INIT(
    0x7a, 0x73, 0x9b, 0x59, 0x8b, 0xc9, 0x66, 0x8a, 0xa4, 0x40, 0xa7, 0x2a, 0xcc, 0x6c, 0x3c, 0xe0);
// 1cbff55e-9a06-4721-a178-1e2d84246dd1 -- Plus: probe number, 8-byte id, 15-byte firmware
static const ble_uuid128_t PLUS_INFO_UUID = BLE_UUID128_INIT(
    0xd1, 0x6d, 0x24, 0x84, 0x2d, 0x1e, 0x78, 0xa1, 0x21, 0x47, 0x06, 0x9a, 0x5e, 0xf5, 0xbf, 0x1c);
// 370aabe7-4837-4bee-aadc-cd1836dbce53 -- Plus: probe RSSI, one signed byte
static const ble_uuid128_t PLUS_RSSI_UUID = BLE_UUID128_INIT(
    0x53, 0xce, 0xdb, 0x36, 0x18, 0xcd, 0xdc, 0xaa, 0xee, 0x4b, 0x37, 0x48, 0xe7, 0xab, 0x0a, 0x37);
// 22db81c4-d125-4e8f-99a4-3609e4c9a017 -- Plus: battery, one byte percent
static const ble_uuid128_t PLUS_BATTERY_UUID = BLE_UUID128_INIT(
    0x17, 0xa0, 0xc9, 0xe4, 0x09, 0x36, 0xa4, 0x99, 0x8f, 0x4e, 0x25, 0xd1, 0xc4, 0x81, 0xdb, 0x22);
// bb9b2404-fcfb-4b73-8acd-b1b08da3749d -- Plus: chip temperature, int16 little-endian
static const ble_uuid128_t PLUS_CHIP_TEMPERATURE_UUID = BLE_UUID128_INIT(
    0x9d, 0x74, 0xa3, 0x8d, 0xb0, 0xb1, 0xcd, 0x8a, 0x73, 0x4b, 0xfb, 0xfc, 0x04, 0x24, 0x9b, 0xbb);

static const ble_uuid16_t DEVICE_INFO_SERVICE_UUID = BLE_UUID16_INIT(0x180A);
static const ble_uuid16_t FIRMWARE_CHAR_UUID = BLE_UUID16_INIT(0x2A26);

// The app treats 1/16 C as the unit on this family, so a reading is multiplied before it goes
// out. Ambient is not a second field: the app derives it from the slope coefficient, which is
// why set_temperature() invents `ra` from the ambient the board already published.
static const int32_t AMBIENT_PER_RA = 9424 / 1487;
static const int32_t MIN_AMBIENT_OFFSET = 48;

class MeaterPresenter : public Component {
 public:
  void set_cook_active_sensor(binary_sensor::BinarySensor *sensor) { this->cook_active_ = sensor; }
  void set_cook_setup_raw_sensor(text_sensor::TextSensor *sensor) { this->cook_setup_raw_ = sensor; }
  void set_log_mode_raw_sensor(text_sensor::TextSensor *sensor) { this->log_mode_raw_ = sensor; }
  void set_probe_firmware(const std::string &firmware) { this->firmware_ = firmware.substr(0, 15); }
  void set_advertised_name(const std::string &name) { this->advertised_name_ = name.substr(0, 12); }
  void set_probe_index(uint8_t index) { this->probe_index_ = index; }
  void set_device_id(const std::string &text);
  void set_advertised_address(const std::string &text);
  void set_source_address(const std::string &text);

  float get_setup_priority() const override { return setup_priority::LATE; }

  // Called from the YAML's on_boot once the Bluetooth host is up. Registering GATT before the
  // host has synced is the one ordering that fails silently, so this is explicit.
  void start_service();

  void set_temperature(float tip_celsius, float ambient_celsius);
  void set_battery_percent(float percent);
  void set_chip_temperature(float celsius);
  void set_rssi(int rssi);
  void set_connected(bool connected);

  void dump_config() override;

 protected:
  static int gatt_access(uint16_t conn_handle, uint16_t attr_handle, struct ble_gatt_access_ctxt *ctxt,
                         void *arg);
  static int gap_event(struct ble_gap_event *event, void *arg);
  const struct ble_gatt_svc_def *build_services();
  void start_advertising();
  void notify_temperature();
  void notify_battery();
  void publish_cook_active(bool active);

  binary_sensor::BinarySensor *cook_active_{nullptr};
  text_sensor::TextSensor *cook_setup_raw_{nullptr};
  text_sensor::TextSensor *log_mode_raw_{nullptr};

  std::string firmware_{"v9.9.9_0"};
  std::string advertised_name_{"MEATER"};
  uint8_t device_id_[8]{0, 0, 0, 0, 0, 0, 0, 1};
  uint8_t probe_index_{1};

  bool started_{false};
  bool connected_{false};
  bool temp_notify_{false};
  bool battery_notify_{false};
  bool cook_active_state_{false};
  uint16_t conn_handle_{BLE_HS_CONN_HANDLE_NONE};
  uint8_t own_addr_type_{BLE_OWN_ADDR_PUBLIC};
  uint8_t advertised_address_[6]{0, 0, 0, 0, 0, 0};
  bool has_advertised_address_{false};
  uint8_t source_address_[6]{0, 0, 0, 0, 0, 0};
  bool has_source_address_{false};

  uint8_t temperature_[8]{0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00};
  uint8_t battery_[2]{0x0A, 0x00};
  uint8_t plus_state_[1]{0x00};
  uint8_t plus_rssi_[1]{0xC4};
  uint8_t plus_battery_[1]{100};
  uint8_t plus_chip_[2]{0, 0};
  uint8_t plus_info_[24]{};
  std::vector<uint8_t> cook_setup_{0x00, 0x00, 0x00, 0x00};
  std::vector<uint8_t> log_mode_{0x00};
  uint8_t mfg_data_[11]{0x7B, 0x03, 0x80, 0, 0, 0, 0, 0, 0, 0, 1};

  uint16_t temp_handle_{0}, battery_handle_{0}, cook_setup_handle_{0}, log_mode_handle_{0};
  uint16_t state_handle_{0}, info_handle_{0}, rssi_handle_{0}, plus_battery_handle_{0};
  uint16_t chip_handle_{0}, firmware_handle_{0};

  static MeaterPresenter *active_;
};

}  // namespace meater_presenter
}  // namespace esphome

#endif  // USE_ESP32
