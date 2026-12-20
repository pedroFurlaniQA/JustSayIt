"""Interface de linha de comando do VozCode."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

from . import __version__
from .config import DEFAULTS, apply_overrides, config_path, load_config, save_config
from .logs import log, set_console

PROG = "vozcode"


def _common(parser: argparse.ArgumentParser, suppress_defaults: bool = True) -> None:
    default = argparse.SUPPRESS if suppress_defaults else None
    parser.add_argument("--model", help="modelo Whisper: tiny, base, small, medium, large-v3")
    parser.add_argument("--language", help="idioma (pt, en, es...) ou 'auto'")
    parser.add_argument("--device", help="numero ou nome do microfone (veja 'vozcode devices')")
    parser.add_argument("--hotkey", help="atalho global, ex.: ctrl+alt+space")
    parser.add_argument("--run", dest="run_command", help='envia por CLI, ex.: "opencode run"')
    parser.add_argument("--run-cwd", dest="run_cwd", help="pasta de trabalho do --run")
    parser.add_argument("--type", dest="paste_mode", action="store_const", const="type",
                        help="digita o texto em vez de colar")
    parser.add_argument("--no-paste", action="store_true", default=default,
                        help="nao envia o texto para o campo em foco")
    parser.add_argument("--no-beep", action="store_true", default=default, help="desliga os bipes")
    parser.add_argument("--config", help="caminho alternativo do config.json")


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog=PROG,
        description="Ditado por voz local (Whisper + VAD) que cola o texto em qualquer app. Feito para o OpenCode.",
        epilog="Exemplos: vozcode run | vozcode once | vozcode devices | vozcode autostart install",
    )
    parser.add_argument("--version", action="version", version=f"{PROG} {__version__}")
    sub = parser.add_subparsers(dest="command")

    run = sub.add_parser("run", help="fica em segundo plano esperando o atalho (padrao)")
    _common(run)
    run.add_argument("--quiet", action="store_true", help="nao imprime no console (so no log)")
    run.add_argument("--widget", action="store_true", help="abre o widget flutuante junto com o atalho")

    widget = sub.add_parser("widget", help="abre o widget flutuante (clique para gravar e colar)")
    _common(widget)

    once = sub.add_parser("once", help="grava uma fala, transcreve e cola; depois sai")
    _common(once)
    once.add_argument("--stdout", action="store_true", help="imprime o texto em vez de colar")

    file_cmd = sub.add_parser("file", help="transcreve um arquivo de audio")
    file_cmd.add_argument("path", help="arquivo de audio (wav, mp3, ogg, m4a...)")
    _common(file_cmd)
    file_cmd.add_argument("--stdout", action="store_true", help="imprime o texto em vez de colar")
    file_cmd.add_argument("--output", help="salva o texto nesse arquivo")

    sub.add_parser("devices", help="lista os microfones disponiveis")

    cfg = sub.add_parser("config", help="mostra ou abre o config.json")
    cfg.add_argument("--path", action="store_true", help="imprime apenas o caminho")
    cfg.add_argument("--open", action="store_true", help="abre o config.json no editor padrao")
    cfg.add_argument("--reset", action="store_true", help="restaura os valores padrao")
    cfg.add_argument("--set", action="append", metavar="CHAVE=VALOR", help="define um valor (pode repetir)")

    auto = sub.add_parser("autostart", help="inicia junto com o Windows")
    auto.add_argument("action", choices=["install", "uninstall", "status"], nargs="?", default="status")

    sub.add_parser("doctor", help="checa dependencias, microfone e modelo")

    return parser


def _cfg(args: argparse.Namespace) -> dict[str, Any]:
    path = Path(args.config).expanduser() if getattr(args, "config", None) else None
    cfg = load_config(path)
    overrides = {
        key: getattr(args, key, None)
        for key in ("model", "language", "device", "hotkey", "run_command", "run_cwd", "paste_mode")
    }
    cfg = apply_overrides(cfg, overrides)
    if getattr(args, "no_paste", False):
        cfg["paste"] = False
    if getattr(args, "no_beep", False):
        cfg["beep"] = False
    return cfg


def _check_imports() -> None:
    missing = []
    for module, package in (
        ("numpy", "numpy"),
        ("sounddevice", "sounddevice"),
        ("faster_whisper", "faster-whisper"),
        ("keyboard", "keyboard"),
        ("pyperclip", "pyperclip"),
    ):
        try:
            __import__(module)
        except Exception:
            missing.append(package)
    if missing:
        raise SystemExit(
            "Dependencias faltando: "
            + ", ".join(missing)
            + f"\nInstale com: {Path(sys.executable).name} -m pip install vozcode"
        )


def _register_hotkey(cfg: dict[str, Any], dictation: Any) -> int | None:
    """Registra o atalho global. Retorna codigo de erro ou None."""
    try:
        import keyboard
    except Exception as exc:
        log(f"Biblioteca 'keyboard' indisponivel: {exc}")
        return 2
    hotkey = str(cfg["hotkey"])
    try:
        keyboard.add_hotkey(
            hotkey,
            dictation.toggle,
            suppress=bool(cfg.get("suppress_hotkey", True)),
            trigger_on_release=True,
        )
    except Exception as exc:
        log(f"Nao consegui registrar o atalho '{hotkey}': {exc}")
        return 2
    return None


def cmd_run(args: argparse.Namespace) -> int:
    from .app import Dictation

    if getattr(args, "quiet", False):
        set_console(False)
    cfg = _cfg(args)
    _check_imports()

    dictation = Dictation(cfg)
    dictation.prepare()
    error = _register_hotkey(cfg, dictation)
    if error:
        return error

    log(f"VozCode {__version__} pronto. Atalho: {cfg['hotkey']}")
    log("  aperte o atalho e fale; a gravacao para sozinha no silencio.")
    log("  aperte de novo para encerrar na hora. Ctrl+C para sair.")

    if getattr(args, "widget", False) or cfg.get("widget", False):
        from .widget import run_widget

        return run_widget(dictation, cfg)

    import keyboard

    try:
        keyboard.wait()
    except KeyboardInterrupt:
        log("Encerrando.")
    return 0


def cmd_widget(args: argparse.Namespace) -> int:
    from .app import Dictation
    from .widget import run_widget

    cfg = _cfg(args)
    _check_imports()

    dictation = Dictation(cfg)
    dictation.prepare()
    error = _register_hotkey(cfg, dictation)
    if error:
        return error
    return run_widget(dictation, cfg)


def cmd_once(args: argparse.Namespace) -> int:
    from .app import Dictation

    cfg = _cfg(args)
    _check_imports()
    dictation = Dictation(cfg)
    text = dictation.listen(allow_paste=not args.stdout)
    if args.stdout:
        print(text)
    return 0 if text else 1


def cmd_file(args: argparse.Namespace) -> int:
    from .asr import Transcriber
    from .audio import load_audio_file
    from .output import deliver

    cfg = _cfg(args)
    _check_imports()
    audio = load_audio_file(args.path, int(cfg["sample_rate"]))
    text = Transcriber(cfg).transcribe(audio)
    if args.output:
        Path(args.output).write_text(text + "\n", encoding="utf-8")
        log(f"Texto salvo em {args.output}")
    if args.stdout:
        print(text)
    else:
        deliver(cfg, text, allow_paste=True)
    return 0 if text else 1


def cmd_devices(_args: argparse.Namespace) -> int:
    import sounddevice as sd

    default = sd.default.device[0]
    print("Microfones (entrada):")
    for index, device in enumerate(sd.query_devices()):
        if device["max_input_channels"] > 0:
            mark = "*" if index == default else " "
            print(f" {mark} {index:>2}  {device['name']}")
    print('\nDefina no config.json:  "device": <numero>')
    return 0


def cmd_config(args: argparse.Namespace) -> int:
    path = config_path()
    if args.reset:
        save_config(dict(DEFAULTS), path)
        print(f"Config restaurado em {path}")
    if getattr(args, "set", None):
        cfg = load_config(path)
        for item in args.set:
            if "=" not in item:
                print(f"Ignorando '{item}': use CHAVE=VALOR")
                continue
            key, value = item.split("=", 1)
            key = key.strip()
            if key not in DEFAULTS:
                print(f"Ignorando chave desconhecida: {key}")
                continue
            cfg = apply_overrides(cfg, {key: value})
        save_config(cfg, path)
        print(f"Config atualizado em {path}")
        return 0
    if args.path:
        print(path)
        return 0
    if args.open:
        try:
            os.startfile(str(path))  # type: ignore[attr-defined]
        except Exception:
            subprocess.Popen(["notepad", str(path)])
        return 0
    cfg = load_config(path)
    print(f"# {path}")
    for key in DEFAULTS:
        print(f"{key} = {cfg.get(key)!r}")
    return 0


def cmd_autostart(args: argparse.Namespace) -> int:
    from . import autostart

    if args.action == "install":
        link = autostart.install()
        print(f"Inicio automatico instalado: {link}")
        print("O VozCode vai subir junto com o Windows (sem janela).")
    elif args.action == "uninstall":
        removed = autostart.uninstall()
        print("Inicio automatico removido." if removed else "Nada para remover.")
    else:
        print("Ativo." if autostart.status() else "Inativo.")
    return 0


def cmd_doctor(_args: argparse.Namespace) -> int:
    ok = True
    print(f"VozCode {__version__} | Python {sys.version.split()[0]} | {sys.platform}")
    print(f"Config: {config_path()} ({'existe' if config_path().exists() else 'sera criado'})")

    try:
        _check_imports()
        print("Dependencias: ok")
    except SystemExit as exc:
        ok = False
        print(f"Dependencias: {exc}")

    try:
        import sounddevice as sd

        inputs = [d for d in sd.query_devices() if d["max_input_channels"] > 0]
        print(f"Microfones: {len(inputs)} encontrado(s); padrao: {sd.query_devices(sd.default.device[0])['name']}")
        sd.query_devices(sd.default.device[0])
    except Exception as exc:
        ok = False
        print(f"Microfones: erro ({exc})")

    try:
        import keyboard

        print(f"Atalho global: biblioteca ok ({'Windows' if os.name == 'nt' else os.name})")
        del keyboard
    except Exception as exc:
        ok = False
        print(f"Atalho global: erro ({exc})")

    try:
        import tkinter

        del tkinter
        print("Widget flutuante (opcional): ok")
    except Exception as exc:
        print(f"Widget flutuante (opcional): indisponivel ({exc})")

    print("Resultado:", "tudo pronto." if ok else "corrija os itens acima.")
    return 0 if ok else 1


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)
    if not args.command:
        args = parser.parse_args((argv or []) + ["run"])

    handlers = {
        "run": cmd_run,
        "widget": cmd_widget,
        "once": cmd_once,
        "file": cmd_file,
        "devices": cmd_devices,
        "config": cmd_config,
        "autostart": cmd_autostart,
        "doctor": cmd_doctor,
    }
    return handlers[args.command](args)
