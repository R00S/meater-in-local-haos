package io.kitchen.meater

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.OnBackPressedCallback
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.viewModels
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.ime
import androidx.compose.foundation.layout.navigationBars
import androidx.compose.foundation.layout.statusBars
import androidx.compose.foundation.layout.union
import androidx.compose.foundation.layout.windowInsetsPadding
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.darkColorScheme
import androidx.compose.ui.Modifier
import io.kitchen.meater.data.CookingDataRepository
import io.kitchen.meater.ui.AppScreen
import io.kitchen.meater.ui.CookHistoryScreen
import io.kitchen.meater.ui.MainScreen
import io.kitchen.meater.ui.MainViewModel
import io.kitchen.meater.ui.PermissionScreen
import io.kitchen.meater.ui.RecipeScreen
import io.kitchen.meater.ui.WebViewCutSelectionScreen

class MainActivity : ComponentActivity() {
    private val viewModel: MainViewModel by viewModels()

    override fun onCreate(savedInstanceState: Bundle?) {
        // Draw edge-to-edge, then pad the whole app surface below the status bar and above
        // the navigation bar and keyboard (gesture or 3-button). The insets API supplies
        // the real sizes, including in landscape, instead of any hardcoded height.
        enableEdgeToEdge()
        super.onCreate(savedInstanceState)
        viewModel.init(this)

        onBackPressedDispatcher.addCallback(this, object : OnBackPressedCallback(true) {
            override fun handleOnBackPressed() {
                val screen = viewModel.uiState.screen
                if (screen == AppScreen.CUT_SELECTION ||
                    screen == AppScreen.HISTORY ||
                    screen == AppScreen.RECIPE) {
                    viewModel.backToDashboard()
                } else {
                    isEnabled = false
                    onBackPressedDispatcher.onBackPressed()
                }
            }
        })

        setContent {
            MaterialTheme(colorScheme = darkColorScheme()) {
                val state = viewModel.uiState
                val safeInsets = WindowInsets.statusBars
                    .union(WindowInsets.navigationBars)
                    .union(WindowInsets.ime)

                Box(
                    modifier = Modifier
                        .fillMaxSize()
                        .background(MaterialTheme.colorScheme.background)
                        .windowInsetsPadding(safeInsets)
                ) {
                    when (state.screen) {

                        AppScreen.PERMISSIONS -> PermissionScreen(
                            onPermissionsGranted = { viewModel.onPermissionsGranted() }
                        )

                        AppScreen.SCAN, AppScreen.DASHBOARD -> MainScreen(
                            state = state,
                            discoveredDevices = viewModel.scannedDevices,
                            onScanToggle = {
                                if (state.isScanning) viewModel.stopScan()
                                else viewModel.startScan(this@MainActivity)
                            },
                            onSelectDevice = { viewModel.selectDevice(it) },
                            onConnectToggle = { viewModel.connectOrDisconnect(this@MainActivity) },
                            onManualMacChange = { viewModel.setManualMacAddress(it) },
                            onConnectManualMac = { viewModel.connectManualMac(this@MainActivity) },
                            onConnectKnownProbe = { probe -> viewModel.connectKnownProbe(this@MainActivity, probe) },
                            onForgetProbe = { address -> viewModel.forgetProbe(address) },
                            onSelectCut = { probeIndex -> viewModel.openCutSelection(probeIndex) },
                            onDismissCookingAlert = { viewModel.dismissCookingAlert() },
                            onAcknowledgeRest = { probeIndex -> viewModel.acknowledgeRest(probeIndex) },
                            onAcknowledgeDone = { probeIndex -> viewModel.acknowledgeDone(probeIndex) },
                            onAddProbeSlot = { viewModel.addProbeSlot() },
                            onOpenWebView = { viewModel.openWebViewPanel() },
                            onLanguageToggle = {
                                val next = if (state.language == "sv") "en" else "sv"
                                viewModel.setLanguage(this@MainActivity, next)
                            }
                        )

                        AppScreen.CUT_SELECTION -> {
                            // The cook path is rendered by the KCE LitElement panel in a WebView.
                            // Per ToR §4.2 no native Compose reimplementation is permitted.
                            val cookingRepo = CookingDataRepository(this@MainActivity)
                            WebViewCutSelectionScreen(
                                probeIndex = state.cutSelectionProbeIndex,
                                language   = state.language,
                                // Restore the setup draft (including an adjusted target temp)
                                // after rotation or after leaving and reopening this screen.
                                initialDraftJson = viewModel.cutDraftFor(state.cutSelectionProbeIndex),
                                onDraftChanged = { draftJson ->
                                    viewModel.saveCutDraft(state.cutSelectionProbeIndex, draftJson)
                                },
                                onStartCook = { probeIndex, cutId, doneness, customTempC, cookingMethod, _ ->
                                    // Enrich bare cut_id / doneness from the JS bridge with display
                                    // names and rest time from CookingDataRepository.
                                    val cut = cookingRepo.findCutById(cutId)
                                    val category = cookingRepo.findCategoryIdByCutId(cutId)
                                    // The cut's own band, never a global per-doneness table:
                                    // pork "medium" (63 °C) and beef "medium" (60 °C) differ.
                                    val targetTempC = customTempC
                                        ?: cut?.methodOverrides?.get(cookingMethod)?.get(doneness)?.tempC
                                        ?: cut?.donenessTargets?.get(doneness)?.tempC
                                        ?: cut?.usdaSafeC
                                        ?: 70
                                    viewModel.startCooking(
                                        probeIndex       = probeIndex,
                                        proteinCategory  = category,
                                        cutId            = cutId,
                                        cutDisplayName   = cut?.name ?: cutId,
                                        cutDisplayNameSv = cut?.nameSv ?: "",
                                        doneness         = doneness,
                                        targetTempC      = targetTempC,
                                        restMinutes      = cut?.restTimeMin ?: 5,
                                        cookingMethod    = cookingMethod
                                    )
                                },
                                onCancel = { viewModel.backToDashboard() }
                            )
                        }

                        AppScreen.HISTORY -> CookHistoryScreen(
                            useSv = state.language == "sv",
                            onBack = { viewModel.backToDashboard() }
                        )

                        AppScreen.RECIPE -> RecipeScreen(
                            slug = state.recipeCutSlug,
                            cutName = state.recipeCutName,
                            cutNameSv = state.recipeCutNameSv,
                            method = state.recipeMethod,
                            useSv = state.language == "sv",
                            onBack = { viewModel.backToDashboard() }
                        )
                    }
                }
            } // MaterialTheme
        }
    }
}
