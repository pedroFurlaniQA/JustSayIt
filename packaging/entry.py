"""Entry point used by PyInstaller to build vozcode.exe."""

import sys

from vozcode.cli import main

if __name__ == "__main__":
    sys.exit(main())
