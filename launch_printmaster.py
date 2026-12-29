"""PyInstaller entry point for PrintMaster (Windows 11 / Linux)."""

from printmaster_linux.main import main

if __name__ == "__main__":
    raise SystemExit(main())
