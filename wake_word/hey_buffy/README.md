# "Hey Buffy" wake word — research, plan and ready-to-run assets

Status: **plan only**. Nothing here is installed on HAOS, and the live wake word is not changed.

## 1. What Buffy is (confirmed by Roos)

Buffy runs **Linux Voice Assistant (LVA)** on the HAOS host (`hallonpajj`) with a USB
microphone. It is the **Assist Satellite** app from OHF-Voice (a Home Assistant OS
app, formerly "add-on"). It talks to Home Assistant through the ESPHome protocol, so
Home Assistant shows it like an ESPHome device. **Wake word detection happens on the
LVA host itself, not in Home Assistant.**

That matches the select options:

- `Hey Mycroft` = microWakeWord model, bundled in LVA.
- `Hey Mycroft (OWW)` = openWakeWord model, run locally by LVA's own openWakeWord
  engine. "OWW" is the label LVA adds for openWakeWord.

The HA **openWakeWord app/add-on plays no part** in this path. It is the streaming
engine used only when the wake word is detected in Home Assistant. Do not copy the
model to `/share/openwakeword` for this route, and do not reload the Wyoming
integration.

### Source of the real paths

- [OHF-Voice/apps `assist_satellite/config.yaml`](https://raw.githubusercontent.com/OHF-Voice/apps/main/assist_satellite/config.yaml)
  maps `share:rw` and stores preferences in `/share/assist_satellite/`.
- [OHF-Voice/apps `assist_satellite/.../run`](https://raw.githubusercontent.com/OHF-Voice/apps/main/assist_satellite/rootfs/etc/s6-overlay/s6-rc.d/assist_satellite/run)
  sets `wake_word_root='/share/assist_satellite/wakewords'` and creates
  `custom/openwakeword` and `custom/microwakeword` there on every start.
- [LVA `wake_word/wake_word.py`](https://raw.githubusercontent.com/OHF-Voice/linux-voice-assistant/main/linux_voice_assistant/wake_word/wake_word.py)
  loads every `*.json` in the wake word folders. For `"type": "openWakeWord"` it loads
  the file named in `"model"` from the same folder.
- [LVA features.md](https://github.com/OHF-Voice/linux-voice-assistant/blob/main/docs/features.md#custom-wake-word)
  says to restart LVA after adding files and that a custom model in
  `wakewords/custom/openwakeword` is shown as `<phrase> (OWW)`.
- [LVA communication.md](https://github.com/OHF-Voice/linux-voice-assistant/blob/main/docs/development/communication.md)
  says Home Assistant reads the wake word list on connect and builds the select from
  the `wake_word` field. So after the Assist Satellite app restarts and reconnects,
  `select.buffy_wake_word` gets the new option.

## 2. Where the two files go (real path on HAOS)

On the HAOS host:

```
/share/assist_satellite/wakewords/custom/openwakeword/hey_buffy.tflite
/share/assist_satellite/wakewords/custom/openwakeword/hey_buffy.json
```

Through Samba or the File editor app (the `share` folder), the same place is:

```
share/assist_satellite/wakewords/custom/openwakeword/
```

What each file is:

- `hey_buffy.tflite` — the trained openWakeWord model from the Colab notebook.
- `hey_buffy.json` — copy of `lva/openwakeword/hey_buffy.json` in this folder:

```json
{
  "type": "openWakeWord",
  "wake_word": "Hey Buffy",
  "model": "hey_buffy.tflite"
}
```

The folder is created by the app on start. If it is not there yet, create
`share/assist_satellite/wakewords/custom/openwakeword/` first (the app creates it on
its next start too).

### Restart and select

1. Copy both files into that folder.
2. In Home Assistant: **Settings → Apps → Assist Satellite → Restart**.
   (Restarting the app restarts LVA; it reconnects to Home Assistant.)
3. Open the Buffy device page. `select.buffy_wake_word` now has **"Hey Buffy (OWW)"**.
   Pick it there, or in the Buffy voice assistant settings if shown there.
4. If "Hey Buffy (OWW)" does not appear in the select, reload the **ESPHome**
   integration entry for Buffy (Settings → Devices & services → ESPHome → Buffy →
   three dots → Reload). Home Assistant reads the list only on connect.
5. The **Wake Word Sensitivity** number entity on the Buffy device page sets the
   model's threshold (the JSON can also set `"openWakeWord": {"probability_cutoff": 0.7}`;
   0.7 is LVA's default if the field is missing).

Do **not** change the "Buffy" pipeline's wake word setting to the new model for this
route. LVA detects the wake word on the device and sends the phrase to Home Assistant.
Home Assistant picks the pipeline by comparing that phrase with the select state, and
the model itself is chosen by `select.buffy_wake_word`. Leave the openWakeWord app and
its `/share/openwakeword` folder alone.

## 3. The two training routes

| | Route A — openWakeWord model | Route B — microWakeWord model |
|---|---|---|
| Engine | openWakeWord, run locally by LVA (or by HA app if detection is in HA) | microWakeWord, run locally by LVA or on an ESP32 |
| Training | Official HA Colab notebook / official `train.py` | `kahrendt/microWakeWord` notebook or a wrapper pipeline |
| Training data | 100% synthetic Piper TTS (LibriTTS-R multi-speaker) + MIT room impulse responses + AudioSet/FMA noise + ~2,000 h pre-computed negatives (ACAV100M) | Same TTS and augmentation idea; pre-computed negatives `kahrendt/microwakeword` on Hugging Face |
| Real voice samples | **Not required** to train. Useful for testing and for an optional second-stage verifier | **Not required** to train. Useful for testing and hard negatives |
| Hardware / time | Free Google Colab T4, ~1 hour for the official notebook; download ~20–30 GB disk; local CPU run is slower | GPU strongly recommended; 10k–20k steps take minutes on a GPU, ~20–60 min on a CPU; ~30–60 GB disk for the full data; author warns it is an early release and "most likely not be usable" without experimenting |
| Output size | One classifier `.tflite`/`.onnx`, about 200 KB–900 KB, on top of openWakeWord's shared feature models | Quantised `.tflite` about 50–300 KB + a v2 `.json` manifest (tensor arena size) |
| Install | Copy `.tflite` + `.json` to `/share/assist_satellite/wakewords/custom/openwakeword`, restart the Assist Satellite app. No firmware change | Copy `.tflite` + `.json` to `/share/assist_satellite/wakewords/custom/microwakeword`, restart the app (or flash an ESP32) |
| Risk | Low. Official HA-documented training | Higher. Needs model tuning |

### Verified facts and sources

- **HA openWakeWord app auto-loads custom models from `/share/openwakeword`.** That
  path belongs to the HA streaming engine (Wyoming), not to LVA. —
  [home-assistant/apps openwakeword DOCS.md](https://github.com/home-assistant/apps/blob/master/openwakeword/DOCS.md).
- **HA official training path is the Colab notebook.** It generates synthetic clips with
  Piper, runs about an hour on a free Colab T4, outputs `.tflite` and `.onnx`; only
  `.tflite` is used. It notes the Colab resources are for small-scale, non-commercial
  personal use. — [HA: Wake words for Assist](https://www.home-assistant.io/voice_control/create_wake_word).
- **openWakeWord needs no real recordings.** "A minimum of several thousand" synthetic
  positives is recommended; pre-trained models used ~30,000 hours of negative data.
  Default config recommends 20,000 positives (often 100,000+ is best). —
  [openWakeWord](https://github.com/dscripka/openWakeWord),
  [custom_model.yml](https://github.com/dscripka/openWakeWord/blob/main/examples/custom_model.yml).
- **Optional custom verifier.** openWakeWord can train a second-stage voice filter for
  specific speakers if false accepts are a problem. This needs recordings of that
  voice. — [custom verifier models](https://github.com/dscripka/openWakeWord/blob/main/docs/custom_verifier_models.md).
- **microWakeWord is an early release.** The notebook says the basic model "will most
  likely not be usable" without experiments; training generates 1,000+ TTS clips and
  pre-computed negative spectrograms; Colab works only with a GPU and "is extremely
  slow". — [kahrendt/microWakeWord](https://github.com/kahrendt/microWakeWord),
  [basic_training_notebook.ipynb](https://github.com/kahrendt/microWakeWord/blob/main/notebooks/basic_training_notebook.ipynb),
  [ESPHome micro_wake_word](https://esphome.io/components/micro_wake_word/).
- **LVA custom wake words.** Copy the `.tflite` and `.json` into
  `wakewords/custom/openwakeword` (or `custom/microwakeword`), restart LVA, then choose
  "Hey Buffy (OWW)" in the wake word select. — [LVA features.md](https://github.com/OHF-Voice/linux-voice-assistant/blob/main/docs/features.md#custom-wake-word).
- **No "Hey Buffy" model exists yet** in the community collection
  ([fwartner/home-assistant-wakewords-collection](https://github.com/fwartner/home-assistant-wakewords-collection/tree/main/en);
  it has `hey_billy`, `hey_buffy` is absent), so one must be trained.
- **Licence.** openWakeWord code is Apache-2.0; its pre-trained models and any model
  trained with the mixed-licence background data are **non-commercial personal use only**
  (CC-BY-NC-SA 4.0 for openWakeWord models). The microWakeWord notebook gives the same
  warning. That is fine for Roos's home use, but the model must not be sold or shipped
  in a paid product. — [openWakeWord licence](https://github.com/dscripka/openWakeWord#license),
  [microWakeWord notebook](https://github.com/kahrendt/microWakeWord/blob/main/notebooks/basic_training_notebook.ipynb).
- **Language.** Both engines currently target English. "Hey Buffy" is English.

## 4. Recommendation: Route A (openWakeWord)

Reasons:

1. It is the official, documented training route with a ready Colab notebook.
2. It fits the existing "Hey Mycroft (OWW)" option on Buffy. Only the two model files
   and an app restart are needed.
3. It needs **no firmware change and no recordings of Roos** to get a first model.
4. It is easy to roll back: the old `hey_mycroft` model stays in place.
5. If quality is poor, the same notebook can be rerun with more samples/negatives, or a
   voice verifier can be added later. Route B stays possible as a second step.

Route B (microWakeWord) is only worth doing later if the openWakeWord model is too
heavy for the HAOS host or misses too often. It needs more tuning.

## 5. What Roos needs to do

Nothing needs to be bought or signed up for. Free Colab is enough (no paid tier
needed); if Colab is busy, run the same notebook on a local Linux GPU/CPU machine.

1. Open `openwakeword/hey_buffy_training.ipynb` in Google Colab (GPU runtime: T4).
   Run all cells. It downloads the data, trains "hey buffy" and downloads
   `hey_buffy.tflite` and `hey_buffy.onnx`. Expect about 1 hour plus download time.
2. Listen to the preview clip in the notebook. If "Hey Buffy" is not pronounced the
   way Roos says it, change `TARGET_PHRASE` and rerun.
3. Record the test set in `recordings/README.md` (64 short clips + 6 minutes of
   background audio, about 20 minutes of work). This is for testing, not training.
4. Run `test/evaluate_wake_word.py` on a computer and check the scores.
5. If the scores pass: copy `hey_buffy.tflite` and `lva/openwakeword/hey_buffy.json`
   (renamed `hey_buffy.json`) into
   `/share/assist_satellite/wakewords/custom/openwakeword/` on HAOS.
6. Restart the **Assist Satellite** app. Pick "Hey Buffy (OWW)" in
   `select.buffy_wake_word`.
7. Do the live test in section 6. If it fails, select **"Hey Mycroft (OWW)"** again
   to roll back.

## 6. Test plan (before hey_mycroft is replaced)

Baseline first: run the same tests with `Hey Mycroft (OWW)` so we can compare.

### Offline (script)

`test/evaluate_wake_word.py` loads the `.tflite` with openWakeWord and scores every
WAV at several thresholds. It prints per-threshold recall on positives and false
accepts on negatives.

Pass gates at the chosen threshold:

- Close positives (0.5 m): **≥ 95 %** detected (at most 2 misses of 20).
- Far positives (2–3 m): **≥ 85 %** detected (at most 3 misses of 20).
- Near-miss negatives ("hey buddy", etc.): **0** false accepts.
- Background/ambient: **0** false accepts in 6 minutes (about < 0.5 per hour, matching
  openWakeWord's own target of < 0.5 false accepts/hour and < 5 % false rejects).
- If a threshold cannot pass both gates, retrain with more negatives
  (`custom_negative_phrases`, `n_samples`, more steps) instead of lowering the
  threshold too far.

### Live (on Buffy)

1. Say "Hey Buffy, what time is it?" 20 times at 0.5 m and 10 times at 3 m, with the
   kitchen fan/water running for half of them. Count misses and false triggers.
2. False-accept run: leave Buffy listening for 30 minutes during normal kitchen use
   and TV/radio speech. Count false triggers. Target: 0–1.
3. Compare with "Hey Mycroft (OWW)" on the same day (10 trials each).
4. If both pass: keep "Hey Buffy (OWW)" selected. If it fails: select
   "Hey Mycroft (OWW)" again and note which clips failed.

## 7. Files in this folder

```
wake_word/hey_buffy/
├── README.md                              this plan and research
├── openwakeword/
│   ├── hey_buffy.yaml                     training config for openWakeWord train.py
│   └── hey_buffy_training.ipynb           ready-to-run Colab notebook (Route A)
├── lva/openwakeword/hey_buffy.json        LVA manifest for /share/assist_satellite/wakewords/custom/openwakeword
├── esphome/
│   ├── hey_buffy.json                     microWakeWord v2 manifest (Route B)
│   └── README.md                          Route B notes (optional, not now)
├── recordings/README.md                   exact recording list, wording and count
└── test/evaluate_wake_word.py             offline score script
```

None of these files touch HAOS. Copying the model to
`/share/assist_satellite/wakewords/custom/openwakeword/` and restarting the Assist
Satellite app is a later step for Roos after the tests pass.
