package io.kitchen.meater.ui

import android.content.Context
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.lifecycle.ViewModel
import io.kitchen.meater.ble.MeaterBleScanner
import io.kitchen.meater.cooking.CookingRuntimeState
import io.kitchen.meater.cooking.CookingSession
import io.kitchen.meater.cooking.CookingSessionManager
import io.kitchen.meater.data.ProbeRepository
import io.kitchen.meater.model.BleDevice
import io.kitchen.meater.service.CookingService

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

    private var probeRepository: ProbeRepository? = null
    private var appContext: Context? = null
    private var manager: CookingSessionManager? = null

    // Cut-selection setup draft per probe (chosen cut, doneness, method and any adjusted
    // target temperature). Held in the ViewModel so it survives rotation and leaving the
    // cut screen; the WebView panel is recreated with it as its initial state.
    private val cutDrafts = mutableMapOf<Int, String>()

    private val runtimeObserver: (CookingRuntimeState) -> Unit = { runtime ->
        applyRuntime(runtime)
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

    fun init(context: Context) {
        val ctx = context.applicationContext
        appContext = ctx
        probeRepository = ProbeRepository(ctx)

        val mgr = CookingSessionManager.get(ctx)
        mgr.init()
        if (manager !== mgr) {
            manager?.removeObserver(runtimeObserver)
            manager = mgr
            mgr.addObserver(runtimeObserver)
        }

        val lang = LanguagePreference.get(ctx)
        mgr.setLanguage(lang)
        uiState = uiState.copy(
            language = lang,
            knownProbes = probeRepository!!.loadAll()
        )
        // Returning to the activity (or starting after a process restart) must show the
        // cook that the foreground service still owns instead of a blank scan screen.
        applyRuntime(mgr.state)
    }

    private fun applyRuntime(runtime: CookingRuntimeState) {
        var next = uiState.copy(
            sessions = runtime.sessions,
            isConnected = runtime.isConnected,
            connectedDeviceAddress = runtime.connectedDeviceAddress,
            status = runtime.status,
            activeCookingAlert = runtime.activeCookingAlert
        )
        if (runtime.hasLink() &&
            (next.screen == AppScreen.PERMISSIONS || next.screen == AppScreen.SCAN)
        ) {
            next = next.copy(screen = AppScreen.DASHBOARD)
        }
        uiState = next
    }

    // ── Permission ──────────────────────────────────────────────────────────

    fun onPermissionsGranted() {
        uiState = uiState.copy(screen = AppScreen.SCAN)
    }

    // ── Language ────────────────────────────────────────────────────────────

    fun setLanguage(context: Context, lang: String) {
        LanguagePreference.set(context, lang)
        manager?.setLanguage(lang)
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
        // Manual disconnect is available both when connected and while a reconnect is
        // waiting (the dashboard stays visible with the remembered cook).
        if (uiState.isConnected || uiState.sessions.isNotEmpty()) {
            init(context)
            manager?.clearForManualDisconnect()
            CookingService.disconnect(context.applicationContext)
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
        scanner.stop()
        init(context)
        probeRepository?.save(device)
        // The foreground service owns the BLE link and reconnect loop. It keeps any
        // existing cooking session: a reconnect must not replace it with a blank slot.
        manager?.onConnectionIntent(device)
        CookingService.connect(context.applicationContext, device)
        uiState = uiState.copy(
            isConnected = true,
            connectedDeviceAddress = device.address,
            selectedDeviceAddress = device.address,
            knownProbes = probeRepository?.loadAll() ?: uiState.knownProbes,
            status = "Connecting to ${device.name}…",
            screen = AppScreen.DASHBOARD
        )
    }

    /** Add another probe slot so multi-probe users can set up a second cut. */
    fun addProbeSlot() {
        manager?.addProbeSlot()
    }

    // ── Cut selection navigation ─────────────────────────────────────────────

    fun openCutSelection(probeIndex: Int) {
        uiState = uiState.copy(screen = AppScreen.CUT_SELECTION, cutSelectionProbeIndex = probeIndex)
    }

    fun openWebViewPanel() {
        uiState = uiState.copy(screen = AppScreen.HISTORY)
    }

    fun saveCutDraft(probeIndex: Int, draftJson: String) {
        if (probeIndex < 0 || draftJson.isBlank()) return
        cutDrafts[probeIndex] = draftJson
    }

    fun cutDraftFor(probeIndex: Int): String? = cutDrafts[probeIndex]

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

    // ── Cooking session management (owned by CookingSessionManager) ─────────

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
        val mgr = manager ?: return
        // The cook now owns the adjusted target temperature, so drop the setup draft.
        cutDrafts.remove(probeIndex)
        mgr.startCooking(
            probeIndex = probeIndex,
            proteinCategory = proteinCategory,
            cutId = cutId,
            cutDisplayName = cutDisplayName,
            cutDisplayNameSv = cutDisplayNameSv,
            doneness = doneness,
            targetTempC = targetTempC,
            restMinutes = restMinutes,
            cookingMethod = cookingMethod
        )
        // Keep the foreground service alive for the whole cook (also covers the case
        // where the cook was started while the service was not yet running).
        appContext?.let { CookingService.keepAlive(it) }
        uiState = uiState.copy(
            screen = AppScreen.DASHBOARD,
            cutSelectionProbeIndex = -1
        )
    }

    fun stopCooking(context: Context, probeIndex: Int) {
        manager?.stopCooking(probeIndex)
    }

    fun updateNotes(probeIndex: Int, notes: String) {
        manager?.updateNotes(probeIndex, notes)
    }

    fun dismissCookingAlert() {
        manager?.dismissCookingAlert()
    }

    fun acknowledgeRest(probeIndex: Int) {
        manager?.acknowledgeRest(probeIndex)
    }

    fun acknowledgeDone(probeIndex: Int) {
        manager?.acknowledgeDone(probeIndex)
    }

    override fun onCleared() {
        // Do NOT disconnect the BLE link or clear the cook here: the foreground service
        // owns them so the cook continues while the user is in another app.
        scanner.stop()
        manager?.removeObserver(runtimeObserver)
        super.onCleared()
    }
}
