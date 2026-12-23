package io.kitchen.meater.service

import android.app.Notification
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.content.pm.ServiceInfo
import io.kitchen.meater.cooking.CookingSessionManager
import io.kitchen.meater.model.BleDevice
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.Robolectric
import org.robolectric.RobolectricTestRunner
import org.robolectric.RuntimeEnvironment
import org.robolectric.Shadows.shadowOf
import org.robolectric.annotation.Config

/**
 * Service lifecycle test: the foreground service starts an ongoing notification, owns
 * the connection intent, and a manual disconnect clears the session and stops itself.
 */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [33])
class CookingServiceTest {

    private lateinit var context: Context

    @Before
    fun setUp() {
        context = RuntimeEnvironment.getApplication()
        CookingSessionManager.resetForTests()
        context.getSharedPreferences("kce_cooking_runtime", Context.MODE_PRIVATE)
            .edit().clear().commit()
        context.getSharedPreferences("meater_history", Context.MODE_PRIVATE)
            .edit().clear().commit()
    }

    @After
    fun tearDown() {
        CookingSessionManager.resetForTests()
    }

    @Test
    fun `manifest declares connectedDevice foreground service and permissions`() {
        val pm = context.packageManager
        val info = pm.getServiceInfo(ComponentName(context, CookingService::class.java), 0)
        val hasType = (info.foregroundServiceType and
            ServiceInfo.FOREGROUND_SERVICE_TYPE_CONNECTED_DEVICE) != 0
        assertTrue("service must be a connectedDevice foreground service", hasType)

        val requested = pm.getPackageInfo(context.packageName, android.content.pm.PackageManager.GET_PERMISSIONS)
            .requestedPermissions?.toList().orEmpty()
        assertTrue(requested.contains(android.Manifest.permission.FOREGROUND_SERVICE))
        assertTrue(requested.contains(android.Manifest.permission.FOREGROUND_SERVICE_CONNECTED_DEVICE))
        assertTrue(requested.contains(android.Manifest.permission.POST_NOTIFICATIONS))
        assertTrue(requested.contains(android.Manifest.permission.BLUETOOTH_CONNECT))
    }

    @Test
    fun `connect starts foreground service with ongoing notification and disconnect stops it`() {
        val connect = Intent(context, CookingService::class.java).apply {
            action = CookingService.ACTION_CONNECT
            putExtra(CookingService.EXTRA_ADDRESS, "AA:BB:CC:DD:EE:FF")
            putExtra(CookingService.EXTRA_NAME, "MEATER+")
        }
        val controller = Robolectric.buildService(CookingService::class.java, connect)
            .create()
            .startCommand(0, 1)
        val service = controller.get()
        val shadow = shadowOf(service)

        val notification = shadow.lastForegroundNotification
        assertNotNull("foreground notification must be posted", notification)
        assertTrue(
            "foreground notification must be ongoing",
            (notification.flags and Notification.FLAG_ONGOING_EVENT) != 0
        )
        assertEquals(CookingService.FOREGROUND_NOTIFICATION_ID, shadow.lastForegroundNotificationId)

        // The service registered the connection intent in the shared session state.
        val manager = CookingSessionManager.get(context)
        assertEquals("AA:BB:CC:DD:EE:FF", manager.state.connectedDeviceAddress)
        assertEquals(1, manager.state.sessions.size)
        // Robolectric has no real Bluetooth adapter, so the link itself cannot come up
        // here; the service must still own the link intent and keep the session slot.
        assertTrue(manager.state.hasLink())

        // Manual disconnect clears the session (old behaviour) and stops the service.
        val disconnect = Intent(context, CookingService::class.java).apply {
            action = CookingService.ACTION_DISCONNECT
        }
        service.onStartCommand(disconnect, 0, 2)

        assertTrue(manager.state.sessions.isEmpty())
        assertFalse(manager.state.isConnected)
        assertTrue("service must stop itself on manual disconnect", shadow.isStoppedBySelf)

        controller.destroy()
    }
}
