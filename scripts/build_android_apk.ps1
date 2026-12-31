param(
    [switch]$SkipSync
)

$ErrorActionPreference = "Stop"
$ProgressPreference = "SilentlyContinue"

$RootDir = Split-Path -Parent $PSScriptRoot
$ToolsDir = Join-Path $RootDir ".android_build_tools"
$JdkDir = Join-Path $ToolsDir "jdk21"
$SdkDir = Join-Path $ToolsDir "sdk"
$GradleHome = Join-Path $ToolsDir "gradle_home"
$BuildsDir = Join-Path $RootDir "builds"
$AndroidDir = Join-Path $RootDir "frontend\android"

New-Item -ItemType Directory -Force -Path $ToolsDir, $SdkDir, $GradleHome, $BuildsDir | Out-Null

# 1. Portable Eclipse Temurin JDK 21
$JavaExe = Get-ChildItem -Path $JdkDir -Recurse -Filter "java.exe" -ErrorAction SilentlyContinue | Select-Object -First 1
if (-not $JavaExe) {
    $JdkZip = Join-Path $ToolsDir "temurin-jdk21.zip"
    if (-not (Test-Path $JdkZip) -or (Get-Item $JdkZip).Length -lt 10MB) {
        Write-Host "[1/5] Downloading portable Eclipse Temurin JDK 21..."
        & curl.exe -L --fail -o $JdkZip "https://api.adoptium.net/v3/binary/latest/21/ga/windows/x64/jdk/hotspot/normal/eclipse?project=jdk"
        if ($LASTEXITCODE -ne 0) { throw "JDK 21 download failed." }
    }
    Write-Host "[1/5] Extracting JDK 21..."
    New-Item -ItemType Directory -Force -Path $JdkDir | Out-Null
    Expand-Archive -Path $JdkZip -DestinationPath $JdkDir -Force
    $JavaExe = Get-ChildItem -Path $JdkDir -Recurse -Filter "java.exe" | Select-Object -First 1
}
$JavaHomePath = Split-Path -Parent (Split-Path -Parent $JavaExe.FullName)
$env:JAVA_HOME = $JavaHomePath
$env:PATH = "$JavaHomePath\bin;$env:PATH"
Write-Host "Using JAVA_HOME=$JavaHomePath"

# 2. Portable Android Command-Line Tools
$SdkManager = Join-Path $SdkDir "cmdline-tools\latest\bin\sdkmanager.bat"
if (-not (Test-Path $SdkManager)) {
    $CmdZip = Join-Path $ToolsDir "cmdline-tools.zip"
    if (-not (Test-Path $CmdZip) -or (Get-Item $CmdZip).Length -lt 10MB) {
        Write-Host "[2/5] Downloading Android SDK Command-Line Tools..."
        & curl.exe -L --fail -o $CmdZip "https://dl.google.com/android/repository/commandlinetools-win-17093898_latest.zip"
        if ($LASTEXITCODE -ne 0) { throw "Android command-line tools download failed." }
    }
    Write-Host "[2/5] Extracting Android Command-Line Tools..."
    $TmpExtract = Join-Path $ToolsDir "cmdline-tmp"
    if (Test-Path $TmpExtract) { Remove-Item -Recurse -Force $TmpExtract }
    Expand-Archive -Path $CmdZip -DestinationPath $TmpExtract -Force
    $CmdLatest = Join-Path $SdkDir "cmdline-tools\latest"
    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $CmdLatest) | Out-Null
    if (Test-Path $CmdLatest) { Remove-Item -Recurse -Force $CmdLatest }
    Move-Item -Path (Join-Path $TmpExtract "cmdline-tools") -Destination $CmdLatest
    Remove-Item -Recurse -Force $TmpExtract
}

$env:ANDROID_HOME = $SdkDir
$env:ANDROID_SDK_ROOT = $SdkDir
$env:GRADLE_USER_HOME = $GradleHome

# 3. Accept licenses & install minimal Android SDK packages
Write-Host "[3/5] Installing required Android SDK platform & build tools..."
$YesLines = @(1..30 | ForEach-Object { "y" })
$YesLines | & $SdkManager --sdk_root="$SdkDir" --licenses | Out-Null

# Read compileSdkVersion from variables.gradle (default 37)
$CompileSdk = "37"
$VarsFile = Join-Path $AndroidDir "variables.gradle"
if (Test-Path $VarsFile) {
    $m = Select-String -Path $VarsFile -Pattern 'compileSdkVersion\s*=\s*(\d+)'
    if ($m) { $CompileSdk = $m.Matches[0].Groups[1].Value }
}

$YesLines | & $SdkManager --sdk_root="$SdkDir" "platform-tools" "platforms;android-$CompileSdk"
if ($LASTEXITCODE -ne 0) {
    Write-Host "Falling back to checking available latest Android platform..."
    throw "sdkmanager failed to install platforms;android-$CompileSdk"
}

# Write local.properties so Gradle finds the portable SDK automatically
$EscapedSdk = $SdkDir.Replace("\", "\\")
Set-Content -Path (Join-Path $AndroidDir "local.properties") -Value "sdk.dir=$EscapedSdk" -Encoding ASCII

# 4. Sync Capacitor web assets (offline bundle)
if (-not $SkipSync) {
    Write-Host "[4/5] Building offline frontend bundle and syncing Capacitor Android..."
    Push-Location (Join-Path $RootDir "frontend")
    try {
        pnpm run build:offline
        if ($LASTEXITCODE -ne 0) { throw "Offline frontend build failed." }
        pnpm exec cap sync android
        if ($LASTEXITCODE -ne 0) { throw "Capacitor sync failed." }
    } finally {
        Pop-Location
    }
}

# 5. Compile installable Debug APK (signed with standard Android debug keystore)
Write-Host "[5/5] Compiling Android APK with Gradle..."
Push-Location $AndroidDir
try {
    & .\gradlew.bat assembleDebug --no-daemon
    if ($LASTEXITCODE -ne 0) { throw "Gradle assembleDebug failed." }
} finally {
    Pop-Location
}

$BuiltApk = Join-Path $AndroidDir "app\build\outputs\apk\debug\app-debug.apk"
if (-not (Test-Path $BuiltApk)) {
    throw "Expected APK not found at $BuiltApk"
}

$FinalApk = Join-Path $BuildsDir "EnglishMastery-v1.1.0-offline.apk"
Copy-Item -Path $BuiltApk -Destination $FinalApk -Force
$SizeMB = [Math]::Round((Get-Item $FinalApk).Length / 1MB, 2)
Write-Host "SUCCESS! Installable APK ready at: $FinalApk ($SizeMB MB)"
