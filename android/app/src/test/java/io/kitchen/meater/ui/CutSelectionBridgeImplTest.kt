package io.kitchen.meater.ui

import android.os.Looper
import org.junit.Assert.assertEquals
import org.junit.Assert.assertSame
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.Shadows.shadowOf
import org.robolectric.annotation.Config
import java.util.concurrent.CopyOnWriteArrayList
import java.util.concurrent.atomic.AtomicReference

/**
 * Regression test for the "Change cut does not change the active cook" bug.
 *
 * The panel runs in a WebView, so @JavascriptInterface methods arrive on the
 * JavaBridge thread. The BLE temperature updates arrive on the main thread and
 * rewrite the same session map. If the start-cook callback runs off the main
 * thread, a BLE update can write the old session back over the new cut.
 */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [33])
class CutSelectionBridgeImplTest {

    @Test
    fun `start_cook callback runs on the main thread with the newly chosen cut`() {
        val mainThread = Looper.getMainLooper().thread
        val callbackThread = AtomicReference<Thread>()
        val received = CopyOnWriteArrayList<String>()

        val bridge = CutSelectionBridgeImpl(
            probeIndex = 0,
            onStartCook = { probeIndex, cutId, doneness, customTempC, method, _ ->
                callbackThread.set(Thread.currentThread())
                received.add("$probeIndex|$cutId|$doneness|$customTempC|$method")
            },
            onCancel = {}
        )

        // Simulate the WebView JavaBridge thread calling onCallService.
        val worker = Thread {
            bridge.onCallService(
                "start_cook",
                """{"cut_id":"pork_chop","doneness":"well_done","cooking_method":"grill","custom_target_temp_c":71}"""
            )
        }
        worker.start()
        worker.join()

        // Nothing may have run on the bridge thread itself.
        assertEquals(emptyList<String>(), received)

        // The queued main-thread callback now applies the new cut.
        shadowOf(Looper.getMainLooper()).idle()

        assertSame(mainThread, callbackThread.get())
        assertEquals(listOf("0|pork_chop|well_done|71|grill"), received)
    }
}
