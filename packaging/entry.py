"""Entry point used by PyInstaller to build JustSayIt.exe."""

import sys

from justsayit.cli import main

if __name__ == "__main__":
    sys.exit(main())
