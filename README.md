# meow
## Uruchomienie

Pobierz zależności przez `python -m pip install -r requirements.txt` i uruchom `python main.py`
Na początku [main.py](main.py) ustaw `DEBUG = True` dla pokoju testowego lub `DEBUG = False` dla menu (jeśli już jest)

## Budowanie EXE na Windows

Polecenie `python build.py` tworzy `dist/PWI-Runner.exe` z bieżącym ustawieniem `DEBUG`

## Przykłady

W folderze [Development](Development) macie:

- [TestRoom](Development/testRoom.py) przykładowy poziom, rozmieszczenie ścian, napisów itp.
- [Blob](Development/blob.py) ruszający się npc ginący po skoku na niego

## Zapis gry

Dane zapisują się w [data.json](Funkcje/data.json), zapis obsługuje [pamiec.py](Funkcje/pamiec.py)
