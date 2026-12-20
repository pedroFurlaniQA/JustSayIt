# Changelog

Todas as mudanças relevantes deste projeto são documentadas aqui.
O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/)
e o projeto usa [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [0.1.0] - 2026-12-20

### Adicionado

- Ditado por voz local com `faster-whisper` (int8 na CPU).
- Detecção de voz (VAD) WebRTC com parada automática no silêncio e reserva por energia.
- Atalho global configurável (`Ctrl+Alt+Espaço` por padrão) e cancelamento com o mesmo atalho.
- Colagem automática no campo em foco (`Ctrl+V`, `Shift+Insert` ou digitação).
- Modo `run_command` para enviar a transcrição via `opencode run "<texto>"`.
- CLI: `run`, `once`, `file`, `devices`, `config`, `autostart`, `doctor`.
- Instalador PowerShell (`install.ps1`), início automático com o Windows e `.exe` via PyInstaller.
- Testes, CI (Windows/Linux) e workflow de release com artefato `vozcode-windows-x64.zip`.
