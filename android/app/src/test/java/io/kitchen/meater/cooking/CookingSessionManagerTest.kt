package io.kitchen.meater.cooking

import android.content.Context
import io.kitchen.meater.model.BleDevice
import io.kitchen.meater.ui.AppScreen
import io.kitchen.meater.ui.MainViewModel
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.RuntimeEnvironment
import org.robolectric.annotation.Config

/**
 * Regression test for the "loses the probe link and cannot continue the cook when
 * another app is used" bug.
 *
 * Before the fix the session lived in the activity's ViewModel and was wiped when the
 * reconnect replaced the session map; the connect loop gave up after 6 attempts and the
 * user was sent back to SCAN. Now the foreground service owns the session, which is
 * persisted and restored, kept across reconnects, and shown again when the activity
 * returns.
 */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [33])
class CookingSessionManagerTest {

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

    private val device = BleDevice(name = "MEATER+", address = "AA:BB:CC:DD:EE:FF")

    private fun startActiveCook(manager: CookingSessionManager) {
        manager.onConnectionIntent(device)
        manager.startCooking(
            probeIndex = 0,
            proteinCategory = "beef",
            cutId = "ribeye_steak",
            cutDisplayName = "Ribeye Steak",
            cutDisplayNameSv = "Entrecôte",
            doneness = "medium_rare",
            targetTempC = 54,
            restMinutes = 5,
            cookingMethod = "pan_sear"
        )
        manager.handleTemperatureUpdate(0, 21.5f, 150f)
    }

    @Test
    fun `session survives manager stop and returning to the screen shows the running cook`() {
        val manager = CookingSessionManager.get(context)
        startActiveCook(manager)
        assertEquals("ribeye_steak", manager.state.sessions[0]?.cutId)

        // Simulate the process/service stopping and a fresh manager starting up.
        CookingSessionManager.resetForTests()
        val restored = CookingSessionManager.get(context)

        val session = restored.state.sessions[0]
        assertNotNull("persisted session must be restored", session)
        assertEquals("ribeye_steak", session!!.cutId)
        assertEquals(54, session.targetTempC)
        assertEquals("medium_rare", session.doneness)
        assertEquals(CookingState.COOKING, session.state)
        assertEquals(21.5f, session.tipCelsius!!, 0.01f)
        assertEquals(150f, session.ambientCelsius!!, 0.01f)
        assertEquals("AA:BB:CC:DD:EE:FF", restored.state.connectedDeviceAddress)

        // The activity comes back: its ViewModel must show the running cook, not SCAN.
        val viewModel = MainViewModel()
        viewModel.init(context)
        assertEquals(AppScreen.DASHBOARD, viewModel.uiState.screen)
        assertEquals("ribeye_steak", viewModel.uiState.sessions[0]?.cutId)
        assertEquals(54, viewModel.uiState.sessions[0]?.targetTempC)
        assertEquals(CookingState.COOKING, viewModel.uiState.sessions[0]?.state)
    }

    @Test
    fun `reconnect keeps waiting with the session intact and does not wipe it`() {
        val manager = CookingSessionManager.get(context)
        startActiveCook(manager)

        // A long spell in another app: far more disconnect/retry rounds than the old
        // 6-attempt limit. The session must stay and the status must keep retrying.
        for (attempt in 1..12) {
            val delayMs = minOf(30_000L, 5_000L * attempt)
            manager.onLinkLost(delayMs, attempt)
            assertFalse("link is down while retrying", manager.state.isConnected)
            assertTrue("cook must still be remembered", manager.state.hasRememberedCook())
            assertEquals("ribeye_steak", manager.state.sessions[0]?.cutId)
            assertEquals(54, manager.state.sessions[0]?.targetTempC)
            assertTrue(manager.state.status.contains("retrying"))
        }

        // A reconnect intent (user or service re-saving the probe) must not replace the
        // running cook with a blank IDLE session.
        manager.onConnectionIntent(device)
        assertEquals("ribeye_steak", manager.state.sessions[0]?.cutId)
        assertEquals(CookingState.COOKING, manager.state.sessions[0]?.state)

        // Link is back: the cook continues with the same session.
        manager.setConnected()
        assertTrue(manager.state.isConnected)
        assertEquals("ribeye_steak", manager.state.sessions[0]?.cutId)
        assertEquals(21.5f, manager.state.sessions[0]?.tipCelsius!!, 0.01f)
    }

    @Test
    fun `manual disconnect still clears the session and the link`() {
        val manager = CookingSessionManager.get(context)
        startActiveCook(manager)

        manager.clearForManualDisconnect()

        assertTrue(manager.state.sessions.isEmpty())
        assertFalse(manager.state.isConnected)
        assertFalse(manager.state.hasLink())
        // A fresh manager after manual disconnect must not resurrect the cook.
        CookingSessionManager.resetForTests()
        val after = CookingSessionManager.get(context)
        assertTrue(after.state.sessions.isEmpty())
    }
}
