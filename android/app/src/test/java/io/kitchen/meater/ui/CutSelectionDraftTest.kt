package io.kitchen.meater.ui

import android.content.Context
import android.os.Looper
import io.kitchen.meater.cooking.CookingSessionManager
import io.kitchen.meater.cooking.CookingState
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
import org.robolectric.Shadows.shadowOf
import org.robolectric.annotation.Config

/**
 * Regression test for the "Done adjusting reverts the adjusted temperature" bug.
 *
 * The panel must keep the adjusted temperature after the user confirms the adjustment,
 * the ViewModel must keep the setup draft across rotation and leaving/reopening the cut
 * screen (the WebView is rebuilt from that draft), and start_cook must carry the
 * adjusted temperature into the cooking session.
 */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [33])
class CutSelectionDraftTest {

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
    fun `adjusted temp survives confirm, rotation and leaving the cut screen and starts the cook`() {
        val viewModel = MainViewModel()
        viewModel.init(context)
        viewModel.onPermissionsGranted()
        viewModel.startScan(context)
        viewModel.stopScan()
        viewModel.openCutSelection(0)

        val started = mutableListOf<Int?>()
        val bridge = CutSelectionBridgeImpl(
            probeIndex = 0,
            onStartCook = { _, _, _, customTempC, _, _ -> started.add(customTempC) },
            onCancel = {},
            onDraftChanged = { draftJson -> viewModel.saveCutDraft(0, draftJson) }
        )

        // Panel after adjusting and confirming with "Done adjusting": the panel reports its
        // draft and keeps custom_target_temp_c = 62.
        val draftWithAdjustedTemp = """
            {"category":"beef","meat":1,"cut_type":2,"cut_id":5,
             "doneness":"medium_rare","cooking_method":"pan_sear",
             "custom_target_temp_c":62}
        """.trimIndent().replace("\n", "")
        bridge.saveCutDraft(draftWithAdjustedTemp)
        shadowOf(Looper.getMainLooper()).idle()

        val savedDraft = viewModel.cutDraftFor(0)
        assertNotNull("draft must be kept after confirming the adjustment", savedDraft)
        assertTrue("draft must contain the adjusted temperature", savedDraft!!.contains("\"custom_target_temp_c\":62"))

        // Rotation / WebView recreation: the rebuilt page receives the draft and restores
        // the adjusted temperature and open adjustment section.
        val recreatedHtml = buildCookPathHtml("en", 0, viewModel.cutDraftFor(0))
        assertTrue(recreatedHtml.contains("\"custom_target_temp_c\":62"))
        assertTrue(recreatedHtml.contains("panel._customTargetTempC = _androidDraft.custom_target_temp_c"))
        assertTrue(recreatedHtml.contains("panel._showTempAdjust = true"))
        assertTrue(recreatedHtml.contains("panel._selectedCut = _androidDraft.cut_id"))

        // Leaving the cut screen and opening it again keeps the draft.
        viewModel.backToDashboard()
        assertEquals(AppScreen.DASHBOARD, viewModel.uiState.screen)
        assertNotNull("draft must survive leaving the cut screen", viewModel.cutDraftFor(0))
        viewModel.openCutSelection(0)
        assertNotNull("draft must still be there when the cut screen returns", viewModel.cutDraftFor(0))

        // Start cook with the adjusted temperature (as the panel sends it after confirm).
        bridge.onCallService(
            "start_cook",
            """{"cut_id":"ribeye_steak","doneness":"medium_rare","cooking_method":"pan_sear","custom_target_temp_c":62}"""
        )
        shadowOf(Looper.getMainLooper()).idle()
        assertEquals(listOf(62), started)

        // MainActivity passes captured customTempC as targetTempC to startCooking.
        viewModel.startCooking(
            probeIndex = 0,
            proteinCategory = "beef",
            cutId = "ribeye_steak",
            cutDisplayName = "Ribeye Steak",
            cutDisplayNameSv = "Entrecôte",
            doneness = "medium_rare",
            targetTempC = started.single()!!,
            restMinutes = 5,
            cookingMethod = "pan_sear"
        )
        val session = CookingSessionManager.get(context).state.sessions[0]
        assertNotNull(session)
        assertEquals(62, session!!.targetTempC)
        assertEquals(CookingState.COOKING, session.state)
        // The cook now owns the temperature, so the setup draft is cleared.
        assertFalse(viewModel.cutDraftFor(0) != null)
    }
}
