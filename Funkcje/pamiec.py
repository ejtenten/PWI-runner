import json
from pathlib import Path
from tempfile import TemporaryDirectory


PLIK_DANYCH = Path(__file__).resolve().parents[1] / "data.json"
dane = json.loads(PLIK_DANYCH.read_text(encoding="utf-8"))


def zapisz() -> None:
    """Podmień plik danych po zapisaniu pełnej zawartości do pliku tymczasowego."""
    with TemporaryDirectory(dir=PLIK_DANYCH.parent) as katalog:
        plik_tymczasowy = Path(katalog) / PLIK_DANYCH.name
        with plik_tymczasowy.open("w", encoding="utf-8") as plik:
            json.dump(dane, plik, ensure_ascii=False, indent=2)
            plik.write("\n")
        plik_tymczasowy.replace(PLIK_DANYCH)
