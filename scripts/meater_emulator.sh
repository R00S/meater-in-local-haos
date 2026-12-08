#!/usr/bin/env bash
# Run the MEATER app in an Android emulator, for trying the probe simulator against it.
#
# Everything lives outside the repository, in ${MEATER_EMU_ROOT:-$HOME/.local/share/meater-emulator}.
# The first `setup` downloads about 2 GB (SDK tools, emulator, an Android 33 system image).
#
#   scripts/meater_emulator.sh setup
#   scripts/meater_emulator.sh start            # window; add --headless on a machine without a display
#   scripts/meater_emulator.sh install ~/path/to/meater.apk
#   scripts/meater_emulator.sh launch
#   scripts/meater_emulator.sh ports            # is anything listening on 7878 / 7887?
#   scripts/meater_emulator.sh send             # push a 14-byte probe packet to 127.0.0.1:7887
#   scripts/meater_emulator.sh ui               # print the on-screen text and coordinates
#   scripts/meater_emulator.sh tap 540 1994     # tap a point on the screen
#   scripts/meater_emulator.sh probe            # advertise as a virtual MEATER probe (needs Bumble)
#
# What to expect: on a fresh install nothing listens on 7878 or 7887, because MeaterLinkService only
# starts once QSG_PERMISSION_PASSED is set (see docs/MEATER_BLOCK_WIFI_RESEARCH.md). `ports` tells you
# whether you have got that far.

set -euo pipefail

ROOT="${MEATER_EMU_ROOT:-$HOME/.local/share/meater-emulator}"
SDK="$ROOT/sdk"
AVD="${MEATER_EMU_AVD:-kce}"
PKG="com.apptionlabs.meater_app"
IMG="system-images;android-33;default;x86_64"
CMDLINE_URL="https://dl.google.com/android/repository/commandlinetools-linux-11076708_latest.zip"

say() { printf '%s\n' "$*" >&2; }
die() { say "fel: $*"; exit 1; }

android_env() {
  export ANDROID_SDK_ROOT="$SDK" ANDROID_HOME="$SDK"
  export PATH="$SDK/platform-tools:$SDK/emulator:$PATH"
  if [ -x "$ROOT/jdk/bin/java" ]; then
    export JAVA_HOME="$ROOT/jdk"
    export PATH="$JAVA_HOME/bin:$PATH"
  fi
}

cmd_setup() {
  command -v curl >/dev/null || die "curl saknas"
  command -v unzip >/dev/null || die "unzip saknas"
  mkdir -p "$ROOT" "$SDK"

  if [ ! -x "$SDK/cmdline-tools/bin/sdkmanager" ]; then
    say "hämtar Android command line tools"
    curl -fsSL -o "$ROOT/cmdline.zip" "$CMDLINE_URL"
    unzip -q -o "$ROOT/cmdline.zip" -d "$SDK"
    rm -f "$ROOT/cmdline.zip"
  fi

  if ! command -v java >/dev/null 2>&1 && [ ! -x "$ROOT/jdk/bin/java" ]; then
    say "hämtar JDK 17 (behövs av sdkmanager)"
    curl -fsSL -o "$ROOT/jdk.tar.gz" \
      "https://api.adoptium.net/v3/binary/latest/17/ga/linux/x64/jdk/hotspot/normal/eclipse"
    mkdir -p "$ROOT/jdk"
    tar xzf "$ROOT/jdk.tar.gz" -C "$ROOT/jdk" --strip-components=1
    rm -f "$ROOT/jdk.tar.gz"
  fi
  android_env

  say "accepterar licenser"
  yes | "$SDK/cmdline-tools/bin/sdkmanager" --sdk_root="$SDK" --licenses >/dev/null 2>&1 || true

  say "hämtar platform-tools, emulator och Android 33 (~2 GB)"
  "$SDK/cmdline-tools/bin/sdkmanager" --sdk_root="$SDK" "platform-tools" "emulator" "$IMG"

  say "skapar AVD $AVD"
  echo no | "$SDK/cmdline-tools/bin/avdmanager" --sdk_root="$SDK" create avd \
    -n "$AVD" -k "$IMG" -d pixel_5 --force >/dev/null
  cfg="$HOME/.android/avd/$AVD.avd/config.ini"
  sed -i 's/^hw.ramSize=.*/hw.ramSize=2048/' "$cfg"
  sed -i 's#^image.sysdir.1=.*#image.sysdir.1=system-images/android-33/default/x86_64/#' "$cfg"
  say "klart: kör 'scripts/meater_emulator.sh start'"
}

cmd_start() {
  android_env
  [ -x "$SDK/emulator/emulator" ] || die "kör setup först"
  local extra=()
  for arg in "$@"; do
    case "$arg" in
      --headless) extra=(-no-window -no-audio -gpu swiftshader_indirect) ;;
      *) extra+=("$arg") ;;
    esac
  done
  say "startar emulatorn (stäng med Ctrl+C eller stäng fönstret)"
  "$SDK/emulator/emulator" -avd "$AVD" -no-snapshot -memory 2048 -cores 2 "${extra[@]}" &
  local pid=$!
  say "väntar på boot"
  adb wait-for-device
  for _ in $(seq 1 60); do
    [ "$(adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = "1" ] && break
    sleep 3
  done
  [ "$(adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = "1" ] \
    || die "emulatorn bootade inte"
  adb shell svc power stayon true >/dev/null 2>&1 || true
  say "igång. PID $pid. Avsluta med: kill $pid"
}

cmd_install() {
  android_env
  [ -n "${1:-}" ] || die "ange sökväg till en MEATER-apk"
  adb install -r -g "$1"
}

cmd_launch() {
  android_env
  adb shell monkey -p "$PKG" -c android.intent.category.LAUNCHER 1 >/dev/null
  say "startade $PKG"
}

cmd_ports() {
  android_env
  local out
  out="$(adb shell cat /proc/net/udp 2>/dev/null | awk 'NR>1 && $2 ~ /:(1EC6|1ECF)$/ {print}')"
  if [ -z "$out" ]; then
    say "inget lyssnar på 7878 eller 7887"
    return 1
  fi
  printf '%s\n' "$out"
}

cmd_send() {
  android_env
  local hex="${1:-08caa8011001180020cd0128fa01}"   # id 21578, serial 1, probe type 0, 205, 250
  command -v gcc >/dev/null || die "gcc saknas (behövs för den statiska sändaren)"
  local src="$ROOT/udpsend.c" bin="$ROOT/udpsend"
  cat > "$src" <<'C'
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <arpa/inet.h>
#include <sys/socket.h>
int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: udpsend <ip> <port> <hex>\n"); return 2; }
    unsigned char buf[512]; int n = 0; const char *h = argv[3];
    while (h[0] && h[1] && n < (int)sizeof buf) { unsigned v; sscanf(h, "%2x", &v); buf[n++] = v; h += 2; }
    int s = socket(AF_INET, SOCK_DGRAM, 0);
    struct sockaddr_in a; memset(&a, 0, sizeof a);
    a.sin_family = AF_INET; a.sin_port = htons(atoi(argv[2])); inet_pton(AF_INET, argv[1], &a.sin_addr);
    int rc = sendto(s, buf, n, 0, (struct sockaddr *)&a, sizeof a);
    printf("sent %d bytes rc=%d\n", n, rc); return rc < 0 ? 1 : 0;
}
C
  [ -x "$bin" ] || gcc -static -O2 -o "$bin" "$src"
  adb push "$bin" /data/local/tmp/udpsend >/dev/null
  adb shell chmod 755 /data/local/tmp/udpsend
  say "skickar till 127.0.0.1:7887 i gästen"
  adb shell "timeout 5 /data/local/tmp/udpsend 127.0.0.1 7887 $hex"
}

cmd_ui() {
  android_env
  adb shell uiautomator dump /sdcard/ui.xml >/dev/null 2>&1 || die "kunde inte dumpa gränssnittet"
  adb shell cat /sdcard/ui.xml | tr '<' '\n' \
    | grep -o 'text="[^"]\+"[^/]*bounds="[^"]*"' \
    | sed 's/text="\([^"]*\)".*bounds="\([^"]*\)"/\2  \1/' | head -40
}

cmd_probe() {
  local python="${MEATER_EMU_PYTHON:-python3}"
  "$python" -c "import bumble" 2>/dev/null || die "Bumble saknas: pip install 'bumble[android]' (sätt MEATER_EMU_PYTHON)"
  exec "$python" "$(dirname "$0")/meater_ble_peripheral.py" "$@"
}

cmd_tap() {
  android_env
  [ -n "${1:-}" ] && [ -n "${2:-}" ] || die "ange x och y, till exempel: tap 540 1994"
  adb shell input tap "$1" "$2"
}

case "${1:-}" in
  setup) shift; cmd_setup "$@" ;;
  start) shift; cmd_start "$@" ;;
  install) shift; cmd_install "$@" ;;
  launch) shift; cmd_launch "$@" ;;
  ports) shift; cmd_ports "$@" ;;
  send) shift; cmd_send "$@" ;;
  ui) shift; cmd_ui "$@" ;;
  tap) shift; cmd_tap "$@" ;;
  probe) shift; cmd_probe "$@" ;;
  *)
    sed -n '2,25p' "$0" | sed 's/^# \{0,1\}//'
    exit 2
    ;;
esac
