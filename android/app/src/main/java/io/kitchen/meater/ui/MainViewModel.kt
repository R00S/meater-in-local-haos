package io.kitchen.meater.ui

import android.content.Context
import android.os.Handler
import android.os.Looper
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.lifecycle.ViewModel
import io.kitchen.meater.ble.MeaterBleScanner
import io.kitchen.meater.ble.MeaterBleService
import io.kitchen.meater.cooking.CookingEngine
import io.kitchen.meater.cooking.CookingSession
import io.kitchen.meater.cooking.CookingState
import io.kitchen.meater.data.ProbeRepository
import io.kitchen.meater.data.SessionHistoryRepository
import io.kitchen.meater.model.BleDevice
import io.kitchen.meater.notification.NotificationHelper
import kotlin.math.min

enum class AppScreen {
    PERMISSIONS,
    SCAN,
    DASHBOARD,
    CUT_SELECTION,
    HISTORY,
    RECIPE
}

enum class CookingAlertKind {
    STARTED,
    FIVE_MINUTES_REMAINING,
    REST_ACK_REQUIRED,
    DONE_ACK_REQUIRED
}

data class InAppCookingAlert(
    val probeIndex: Int,
    val kind: CookingAlertKind,
    val createdAtMillis: Long = System.currentTimeMillis()
)

data class MainUiState(
    val screen: AppScreen = AppScreen.PERMISSIONS,
    val isScanning: Boolean = false,
    val knownProbes: List<BleDevice> = emptyList(),
    val selectedDeviceAddress: String? = null,
    val connectedDeviceAddress: String? = null,
    val isConnected: Boolean = false,
    val status: String = "Ready",
    val sessions: Map<Int, CookingSession> = emptyMap(),
    val language: String = "en",
    // Which probe the cut selection screen is targeting (-1 = none)
    val cutSelectionProbeIndex: Int = -1,
    // Full MAC for direct connect without scanning
    val manualMacAddress: String = "",
    // Recipe viewer state
    val recipeProbeIndex: Int = -1,
    val recipeCutSlug: String = "",
    val recipeCutName: String = "",
    val recipeCutNameSv: String = "",
    val recipeMethod: String = "",
    val activeCookingAlert: InAppCookingAlert? = null
)

class MainViewModel : ViewModel() {
    var uiState by mutableStateOf(MainUiState())
        private set

    // Scan results — mutableStateListOf is Compose snapshot state, thread-safe from the BLE
    // binder thread (grgcmz/BLEScanner pattern: no Handler.post() needed).
    val scannedDevices = mutableStateListOf<BleDevice>()

    private var notificationHelper: NotificationHelper? = null
    private var historyRepository: SessionHistoryRepository? = null
    private var probeRepository: ProbeRepository? = null

    // ── Auto-reconnect state ─────────────────────────────────────────────────
    private var appContext: Context? = null
    private var isManualDisconnect = false
    private var reconnectAttempts = 0
    private val maxReconnectAttempts = 6
    private var lastConnectedDevice: BleDevice? = null
    private val reconnectHandler = Handler(Looper.getMainLooper())
    private val reconnectRunnable = Runnable { attemptReconnect() }

    private fun attemptReconnect() {
        val ctx = appContext ?: run { fallBackToScan(); return }
        val device = lastConnectedDevice ?: run { fallBackToScan(); return }
        reconnectAttempts++
        uiState = uiState.copy(status = "Reconnecting… ($reconnectAttempts/$maxReconnectAttempts)")
        bleService.connect(ctx, device.address)
    }

    private fun fallBackToScan() {
        reconnectAttempts = 0
        uiState = uiState.copy(
            isConnected = false,
            connectedDeviceAddress = null,
            status = "Connection lost",
            screen = AppScreen.SCAN,
            activeCookingAlert = null
        )
    }

    private val scanner = MeaterBleScanner(
        onDeviceFound = { device ->
            // Called from BLE binder thread — mutableStateListOf is thread-safe.
            // Accumulate the best name seen for each MAC; keep the latest RSSI.
            val idx = scannedDevices.indexOfFirst { it.address == device.address }
            if (idx >= 0) {
                val existing = scannedDevices[idx]
                val bestName = when {
                    device.name  != device.address  -> device.name
                    existing.name != existing.address -> existing.name
                    else                              -> device.address
                }
                scannedDevices[idx] = existing.copy(
                    name = bestName,
                    rssi = device.rssi,
                    isMeaterDevice = device.isMeaterDevice || existing.isMeaterDevice
                )
            } else {
                scannedDevices.add(device)
            }
            // Re-sort in place: MEATER first, then by RSSI descending
            val sorted = scannedDevices.sortedWith(
                compareByDescending<BleDevice> { it.isMeaterDevice }.thenByDescending { it.rssi }
            )
            scannedDevices.clear()
            scannedDevices.addAll(sorted)
        },
        onError = { message ->
            uiState = uiState.copy(status = message, isScanning = false)
        }
    )

    private val bleService = MeaterBleService(
        onStatus = { message -> uiState = uiState.copy(status = message) },
        onConnected = {
            // Fires when GATT services are discovered and subscriptions are ready.
            // For an auto-reconnect this re-establishes isConnected without
            // changing the screen — the user stays on DASHBOARD / CUT_SELECTION.
            reconnectAttempts = 0
            val addr = lastConnectedDevice?.address ?: uiState.connectedDeviceAddress
            uiState = uiState.copy(
                isConnected = true,
                connectedDeviceAddress = addr,
                status = "Connected"
            )
        },
        onTemperature = { probeIndex, tipC, ambientC ->
            handleTemperatureUpdate(probeIndex, tipC, ambientC)
        },
        onBattery = { probeIndex, percent ->
            val sessions = uiState.sessions.toMutableMap()
            val existing = sessions[probeIndex] ?: CookingSession(
                probeIndex = probeIndex,
                probeAddress = uiState.connectedDeviceAddress ?: ""
            )
            sessions[probeIndex] = existing.copy(batteryPercent = percent)
            uiState = uiState.copy(sessions = sessions)
        },
        onDisconnected = {
            reconnectHandler.removeCallbacks(reconnectRunnable)
            if (isManualDisconnect) {
                // User tapped Disconnect — clear everything and go to scan.
                isManualDisconnect = false
                reconnectAttempts = 0
                uiState = uiState.copy(
                    isConnected = false,
                    connectedDeviceAddress = null,
                    status = "Disconnected",
                    screen = AppScreen.SCAN,
                    activeCookingAlert = null
                )
            } else if (reconnectAttempts < maxReconnectAttempts && lastConnectedDevice != null) {
                // Involuntary disconnect (a probe that dropped after its supervision
                // timeout, a stalled link the watchdog tore down, or the Block
                // reconnecting to the cloud). Keep the current screen and retry in the
                // background with an escalating delay: a probe held by the phone app
                // or its charger needs time to free its single connection slot, so
                // hammering it every three seconds only adds failed attempts.
                val delayMs = min(30_000L, 5_000L * (reconnectAttempts + 1))
                uiState = uiState.copy(
                    isConnected = false,
                    connectedDeviceAddress = null,
                    status = "Connection lost — retrying in ${delayMs / 1000} s " +
                        "(${reconnectAttempts + 1}/$maxReconnectAttempts)"
                )
                reconnectHandler.postDelayed(reconnectRunnable, delayMs)
            } else {
                fallBackToScan()
            }
        },
        onError = { message -> uiState = uiState.copy(status = message) }
    )

    fun init(context: Context) {
        appContext = context.applicationContext
        notificationHelper = NotificationHelper(context)
        historyRepository = SessionHistoryRepository(context)
        probeRepository = ProbeRepository(context)
        val lang = LanguagePreference.get(context)
        val known = probeRepository!!.loadAll()
        uiState = uiState.copy(language = lang, knownProbes = known)
    }

    // ── Permission ──────────────────────────────────────────────────────────

    fun onPermissionsGranted() {
        uiState = uiState.copy(screen = AppScreen.SCAN)
    }

    // ── Language ────────────────────────────────────────────────────────────

    fun setLanguage(context: Context, lang: String) {
        LanguagePreference.set(context, lang)
        uiState = uiState.copy(language = lang)
    }

    // ── Scan ─────────────────────────────────────────────────────────────────

    fun startScan(context: Context) {
        init(context)
        scannedDevices.clear()
        uiState = uiState.copy(
            isScanning = true,
            status = "Scanning for BLE devices…",
            selectedDeviceAddress = null
        )
        scanner.start(context)
    }

    fun stopScan() {
        scanner.stop()
        uiState = uiState.copy(isScanning = false, status = "Scan stopped")
    }

    fun selectDevice(address: String) {
        uiState = uiState.copy(selectedDeviceAddress = address)
    }

    fun setManualMacAddress(mac: String) {
        uiState = uiState.copy(manualMacAddress = mac)
    }

    fun connectManualMac(context: Context) {
        val mac = uiState.manualMacAddress.trim().uppercase()
        if (!mac.matches(Regex("^([0-9A-F]{2}:){5}[0-9A-F]{2}$"))) {
            uiState = uiState.copy(status = "Invalid MAC — use XX:XX:XX:XX:XX:XX")
            return
        }
        connectToAddress(context, BleDevice(name = mac, address = mac))
    }

    // ── Connect ──────────────────────────────────────────────────────────────

    fun connectOrDisconnect(context: Context) {
        if (uiState.isConnected) {
            isManualDisconnect = true
            reconnectHandler.removeCallbacks(reconnectRunnable)
            bleService.disconnect()
            uiState = uiState.copy(
                isConnected = false,
                connectedDeviceAddress = null,
                status = "Disconnected",
                sessions = emptyMap(),
                screen = AppScreen.SCAN,
                activeCookingAlert = null
            )
            return
        }

        val selected = uiState.selectedDeviceAddress ?: run {
            uiState = uiState.copy(status = "Select a device first")
            return
        }
        val device = scannedDevices.find { it.address == selected }
            ?: BleDevice(name = selected, address = selected)
        connectToAddress(context, device)
    }

    fun connectKnownProbe(context: Context, probe: BleDevice) {
        connectToAddress(context, probe)
    }

    fun forgetProbe(address: String) {
        probeRepository?.delete(address)
        uiState = uiState.copy(knownProbes = probeRepository?.loadAll() ?: emptyList())
    }

    private fun connectToAddress(context: Context, device: BleDevice) {
        reconnectHandler.removeCallbacks(reconnectRunnable)
        reconnectAttempts = 0
        lastConnectedDevice = device
        scanner.stop()
        init(context)
        bleService.connect(context, device.address)
        // Save as a known probe for future sessions
        probeRepository?.save(device)
        // Seed probe slot 0 immediately so the user can set up a cut before
        // the first temperature reading arrives.
        val initialSession = CookingSession(probeIndex = 0, probeAddress = device.address)
        uiState = uiState.copy(
            isConnected = true,
            connectedDeviceAddress = device.address,
            selectedDeviceAddress = device.address,
            knownProbes = probeRepository?.loadAll() ?: uiState.knownProbes,
            sessions = mapOf(0 to initialSession),
            status = "Connecting to ${device.name}…",
            screen = AppScreen.DASHBOARD
        )
    }

    /** Add another probe slot so multi-probe users can set up a second cut. */
    fun addProbeSlot() {
        val address = uiState.connectedDeviceAddress ?: return
        val nextIndex = (0..3).firstOrNull { it !in uiState.sessions } ?: return
        val sessions = uiState.sessions.toMutableMap()
        sessions[nextIndex] = CookingSession(probeIndex = nextIndex, probeAddress = address)
        uiState = uiState.copy(sessions = sessions)
    }

    // ── Cut selection navigation ─────────────────────────────────────────────

    fun openCutSelection(probeIndex: Int) {
        uiState = uiState.copy(screen = AppScreen.CUT_SELECTION, cutSelectionProbeIndex = probeIndex)
    }

    fun openWebViewPanel() {
        uiState = uiState.copy(screen = AppScreen.HISTORY)
    }

    fun backToDashboard() {
        uiState = uiState.copy(
            screen = AppScreen.DASHBOARD,
            cutSelectionProbeIndex = -1,
            recipeProbeIndex = -1,
            recipeCutSlug = "",
            recipeCutName = "",
            recipeCutNameSv = "",
            recipeMethod = ""
        )
    }

    fun openRecipe(
        probeIndex: Int,
        slug: String,
        cutName: String,
        cutNameSv: String,
        method: String
    ) {
        uiState = uiState.copy(
            screen = AppScreen.RECIPE,
            recipeProbeIndex = probeIndex,
            recipeCutSlug = slug,
            recipeCutName = cutName,
            recipeCutNameSv = cutNameSv,
            recipeMethod = method
        )
    }

    // ── Cooking session management ───────────────────────────────────────────

    fun startCooking(
        probeIndex: Int,
        proteinCategory: String,
        cutId: String,
        cutDisplayName: String,
        cutDisplayNameSv: String = "",
        doneness: String,
        targetTempC: Int,
        restMinutes: Int = 5,
        cookingMethod: String = ""
    ) {
        val sessions = uiState.sessions.toMutableMap()
        val existing = sessions[probeIndex] ?: CookingSession(
            probeIndex = probeIndex,
            probeAddress = uiState.connectedDeviceAddress ?: ""
        )
        val started = CookingEngine.startSession(
            session = existing,
            proteinCategory = proteinCategory,
            cutId = cutId,
            cutDisplayName = cutDisplayName,
            cutDisplayNameSv = cutDisplayNameSv,
            doneness = doneness,
            targetTempC = targetTempC,
            restMinutes = restMinutes,
            cookingMethod = cookingMethod
        )
        sessions[probeIndex] = started
        notificationHelper?.notifyCookingStarted(started, uiState.language == "sv")
        uiState = uiState.copy(
            sessions = sessions,
            screen = AppScreen.DASHBOARD,
            cutSelectionProbeIndex = -1,
            activeCookingAlert = InAppCookingAlert(probeIndex, CookingAlertKind.STARTED)
        )
    }

    fun stopCooking(context: Context, probeIndex: Int) {
        val sessions = uiState.sessions.toMutableMap()
        val session = sessions[probeIndex] ?: return
        saveSessionToHistory(session)
        sessions[probeIndex] = session.copy(state = CookingState.IDLE)
        uiState = uiState.copy(sessions = sessions)
    }

    fun updateNotes(probeIndex: Int, notes: String) {
        val sessions = uiState.sessions.toMutableMap()
        sessions[probeIndex] = sessions[probeIndex]?.copy(notes = notes) ?: return
        uiState = uiState.copy(sessions = sessions)
    }

    fun dismissCookingAlert() {
        uiState = uiState.copy(activeCookingAlert = null)
    }

    fun acknowledgeRest(probeIndex: Int) {
        val sessions = uiState.sessions.toMutableMap()
        val session = sessions[probeIndex] ?: return
        val updated = CookingEngine.acknowledgeRest(session)
        sessions[probeIndex] = updated
        uiState = uiState.copy(
            sessions = sessions,
            activeCookingAlert = uiState.activeCookingAlert
                ?.takeUnless { it.probeIndex == probeIndex && it.kind == CookingAlertKind.REST_ACK_REQUIRED }
        )
    }

    fun acknowledgeDone(probeIndex: Int) {
        val sessions = uiState.sessions.toMutableMap()
        val session = sessions[probeIndex] ?: return
        val updated = CookingEngine.acknowledgeDone(session)
        sessions[probeIndex] = updated
        if (updated.state == CookingState.DONE && session.state != CookingState.DONE) {
            saveSessionToHistory(updated)
        }
        uiState = uiState.copy(
            sessions = sessions,
            activeCookingAlert = uiState.activeCookingAlert
                ?.takeUnless { it.probeIndex == probeIndex && it.kind == CookingAlertKind.DONE_ACK_REQUIRED }
        )
    }

    private fun handleTemperatureUpdate(probeIndex: Int, tipC: Float, ambientC: Float) {
        val sessions = uiState.sessions.toMutableMap()
        val existing = sessions[probeIndex] ?: CookingSession(
            probeIndex = probeIndex,
            probeAddress = uiState.connectedDeviceAddress ?: ""
        )

        val prevState = existing.state
        var updated = CookingEngine.update(existing, tipC, ambientC)
        sessions[probeIndex] = updated

        val helper = notificationHelper
        var activeAlert = uiState.activeCookingAlert
        if (helper != null) {
            if (!updated.fiveMinuteRemainingNotified &&
                (updated.state == CookingState.COOKING || updated.state == CookingState.APPROACHING) &&
                (updated.etaMinutes ?: Int.MAX_VALUE) <= 5
            ) {
                helper.notifyFiveMinutesRemaining(updated, uiState.language == "sv")
                updated = updated.copy(fiveMinuteRemainingNotified = true)
                sessions[probeIndex] = updated
                activeAlert = InAppCookingAlert(probeIndex, CookingAlertKind.FIVE_MINUTES_REMAINING)
            }

            when {
                prevState != CookingState.WAITING_FOR_REST_ACK &&
                    updated.state == CookingState.WAITING_FOR_REST_ACK -> {
                    helper.notifyRestRequired(updated, uiState.language == "sv")
                    activeAlert = InAppCookingAlert(probeIndex, CookingAlertKind.REST_ACK_REQUIRED)
                }
                prevState != CookingState.WAITING_FOR_DONE_ACK &&
                    updated.state == CookingState.WAITING_FOR_DONE_ACK -> {
                    helper.notifyDoneRequired(updated, uiState.language == "sv")
                    activeAlert = InAppCookingAlert(probeIndex, CookingAlertKind.DONE_ACK_REQUIRED)
                }
            }
        }

        if (updated.state == CookingState.RESTING &&
            activeAlert?.probeIndex == probeIndex &&
            activeAlert.kind == CookingAlertKind.REST_ACK_REQUIRED
        ) {
            activeAlert = null
        }
        if (updated.state == CookingState.DONE &&
            activeAlert?.probeIndex == probeIndex &&
            activeAlert.kind == CookingAlertKind.DONE_ACK_REQUIRED
        ) {
            activeAlert = null
        }

        if (updated.state == CookingState.DONE && prevState != CookingState.DONE) {
            saveSessionToHistory(updated)
        }

        uiState = uiState.copy(sessions = sessions, activeCookingAlert = activeAlert)
    }

    private fun saveSessionToHistory(session: CookingSession) {
        val repo = historyRepository ?: return
        repo.saveSession(
            SessionHistoryRepository.SessionRecord(
                id = "${session.probeAddress}_${session.cookStartedAt?.epochSecond ?: 0}",
                cutDisplayName = session.cutDisplayName,
                doneness = session.doneness,
                targetTempC = session.targetTempC,
                finalTipC = session.tipCelsius,
                cookStartedAt = session.cookStartedAt?.toString(),
                restMinutes = session.restMinutes,
                notes = session.notes
            )
        )
    }

    override fun onCleared() {
        reconnectHandler.removeCallbacks(reconnectRunnable)
        scanner.stop()
        bleService.disconnect()
        super.onCleared()
    }
}
