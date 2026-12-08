#include "meater_presenter.h"

#ifdef USE_ESP32

namespace esphome {
namespace meater_presenter {

MeaterPresenter *MeaterPresenter::active_ = nullptr;

namespace {

// NimBLE keeps pointers to these tables for the life of the host, so they live here rather than
// on the stack. Only one presenter per board is supported (MULTI_CONF is off), which is also what
// the app sees: one connection, one probe.
struct ble_gatt_chr_def g_meater_chars[7];
struct ble_gatt_chr_def g_info_chars[2];
struct ble_gatt_svc_def g_services[3];

bool parse_bytes(const std::string &text, uint8_t *out, size_t count) {
  uint8_t values[8] = {0};
  size_t index = 0;
  const char *cursor = text.c_str();
  while (*cursor != '\0' && index < count) {
    // Accept 00:00:…:01 and 0000000000000001 alike: both spell the same eight bytes.
    while (*cursor == ':' || *cursor == '-' || *cursor == ' ') cursor++;
    if (*cursor == '\0') break;
    char *end = nullptr;
    long value = strtol(cursor, &end, 16);
    if (end == cursor || value < 0 || value > 0xFF) return false;
    values[index++] = static_cast<uint8_t>(value);
    cursor = end;
  }
  if (index != count) return false;
  memcpy(out, values, count);
  return true;
}

std::string to_hex(const uint8_t *data, size_t length) {
  std::string out;
  char pair[3];
  for (size_t i = 0; i < length; i++) {
    snprintf(pair, sizeof(pair), "%02x", data[i]);
    if (!out.empty()) out += " ";
    out += pair;
  }
  return out;
}

}  // namespace

void MeaterPresenter::set_device_id(const std::string &text) {
  uint8_t parsed[8];
  if (parse_bytes(text, parsed, 8)) {
    memcpy(this->device_id_, parsed, 8);
  } else {
    ESP_LOGW(TAG, "device_id '%s' is not eight bytes; keeping %s", text.c_str(),
             to_hex(this->device_id_, 8).c_str());
  }
  // The advertisement repeats the id after the company id and the probe type, which is what the
  // app reads in the scan to tell one probe from another.
  for (size_t i = 0; i < 8; i++) this->mfg_data_[3 + i] = this->device_id_[i];
  this->plus_info_[0] = this->probe_index_;
  memcpy(this->plus_info_ + 1, this->device_id_, 8);
  const std::string firmware = this->firmware_;
  memset(this->plus_info_ + 9, 0, 15);
  memcpy(this->plus_info_ + 9, firmware.data(), firmware.size() > 15 ? 15 : firmware.size());
}

void MeaterPresenter::set_advertised_address(const std::string &text) {
  if (text.empty()) return;
  uint8_t parsed[6];
  if (!parse_bytes(text, parsed, 6)) {
    ESP_LOGW(TAG, "advertised_address '%s' is not six bytes; using the chip's own address",
             text.c_str());
    return;
  }
  memcpy(this->advertised_address_, parsed, 6);
  this->has_advertised_address_ = true;
}

void MeaterPresenter::set_source_address(const std::string &text) {
  if (text.empty()) return;
  uint8_t parsed[6];
  if (!parse_bytes(text, parsed, 6)) {
    ESP_LOGW(TAG, "source_address '%s' is not six bytes; the self-read guard is off",
             text.c_str());
    return;
  }
  memcpy(this->source_address_, parsed, 6);
  this->has_source_address_ = true;
}

void MeaterPresenter::dump_config() {
  ESP_LOGCONFIG(TAG, "MEATER+ presenter (probe type 128)");
  ESP_LOGCONFIG(TAG, "  Advertised name: %s", this->advertised_name_.c_str());
  ESP_LOGCONFIG(TAG, "  Device id: %s", to_hex(this->device_id_, 8).c_str());
  if (this->has_source_address_) {
    ESP_LOGCONFIG(TAG, "  Reads (source): %02X:%02X:%02X:%02X:%02X:%02X", this->source_address_[0],
                  this->source_address_[1], this->source_address_[2], this->source_address_[3],
                  this->source_address_[4], this->source_address_[5]);
  }
  ESP_LOGCONFIG(TAG, "  Probe slot: %u", this->probe_index_);
  ESP_LOGCONFIG(TAG, "  Firmware reported to the app: %s", this->firmware_.c_str());
  if (!this->started_) {
    ESP_LOGE(TAG, "  The BLE service was never started: call start_service() from on_boot.");
  }
}

void MeaterPresenter::start_service() {
  if (this->started_) return;

  // Several boards may sit in one house, all advertising as a MEATER+. Every one of them must read
  // its own block, never another board's presenter -- least of all itself, which would hand the
  // app the reading it just wrote and look like a healthy probe with a frozen value. If the two
  // addresses are the same, nothing is advertised at all: a board the app cannot find is a much
  // clearer failure than a board that answers with its own echo.
  if (this->has_source_address_ && this->has_advertised_address_ &&
      memcmp(this->source_address_, this->advertised_address_, 6) == 0) {
    ESP_LOGE(TAG,
             "source_address and advertised_address are the same (%02X:%02X:%02X:%02X:%02X:%02X). "
             "This board would read itself instead of the block, so it does not advertise: give "
             "each board its own advertised_address and pin meater_mac_address to its block.",
             this->source_address_[0], this->source_address_[1], this->source_address_[2],
             this->source_address_[3], this->source_address_[4], this->source_address_[5]);
    return;
  }

  active_ = this;

  // Remember the identity in the Plus characteristics before anything can read them.
  this->set_device_id(to_hex(this->device_id_, 8));

  // The app greys out a device whose address is not an Apption Labs one, so the address is part
  // of the gate set. A static random address is the only way to choose it from here, and a
  // controller that insists on the 11xxxx top bits refuses this OUI -- hence the explicit error
  // instead of a silent fallback that would look like a working presenter in the log.
  if (this->has_advertised_address_) {
    int address_rc = ble_hs_id_set_rnd(this->advertised_address_);
    if (address_rc == 0) {
      this->own_addr_type_ = BLE_OWN_ADDR_RANDOM;
      ESP_LOGI(TAG, "Advertising from %02X:%02X:%02X:%02X:%02X:%02X", this->advertised_address_[0],
               this->advertised_address_[1], this->advertised_address_[2],
               this->advertised_address_[3], this->advertised_address_[4],
               this->advertised_address_[5]);
    } else {
      ESP_LOGE(TAG,
               "The controller refused the advertised address %02X:%02X:%02X:%02X:%02X:%02X (%d). "
               "The app may grey this device out in its scan; the chip's own address is used.",
               this->advertised_address_[0], this->advertised_address_[1],
               this->advertised_address_[2], this->advertised_address_[3],
               this->advertised_address_[4], this->advertised_address_[5], address_rc);
    }
  }

  int rc = ble_svc_gap_device_name_set(this->advertised_name_.c_str());
  if (rc != 0) ESP_LOGW(TAG, "Could not set the GAP device name: %d", rc);

  rc = ble_gatts_count_cfg(this->build_services());
  if (rc != 0) {
    ESP_LOGE(TAG, "Could not count the GATT services: %d", rc);
    return;
  }
  rc = ble_gatts_add_svcs(this->build_services());
  if (rc != 0) {
    ESP_LOGE(TAG, "Could not add the GATT services: %d", rc);
    return;
  }
  ble_gatts_start();

  this->started_ = true;
  this->start_advertising();
  ESP_LOGI(TAG, "Serving a MEATER+ as '%s'; the app pairs with this board, not with the block",
           this->advertised_name_.c_str());
}

const struct ble_gatt_svc_def *MeaterPresenter::build_services() {
  memset(g_meater_chars, 0, sizeof(g_meater_chars));
  memset(g_info_chars, 0, sizeof(g_info_chars));
  memset(g_services, 0, sizeof(g_services));

  g_meater_chars[0] = {.uuid = (const ble_uuid_t *) &TEMPERATURE_UUID,
                       .access_cb = MeaterPresenter::gatt_access,
                       .flags = static_cast<uint16_t>(BLE_GATT_CHR_F_READ | BLE_GATT_CHR_F_NOTIFY),
                       .val_handle = &this->temp_handle_};
  g_meater_chars[1] = {.uuid = (const ble_uuid_t *) &BATTERY_UUID,
                       .access_cb = MeaterPresenter::gatt_access,
                       .flags = static_cast<uint16_t>(BLE_GATT_CHR_F_READ | BLE_GATT_CHR_F_NOTIFY),
                       .val_handle = &this->battery_handle_};
  // The app writes the cook setup and reads it back; without a write handler the pairing exchange
  // ends in an error, which is what kept the first ESP32 attempt from staying connected.
  g_meater_chars[2] = {.uuid = (const ble_uuid_t *) &COOK_SETUP_UUID,
                       .access_cb = MeaterPresenter::gatt_access,
                       .flags = static_cast<uint16_t>(BLE_GATT_CHR_F_READ | BLE_GATT_CHR_F_WRITE),
                       .val_handle = &this->cook_setup_handle_};
  g_meater_chars[3] = {.uuid = (const ble_uuid_t *) &LOG_MODE_UUID,
                       .access_cb = MeaterPresenter::gatt_access,
                       .flags = static_cast<uint16_t>(BLE_GATT_CHR_F_READ | BLE_GATT_CHR_F_WRITE),
                       .val_handle = &this->log_mode_handle_};
  g_meater_chars[4] = {.uuid = (const ble_uuid_t *) &PLUS_STATE_UUID,
                       .access_cb = MeaterPresenter::gatt_access,
                       .flags = BLE_GATT_CHR_F_READ,
                       .val_handle = &this->state_handle_};
  g_meater_chars[5] = {.uuid = (const ble_uuid_t *) &PLUS_INFO_UUID,
                       .access_cb = MeaterPresenter::gatt_access,
                       .flags = BLE_GATT_CHR_F_READ,
                       .val_handle = &this->info_handle_};
  g_meater_chars[6] = {.uuid = (const ble_uuid_t *) &PLUS_RSSI_UUID,
                       .access_cb = MeaterPresenter::gatt_access,
                       .flags = BLE_GATT_CHR_F_READ,
                       .val_handle = &this->rssi_handle_};
  // Four more characteristics do not fit in this table; they are appended below by handle.
  static struct ble_gatt_chr_def extra_chars[3];
  static struct ble_gatt_chr_def all_meater_chars[10];
  memset(extra_chars, 0, sizeof(extra_chars));
  extra_chars[0] = {.uuid = (const ble_uuid_t *) &PLUS_BATTERY_UUID,
                    .access_cb = MeaterPresenter::gatt_access,
                    .flags = BLE_GATT_CHR_F_READ,
                    .val_handle = &this->plus_battery_handle_};
  extra_chars[1] = {.uuid = (const ble_uuid_t *) &PLUS_CHIP_TEMPERATURE_UUID,
                    .access_cb = MeaterPresenter::gatt_access,
                    .flags = BLE_GATT_CHR_F_READ,
                    .val_handle = &this->chip_handle_};

  memcpy(all_meater_chars, g_meater_chars, sizeof(g_meater_chars));
  memcpy(all_meater_chars + 7, extra_chars, sizeof(extra_chars));

  g_info_chars[0] = {.uuid = (const ble_uuid_t *) &FIRMWARE_CHAR_UUID,
                     .access_cb = MeaterPresenter::gatt_access,
                     .flags = BLE_GATT_CHR_F_READ,
                     .val_handle = &this->firmware_handle_};

  g_services[0] = {.type = BLE_GATT_SVC_TYPE_PRIMARY,
                   .uuid = (const ble_uuid_t *) &MEATER_SERVICE_UUID,
                   .characteristics = all_meater_chars};
  g_services[1] = {.type = BLE_GATT_SVC_TYPE_PRIMARY,
                   .uuid = (const ble_uuid_t *) &DEVICE_INFO_SERVICE_UUID,
                   .characteristics = g_info_chars};
  return g_services;
}

void MeaterPresenter::set_temperature(float tip_celsius, float ambient_celsius) {
  int32_t tip_raw = static_cast<int32_t>(lroundf(tip_celsius * 16.0f));
  int32_t ambient_raw = static_cast<int32_t>(lroundf(ambient_celsius * 16.0f));
  if (ambient_raw < tip_raw) ambient_raw = tip_raw;
  // The app derives ambient itself: ambient = tip + (ra - min(48, oa)) * 9424 / 1487. Sending the
  // ambient reading therefore means sending the slope that produces it, not a second temperature.
  int32_t ra = 0;
  if (ambient_raw - tip_raw > 0) {
    ra = static_cast<int32_t>(lroundf(static_cast<float>(ambient_raw - tip_raw) / AMBIENT_PER_RA));
  }
  if (ra > 0xFFFF) ra = 0xFFFF;

  this->temperature_[0] = static_cast<uint8_t>(tip_raw & 0xFF);
  this->temperature_[1] = static_cast<uint8_t>((tip_raw >> 8) & 0xFF);
  this->temperature_[2] = static_cast<uint8_t>(ra & 0xFF);
  this->temperature_[3] = static_cast<uint8_t>((ra >> 8) & 0xFF);
  this->temperature_[4] = 0;
  this->temperature_[5] = 0;
  this->temperature_[6] = 0;
  this->temperature_[7] = 0;
  this->notify_temperature();
}

void MeaterPresenter::set_battery_percent(float percent) {
  if (percent < 0) percent = 0;
  if (percent > 100) percent = 100;
  // The probe characteristic carries the level in tens (the app multiplies by ten), the Plus
  // characteristic in whole percent.
  uint16_t level = static_cast<uint16_t>(lroundf(percent / 10.0f));
  this->battery_[0] = static_cast<uint8_t>(level & 0xFF);
  this->battery_[1] = static_cast<uint8_t>((level >> 8) & 0xFF);
  this->plus_battery_[0] = static_cast<uint8_t>(lroundf(percent));
  this->notify_battery();
}

void MeaterPresenter::set_chip_temperature(float celsius) {
  int32_t raw = static_cast<int32_t>(lroundf(celsius * 16.0f));
  this->plus_chip_[0] = static_cast<uint8_t>(raw & 0xFF);
  this->plus_chip_[1] = static_cast<uint8_t>((raw >> 8) & 0xFF);
}

void MeaterPresenter::set_rssi(int rssi) {
  if (rssi < -128) rssi = -128;
  if (rssi > 127) rssi = 127;
  this->plus_rssi_[0] = static_cast<uint8_t>(static_cast<int8_t>(rssi));
}

void MeaterPresenter::set_connected(bool connected) {
  this->plus_state_[0] = connected ? 0x00 : 0x01;
}

void MeaterPresenter::notify_temperature() {
  if (!this->connected_ || !this->temp_notify_ || this->temp_handle_ == 0) return;
  struct os_mbuf *om = ble_hs_mbuf_from_flat(this->temperature_, sizeof(this->temperature_));
  if (om == nullptr) return;
  ble_gatts_notify_custom(this->conn_handle_, this->temp_handle_, om);
}

void MeaterPresenter::notify_battery() {
  if (!this->connected_ || !this->battery_notify_ || this->battery_handle_ == 0) return;
  struct os_mbuf *om = ble_hs_mbuf_from_flat(this->battery_, sizeof(this->battery_));
  if (om == nullptr) return;
  ble_gatts_notify_custom(this->conn_handle_, this->battery_handle_, om);
}

void MeaterPresenter::publish_cook_active(bool active) {
  if (this->cook_active_ == nullptr || this->cook_active_state_ == active) return;
  this->cook_active_state_ = active;
  this->cook_active_->publish_state(active);
}

int MeaterPresenter::gatt_access(uint16_t conn_handle, uint16_t attr_handle,
                                 struct ble_gatt_access_ctxt *ctxt, void *arg) {
  MeaterPresenter *self = MeaterPresenter::active_;
  if (self == nullptr) return BLE_ATT_ERR_UNLIKELY;

  if (ctxt->op == BLE_GATT_ACCESS_OP_READ_CHR) {
    const uint8_t *data = nullptr;
    size_t length = 0;
    if (attr_handle == self->temp_handle_) {
      data = self->temperature_;
      length = sizeof(self->temperature_);
    } else if (attr_handle == self->battery_handle_) {
      data = self->battery_;
      length = sizeof(self->battery_);
    } else if (attr_handle == self->cook_setup_handle_) {
      data = self->cook_setup_.data();
      length = self->cook_setup_.size();
    } else if (attr_handle == self->log_mode_handle_) {
      data = self->log_mode_.data();
      length = self->log_mode_.size();
    } else if (attr_handle == self->state_handle_) {
      data = self->plus_state_;
      length = sizeof(self->plus_state_);
    } else if (attr_handle == self->info_handle_) {
      data = self->plus_info_;
      length = sizeof(self->plus_info_);
    } else if (attr_handle == self->rssi_handle_) {
      data = self->plus_rssi_;
      length = sizeof(self->plus_rssi_);
    } else if (attr_handle == self->plus_battery_handle_) {
      data = self->plus_battery_;
      length = sizeof(self->plus_battery_);
    } else if (attr_handle == self->chip_handle_) {
      data = self->plus_chip_;
      length = sizeof(self->plus_chip_);
    } else if (attr_handle == self->firmware_handle_) {
      data = reinterpret_cast<const uint8_t *>(self->firmware_.data());
      length = self->firmware_.size();
    } else {
      return BLE_ATT_ERR_UNLIKELY;
    }
    int rc = os_mbuf_append(ctxt->om, data, static_cast<uint16_t>(length));
    return rc == 0 ? 0 : BLE_ATT_ERR_INSUFFICIENT_RES;
  }

  if (ctxt->op == BLE_GATT_ACCESS_OP_WRITE_CHR) {
    uint8_t buffer[32];
    uint16_t length = 0;
    int rc = ble_hs_mbuf_to_flat(ctxt->om, buffer, sizeof(buffer), &length);
    if (rc != 0) return BLE_ATT_ERR_UNLIKELY;
    if (attr_handle == self->cook_setup_handle_) {
      self->cook_setup_.assign(buffer, buffer + length);
      // The frame's layout is not known: the app did not write it in the emulator run that
      // produced a whole cook, so it is published raw and one real frame settles the format.
      if (self->cook_setup_raw_ != nullptr) {
        self->cook_setup_raw_->publish_state(to_hex(buffer, length));
      }
      self->publish_cook_active(true);
      return 0;
    }
    if (attr_handle == self->log_mode_handle_) {
      self->log_mode_.assign(buffer, buffer + length);
      if (self->log_mode_raw_ != nullptr) {
        self->log_mode_raw_->publish_state(to_hex(buffer, length));
      }
      // 0x00 is what the app wrote at Start Cook; 0x02 is what it wrote when the cook was over.
      if (length >= 1) self->publish_cook_active(buffer[0] == 0x00);
      return 0;
    }
    return BLE_ATT_ERR_UNLIKELY;
  }

  return BLE_ATT_ERR_UNLIKELY;
}

int MeaterPresenter::gap_event(struct ble_gap_event *event, void *arg) {
  MeaterPresenter *self = MeaterPresenter::active_;
  if (self == nullptr) return 0;

  switch (event->type) {
    case BLE_GAP_EVENT_CONNECT:
      if (event->connect.status == 0) {
        self->conn_handle_ = event->connect.conn_handle;
        self->connected_ = true;
        self->temp_notify_ = false;
        self->battery_notify_ = false;
        self->plus_state_[0] = 0x00;
        ESP_LOGI(TAG, "The app connected");
      } else {
        ESP_LOGW(TAG, "Connection attempt failed (status %d)", event->connect.status);
        self->start_advertising();
      }
      break;
    case BLE_GAP_EVENT_DISCONNECT:
      self->connected_ = false;
      self->conn_handle_ = BLE_HS_CONN_HANDLE_NONE;
      self->temp_notify_ = false;
      self->battery_notify_ = false;
      self->plus_state_[0] = 0x01;
      ESP_LOGI(TAG, "The app disconnected (reason %d); advertising again",
               event->disconnect.reason);
      self->start_advertising();
      break;
    case BLE_GAP_EVENT_ADV_COMPLETE:
      self->start_advertising();
      break;
    case BLE_GAP_EVENT_SUBSCRIBE:
      if (event->subscribe.attr_handle == self->temp_handle_) {
        self->temp_notify_ = event->subscribe.cur_notify != 0;
      } else if (event->subscribe.attr_handle == self->battery_handle_) {
        self->battery_notify_ = event->subscribe.cur_notify != 0;
      }
      break;
    default:
      break;
  }
  return 0;
}

void MeaterPresenter::start_advertising() {
  struct ble_hs_adv_fields fields;
  memset(&fields, 0, sizeof(fields));
  fields.flags = BLE_HS_ADV_F_DISC_GEN | BLE_HS_ADV_F_BREDR_UNSUP;
  fields.name = reinterpret_cast<const uint8_t *>(this->advertised_name_.c_str());
  fields.name_len = this->advertised_name_.size();
  fields.name_is_complete = 1;
  // 0x037B, then the probe type (0x80 = MEATER+) and the eight-byte id: nine bytes after the
  // company id, or the app reports "No Device Found".
  fields.mfg_data = this->mfg_data_;
  fields.mfg_data_len = sizeof(this->mfg_data_);

  int rc = ble_gap_adv_set_fields(&fields);
  if (rc != 0) {
    ESP_LOGE(TAG, "Could not set the advertising data: %d", rc);
    return;
  }

  // The two services a real probe advertises go in the scan response: both do not fit in 31 bytes.
  static const ble_uuid16_t scan_uuids16[] = {BLE_UUID16_INIT(0x180A)};
  struct ble_hs_adv_fields response;
  memset(&response, 0, sizeof(response));
  response.uuids16 = scan_uuids16;
  response.num_uuids16 = 1;
  response.uuids16_is_complete = 1;
  response.uuids128 = &MEATER_SERVICE_UUID;
  response.num_uuids128 = 1;
  response.uuids128_is_complete = 1;
  rc = ble_gap_adv_rsp_set_fields(&response);
  if (rc != 0) ESP_LOGW(TAG, "Could not set the scan response: %d", rc);

  struct ble_gap_adv_params params;
  memset(&params, 0, sizeof(params));
  params.conn_mode = BLE_GAP_CONN_MODE_UND;
  params.disc_mode = BLE_GAP_DISC_MODE_GEN;
  params.itvl_min = 0x20;  // 20 ms
  params.itvl_max = 0x40;  // 40 ms
  rc = ble_gap_adv_start(this->own_addr_type_, nullptr, BLE_HS_FOREVER, &params,
                         MeaterPresenter::gap_event, nullptr);
  if (rc != 0) {
    ESP_LOGE(TAG, "Could not start advertising: %d", rc);
  }
}

}  // namespace meater_presenter
}  // namespace esphome

#endif  // USE_ESP32
