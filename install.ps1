<#
.SYNOPSIS
    Installs VozCode (local voice dictation) on Windows.

.DESCRIPTION
    Creates an isolated Python environment in %LOCALAPPDATA%\vozcode, installs
    the package, asks for the interface language, dictation language and model
    quality (picking and downloading the right Whisper model), adds the
    "vozcode" command to the user PATH and enables autostart.

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File install.ps1

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File install.ps1 -Language pt -Quality accurate -Hotkey "ctrl+shift+d" -Widget -NoAutostart

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File install.ps1 -Language en -Model small.en -NoDownload -NoSetup

.EXAMPLE
    irm https://raw.githubusercontent.com/pedroFurlaniQA/vozcode/main/install.ps1 | iex
#>
[CmdletBinding()]
param(
    [string]$Hotkey = "ctrl+alt+d",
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
Write-Host "VozCode - local voice dictation for OpenCode" -ForegroundColor White
Write-Host ""

$root = Join-Path $env:LOCALAPPDATA "vozcode"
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

Write-Step "Installing VozCode and dependencies (this may take a few minutes)"
& $python -m pip install --upgrade pip --quiet
$localProject = $null
if ($PSScriptRoot -and (Test-Path (Join-Path $PSScriptRoot "pyproject.toml"))) {
    $localProject = $PSScriptRoot
}
if ($localProject) {
    Write-Ok "Installing from local folder: $localProject"
    & $python -m pip install --quiet $localProject
} else {
    & $python -m pip install --quiet vozcode
}
if ($LASTEXITCODE -ne 0) {
    throw "Failed to install the package. See the message above."
}
Write-Ok "Installed."

if (-not $NoSetup) {
    Write-Step "Choosing language and Whisper model"
    $setupArgs = @("-m", "vozcode", "setup")
    if ($UiLanguage) { $setupArgs += @("--ui-language", $UiLanguage) }
    if ($Language) { $setupArgs += @("--language", $Language) }
    if ($Quality) { $setupArgs += @("--quality", $Quality) }
    if ($Model) { $setupArgs += @("--model", $Model) }
    if ($NoDownload) { $setupArgs += "--no-download" }
    & $python @setupArgs
    if ($LASTEXITCODE -ne 0) {
        Write-Warn "'vozcode setup' did not finish; run 'vozcode setup' later to choose your language and model."
    }
}

Write-Step "Saving preferences"
$widgetValue = if ($Widget) { "true" } else { "false" }
$configArgs = @("-m", "vozcode", "config", "--set", "hotkey=$Hotkey", "--set", "widget=$widgetValue")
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
if ($LASTEXITCODE -ne 0) { Write-Warn "Could not write the config; run 'vozcode config --open' later." }

if (-not $NoPath) {
    Write-Step "Adding the 'vozcode' command to the user PATH"
    New-Item -ItemType Directory -Force -Path $bin | Out-Null
    $shimPath = Join-Path $bin "vozcode.cmd"
    $shim = "@echo off`r`n`"$python`" -m vozcode %*`r`n"
    Set-Content -Path $shimPath -Value $shim -Encoding ASCII
    $userPath = [Environment]::GetEnvironmentVariable("Path", "User")
    if ($null -eq $userPath) { $userPath = "" }
    if ($userPath -notlike "*$bin*") {
        $newPath = ($userPath.TrimEnd(";") + ";" + $bin).TrimStart(";")
        [Environment]::SetEnvironmentVariable("Path", $newPath, "User")
        Write-Ok "PATH updated (open a new terminal to use 'vozcode')."
    } else {
        Write-Ok "PATH already configured."
    }
}

if (-not $NoAutostart) {
    Write-Step "Configuring autostart with Windows"
    & $python -m vozcode autostart install
}

$resolved = & $python -c "from vozcode.config import load_config; c = load_config(create=False); print(c['model']); print(c['language']); print(c['ui_language'])" 2>$null
$modelShown = if ($resolved -and $resolved.Count -ge 3) { $resolved[0] } else { "small.en" }
$langShown = if ($resolved -and $resolved.Count -ge 3) { $resolved[1] } else { "en" }
$uiShown = if ($resolved -and $resolved.Count -ge 3) { $resolved[2] } else { "en" }

Write-Host ""
Write-Host "Done!" -ForegroundColor Green
Write-Host ""
Write-Host "  Hotkey:    $Hotkey"
Write-Host "  Language:  $langShown  (interface: $uiShown)"
Write-Host "  Model:     $modelShown"
Write-Host "  Start:     vozcode run        (or: $python -m vozcode run)"
Write-Host "  Try it:    vozcode once"
Write-Host "  Widget:    vozcode widget     (or: vozcode config --set widget=true)"
Write-Host "  Setup:     vozcode setup      (change language / model later)"
Write-Host "  Help:      vozcode --help"
Write-Host "  Config:    vozcode config --open"
Write-Host ""
if ($NoDownload -or $NoSetup) {
    Write-Host "The '$modelShown' model is downloaded on first use (once)." -ForegroundColor DarkGray
    Write-Host ""
}
