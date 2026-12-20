"""Ponto de entrada usado pelo PyInstaller para gerar vozcode.exe."""

import sys

from vozcode.cli import main

if __name__ == "__main__":
    sys.exit(main())
