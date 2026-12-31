#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PATH="$ROOT_DIR/.local_tools/node/bin:$PATH"
export XDG_CONFIG_HOME="$ROOT_DIR/.local_tools/config"
mkdir -p "$XDG_CONFIG_HOME"

TOOLS_DIR="$ROOT_DIR/.android_build_tools_linux"
JDK_DIR="$TOOLS_DIR/jdk21"
SDK_DIR="$TOOLS_DIR/sdk"
GRADLE_HOME="$TOOLS_DIR/gradle_home"
BUILDS_DIR="$ROOT_DIR/builds"
ANDROID_DIR="$ROOT_DIR/frontend/android"
VERSION="1.1.0"

SKIP_SYNC=false
BUILD_TYPE="debug"
for arg in "$@"; do
  case "$arg" in
    --skip-sync) SKIP_SYNC=true ;;
    --release) BUILD_TYPE="release" ;;
  esac
done

mkdir -p "$TOOLS_DIR" "$SDK_DIR" "$GRADLE_HOME" "$BUILDS_DIR"

# 1. Portable Linux Eclipse Temurin JDK 21
JAVA_BIN="$(find "$JDK_DIR" -maxdepth 3 -type f -name java 2>/dev/null | head -n 1 || true)"
if [[ -z "$JAVA_BIN" ]]; then
  echo "[1/5] Downloading portable Linux Eclipse Temurin JDK 21..."
  JDK_TAR="$TOOLS_DIR/temurin-jdk21-linux.tar.gz"
  curl -fL -o "$JDK_TAR" "https://api.adoptium.net/v3/binary/latest/21/ga/linux/x64/jdk/hotspot/normal/eclipse?project=jdk"
  mkdir -p "$JDK_DIR"
  tar -xzf "$JDK_TAR" -C "$JDK_DIR"
  rm -f "$JDK_TAR"
  JAVA_BIN="$(find "$JDK_DIR" -maxdepth 3 -type f -name java | head -n 1)"
fi
JAVA_HOME_PATH="$(dirname "$(dirname "$JAVA_BIN")")"
export JAVA_HOME="$JAVA_HOME_PATH"
export PATH="$JAVA_HOME/bin:$PATH"
echo "Using JAVA_HOME=$JAVA_HOME"

# 2. Portable Linux Android SDK Command-Line Tools
SDKMANAGER="$SDK_DIR/cmdline-tools/latest/bin/sdkmanager"
if [[ ! -x "$SDKMANAGER" ]]; then
  echo "[2/5] Downloading Android SDK Command-Line Tools (Linux)..."
  CMD_ZIP="$TOOLS_DIR/cmdline-tools-linux.zip"
  curl -fL -o "$CMD_ZIP" "https://dl.google.com/android/repository/commandlinetools-linux-13114758_latest.zip" \
    || curl -fL -o "$CMD_ZIP" "https://dl.google.com/android/repository/commandlinetools-linux-11076708_latest.zip"
  rm -rf "$TOOLS_DIR/cmdline-tmp"
  unzip -q "$CMD_ZIP" -d "$TOOLS_DIR/cmdline-tmp"
  mkdir -p "$SDK_DIR/cmdline-tools"
  rm -rf "$SDK_DIR/cmdline-tools/latest"
  mv "$TOOLS_DIR/cmdline-tmp/cmdline-tools" "$SDK_DIR/cmdline-tools/latest"
  rm -rf "$TOOLS_DIR/cmdline-tmp" "$CMD_ZIP"
fi

export ANDROID_HOME="$SDK_DIR"
export ANDROID_SDK_ROOT="$SDK_DIR"
export GRADLE_USER_HOME="$GRADLE_HOME"

# 3. Accept licenses & install minimal Android SDK packages
COMPILE_SDK="$(grep -oP 'compileSdkVersion\s*=\s*\K\d+' "$ANDROID_DIR/variables.gradle" || echo 37)"
echo "[3/5] Ensuring Android SDK platform (android-$COMPILE_SDK) & platform-tools..."
YES_INPUT="$(printf 'y\n%.0s' $(seq 1 40))"
printf "%s\n" "$YES_INPUT" | "$SDKMANAGER" --sdk_root="$SDK_DIR" --licenses >/dev/null 2>&1 || true
if ! "$SDKMANAGER" --sdk_root="$SDK_DIR" --list_installed 2>/dev/null | grep -q "platforms;android-${COMPILE_SDK}"; then
  printf "%s\n" "$YES_INPUT" | "$SDKMANAGER" --sdk_root="$SDK_DIR" "platform-tools" "build-tools;36.0.0" "platforms;android-${COMPILE_SDK}.0" \
    || printf "%s\n" "$YES_INPUT" | "$SDKMANAGER" --sdk_root="$SDK_DIR" "platform-tools" "build-tools;36.0.0" "platforms;android-${COMPILE_SDK}"
fi

# Write local.properties for Gradle on Linux
printf "sdk.dir=%s\n" "$SDK_DIR" > "$ANDROID_DIR/local.properties"

# 4. Build offline frontend bundle & sync Capacitor Android plugins + web assets
if [[ "$SKIP_SYNC" != "true" ]]; then
  echo "[4/5] Building offline Web bundle and syncing Capacitor Android..."
  cd "$ROOT_DIR/frontend"
  pnpm run build:offline
  pnpm exec cap sync android
fi

# 5. Compile Android APK with Gradle
echo "[5/5] Compiling Android APK ($BUILD_TYPE) with Gradle..."
cd "$ANDROID_DIR"
chmod +x ./gradlew
if [[ "$BUILD_TYPE" == "release" ]]; then
  ./gradlew assembleRelease --no-daemon
  BUILT_APK="$ANDROID_DIR/app/build/outputs/apk/release/app-release-unsigned.apk"
  [[ -f "$ANDROID_DIR/app/build/outputs/apk/release/app-release.apk" ]] && BUILT_APK="$ANDROID_DIR/app/build/outputs/apk/release/app-release.apk"
  FINAL_APK="$BUILDS_DIR/EnglishMastery-v${VERSION}-offline-release.apk"
else
  ./gradlew assembleDebug --no-daemon
  BUILT_APK="$ANDROID_DIR/app/build/outputs/apk/debug/app-debug.apk"
  FINAL_APK="$BUILDS_DIR/EnglishMastery-v${VERSION}-offline.apk"
fi

if [[ ! -f "$BUILT_APK" ]]; then
  echo "ERROR: Expected APK not found at $BUILT_APK" >&2
  exit 1
fi

cp -f "$BUILT_APK" "$FINAL_APK"
SIZE_MB="$(du -m "$FINAL_APK" | cut -f1)"
echo "SUCCESS! Installable APK ready at: $FINAL_APK (~${SIZE_MB} MB)"
