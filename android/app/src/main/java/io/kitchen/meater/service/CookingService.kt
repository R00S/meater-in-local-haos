package io.kitchen.meater.service

import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.app.Service
import android.content.Context
import android.content.Intent
import android.content.pm.ServiceInfo
import android.os.Build
import android.os.Handler
import android.os.IBinder
import android.os.Looper
import androidx.core.app.NotificationCompat
import androidx.core.app.ServiceCompat
import androidx.core.content.ContextCompat
import io.kitchen.meater.MainActivity
import io.kitchen.meater.ble.MeaterBleService
import io.kitchen.meater.cooking.CookingRuntimeState
import io.kitchen.meater.cooking.CookingSession
import io.kitchen.meater.cooking.CookingSessionManager
import io.kitchen.meater.cooking.CookingState
import io.kitchen.meater.model.BleDevice
import kotlin.math.min

/**
 * Foreground service that owns the BLE link, the reconnect loop and the ongoing cook.
 *
 * Android freezes or kills a backgrounded activity's process and does not let a plain
 * activity keep a long-running GATT connection alive across app switches or screen-off.
 * Running as a `connectedDevice` foreground service keeps the process alive, keeps the
 * GATT link and reconnect loop scheduling, and shows an ongoing notification for the
 * active cook. Session state lives in [CookingSessionManager], so the activity shows the
 * running cook again when it returns.
 */
class CookingService : Service() {

    companion object {
        const val ACTION_CONNECT = "io.kitchen.meater.action.CONNECT"
        const val ACTION_DISCONNECT = "io.kitchen.meater.action.DISCONNECT"
        const val ACTION_KEEP_ALIVE = "io.kitchen.meater.action.KEEP_ALIVE"
        const val EXTRA_ADDRESS = "address"
        const val EXTRA_NAME = "name"
        const val FOREGROUND_NOTIFICATION_ID = 4200
        const val ONGOING_CHANNEL_ID = "meater_cook_ongoing"

        fun connect(context: Context, device: BleDevice) {
            val intent = Intent(context, CookingService::class.java).apply {
                action = ACTION_CONNECT
                putExtra(EXTRA_ADDRESS, device.address)
                putExtra(EXTRA_NAME, device.name)
            }
            ContextCompat.startForegroundService(context, intent)
        }

        fun keepAlive(context: Context) {
            val intent = Intent(context, CookingService::class.java).apply {
                action = ACTION_KEEP_ALIVE
            }
            ContextCompat.startForegroundService(context, intent)
        }

        fun disconnect(context: Context) {
            val intent = Intent(context, CookingService::class.java).apply {
                action = ACTION_DISCONNECT
            }
            context.startService(intent)
        }
    }

    private lateinit var manager: CookingSessionManager
    private val handler = Handler(Looper.getMainLooper())
    private var bleService: MeaterBleService? = null
    private var reconnectRunnable: Runnable? = null
    private var reconnectAttempts = 0
    private var manualDisconnect = false
    private var foregroundStarted = false
    private var currentAddress: String? = null

    private val managerObserver: (CookingRuntimeState) -> Unit = { runtime ->
        updateNotification(runtime)
        if (!runtime.hasLink() && !manualDisconnect) {
            stopForegroundAndSelf()
        }
    }

    override fun onCreate() {
        super.onCreate()
        manager = CookingSessionManager.get(this)
        manager.init()
        manager.addObserver(managerObserver)
        createOngoingChannel()
    }

    override fun onBind(intent: Intent?): IBinder? = null

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        val action = intent?.action

        if (action == ACTION_DISCONNECT) {
            manualDisconnect = true
            stopReconnect()
            bleService?.disconnect()
            bleService = null
            currentAddress = null
            manager.clearForManualDisconnect()
            stopForegroundAndSelf()
            return START_NOT_STICKY
        }

        startForegroundNow()

        when (action) {
            ACTION_CONNECT -> {
                manualDisconnect = false
                val address = intent.getStringExtra(EXTRA_ADDRESS)
                if (address.isNullOrBlank()) {
                    if (!manager.state.hasLink()) {
                        stopForegroundAndSelf()
                        return START_NOT_STICKY
                    }
                    return START_STICKY
                }
                val name = intent.getStringExtra(EXTRA_NAME) ?: address
                currentAddress = address
                reconnectAttempts = 0
                manager.onConnectionIntent(BleDevice(name = name, address = address))
                connectBle(address)
            }
            ACTION_KEEP_ALIVE -> {
                manualDisconnect = false
                if (bleService == null) {
                    val address = manager.state.connectedDeviceAddress
                        ?: manager.state.lastConnectedDevice?.address
                        ?: currentAddress
                    if (address != null) {
                        currentAddress = address
                        manager.setStatus("Reconnecting…")
                        connectBle(address)
                    } else if (!manager.state.sessions.isNotEmpty()) {
                        stopForegroundAndSelf()
                        return START_NOT_STICKY
                    }
                }
            }
            else -> {
                // Sticky restart (null intent) after the process was killed: restore the
                // persisted cook and reconnect the probe if one was linked.
                manualDisconnect = false
                val runtime = manager.state
                val address = runtime.connectedDeviceAddress
                    ?: runtime.lastConnectedDevice?.address
                    ?: currentAddress
                if (address != null && bleService == null) {
                    currentAddress = address
                    manager.setStatus("Reconnecting…")
                    connectBle(address)
                } else if (address == null && !runtime.sessions.isNotEmpty()) {
                    stopForegroundAndSelf()
                    return START_NOT_STICKY
                }
            }
        }
        return START_STICKY
    }

    // ── BLE link + reconnect loop (owned by this service) ────────────────────

    private fun connectBle(address: String) {
        stopReconnect()
        val service = bleService ?: MeaterBleService(
            onStatus = { message -> manager.setStatus(message) },
            onConnected = {
                reconnectAttempts = 0
                manager.setConnected()
                updateNotification(manager.state)
            },
            onTemperature = { probeIndex, tipC, ambientC ->
                manager.handleTemperatureUpdate(probeIndex, tipC, ambientC)
            },
            onBattery = { probeIndex, percent ->
                manager.handleBattery(probeIndex, percent)
            },
            onDisconnected = {
                handleLinkLost()
            },
            onError = { message ->
                manager.setStatus(message)
                // An adapter/permission error never fires onDisconnected; schedule a retry
                // so a transient error does not silently stop the cook.
                if (!manualDisconnect) handleLinkLost()
            }
        ).also { bleService = it }
        service.connect(this, address)
    }

    private fun handleLinkLost() {
        if (manualDisconnect) return
        // A GATT error fires onError and then onDisconnected; only schedule one retry.
        if (reconnectRunnable != null) return
        val address = manager.state.connectedDeviceAddress
            ?: manager.state.lastConnectedDevice?.address
            ?: currentAddress
            ?: return
        currentAddress = address
        reconnectAttempts++
        // Escalating delay capped at 30 s, retried indefinitely while a cook is owned by
        // this service. The old ViewModel gave up after 6 attempts and went back to SCAN.
        val delayMs = min(30_000L, 5_000L * reconnectAttempts)
        manager.onLinkLost(delayMs, reconnectAttempts)
        stopReconnect()
        val runnable = Runnable {
            reconnectRunnable = null
            if (manualDisconnect) return@Runnable
            val addr = manager.state.connectedDeviceAddress
                ?: manager.state.lastConnectedDevice?.address
                ?: currentAddress
                ?: return@Runnable
            currentAddress = addr
            connectBle(addr)
        }
        reconnectRunnable = runnable
        handler.postDelayed(runnable, delayMs)
    }

    private fun stopReconnect() {
        reconnectRunnable?.let { handler.removeCallbacks(it) }
        reconnectRunnable = null
    }

    // ── Foreground notification ──────────────────────────────────────────────

    private fun createOngoingChannel() {
        val nm = getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
        if (nm.getNotificationChannel(ONGOING_CHANNEL_ID) == null) {
            val channel = NotificationChannel(
                ONGOING_CHANNEL_ID,
                "Active cook",
                NotificationManager.IMPORTANCE_LOW
            )
            channel.description = "Ongoing cooking session while the app is in the background"
            channel.setShowBadge(false)
            nm.createNotificationChannel(channel)
        }
    }

    private fun startForegroundNow() {
        val notification = buildNotification(manager.state)
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
            ServiceCompat.startForeground(
                this,
                FOREGROUND_NOTIFICATION_ID,
                notification,
                ServiceInfo.FOREGROUND_SERVICE_TYPE_CONNECTED_DEVICE
            )
        } else {
            ServiceCompat.startForeground(this, FOREGROUND_NOTIFICATION_ID, notification, 0)
        }
        foregroundStarted = true
    }

    private fun updateNotification(runtime: CookingRuntimeState) {
        if (!foregroundStarted) return
        val nm = getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
        nm.notify(FOREGROUND_NOTIFICATION_ID, buildNotification(runtime))
    }

    private fun buildNotification(runtime: CookingRuntimeState): Notification {
        val useSv = runtime.language == "sv"
        val session = pickActiveSession(runtime.sessions)
        val title: String
        val body: String
        if (session != null) {
            val cut = cutLabel(session, useSv)
            title = if (useSv) "Tillagar $cut" else "Cooking $cut"
            body = sessionSummary(session, useSv, runtime)
        } else if (runtime.isConnected) {
            title = if (useSv) "Ansluten till prob" else "Probe connected"
            body = runtime.status
        } else {
            title = if (useSv) "Ansluter till prob" else "Connecting to probe"
            body = runtime.status
        }

        val launchIntent = Intent(this, MainActivity::class.java).apply {
            flags = Intent.FLAG_ACTIVITY_NEW_TASK or
                Intent.FLAG_ACTIVITY_CLEAR_TOP or
                Intent.FLAG_ACTIVITY_SINGLE_TOP
        }
        val contentIntent = PendingIntent.getActivity(
            this,
            0,
            launchIntent,
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        )

        return NotificationCompat.Builder(this, ONGOING_CHANNEL_ID)
            .setSmallIcon(android.R.drawable.ic_dialog_info)
            .setContentTitle(title)
            .setContentText(body)
            .setStyle(NotificationCompat.BigTextStyle().bigText(body))
            .setOngoing(true)
            .setOnlyAlertOnce(true)
            .setPriority(NotificationCompat.PRIORITY_LOW)
            .setCategory(NotificationCompat.CATEGORY_SERVICE)
            .setContentIntent(contentIntent)
            .build()
    }

    private fun pickActiveSession(sessions: Map<Int, CookingSession>): CookingSession? {
        val active = sessions.values.filter {
            it.state != CookingState.IDLE && it.state != CookingState.DONE
        }
        return active.minByOrNull { it.probeIndex }
            ?: sessions.values.firstOrNull { it.cutId.isNotBlank() }
    }

    private fun cutLabel(session: CookingSession, useSv: Boolean): String {
        val name = when {
            useSv && session.cutDisplayNameSv.isNotBlank() -> session.cutDisplayNameSv
            session.cutDisplayName.isNotBlank() -> session.cutDisplayName
            else -> if (useSv) "Prob ${session.probeIndex + 1}" else "Probe ${session.probeIndex + 1}"
        }
        return name
    }

    private fun sessionSummary(
        session: CookingSession,
        useSv: Boolean,
        runtime: CookingRuntimeState
    ): String {
        val parts = mutableListOf<String>()
        val tip = session.tipCelsius?.let { "%.1f°C".format(it) }
        val target = session.targetTempC?.let { "$it°C" }
        when {
            tip != null && target != null -> parts.add("$tip → $target")
            tip != null -> parts.add(tip)
            target != null -> parts.add(if (useSv) "Mål $target" else "Target $target")
        }
        when (session.state) {
            CookingState.COOKING -> parts.add(if (useSv) "Tillagas" else "Cooking")
            CookingState.APPROACHING -> parts.add(if (useSv) "Närmar sig målet" else "Approaching target")
            CookingState.WAITING_FOR_REST_ACK -> parts.add(if (useSv) "Klar för vila" else "Ready to rest")
            CookingState.RESTING -> parts.add(if (useSv) "Vilar" else "Resting")
            CookingState.WAITING_FOR_DONE_ACK -> parts.add(if (useSv) "Klar att servera" else "Ready to serve")
            CookingState.DONE -> parts.add(if (useSv) "Klar" else "Done")
            CookingState.IDLE -> Unit
        }
        session.etaMinutes?.let {
            parts.add(if (useSv) "ETA $it min" else "ETA $it min")
        }
        if (!runtime.isConnected) {
            parts.add(if (useSv) "Återansluter…" else "Reconnecting…")
        }
        return parts.joinToString(" · ").ifBlank { runtime.status }
    }

    private fun stopForegroundAndSelf() {
        foregroundStarted = false
        ServiceCompat.stopForeground(this, ServiceCompat.STOP_FOREGROUND_REMOVE)
        stopSelf()
    }

    override fun onDestroy() {
        manager.removeObserver(managerObserver)
        stopReconnect()
        bleService?.disconnect()
        bleService = null
        foregroundStarted = false
        super.onDestroy()
    }
}
