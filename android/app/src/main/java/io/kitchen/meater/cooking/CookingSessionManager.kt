package io.kitchen.meater.cooking

import android.content.Context
import android.content.SharedPreferences
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import io.kitchen.meater.data.SessionHistoryRepository
import io.kitchen.meater.model.BleDevice
import io.kitchen.meater.notification.NotificationHelper
import io.kitchen.meater.ui.CookingAlertKind
import io.kitchen.meater.ui.InAppCookingAlert
import org.json.JSONArray
import org.json.JSONObject
import java.time.Instant
import java.util.concurrent.CopyOnWriteArrayList

/**
 * Runtime state owned by [CookingService] (the foreground service) rather than by the
 * activity. The activity's ViewModel and the foreground service both observe this state,
 * so a cook keeps running when the user switches to another app, and the running cook
 * is shown again when the activity returns.
 */
data class CookingRuntimeState(
    val sessions: Map<Int, CookingSession> = emptyMap(),
    val isConnected: Boolean = false,
    val connectedDeviceAddress: String? = null,
    val status: String = "Ready",
    val activeCookingAlert: InAppCookingAlert? = null,
    val lastConnectedDevice: BleDevice? = null,
    val language: String = "en"
) {
    /** True when there is a cook the user must not lose: a chosen cut or a non-idle state. */
    fun hasRememberedCook(): Boolean =
        sessions.values.any { it.cutId.isNotBlank() || it.state != CookingState.IDLE }

    /** True when a probe link exists or existed (connection intent, reconnect pending). */
    fun hasLink(): Boolean =
        connectedDeviceAddress != null || lastConnectedDevice != null || sessions.isNotEmpty()
}

/**
 * Process-wide owner of the cooking sessions and connection status.
 *
 * All session mutations, history saves and milestone notifications happen here, so the
 * foreground service can keep updating the cook while no activity exists. Active sessions
 * and the last probe address are written to SharedPreferences after every change so the
 * service can restore and reconnect after a process restart, and the activity shows the
 * running cook again when it returns.
 */
class CookingSessionManager private constructor(private val appContext: Context) {

    companion object {
        @Volatile
        private var instance: CookingSessionManager? = null

        fun get(context: Context): CookingSessionManager =
            instance ?: synchronized(this) {
                instance ?: CookingSessionManager(context.applicationContext).also {
                    instance = it
                    it.init()
                }
            }

        /** Test hook: drop the singleton as if the process had stopped. */
        internal fun resetForTests() {
            synchronized(this) { instance = null }
        }

        private const val PREFS_NAME = "kce_cooking_runtime"
        private const val KEY_SESSIONS = "sessions"
        private const val KEY_ADDRESS = "device_address"
        private const val KEY_NAME = "device_name"
    }

    var state by mutableStateOf(CookingRuntimeState())
        private set

    private val prefs: SharedPreferences =
        appContext.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
    private val notificationHelper = NotificationHelper(appContext)
    private val historyRepository = SessionHistoryRepository(appContext)
    private val observers = CopyOnWriteArrayList<(CookingRuntimeState) -> Unit>()
    private var loaded = false

    fun addObserver(observer: (CookingRuntimeState) -> Unit) {
        observers.add(observer)
    }

    fun removeObserver(observer: (CookingRuntimeState) -> Unit) {
        observers.remove(observer)
    }

    /** Load persisted sessions and the last probe once per process. */
    fun init() {
        if (loaded) return
        loaded = true
        restore()
    }

    fun setLanguage(lang: String) {
        if (state.language != lang) updateState(state.copy(language = lang))
    }

    // ── Connection lifecycle (called by the foreground service / ViewModel) ──

    /**
     * The user (or service) wants a link to [device]. An existing running cook is kept:
     * a reconnect must never replace it with a blank IDLE slot.
     */
    fun onConnectionIntent(device: BleDevice) {
        init()
        val current = state
        val sessions = if (current.sessions.isEmpty()) {
            mapOf(0 to CookingSession(probeIndex = 0, probeAddress = device.address))
        } else {
            current.sessions
        }
        updateState(
            current.copy(
                sessions = sessions,
                isConnected = true,
                connectedDeviceAddress = device.address,
                lastConnectedDevice = device,
                status = "Connecting to ${device.name}…"
            )
        )
    }

    fun setConnected() {
        val current = state
        val addr = current.connectedDeviceAddress
            ?: current.lastConnectedDevice?.address
        updateState(
            current.copy(
                isConnected = true,
                connectedDeviceAddress = addr,
                status = "Connected"
            )
        )
    }

    /**
     * The GATT link dropped without a manual disconnect. Keep the sessions and the
     * probe address so the service can reconnect and the cook can continue.
     */
    fun onLinkLost(delayMs: Long, attempt: Int) {
        val current = state
        updateState(
            current.copy(
                isConnected = false,
                status = "Connection lost — retrying in ${delayMs / 1000} s ($attempt)"
            )
        )
    }

    fun setStatus(message: String) {
        updateState(state.copy(status = message))
    }

    /** Manual disconnect: the existing behaviour — clear sessions and go to the scan screen. */
    fun clearForManualDisconnect() {
        prefs.edit()
            .remove(KEY_SESSIONS)
            .remove(KEY_ADDRESS)
            .remove(KEY_NAME)
            .apply()
        updateState(state.copy(
            sessions = emptyMap(),
            isConnected = false,
            connectedDeviceAddress = null,
            status = "Disconnected",
            activeCookingAlert = null,
            lastConnectedDevice = null
        ))
    }

    fun addProbeSlot(): Int? {
        val address = state.connectedDeviceAddress ?: state.lastConnectedDevice?.address ?: return null
        val nextIndex = (0..3).firstOrNull { it !in state.sessions } ?: return null
        val sessions = state.sessions.toMutableMap()
        sessions[nextIndex] = CookingSession(probeIndex = nextIndex, probeAddress = address)
        updateState(state.copy(sessions = sessions))
        return nextIndex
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
        val sessions = state.sessions.toMutableMap()
        val existing = sessions[probeIndex] ?: CookingSession(
            probeIndex = probeIndex,
            probeAddress = state.connectedDeviceAddress
                ?: state.lastConnectedDevice?.address
                ?: ""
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
        notificationHelper.notifyCookingStarted(started, state.language == "sv")
        updateState(
            state.copy(
                sessions = sessions,
                activeCookingAlert = InAppCookingAlert(probeIndex, CookingAlertKind.STARTED)
            )
        )
    }

    fun stopCooking(probeIndex: Int) {
        val session = state.sessions[probeIndex] ?: return
        saveSessionToHistory(session)
        val sessions = state.sessions.toMutableMap()
        sessions[probeIndex] = session.copy(state = CookingState.IDLE)
        updateState(state.copy(sessions = sessions))
    }

    fun updateNotes(probeIndex: Int, notes: String) {
        val sessions = state.sessions.toMutableMap()
        sessions[probeIndex] = sessions[probeIndex]?.copy(notes = notes) ?: return
        updateState(state.copy(sessions = sessions))
    }

    fun dismissCookingAlert() {
        updateState(state.copy(activeCookingAlert = null))
    }

    fun acknowledgeRest(probeIndex: Int) {
        val session = state.sessions[probeIndex] ?: return
        val sessions = state.sessions.toMutableMap()
        sessions[probeIndex] = CookingEngine.acknowledgeRest(session)
        updateState(
            state.copy(
                sessions = sessions,
                activeCookingAlert = state.activeCookingAlert
                    ?.takeUnless { it.probeIndex == probeIndex && it.kind == CookingAlertKind.REST_ACK_REQUIRED }
            )
        )
    }

    fun acknowledgeDone(probeIndex: Int) {
        val session = state.sessions[probeIndex] ?: return
        val updated = CookingEngine.acknowledgeDone(session)
        val sessions = state.sessions.toMutableMap()
        sessions[probeIndex] = updated
        if (updated.state == CookingState.DONE && session.state != CookingState.DONE) {
            saveSessionToHistory(updated)
        }
        updateState(
            state.copy(
                sessions = sessions,
                activeCookingAlert = state.activeCookingAlert
                    ?.takeUnless { it.probeIndex == probeIndex && it.kind == CookingAlertKind.DONE_ACK_REQUIRED }
            )
        )
    }

    fun handleBattery(probeIndex: Int, percent: Int) {
        val sessions = state.sessions.toMutableMap()
        val existing = sessions[probeIndex] ?: CookingSession(
            probeIndex = probeIndex,
            probeAddress = state.connectedDeviceAddress ?: state.lastConnectedDevice?.address ?: ""
        )
        sessions[probeIndex] = existing.copy(batteryPercent = percent)
        updateState(state.copy(sessions = sessions))
    }

    fun handleTemperatureUpdate(probeIndex: Int, tipC: Float, ambientC: Float) {
        val sessions = state.sessions.toMutableMap()
        val existing = sessions[probeIndex] ?: CookingSession(
            probeIndex = probeIndex,
            probeAddress = state.connectedDeviceAddress ?: state.lastConnectedDevice?.address ?: ""
        )

        val prevState = existing.state
        var updated = CookingEngine.update(existing, tipC, ambientC)
        sessions[probeIndex] = updated

        var activeAlert = state.activeCookingAlert
        if (!updated.fiveMinuteRemainingNotified &&
            (updated.state == CookingState.COOKING || updated.state == CookingState.APPROACHING) &&
            (updated.etaMinutes ?: Int.MAX_VALUE) <= 5
        ) {
            notificationHelper.notifyFiveMinutesRemaining(updated, state.language == "sv")
            updated = updated.copy(fiveMinuteRemainingNotified = true)
            sessions[probeIndex] = updated
            activeAlert = InAppCookingAlert(probeIndex, CookingAlertKind.FIVE_MINUTES_REMAINING)
        }

        when {
            prevState != CookingState.WAITING_FOR_REST_ACK &&
                updated.state == CookingState.WAITING_FOR_REST_ACK -> {
                notificationHelper.notifyRestRequired(updated, state.language == "sv")
                activeAlert = InAppCookingAlert(probeIndex, CookingAlertKind.REST_ACK_REQUIRED)
            }
            prevState != CookingState.WAITING_FOR_DONE_ACK &&
                updated.state == CookingState.WAITING_FOR_DONE_ACK -> {
                notificationHelper.notifyDoneRequired(updated, state.language == "sv")
                activeAlert = InAppCookingAlert(probeIndex, CookingAlertKind.DONE_ACK_REQUIRED)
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

        updateState(state.copy(sessions = sessions, activeCookingAlert = activeAlert))
    }

    private fun saveSessionToHistory(session: CookingSession) {
        historyRepository.saveSession(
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

    // ── State update + persistence ───────────────────────────────────────────

    private fun updateState(newState: CookingRuntimeState) {
        state = newState
        persist(newState)
        observers.forEach { it(newState) }
    }

    private fun persist(newState: CookingRuntimeState) {
        val activeSessions = newState.sessions.filter { it.value.hasCookStateToKeep() }
        val editor = prefs.edit()
        if (activeSessions.isEmpty()) {
            editor.remove(KEY_SESSIONS)
        } else {
            editor.putString(KEY_SESSIONS, serializeSessions(activeSessions))
        }
        val device = newState.lastConnectedDevice
            ?: newState.connectedDeviceAddress?.let { BleDevice(it, it) }
        if (device != null) {
            editor.putString(KEY_ADDRESS, device.address)
            editor.putString(KEY_NAME, device.name)
        }
        editor.apply()
    }

    private fun restore() {
        val sessionsJson = prefs.getString(KEY_SESSIONS, null)
        val restoredSessions = sessionsJson?.let {
            runCatching { deserializeSessions(it) }.getOrNull()
        } ?: emptyMap()
        val address = prefs.getString(KEY_ADDRESS, null)
        val name = prefs.getString(KEY_NAME, address)

        if (restoredSessions.isNotEmpty() || address != null) {
            state = state.copy(
                sessions = restoredSessions,
                connectedDeviceAddress = address,
                lastConnectedDevice = if (address != null) BleDevice(name ?: address, address) else null,
                isConnected = false,
                status = if (address != null) "Reconnecting…" else state.status
            )
        }
    }

    private fun CookingSession.hasCookStateToKeep(): Boolean =
        cutId.isNotBlank() || state != CookingState.IDLE

    private fun serializeSessions(sessions: Map<Int, CookingSession>): String {
        val arr = JSONArray()
        sessions.values.sortedBy { it.probeIndex }.forEach { s ->
            arr.put(JSONObject().apply {
                put("probeIndex", s.probeIndex)
                put("probeAddress", s.probeAddress)
                put("proteinCategory", s.proteinCategory)
                put("cutId", s.cutId)
                put("cutDisplayName", s.cutDisplayName)
                put("cutDisplayNameSv", s.cutDisplayNameSv)
                put("doneness", s.doneness)
                put("targetTempC", s.targetTempC ?: JSONObject.NULL)
                put("tipCelsius", s.tipCelsius?.toDouble() ?: JSONObject.NULL)
                put("ambientCelsius", s.ambientCelsius?.toDouble() ?: JSONObject.NULL)
                put("batteryPercent", s.batteryPercent ?: JSONObject.NULL)
                put("state", s.state.name)
                put("etaMinutes", s.etaMinutes ?: JSONObject.NULL)
                put("fiveMinuteRemainingNotified", s.fiveMinuteRemainingNotified)
                put("tempHistory", JSONArray().apply {
                    s.tempHistory.forEach { t ->
                        put(JSONObject().apply {
                            put("sec", t.time.epochSecond)
                            put("tempC", t.tempC.toDouble())
                        })
                    }
                })
                put("cookStartedAt", s.cookStartedAt?.epochSecond ?: JSONObject.NULL)
                put("restStartedAt", s.restStartedAt?.epochSecond ?: JSONObject.NULL)
                put("restMinutes", s.restMinutes)
                put("transitionTriggeredAt", s.transitionTriggeredAt?.epochSecond ?: JSONObject.NULL)
                put("restNotified", s.restNotified)
                put("cookingMethod", s.cookingMethod)
                put("notes", s.notes)
            })
        }
        return arr.toString()
    }

    private fun deserializeSessions(json: String): Map<Int, CookingSession> {
        val arr = JSONArray(json)
        val result = mutableMapOf<Int, CookingSession>()
        for (i in 0 until arr.length()) {
            val o = arr.getJSONObject(i)
            val history = mutableListOf<TempSample>()
            val histArr = o.optJSONArray("tempHistory")
            if (histArr != null) {
                for (h in 0 until histArr.length()) {
                    val ho = histArr.getJSONObject(h)
                    history.add(TempSample(Instant.ofEpochSecond(ho.optLong("sec")), ho.optDouble("tempC").toFloat()))
                }
            }
            val session = CookingSession(
                probeIndex = o.optInt("probeIndex"),
                probeAddress = o.optString("probeAddress", ""),
                proteinCategory = o.optString("proteinCategory", ""),
                cutId = o.optString("cutId", ""),
                cutDisplayName = o.optString("cutDisplayName", ""),
                cutDisplayNameSv = o.optString("cutDisplayNameSv", ""),
                doneness = o.optString("doneness", ""),
                targetTempC = o.nullableInt("targetTempC"),
                tipCelsius = o.nullableDouble("tipCelsius")?.toFloat(),
                ambientCelsius = o.nullableDouble("ambientCelsius")?.toFloat(),
                batteryPercent = o.nullableInt("batteryPercent"),
                state = runCatching { CookingState.valueOf(o.optString("state", "IDLE")) }
                    .getOrDefault(CookingState.IDLE),
                etaMinutes = o.nullableInt("etaMinutes"),
                fiveMinuteRemainingNotified = o.optBoolean("fiveMinuteRemainingNotified", false),
                tempHistory = history,
                cookStartedAt = o.nullableLong("cookStartedAt")?.let { Instant.ofEpochSecond(it) },
                restStartedAt = o.nullableLong("restStartedAt")?.let { Instant.ofEpochSecond(it) },
                restMinutes = o.optInt("restMinutes", 0),
                transitionTriggeredAt = o.nullableLong("transitionTriggeredAt")?.let { Instant.ofEpochSecond(it) },
                restNotified = o.optBoolean("restNotified", false),
                cookingMethod = o.optString("cookingMethod", ""),
                notes = o.optString("notes", "")
            )
            result[session.probeIndex] = session
        }
        return result
    }

    private fun JSONObject.nullableInt(key: String): Int? =
        if (has(key) && !isNull(key)) getInt(key) else null

    private fun JSONObject.nullableLong(key: String): Long? =
        if (has(key) && !isNull(key)) getLong(key) else null

    private fun JSONObject.nullableDouble(key: String): Double? =
        if (has(key) && !isNull(key)) getDouble(key) else null
}
