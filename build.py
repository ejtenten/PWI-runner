"""Budowanie pojedynczego pliku EXE na Windows."""

import subprocess
import sys
from importlib.util import find_spec
from pathlib import Path


ROOT = Path(__file__).resolve().parent
NAME = "PWI-Runner"


def check_project() -> bool:
    if sys.platform != "win32":
        raise SystemExit("Plik EXE trzeba zbudować na Windows.")
    if not find_spec("PyInstaller") or not find_spec("pygame"):
        raise SystemExit("Zainstaluj zależności: python -m pip install -r requirements.txt pyinstaller")

    # PyInstaller może spakować grę nawet wtedy, gdy import main.py nie działa.
    try:
        import main
    except ImportError as error:
        raise SystemExit(f"Nie można zaimportować main.py. {error}") from error
    return main.DEBUG


def build() -> None:
    debug = check_project()
    command = [
        sys.executable, "-m", "PyInstaller",
        "--onefile", "--windowed", "--noconfirm",
        "--name", NAME,
        "--specpath", "build",
        "--workpath", "build",
        "--distpath", "dist",
        "--add-data", f"{ROOT / 'Assets'}:Assets",
        "--add-data", f"{ROOT / 'Funkcje' / 'data.json'}:Funkcje",
    ]
    if debug:
        sprites = ROOT / "Development" / "Sprites"
        command.extend(["--add-data", f"{sprites}:Development/Sprites"])
    else:
        command.extend(["--exclude-module", "Development"])

    icon = ROOT / "Assets" / "icon.ico"
    if icon.is_file():
        command.extend(["--icon", str(icon)])

    print(f"Buduję {NAME} (DEBUG={debug})...", flush=True)
    result = subprocess.run([*command, "main.py"], cwd=ROOT)
    if result.returncode:
        raise SystemExit(result.returncode)
    print(f"Gotowe: {ROOT / 'dist' / NAME}.exe")


if __name__ == "__main__":
    build()
