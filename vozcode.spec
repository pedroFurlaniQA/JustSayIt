# -*- mode: python ; coding: utf-8 -*-
"""Build do executavel Windows do VozCode (PyInstaller).

    pyinstaller --noconfirm vozcode.spec

Gera uma pasta dist/vozcode com vozcode.exe e as DLLs (ctranslate2,
onnxruntime, etc.). O modelo Whisper NAO e embutido: ele e baixado no primeiro
uso e fica no cache do Hugging Face do usuario.
"""

from PyInstaller.utils.hooks import collect_all

datas = []
binaries = []
hiddenimports = []

for package in (
    "faster_whisper",
    "ctranslate2",
    "onnxruntime",
    "tokenizers",
    "huggingface_hub",
    "av",
    "sounddevice",
    "webrtcvad",
    "keyboard",
    "pyperclip",
):
    try:
        pkg_datas, pkg_binaries, pkg_hidden = collect_all(package)
    except Exception:
        continue
    datas += pkg_datas
    binaries += pkg_binaries
    hiddenimports += pkg_hidden

analysis = Analysis(
    ["packaging/entry.py"],
    pathex=["src"],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    runtime_hooks=[],
    excludes=["tkinter", "matplotlib", "IPython", "pytest"],
    noarchive=False,
)

pyz = PYZ(analysis.pure)

exe = EXE(
    pyz,
    analysis.scripts,
    [],
    exclude_binaries=True,
    name="vozcode",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=True,
)

collection = COLLECT(
    exe,
    analysis.binaries,
    analysis.datas,
    strip=False,
    upx=False,
    name="vozcode",
)
