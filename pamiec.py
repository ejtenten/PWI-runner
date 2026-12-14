import json
from pathlib import Path
from tempfile import TemporaryDirectory

PLIK_DANYCH = Path(__file__).resolve().with_name("data.json")
dane = json.loads(PLIK_DANYCH.read_text(encoding="utf-8"))

def zapisz() -> None:
    zawartosc = json.dumps(dane, ensure_ascii=False, indent=2) + "\n"
    with TemporaryDirectory(dir=PLIK_DANYCH.parent) as katalog:
        plik_tymczasowy = Path(katalog) / PLIK_DANYCH.name
        plik_tymczasowy.write_text(zawartosc, encoding="utf-8")
        plik_tymczasowy.replace(PLIK_DANYCH)
