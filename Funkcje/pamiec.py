import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


DOMYSLNE_DANE = Path(__file__).resolve().parents[1] / "data.json"
PLIK_DANYCH = DOMYSLNE_DANE
if getattr(sys, "frozen", False):
    # PyInstaller rozpakowuje zasoby tymczasowo, więc postęp zapisujemy obok EXE.
    PLIK_DANYCH = Path(sys.executable).with_name("data.json")

plik_startowy = PLIK_DANYCH if PLIK_DANYCH.exists() else DOMYSLNE_DANE
dane = json.loads(plik_startowy.read_text(encoding="utf-8"))


def zapisz() -> None:
    """Podmień plik danych po zapisaniu pełnej zawartości do pliku tymczasowego."""
    with TemporaryDirectory(dir=PLIK_DANYCH.parent) as katalog:
        plik_tymczasowy = Path(katalog) / PLIK_DANYCH.name
        with plik_tymczasowy.open("w", encoding="utf-8") as plik:
            json.dump(dane, plik, ensure_ascii=False, indent=2)
            plik.write("\n")
        plik_tymczasowy.replace(PLIK_DANYCH)
