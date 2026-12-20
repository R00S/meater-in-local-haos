# Route B — microWakeWord on the device (optional, later)

Do not start here. Use Route A first. This is a note for later if Roos wants to try
an on-device microWakeWord model on the same Assist Satellite app.

## What it needs

- A trained microWakeWord model: `hey_buffy.tflite` (streaming, quantised) and its
  manifest `hey_buffy.json` (already in this folder; set `tensor_arena_size` and
  `probability_cutoff` from the training output / tests).
- Training with `kahrendt/microWakeWord`
  (`notebooks/basic_training_notebook.ipynb`) or a wrapper such as
  `HuskerMinion/wakesmith`. The official notebook says the basic model often is
  not usable without experimenting with settings; use a GPU.
- No ESP32 is needed on Buffy. The Assist Satellite app runs LVA on the HAOS host,
  which supports both microWakeWord and openWakeWord models in software.

## LVA (Buffy's real setup: Assist Satellite app on HAOS)

The app reads wake words from `/share/assist_satellite/wakewords`:

```
/share/assist_satellite/wakewords/custom/microwakeword/hey_buffy.tflite
/share/assist_satellite/wakewords/custom/microwakeword/hey_buffy.json
```

Through Samba or the File editor app: `share/assist_satellite/wakewords/custom/microwakeword/`.

1. Copy both files there. The app creates the folder on start.
2. Restart the **Assist Satellite** app (Settings → Apps → Assist Satellite →
   Restart).
3. Pick **"Hey Buffy"** (without ` (OWW)`) in `select.buffy_wake_word`. It is the
   microWakeWord variant, so it does not clash with the `Hey Buffy (OWW)` option
   from Route A.
4. If it does not show, reload the ESPHome integration entry for Buffy.

The manifest must have `"type": "micro"`. If the model fails to load, check the app
log for a tensor arena error and increase `tensor_arena_size` in the JSON in small
steps (for example +10000).

## ESP32 (not Buffy)

If a separate ESPHome satellite is ever used, put the files in the ESPHome config
directory and add to the device YAML:

```yaml
micro_wake_word:
  models:
    - model: /config/esphome/models/hey_buffy.json
      id: hey_buffy_model
      probability_cutoff: 0.85
      sliding_window_size: 5
```

That needs a flash. Test with the same test plan as Route A before replacing
"Hey Mycroft".
