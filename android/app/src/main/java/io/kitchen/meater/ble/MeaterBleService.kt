package io.kitchen.meater.ble

import android.Manifest
import android.annotation.SuppressLint
import android.bluetooth.BluetoothAdapter
import android.bluetooth.BluetoothGatt
import android.bluetooth.BluetoothGattCallback
import android.bluetooth.BluetoothGattCharacteristic
import android.bluetooth.BluetoothGattDescriptor
import android.bluetooth.BluetoothManager
import android.content.Context
import android.content.pm.PackageManager
import android.os.Handler
import android.os.Looper
import android.os.SystemClock
import androidx.core.content.ContextCompat
import java.util.ArrayDeque
import java.util.UUID
import kotlin.math.max
import kotlin.math.min

/**
 * BLE GATT client for the MEATER family (original MEATER / MEATER+, and MEATER Pro / 2 Plus).
 *
 * Connects to whichever device the user picked — a probe directly, or a MEATER Block /
 * Smart Charger that relays a docked probe through the same GATT interface.
 *
 * Connection-layer behaviour follows what field testing in Emkraan/homeassistant-meater
 * established (MIT, © 2026 Emkraan — see THIRD_PARTY_NOTICES.md):
 *  - the probe is read-populated, so an active read doubles as data path and heartbeat;
 *  - a half-open link produces no disconnect callback, so a stall watchdog tears it down;
 *  - a late disconnect callback from a torn-down attempt must not kill a newer session;
 *  - battery is read on its own cadence so a battery error cannot disturb the cook;
 *  - an ambient reading outside a plausible range is a corrupt packet, not a temperature.
 *
 * References:
 *  - halted-ble-server-dev/MEATER_BLE_PROTOCOL.md
 *  - docs/ANDROID_APP_TOR.md §4.1
 */
class MeaterBleService(
    private val onStatus: (String) -> Unit,
    private val onConnected: () -> Unit,
    private val onTemperature: (probeIndex: Int, tipCelsius: Float, ambientCelsius: Float) -> Unit,
    private val onBattery: (probeIndex: Int, percent: Int) -> Unit,
    private val onDisconnected: () -> Unit,
    private val onError: (String) -> Unit
) {
    private var gatt: BluetoothGatt? = null
    private val mainHandler = Handler(Looper.getMainLooper())

    /** Last time any temperature packet arrived, on the [SystemClock.elapsedRealtime] scale. */
    private var lastPacketAtMs = 0L

    /** Last plausible ambient reading, used when a corrupt packet carries an impossible one. */
    private var lastAmbientCelsius: Float? = null

    private var lastBatteryReadAtMs = 0L

    // ── GATT operation queue ─────────────────────────────────────────────────
    // Android BLE only processes one GATT operation at a time.  Queue them here
    // and call runNextGattOp() from each completion callback.
    private val gattOpQueue = ArrayDeque<(BluetoothGatt) -> Unit>()
    private var gattOpRunning = false

    private fun enqueueGattOp(op: (BluetoothGatt) -> Unit) {
        gattOpQueue.add(op)
        if (!gattOpRunning) runNextGattOp()
    }

    private fun runNextGattOp() {
        val g = gatt ?: run { gattOpRunning = false; return }
        val op = gattOpQueue.pollFirst() ?: run { gattOpRunning = false; return }
        gattOpRunning = true
        op(g)
    }

    // ── BLE keepalive ────────────────────────────────────────────────────────
    // The MEATER sends no GATT notifications while idle (probe not in meat), and
    // without periodic GATT traffic the link supervision timeout fires.  Reading
    // the temperature characteristic is both a real data path for the
    // read-populated original probe and a heartbeat; battery is polled far less
    // often because a battery error (status 133 on some firmware) must not
    // disturb the cook.
    private val keepaliveRunnable = object : Runnable {
        override fun run() {
            pingKeepalive()
            mainHandler.postDelayed(this, KEEPALIVE_INTERVAL_MS)
        }
    }

    @SuppressLint("MissingPermission")
    private fun pingKeepalive() {
        val g = gatt ?: return

        findCharacteristic(g, TEMPERATURE_CHARACTERISTIC_UUID)?.let { tempChar ->
            enqueueGattOp { it.readCharacteristic(tempChar) }
        }

        val now = SystemClock.elapsedRealtime()
        if (now - lastBatteryReadAtMs >= BATTERY_INTERVAL_MS) {
            lastBatteryReadAtMs = now
            findCharacteristic(g, BATTERY_CHARACTERISTIC_UUID)?.let { battChar ->
                enqueueGattOp { it.readCharacteristic(battChar) }
            }
        }
    }

    // ── Stall watchdog ───────────────────────────────────────────────────────
    // A half-open link leaves the connection nominally alive while notifications
    // stop, and Android never calls onConnectionStateChange for it.  Without this
    // the UI would sit on a frozen reading forever.
    private val watchdogRunnable = object : Runnable {
        override fun run() {
            val g = gatt
            if (g != null && lastPacketAtMs > 0L) {
                val silentMs = SystemClock.elapsedRealtime() - lastPacketAtMs
                if (silentMs > STALL_TIMEOUT_MS) {
                    mainHandler.post {
                        onStatus("Link silent for ${silentMs / 1000} s — reconnecting")
                    }
                    forceDisconnect()
                }
            }
            mainHandler.postDelayed(this, WATCHDOG_INTERVAL_MS)
        }
    }

    /**
     * Tear the link down without trusting [BluetoothGatt.disconnect] to complete: a
     * half-open link can make the disconnect callback hang indefinitely.
     */
    private fun forceDisconnect() {
        val g = gatt
        gatt = null
        stopTimers()
        gattOpQueue.clear()
        gattOpRunning = false
        try {
            g?.disconnect()
        } catch (_: Exception) {
            // Already gone; the close below is what matters.
        }
        mainHandler.postDelayed({ runCatching { g?.close() } }, 1_000L)
        mainHandler.post { onDisconnected() }
    }

    private fun stopTimers() {
        mainHandler.removeCallbacks(keepaliveRunnable)
        mainHandler.removeCallbacks(watchdogRunnable)
    }

    @SuppressLint("MissingPermission")
    fun connect(context: Context, deviceAddress: String) {
        val appContext = context.applicationContext

        if (!hasBluetoothConnectPermission(appContext)) {
            mainHandler.post { onError("BLUETOOTH_CONNECT permission not granted") }
            return
        }

        val manager = appContext.getSystemService(Context.BLUETOOTH_SERVICE) as BluetoothManager
        val adapter: BluetoothAdapter = manager.adapter ?: run {
            mainHandler.post { onError("Bluetooth adapter unavailable") }
            return
        }

        val device = runCatching { adapter.getRemoteDevice(deviceAddress) }.getOrNull()
        if (device == null) {
            mainHandler.post { onError("Invalid BLE device address") }
            return
        }

        disconnect()
        lastAmbientCelsius = null
        lastPacketAtMs = 0L
        lastBatteryReadAtMs = 0L
        mainHandler.post { onStatus("Connecting to $deviceAddress …") }
        gatt = device.connectGatt(appContext, false, callback, BluetoothDeviceTransport.LE)
    }

    @SuppressLint("MissingPermission")
    fun disconnect() {
        stopTimers()
        gattOpQueue.clear()
        gattOpRunning = false
        val g = gatt
        gatt = null
        try {
            g?.disconnect()
            g?.close()
        } catch (_: Exception) {
            // Adapter gone or already closed.
        }
    }

    private val callback = object : BluetoothGattCallback() {
        @SuppressLint("MissingPermission")
        override fun onConnectionStateChange(gatt: BluetoothGatt, status: Int, newState: Int) {
            // A late callback from a torn-down attempt must not touch the current session.
            if (gatt !== this@MeaterBleService.gatt) {
                runCatching { gatt.close() }
                return
            }

            if (status != BluetoothGatt.GATT_SUCCESS) {
                mainHandler.post {
                    onError("GATT connection error: $status")
                    this@MeaterBleService.gatt = null
                    stopTimers()
                    runCatching { gatt.close() }
                    onDisconnected()
                }
                return
            }

            when (newState) {
                BluetoothGatt.STATE_CONNECTED -> {
                    mainHandler.post { onStatus("Connected. Discovering services …") }
                    gatt.discoverServices()
                }
                BluetoothGatt.STATE_DISCONNECTED -> {
                    mainHandler.post {
                        onStatus("Disconnected")
                        this@MeaterBleService.gatt = null
                        stopTimers()
                        runCatching { gatt.close() }
                        onDisconnected()
                    }
                }
            }
        }

        @SuppressLint("MissingPermission")
        override fun onServicesDiscovered(gatt: BluetoothGatt, status: Int) {
            if (gatt !== this@MeaterBleService.gatt) return

            if (status != BluetoothGatt.GATT_SUCCESS) {
                mainHandler.post { onError("Service discovery failed: $status") }
                return
            }

            // The Block may expose the same service once per probe slot; the Pro
            // advertises a different service UUID with the same characteristics.
            val meaterServices = gatt.services.filter { it.uuid in SUPPORTED_SERVICE_UUIDS }

            if (meaterServices.isEmpty()) {
                mainHandler.post { onError("MEATER service not found") }
                return
            }

            // Queue all GATT operations sequentially (Android only handles one at a time).
            meaterServices.forEach { service ->
                val tempChar = service.getCharacteristic(TEMPERATURE_CHARACTERISTIC_UUID)
                val battChar = service.getCharacteristic(BATTERY_CHARACTERISTIC_UUID)

                // 1. Enable temp notifications
                tempChar?.let { c -> enqueueGattOp { g -> enableNotifications(g, c) } }
                // 2. Enable battery notifications
                battChar?.let { c -> enqueueGattOp { g -> enableNotifications(g, c) } }
                // 3. Read both immediately — the original probe answers reads, and a
                //    first value right away beats waiting for the next notification.
                battChar?.let { c -> enqueueGattOp { g -> g.readCharacteristic(c) } }
                tempChar?.let { c -> enqueueGattOp { g -> g.readCharacteristic(c) } }
            }

            val count = meaterServices.size
            mainHandler.post {
                onStatus("Connected ($count probe slot${if (count != 1) "s" else ""})")
                onConnected()
            }

            // Arm the timers. lastPacketAtMs is set here so the watchdog measures
            // silence from the moment the link became usable.
            lastPacketAtMs = SystemClock.elapsedRealtime()
            mainHandler.postDelayed(keepaliveRunnable, KEEPALIVE_INTERVAL_MS)
            mainHandler.postDelayed(watchdogRunnable, WATCHDOG_INTERVAL_MS)
        }

        // Advance the queue after each descriptor write completes.
        override fun onDescriptorWrite(
            gatt: BluetoothGatt,
            descriptor: BluetoothGattDescriptor,
            status: Int
        ) {
            if (gatt !== this@MeaterBleService.gatt) return
            runNextGattOp()
        }

        @Deprecated("Deprecated in Java")
        override fun onCharacteristicChanged(
            gatt: BluetoothGatt,
            characteristic: BluetoothGattCharacteristic
        ) {
            if (gatt !== this@MeaterBleService.gatt) return
            handleCharacteristic(gatt, characteristic, characteristic.value)
        }

        @Deprecated("Deprecated in Java")
        override fun onCharacteristicRead(
            gatt: BluetoothGatt,
            characteristic: BluetoothGattCharacteristic,
            status: Int
        ) {
            if (gatt !== this@MeaterBleService.gatt) return
            if (status == BluetoothGatt.GATT_SUCCESS) {
                handleCharacteristic(gatt, characteristic, characteristic.value)
            }
            // Advance the queue regardless of success/failure — a failed battery
            // read must not stall the operations queued behind it.
            runNextGattOp()
        }
    }

    @SuppressLint("MissingPermission")
    private fun enableNotifications(
        gatt: BluetoothGatt,
        characteristic: BluetoothGattCharacteristic
    ) {
        gatt.setCharacteristicNotification(characteristic, true)
        val cccd = characteristic.getDescriptor(CLIENT_CHARACTERISTIC_CONFIG_UUID) ?: run {
            // No CCCD — nothing to write; advance the queue immediately.
            runNextGattOp()
            return
        }
        cccd.value = BluetoothGattDescriptor.ENABLE_NOTIFICATION_VALUE
        gatt.writeDescriptor(cccd)
    }

    private fun handleCharacteristic(
        gatt: BluetoothGatt,
        characteristic: BluetoothGattCharacteristic,
        value: ByteArray?
    ) {
        if (value == null) return

        val probeIndex = resolveProbeIndex(gatt, characteristic)

        when (characteristic.uuid) {
            TEMPERATURE_CHARACTERISTIC_UUID -> {
                val decoded = decodeTemperature(value) ?: return
                lastPacketAtMs = SystemClock.elapsedRealtime()
                // A corrupt ambient field holds the last good value instead of
                // spiking the graph; the tip still updates.
                val ambient = decoded.ambientCelsius
                    ?: lastAmbientCelsius
                    ?: decoded.tipCelsius
                lastAmbientCelsius = ambient
                mainHandler.post { onTemperature(probeIndex, decoded.tipCelsius, ambient) }
            }
            BATTERY_CHARACTERISTIC_UUID -> {
                val percent = decodeBattery(value) ?: return
                mainHandler.post { onBattery(probeIndex, percent) }
            }
        }
    }

    /** Find which service instance (0-based) this characteristic belongs to. */
    private fun resolveProbeIndex(
        gatt: BluetoothGatt,
        characteristic: BluetoothGattCharacteristic
    ): Int {
        val meaterServices = gatt.services.filter { it.uuid in SUPPORTED_SERVICE_UUIDS }
        meaterServices.forEachIndexed { index, service ->
            // Match on the characteristic instance, not its UUID: every Block slot
            // exposes the same UUID, so a UUID lookup would always answer slot 0.
            if (service.characteristics.any { it.instanceId == characteristic.instanceId }) {
                return index
            }
        }
        return 0
    }

    @SuppressLint("MissingPermission")
    private fun findCharacteristic(
        gatt: BluetoothGatt,
        uuid: UUID
    ): BluetoothGattCharacteristic? {
        for (service in gatt.services) {
            if (service.uuid !in SUPPORTED_SERVICE_UUIDS) continue
            service.getCharacteristic(uuid)?.let { return it }
        }
        return null
    }

    private fun hasBluetoothConnectPermission(context: Context): Boolean =
        ContextCompat.checkSelfPermission(
            context, Manifest.permission.BLUETOOTH_CONNECT
        ) == PackageManager.PERMISSION_GRANTED

    private data class DecodedTemperature(val tipCelsius: Float, val ambientCelsius: Float?)

    /**
     * MEATER Pro / 2 Plus delivers 12 bytes — six signed int16 LE sensor values — on
     * the same characteristic as the original's 6 bytes. Tip is sensor T0, ambient T5,
     * both in 1/32 °C.
     */
    private fun decodeTemperature(payload: ByteArray): DecodedTemperature? {
        if (payload.size >= PRO_PAYLOAD_BYTES) {
            val tip = s16(payload[0], payload[1]) / 32f
            val ambient = s16(payload[10], payload[11]) / 32f
            return DecodedTemperature(tip, ambient.takeIf { it in AMBIENT_TEMP_MIN_C..AMBIENT_TEMP_MAX_C })
        }

        if (payload.size < 6) return null

        val tipRaw = u16(payload[0], payload[1])
        val raRaw  = u16(payload[2], payload[3])
        val oaRaw  = u16(payload[4], payload[5])

        val ambientRaw = tipRaw + max(0f, ((raRaw - min(48, oaRaw)) * 9424f) / 1487f).toInt()

        return DecodedTemperature(
            tipCelsius     = toCelsius(tipRaw),
            ambientCelsius = toCelsius(ambientRaw)
                .takeIf { it in AMBIENT_TEMP_MIN_C..AMBIENT_TEMP_MAX_C }
        )
    }

    /** 5-byte battery payload (Pro / 2 Plus) carries the percentage in its first byte. */
    private fun decodeBattery(payload: ByteArray): Int? = when {
        payload.size >= PRO_BATTERY_PAYLOAD_BYTES ->
            (payload[0].toInt() and 0xFF).coerceIn(0, 100)
        payload.size >= 2 ->
            (u16(payload[0], payload[1]) * 10).coerceIn(0, 100)
        else -> null
    }

    // Mirrors the algorithm in meater.yaml (and nathanfaber/meaterble):
    //   tip_celsius = (x[0] + (x[1] << 8) + 8.0) / 16.0
    // The previous /32 divisor produced exactly half the real Celsius value
    // (e.g. boiling water tip reading ~30–47 °C instead of ~95–100 °C).
    private fun toCelsius(raw: Int): Float = when {
        raw > 0 -> (raw + 8) / 16f
        raw < 0 -> (raw - 8) / 16f
        else    -> 0f
    }

    private fun u16(low: Byte, high: Byte): Int =
        (low.toInt() and 0xFF) + ((high.toInt() and 0xFF) shl 8)

    private fun s16(low: Byte, high: Byte): Int =
        u16(low, high).toShort().toInt()

    private object BluetoothDeviceTransport {
        const val LE = 2
    }

    companion object {
        val MEATER_SERVICE_UUID: UUID =
            UUID.fromString("a75cc7fc-c956-488f-ac2a-2dbc08b63a04")
        /** MEATER Pro / MEATER 2 Plus probe; same characteristics, 12-byte payload. */
        val MEATER_PRO_SERVICE_UUID: UUID =
            UUID.fromString("c9e2746c-59f1-4e54-a0dd-e1e54555cf8b")
        /** MEATER Pro / 2 Plus charger dock — advertises, but connecting returns ATT 0x0e. */
        val MEATER_DOCK_SERVICE_UUID: UUID =
            UUID.fromString("dcbb67ca-64fb-41a3-99d1-5d9fd8cf33ca")

        /** Every service the app can read temperatures from. */
        val SUPPORTED_SERVICE_UUIDS: Set<UUID> =
            setOf(MEATER_SERVICE_UUID, MEATER_PRO_SERVICE_UUID)

        val TEMPERATURE_CHARACTERISTIC_UUID: UUID =
            UUID.fromString("7edda774-045e-4bbf-909b-45d1991a2876")
        val BATTERY_CHARACTERISTIC_UUID: UUID =
            UUID.fromString("2adb4877-68d8-4884-bd3c-d83853bf27b8")
        val CLIENT_CHARACTERISTIC_CONFIG_UUID: UUID =
            UUID.fromString("00002902-0000-1000-8000-00805f9b34fb")

        /** Interval between keepalive temperature reads to hold the idle link. */
        const val KEEPALIVE_INTERVAL_MS = 15_000L
        /** Battery is read far less often; a battery error must not disturb the cook. */
        const val BATTERY_INTERVAL_MS = 60_000L
        /** How long the link may stay silent before the watchdog tears it down. */
        const val STALL_TIMEOUT_MS = 45_000L
        const val WATCHDOG_INTERVAL_MS = 5_000L

        const val PRO_PAYLOAD_BYTES = 12
        const val PRO_BATTERY_PAYLOAD_BYTES = 5

        /** Plausible ambient range (°C); outside this the packet is corrupt. */
        const val AMBIENT_TEMP_MIN_C = -20f
        const val AMBIENT_TEMP_MAX_C = 600f
    }
}
