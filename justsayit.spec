# -*- mode: python ; coding: utf-8 -*-
"""Build of the JustSayIt Windows executable (PyInstaller).

    pyinstaller --noconfirm justsayit.spec

Produces the dist/JustSayIt folder with JustSayIt.exe and the DLLs (ctranslate2,
onnxruntime, etc.). The Whisper model is NOT bundled: it is downloaded on the
first run and stored in the user's Hugging Face cache. Locale catalogs are
plain Python modules inside the package, so PyInstaller bundles them
automatically.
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
    excludes=["matplotlib", "IPython", "pytest"],
    noarchive=False,
)

pyz = PYZ(analysis.pure)

exe = EXE(
    pyz,
    analysis.scripts,
    [],
    exclude_binaries=True,
    name="JustSayIt",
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
    name="JustSayIt",
)
