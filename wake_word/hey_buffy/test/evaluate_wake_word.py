#!/usr/bin/env python3
"""Score an openWakeWord model against recorded WAV files.

Usage:
  python evaluate_wake_word.py --model hey_buffy.tflite \
      --positive-dir recordings/data --negative-dir recordings/data

Files are picked by name: positives start with "pos_", negatives with "neg_" or
"bg_". All files must be 16 kHz mono WAV (or any WAV; this script resamples).

Requires: pip install openwakeword scipy numpy
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

THRESHOLDS = [0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]


def read_wav_16k_mono(path: Path):
    import numpy as np
    from scipy.io import wavfile
    from scipy.signal import resample_poly

    rate, data = wavfile.read(str(path))
    if data.ndim > 1:
        data = data.mean(axis=1)
    if data.dtype.kind == "f":
        data = np.clip(data, -1.0, 1.0)
        data = (data * 32767).astype(np.int16)
    elif data.dtype != np.int16:
        maxv = float(np.max(np.abs(data))) or 1.0
        data = (data.astype(np.float32) / maxv * 32767).astype(np.int16)
    if rate != 16000:
        g = np.gcd(rate, 16000)
        data = resample_poly(data, 16000 // g, rate // g)
        data = np.clip(data, -32768, 32767).astype(np.int16)
    return data


def score_file(model, path: Path) -> float:
    audio = read_wav_16k_mono(path)
    model.reset()
    scores = model.predict_clip(audio)
    if not scores:
        return 0.0
    values = [float(v) for arr in scores.values() for v in arr]
    return max(values) if values else 0.0


def find_files(directory: Path, prefixes: tuple[str, ...]) -> list[Path]:
    if not directory or not directory.exists():
        return []
    return sorted(p for p in directory.glob("*.wav") if p.name.startswith(prefixes))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--model", required=True, type=Path, help=".tflite or .onnx openWakeWord model")
    ap.add_argument("--positive-dir", type=Path, help="folder with pos_*.wav files")
    ap.add_argument("--negative-dir", type=Path, help="folder with neg_*.wav and bg_*.wav files")
    ap.add_argument("--verbose", action="store_true", help="print every file score")
    args = ap.parse_args()

    if not args.model.exists():
        print(f"Model not found: {args.model}", file=sys.stderr)
        return 2
    try:
        from openwakeword.model import Model
    except ImportError:
        print("openwakeword is not installed. Run: pip install openwakeword", file=sys.stderr)
        return 2

    positives = find_files(args.positive_dir, ("pos_",))
    near_miss = find_files(args.negative_dir, ("neg_",))
    ambient = find_files(args.negative_dir, ("bg_",))
    if not positives and not near_miss and not ambient:
        print("No WAV files found. See recordings/README.md for file names.", file=sys.stderr)
        return 2

    model = Model(wakeword_models=[str(args.model)], inference_framework=args.model.suffix.lstrip("."))
    key = next(iter(model.models.keys())) if hasattr(model, "models") else None

    def score(path: Path) -> float:
        audio = read_wav_16k_mono(path)
        model.reset()
        scores = model.predict_clip(audio)
        if key is not None and key in scores:
            return float(max(scores[key])) if len(scores[key]) else 0.0
        values = [float(v) for arr in scores.values() for v in arr]
        return max(values) if values else 0.0

    pos_scores = [(p, score(p)) for p in positives]
    neg_scores = [(p, score(p)) for p in near_miss]
    bg_scores = [(p, score(p)) for p in ambient]

    if args.verbose:
        for label, items in (("POS", pos_scores), ("NEG", neg_scores), ("BG", bg_scores)):
            for path, value in items:
                print(f"{label} {value:.3f} {path.name}")

    print(f"\nPositives: {len(pos_scores)}  near-miss negatives: {len(neg_scores)}  ambient clips: {len(bg_scores)}")
    print(f"{'thr':>5}  {'detected':>16}  {'near-miss FA':>12}  {'ambient FA':>10}")
    for thr in THRESHOLDS:
        det = sum(1 for _, s in pos_scores if s >= thr)
        fa_neg = sum(1 for _, s in neg_scores if s >= thr)
        fa_bg = sum(1 for _, s in bg_scores if s >= thr)
        pct = (100.0 * det / len(pos_scores)) if pos_scores else 0.0
        print(f"{thr:5.2f}  {det:>6}/{len(pos_scores):<3} ({pct:5.1f}%)  {fa_neg:>12}  {fa_bg:>10}")

    if pos_scores:
        misses = [p.name for p, s in pos_scores if s < 0.5]
        if misses:
            print("\nMissed at 0.50:", ", ".join(misses))
    if neg_scores or bg_scores:
        false_pos = [p.name for p, s in neg_scores + bg_scores if s >= 0.5]
        if false_pos:
            print("False accepts at 0.50:", ", ".join(false_pos))
    print("\nTargets: >=95% close positives, >=85% far positives, 0 false accepts.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
