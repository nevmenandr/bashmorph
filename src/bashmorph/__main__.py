"""Запуск командной строки: ``python -m bashmorph``."""

import sys

from .cli import main

if __name__ == "__main__":
    sys.exit(main())
