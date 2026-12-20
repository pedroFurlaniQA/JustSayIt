"""JustSayIt command line interface."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

from . import __version__
from .config import DEFAULTS, apply_overrides, config_path, load_config, save_config
from .i18n import set_language, t
from .logs import log, set_console

PROG = "justsayit"


def _common(parser: argparse.ArgumentParser, suppress_defaults: bool = True) -> None:
    default = argparse.SUPPRESS if suppress_defaults else None
    parser.add_argument("--model", help=t("arg.model"))
    parser.add_argument("--language", help=t("arg.language"))
    parser.add_argument("--device", help=t("arg.device"))
    parser.add_argument("--hotkey", help=t("arg.hotkey"))
    parser.add_argument("--run", dest="run_command", help=t("arg.run"))
    parser.add_argument("--run-cwd", dest="run_cwd", help=t("arg.run_cwd"))
    parser.add_argument("--type", dest="paste_mode", action="store_const", const="type",
                        help=t("arg.type"))
    parser.add_argument("--no-paste", action="store_true", default=default,
                        help=t("arg.no_paste"))
    parser.add_argument("--no-beep", action="store_true", default=default, help=t("arg.no_beep"))
    parser.add_argument("--config", help=t("arg.config"))


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog=PROG,
        description=t("app.desc"),
        epilog=t("app.epilog"),
    )
    parser.add_argument("--version", action="version", version=f"{PROG} {__version__}")
    parser.add_argument("--ui-language", dest="ui_language", default=None, help=t("arg.ui_language"))
    sub = parser.add_subparsers(dest="command")

    run = sub.add_parser("run", help=t("cmd.run.help"))
    _common(run)
    run.add_argument("--quiet", action="store_true", help=t("arg.quiet"))
    run.add_argument("--widget", action="store_true", help=t("arg.run_widget"))

    widget = sub.add_parser("widget", help=t("cmd.widget.help"))
    _common(widget)

    once = sub.add_parser("once", help=t("cmd.once.help"))
    _common(once)
    once.add_argument("--stdout", action="store_true", help=t("arg.stdout"))

    file_cmd = sub.add_parser("file", help=t("cmd.file.help"))
    file_cmd.add_argument("path", help=t("arg.file.path"))
    _common(file_cmd)
    file_cmd.add_argument("--stdout", action="store_true", help=t("arg.stdout"))
    file_cmd.add_argument("--output", help=t("arg.file.output"))

    sub.add_parser("devices", help=t("cmd.devices.help"))

    cfg = sub.add_parser("config", help=t("cmd.config.help"))
    cfg.add_argument("--path", action="store_true", help=t("arg.config.path"))
    cfg.add_argument("--open", action="store_true", help=t("arg.config.open"))
    cfg.add_argument("--reset", action="store_true", help=t("arg.config.reset"))
    cfg.add_argument("--set", action="append", metavar="KEY=VALUE", help=t("arg.config.set"))

    auto = sub.add_parser("autostart", help=t("cmd.autostart.help"))
    auto.add_argument("action", choices=["install", "uninstall", "status"], nargs="?", default="status")

    sub.add_parser("doctor", help=t("cmd.doctor.help"))

    setup = sub.add_parser("setup", help=t("cmd.setup.help"))
    setup.add_argument("--ui-language", dest="ui_language", default=argparse.SUPPRESS, help=t("arg.ui_language"))
    setup.add_argument("--language", help=t("arg.setup.language"))
    setup.add_argument("--quality", choices=["fast", "balanced", "accurate"], help=t("arg.setup.quality"))
    setup.add_argument("--model", help=t("arg.setup.model"))
    setup.add_argument("--hotkey", help=t("arg.setup.hotkey"))
    setup.add_argument("--yes", action="store_true", help=t("arg.setup.yes"))
    setup.add_argument("--no-download", action="store_true", help=t("arg.setup.no_download"))
    setup.add_argument("--config", help=t("arg.config"))

    return parser


def _pre_scan(argv: list[str]) -> tuple[str | None, str | None]:
    """Find --config and --ui-language before argparse builds translated help."""
    config_arg: str | None = None
    ui_arg: str | None = None
    for index, token in enumerate(argv):
        if token == "--config" and index + 1 < len(argv):
            config_arg = argv[index + 1]
        elif token.startswith("--config="):
            config_arg = token.split("=", 1)[1]
        elif token == "--ui-language" and index + 1 < len(argv):
            ui_arg = argv[index + 1]
        elif token.startswith("--ui-language="):
            ui_arg = token.split("=", 1)[1]
    return config_arg, ui_arg


def _init_i18n(config_arg: str | None, ui_arg: str | None) -> None:
    code = ui_arg or os.environ.get("JUSTSAYIT_UI_LANGUAGE")
    if not code:
        try:
            path = Path(config_arg).expanduser() if config_arg else None
            cfg = load_config(path, create=False)
            code = str(cfg.get("ui_language") or "en")
        except Exception:
            code = "en"
    set_language(code)


def _stdin_is_tty() -> bool:
    try:
        return bool(sys.stdin and sys.stdin.isatty())
    except Exception:
        return False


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
        raise SystemExit(t("deps.missing", packages=", ".join(missing), python=Path(sys.executable).name))


def _register_hotkey(cfg: dict[str, Any], dictation: Any) -> int | None:
    """Register the global hotkey. Returns an error code or None."""
    try:
        import keyboard
    except Exception as exc:
        log(t("log.hotkey_missing", error=exc))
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
        log(t("log.hotkey_failed", hotkey=hotkey, error=exc))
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

    log(t("log.ready", version=__version__, hotkey=cfg["hotkey"]))
    log(t("log.ready_hint1"))
    log(t("log.ready_hint2"))

    if getattr(args, "widget", False) or cfg.get("widget", False):
        from .widget import run_widget

        return run_widget(dictation, cfg)

    import keyboard

    try:
        keyboard.wait()
    except KeyboardInterrupt:
        log(t("log.stopping"))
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
        log(t("log.saved_text", path=args.output))
    if args.stdout:
        print(text)
    else:
        deliver(cfg, text, allow_paste=True)
    return 0 if text else 1


def cmd_devices(_args: argparse.Namespace) -> int:
    import sounddevice as sd

    default = sd.default.device[0]
    print(t("devices.title"))
    for index, device in enumerate(sd.query_devices()):
        if device["max_input_channels"] > 0:
            mark = "*" if index == default else " "
            print(f" {mark} {index:>2}  {device['name']}")
    print("\n" + t("devices.hint"))
    return 0


def cmd_config(args: argparse.Namespace) -> int:
    path = config_path()
    if args.reset:
        save_config(dict(DEFAULTS), path)
        set_language(DEFAULTS["ui_language"])
        print(t("config.restored", path=path))
    if getattr(args, "set", None):
        cfg = load_config(path)
        for item in args.set:
            if "=" not in item:
                print(t("config.ignored_item", item=item))
                continue
            key, value = item.split("=", 1)
            key = key.strip()
            if key not in DEFAULTS:
                print(t("config.unknown_key", key=key))
                continue
            cfg = apply_overrides(cfg, {key: value})
        save_config(cfg, path)
        set_language(cfg.get("ui_language") or "en")
        print(t("config.updated", path=path))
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
        print(t("autostart.installed", link=link))
        print(t("autostart.installed_hint"))
    elif args.action == "uninstall":
        removed = autostart.uninstall()
        print(t("autostart.removed") if removed else t("autostart.nothing"))
    else:
        print(t("autostart.active") if autostart.status() else t("autostart.inactive"))
    return 0


def cmd_doctor(_args: argparse.Namespace) -> int:
    ok = True
    print(t("doctor.title", version=__version__, python=sys.version.split()[0], platform=sys.platform))
    cfg = load_config(create=False)
    state = t("doctor.exists") if config_path().exists() else t("doctor.will_create")
    print(t("doctor.config", path=config_path(), state=state))

    from .setup import model_mismatch

    model = str(cfg.get("model") or "")
    language = str(cfg.get("language") or "auto")
    print(t("doctor.model", model=model, language=language))
    mismatch = model_mismatch(model, language)
    if mismatch:
        ok = False
        print(t("doctor.model_mismatch", model=model, language=mismatch))

    try:
        _check_imports()
        print(t("doctor.deps_ok"))
    except SystemExit as exc:
        ok = False
        print(t("doctor.deps_error", message=exc))

    try:
        import sounddevice as sd

        inputs = [d for d in sd.query_devices() if d["max_input_channels"] > 0]
        default_name = sd.query_devices(sd.default.device[0])["name"]
        print(t("doctor.mics", count=len(inputs), name=default_name))
    except Exception as exc:
        ok = False
        print(t("doctor.mics_error", error=exc))

    try:
        import keyboard

        print(t("doctor.hotkey", os="Windows" if os.name == "nt" else os.name))
        del keyboard
    except Exception as exc:
        ok = False
        print(t("doctor.hotkey_error", error=exc))

    try:
        import tkinter

        del tkinter
        print(t("doctor.widget"))
    except Exception as exc:
        print(t("doctor.widget_error", error=exc))

    print(t("doctor.result_ok") if ok else t("doctor.result_fail"))
    return 0 if ok else 1


def cmd_setup(args: argparse.Namespace) -> int:
    from .setup import run_setup

    path = Path(args.config).expanduser() if getattr(args, "config", None) else None
    assume_yes = bool(getattr(args, "yes", False)) or not _stdin_is_tty()
    return run_setup(
        path,
        ui_language=getattr(args, "ui_language", None),
        language=getattr(args, "language", None),
        quality=getattr(args, "quality", None),
        model=getattr(args, "model", None),
        hotkey=getattr(args, "hotkey", None),
        assume_yes=assume_yes,
        download=not getattr(args, "no_download", False),
    )


def main(argv: list[str] | None = None) -> int:
    # Emit UTF-8 on every stream (console or pipe) so translated messages
    # survive redirections and non-UTF-8 Windows code pages.
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass

    args_list = list(sys.argv[1:] if argv is None else argv)
    _init_i18n(*_pre_scan(args_list))
    parser = _build_parser()
    args = parser.parse_args(args_list)
    if not args.command:
        args = parser.parse_args(args_list + ["run"])

    handlers = {
        "run": cmd_run,
        "widget": cmd_widget,
        "once": cmd_once,
        "file": cmd_file,
        "devices": cmd_devices,
        "config": cmd_config,
        "autostart": cmd_autostart,
        "doctor": cmd_doctor,
        "setup": cmd_setup,
    }
    return handlers[args.command](args)
