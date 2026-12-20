<#
.SYNOPSIS
    Installs JustSayIt (local voice dictation) on Windows.

.DESCRIPTION
    Creates an isolated Python environment in %LOCALAPPDATA%\justsayit, installs
    the package, asks for the interface language, dictation language, recording
    hotkey and model quality (picking and downloading the right Whisper model),
    adds the "justsayit" command to the user PATH and enables autostart.

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File install.ps1

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File install.ps1 -Language pt -Quality accurate -Hotkey "ctrl+shift+d" -Widget -NoAutostart

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File install.ps1 -Language en -Model small.en -NoDownload -NoSetup

.EXAMPLE
    irm https://raw.githubusercontent.com/pedroFurlaniQA/JustSayIt/main/install.ps1 | iex
#>
[CmdletBinding()]
param(
    [string]$Hotkey = "",
    [string]$UiLanguage = "",
    [string]$Language = "",
    [ValidateSet("", "fast", "balanced", "accurate")]
    [string]$Quality = "",
    [string]$Model = "",
    [switch]$Widget,
    [switch]$NoAutostart,
    [switch]$NoPath,
    [switch]$NoSetup,
    [switch]$NoDownload
)

$ErrorActionPreference = "Stop"
$ProgressPreference = "SilentlyContinue"

function Write-Step($text) { Write-Host "==> $text" -ForegroundColor Cyan }
function Write-Ok($text) { Write-Host "    $text" -ForegroundColor Green }
function Write-Warn($text) { Write-Host "    $text" -ForegroundColor Yellow }

function Find-Python {
    $candidates = @(
        @{ Exe = "py"; Args = @("-3") },
        @{ Exe = "python"; Args = @() },
        @{ Exe = "python3"; Args = @() }
    )
    foreach ($candidate in $candidates) {
        if (-not (Get-Command $candidate.Exe -ErrorAction SilentlyContinue)) { continue }
        $probe = $candidate.Args + @("-c", "import sys; raise SystemExit(0 if sys.version_info >= (3,10) else 1)")
        & $candidate.Exe @probe 2>$null | Out-Null
        if ($LASTEXITCODE -eq 0) { return $candidate }
    }
    return $null
}

Write-Host ""
Write-Host "JustSayIt - local voice dictation: speak instead of typing" -ForegroundColor White
Write-Host ""

$root = Join-Path $env:LOCALAPPDATA "justsayit"
$venv = Join-Path $root "venv"
$bin = Join-Path $root "bin"
$python = Join-Path $venv "Scripts\python.exe"

Write-Step "Looking for Python 3.10+"
$py = Find-Python
if (-not $py) {
    Write-Warn "Python 3.10+ not found."
    if (Get-Command winget -ErrorAction SilentlyContinue) {
        Write-Step "Installing Python 3.12 via winget"
        winget install --id Python.Python.3.12 --exact --silent --accept-package-agreements --accept-source-agreements
        $py = Find-Python
    }
    if (-not $py) {
        throw "Install Python 3.10+ (https://www.python.org/downloads/) and run this script again."
    }
}
Write-Ok "Python found."

if (-not (Test-Path $python)) {
    Write-Step "Creating isolated environment in $venv"
    $venvArgs = $py.Args + @("-m", "venv", $venv)
    & $py.Exe @venvArgs
    if ($LASTEXITCODE -ne 0) { throw "Failed to create the Python environment." }
}
Write-Ok "Environment ready."

Write-Step "Installing JustSayIt and dependencies (this may take a few minutes)"
& $python -m pip install --upgrade pip --quiet
$localProject = $null
if ($PSScriptRoot -and (Test-Path (Join-Path $PSScriptRoot "pyproject.toml"))) {
    $localProject = $PSScriptRoot
}
if ($localProject) {
    Write-Ok "Installing from local folder: $localProject"
    & $python -m pip install --quiet $localProject
} else {
    & $python -m pip install --quiet justsayit
}
if ($LASTEXITCODE -ne 0) {
    throw "Failed to install the package. See the message above."
}
Write-Ok "Installed."

if (-not $NoSetup) {
    Write-Step "Choosing language, hotkey and Whisper model"
    $setupArgs = @("-m", "justsayit", "setup")
    if ($UiLanguage) { $setupArgs += @("--ui-language", $UiLanguage) }
    if ($Language) { $setupArgs += @("--language", $Language) }
    if ($Hotkey) { $setupArgs += @("--hotkey", $Hotkey) }
    if ($Quality) { $setupArgs += @("--quality", $Quality) }
    if ($Model) { $setupArgs += @("--model", $Model) }
    if ($NoDownload) { $setupArgs += "--no-download" }
    & $python @setupArgs
    if ($LASTEXITCODE -ne 0) {
        Write-Warn "'justsayit setup' did not finish; run 'justsayit setup' later to choose your language, hotkey and model."
    }
}

Write-Step "Saving preferences"
$widgetValue = if ($Widget) { "true" } else { "false" }
$configArgs = @("-m", "justsayit", "config", "--set", "widget=$widgetValue")
if ($Hotkey) { $configArgs += @("--set", "hotkey=$Hotkey") }
if ($NoSetup) {
    if ($Language) { $configArgs += @("--set", "language=$Language") }
    if ($UiLanguage) { $configArgs += @("--set", "ui_language=$UiLanguage") }
    if ($Model) {
        $configArgs += @("--set", "model=$Model")
    } elseif ($Language -and $Language -ne "en") {
        $configArgs += @("--set", "model=small")
    }
}
& $python @configArgs
if ($LASTEXITCODE -ne 0) { Write-Warn "Could not write the config; run 'justsayit config --open' later." }

if (-not $NoPath) {
    Write-Step "Adding the 'justsayit' command to the user PATH"
    New-Item -ItemType Directory -Force -Path $bin | Out-Null
    $shimPath = Join-Path $bin "justsayit.cmd"
    $shim = "@echo off`r`n`"$python`" -m justsayit %*`r`n"
    Set-Content -Path $shimPath -Value $shim -Encoding ASCII
    $userPath = [Environment]::GetEnvironmentVariable("Path", "User")
    if ($null -eq $userPath) { $userPath = "" }
    if ($userPath -notlike "*$bin*") {
        $newPath = ($userPath.TrimEnd(";") + ";" + $bin).TrimStart(";")
        [Environment]::SetEnvironmentVariable("Path", $newPath, "User")
        Write-Ok "PATH updated (open a new terminal to use 'justsayit')."
    } else {
        Write-Ok "PATH already configured."
    }
}

if (-not $NoAutostart) {
    Write-Step "Configuring autostart with Windows"
    & $python -m justsayit autostart install
}

$resolved = & $python -c "from justsayit.config import load_config; c = load_config(create=False); print(c['model']); print(c['language']); print(c['ui_language']); print(c['hotkey'])" 2>$null
$modelShown = if ($resolved -and $resolved.Count -ge 4) { $resolved[0] } else { "small.en" }
$langShown = if ($resolved -and $resolved.Count -ge 4) { $resolved[1] } else { "en" }
$uiShown = if ($resolved -and $resolved.Count -ge 4) { $resolved[2] } else { "en" }
$hotkeyShown = if ($resolved -and $resolved.Count -ge 4) { $resolved[3] } else { "ctrl+alt+d" }

Write-Host ""
Write-Host "Done!" -ForegroundColor Green
Write-Host ""
Write-Host "  Hotkey:    $hotkeyShown"
Write-Host "  Language:  $langShown  (interface: $uiShown)"
Write-Host "  Model:     $modelShown"
Write-Host "  Start:     justsayit run        (or: $python -m justsayit run)"
Write-Host "  Try it:    justsayit once"
Write-Host "  Widget:    justsayit widget     (or: justsayit config --set widget=true)"
Write-Host "  Setup:     justsayit setup      (change language / hotkey / model later)"
Write-Host "  Help:      justsayit --help"
Write-Host "  Config:    justsayit config --open"
Write-Host ""
if ($NoDownload -or $NoSetup) {
    Write-Host "The '$modelShown' model is downloaded on first use (once)." -ForegroundColor DarkGray
    Write-Host ""
}
