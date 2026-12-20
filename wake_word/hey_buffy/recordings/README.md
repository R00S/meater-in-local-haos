# Recordings for testing "Hey Buffy"

These samples are for **testing** the trained model (and, if needed later, a voice
verifier). They are not needed to train the first openWakeWord model.

## Format

- WAV, 16 kHz, mono, 16-bit PCM. Many phones record m4a; convert with
  `ffmpeg -i in.m4a -ar 16000 -ac 1 -sample_fmt s16 out.wav`.
- Start speaking within 0.5 s of the start of the clip. Keep about 1 s after the phrase.
- Use Buffy's own microphone where possible, or the phone at the same distance.
- One phrase per file. Do not cut or edit files.

## A. Positive clips — 40 files

Say **"Hey Buffy"** (English, normal voice, not shouted). Exact phrase only.

| Group | Count | How |
|---|---|---|
| `pos_near_XX.wav` | 20 | 0.5 m from the microphone, normal speaking voice, 10 in a quiet room and 10 with kitchen noise (fan, water, pans) |
| `pos_mid_XX.wav` | 10 | 2 m from the microphone, 5 quiet and 5 with background noise |
| `pos_far_XX.wav` | 10 | 3 m from the microphone (normal position in the kitchen), 5 quiet and 5 with TV/radio or music at normal volume |

Vary your speed and pitch a little between takes. Do not say the wake word and a
command in the same clip, and do not say other words in the same clip.

## B. Near-miss negatives — 24 files

Say each phrase 2 times, at 0.5 m, normal voice, as if starting a command. Name them
`neg_<phrase>_XX.wav`.

1. "hey buddy" (2)
2. "hey bobby" (2)
3. "hey baby" (2)
4. "hey Barbie" (2)
5. "hey fluffy" (2)
6. "hey muffin" (2)
7. "hey puppy" (2)
8. "hey Daffy" (2)
9. "hey Puffy" (2)
10. "Buffy" (2) — without "hey"
11. "buffet" (2)
12. "hey lucky" (2)

## C. Background (false-accept) clips — 6 files of 60 s

Record 60 seconds each (`bg_01.wav` … `bg_06.wav`) with the satellite's microphone in
its normal place:

1. TV news speech (no wake word)
2. Music
3. Kitchen sounds (fan, tap, cooking) with no talking
4. Two people talking in the room (no wake word)
5. Radio or podcast
6. Silence / empty kitchen (room tone)

Keep the clips raw with whatever normally happens; the point is to see if the model
triggers by mistake.

## File layout

Put all files in one folder, for example `wake_word/hey_buffy/recordings/data/`:

```
recordings/data/
├── pos_near_01.wav ... pos_near_20.wav
├── pos_mid_01.wav  ... pos_mid_10.wav
├── pos_far_01.wav  ... pos_far_10.wav
├── neg_hey_buddy_01.wav ...
└── bg_01.wav ... bg_06.wav
```

## Total

40 positive clips + 24 near-miss clips + 6 × 60 s background = about 20 minutes of
recording work.
