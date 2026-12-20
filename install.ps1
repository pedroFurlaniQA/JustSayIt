<#
.SYNOPSIS
    Instala o VozCode (ditado por voz local) no Windows.

.DESCRIPTION
    Cria um ambiente Python isolado em %LOCALAPPDATA%\vozcode, instala o pacote,
    adiciona o comando "vozcode" ao PATH do usuario e configura o inicio automatico.

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File install.ps1

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File install.ps1 -Model medium -Hotkey "ctrl+shift+d" -Widget -NoAutostart

.EXAMPLE
    irm https://raw.githubusercontent.com/pedroFurlaniQA/vozcode/main/install.ps1 | iex
#>
[CmdletBinding()]
param(
    [string]$Model = "small",
    [string]$Language = "pt",
    [string]$Hotkey = "ctrl+alt+d",
    [switch]$Widget,
    [switch]$NoAutostart,
    [switch]$NoPath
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
Write-Host "VozCode - ditado por voz local para o OpenCode" -ForegroundColor White
Write-Host ""

$root = Join-Path $env:LOCALAPPDATA "vozcode"
$venv = Join-Path $root "venv"
$bin = Join-Path $root "bin"
$python = Join-Path $venv "Scripts\python.exe"

Write-Step "Procurando Python 3.10+"
$py = Find-Python
if (-not $py) {
    Write-Warn "Python 3.10+ nao encontrado."
    if (Get-Command winget -ErrorAction SilentlyContinue) {
        Write-Step "Instalando Python 3.12 via winget"
        winget install --id Python.Python.3.12 --exact --silent --accept-package-agreements --accept-source-agreements
        $py = Find-Python
    }
    if (-not $py) {
        throw "Instale o Python 3.10+ (https://www.python.org/downloads/) e rode este script de novo."
    }
}
Write-Ok "Python encontrado."

if (-not (Test-Path $python)) {
    Write-Step "Criando ambiente isolado em $venv"
    $venvArgs = $py.Args + @("-m", "venv", $venv)
    & $py.Exe @venvArgs
    if ($LASTEXITCODE -ne 0) { throw "Falha ao criar o ambiente Python." }
}
Write-Ok "Ambiente pronto."

Write-Step "Instalando o VozCode e dependencias (pode demorar alguns minutos)"
& $python -m pip install --upgrade pip --quiet
$localProject = $null
if ($PSScriptRoot -and (Test-Path (Join-Path $PSScriptRoot "pyproject.toml"))) {
    $localProject = $PSScriptRoot
}
if ($localProject) {
    Write-Ok "Instalando a partir da pasta local: $localProject"
    & $python -m pip install --quiet $localProject
} else {
    & $python -m pip install --quiet vozcode
}
if ($LASTEXITCODE -ne 0) {
    throw "Falha ao instalar o pacote. Veja a mensagem acima."
}
Write-Ok "Instalado."

Write-Step "Configurando valores padrao"
$widgetValue = if ($Widget) { "true" } else { "false" }
& $python -m vozcode config --set "model=$Model" --set "language=$Language" --set "hotkey=$Hotkey" --set "widget=$widgetValue"
if ($LASTEXITCODE -ne 0) { Write-Warn "Nao consegui gravar o config; rode 'vozcode config --open' depois." }

if (-not $NoPath) {
    Write-Step "Adicionando o comando 'vozcode' ao PATH do usuario"
    New-Item -ItemType Directory -Force -Path $bin | Out-Null
    $shimPath = Join-Path $bin "vozcode.cmd"
    $shim = "@echo off`r`n`"$python`" -m vozcode %*`r`n"
    Set-Content -Path $shimPath -Value $shim -Encoding ASCII
    $userPath = [Environment]::GetEnvironmentVariable("Path", "User")
    if ($null -eq $userPath) { $userPath = "" }
    if ($userPath -notlike "*$bin*") {
        $newPath = ($userPath.TrimEnd(";") + ";" + $bin).TrimStart(";")
        [Environment]::SetEnvironmentVariable("Path", $newPath, "User")
        Write-Ok "PATH atualizado (abra um terminal novo para usar 'vozcode')."
    } else {
        Write-Ok "PATH ja configurado."
    }
}

if (-not $NoAutostart) {
    Write-Step "Configurando inicio automatico com o Windows"
    & $python -m vozcode autostart install
}

Write-Host ""
Write-Host "Pronto!" -ForegroundColor Green
Write-Host ""
Write-Host "  Atalho:  $Hotkey"
Write-Host "  Iniciar: vozcode run        (ou: $python -m vozcode run)"
Write-Host "  Testar:  vozcode once"
Write-Host "  Ajuda:   vozcode --help"
Write-Host "  Widget:  vozcode widget   (ou: vozcode config --set widget=true)"
Write-Host "  Config:  vozcode config --open"
Write-Host ""
Write-Host "O modelo '$Model' e baixado no primeiro uso (uma vez so)." -ForegroundColor DarkGray
Write-Host ""
