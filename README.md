# meow

## Uruchomienie

Pobierz zależności przez `python -m pip install -r requirements.txt` i uruchom `python main.py`
W celu przejścia do test roomu, kliknijcie graj i TEST ROOM.
## Budowanie EXE na Windows

Polecenie `python build.py` tworzy `dist/PWI-Runner.exe` z bieżącym ustawieniem `DEBUG`

## Przykłady

W folderze [Development](Development) macie:

- [TestRoom](Development/testRoom.py) przykładowy poziom, rozmieszczenie ścian, napisów itp.
- [Blob](Development/blob.py) ruszający się npc ginący po skoku na niego

## Zapis gry

Dane zapisują się w [data.json](data.json), zapis obsługuje [pamiec.py](Funkcje/pamiec.py)
