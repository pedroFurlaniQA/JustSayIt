# Builds the Windows executable (dist\vozcode\vozcode.exe) and the release zip.
#
#   powershell -ExecutionPolicy Bypass -File build.ps1
#
param(
    [switch]$SkipTests
)

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

if (-not (Test-Path ".venv")) {
    python -m venv .venv
}

$python = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"

Write-Host "==> Installing build dependencies" -ForegroundColor Cyan
& $python -m pip install --quiet --upgrade pip
& $python -m pip install --quiet -e ".[dev]"

if (-not $SkipTests) {
    Write-Host "==> Running tests" -ForegroundColor Cyan
    & $python -m pytest -q
}

Write-Host "==> Building executable with PyInstaller" -ForegroundColor Cyan
& $python -m PyInstaller --noconfirm --clean vozcode.spec

Write-Host "==> Packaging" -ForegroundColor Cyan
$zip = "dist\vozcode-windows-x64.zip"
if (Test-Path $zip) { Remove-Item $zip -Force }
Compress-Archive -Path "dist\vozcode\*" -DestinationPath $zip

Write-Host ""
Write-Host "Done:" -ForegroundColor Green
Write-Host "  dist\vozcode\vozcode.exe"
Write-Host "  $zip"
Write-Host ""
Write-Host "Try it: dist\vozcode\vozcode.exe doctor"
