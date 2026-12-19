# Third-party notices

Kitchen Cooking Engine's own code is BSD-3-Clause (see [LICENSE](LICENSE) and
[LICENSING.md](LICENSING.md)). The culinary research in `www/recipes` and
`www/cuisines` is a separate body of work, all rights reserved.

This file records the third-party work that is included in, or that this project's
BLE handling was derived from, with the licence each is offered under. A copy of
this file ships inside the Android APK as `assets/licenses/THIRD_PARTY_NOTICES.txt`.

## Emkraan/homeassistant-meater — MIT

The connection-layer behaviour of the Android BLE client — active-read keepalive,
stall watchdog, late-callback guard, battery isolated from the temperature path,
ambient plausibility guard, and the backoff that does not reset on every
advertisement — follows what this integration established through field testing.
The MEATER Pro / MEATER 2 Plus service UUID, its 12-byte payload layout (six signed
int16 LE sensors, tip T0, ambient T5, 1/32 °C), its 5-byte battery payload and the
unconnectable dock UUID also come from its notes.

No Python source was copied; the Kotlin implementation was written from the
documented behaviour in its README and CHANGELOG.

```
MIT License

Copyright (c) 2026 Emkraan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## yyrliu/meater-pro-display — MIT

The MEATER Pro payload layout used above was independently validated against this
project's active-scan captures.

```
MIT License — Copyright (c) 2026 yyrliu
See https://github.com/yyrliu/meater-pro-display/blob/main/LICENSE for the full text.
```

## Pattern attributions

Two BLE-scanning patterns in `MeaterBleScanner.kt` follow published MIT sample apps,
as noted in the file header: `grgcmz/BLEScanner` and `santansarah/ble-scanner`. No
code was copied from either; the patterns (calling the scan callback directly rather
than marshalling to the main thread, and restarting on `SCAN_FAILED_ALREADY_STARTED`)
are reimplemented.

The Android app and the Home Assistant panel bundle `lit-element-bundle.js`,
built from `lit-element@2.4.0` and its dependencies. Those packages are
BSD-3-Clause and their licence headers are preserved inside the bundle, as
Polymer's licence requires.
