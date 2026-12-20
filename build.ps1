# Gera o executavel Windows (dist\vozcode\vozcode.exe) e o zip para release.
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

Write-Host "==> Instalando dependencias de build" -ForegroundColor Cyan
& $python -m pip install --quiet --upgrade pip
& $python -m pip install --quiet -e ".[dev]"

if (-not $SkipTests) {
    Write-Host "==> Rodando testes" -ForegroundColor Cyan
    & $python -m pytest -q
}

Write-Host "==> Gerando executavel com PyInstaller" -ForegroundColor Cyan
& $python -m PyInstaller --noconfirm --clean vozcode.spec

Write-Host "==> Compactando" -ForegroundColor Cyan
$zip = "dist\vozcode-windows-x64.zip"
if (Test-Path $zip) { Remove-Item $zip -Force }
Compress-Archive -Path "dist\vozcode\*" -DestinationPath $zip

Write-Host ""
Write-Host "Pronto:" -ForegroundColor Green
Write-Host "  dist\vozcode\vozcode.exe"
Write-Host "  $zip"
Write-Host ""
Write-Host "Teste com: dist\vozcode\vozcode.exe doctor"
