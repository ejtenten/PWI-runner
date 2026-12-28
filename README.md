# PWI-runner

Gra platformowa tworzona na zajęcia z PWI na UWr.

## Uruchomienie

Zainstaluj zależności przez `python -m pip install -r requirements.txt` i uruchom `python main.py`. Na początku [main.py](main.py) ustaw `DEBUG = True` dla pokoju testowego lub `DEBUG = False` dla menu (wymaga klasy `Menu` w `Menu.py`).

Pokój możesz też uruchomić bezpośrednio w IDE lub przez `python Development/testRoom.py`, niezależnie od `DEBUG`.

Ruch — A/D lub strzałki. Skok — W, ↑ lub Spacja. F4/F11 przełącza pełny ekran, Esc zamyka pokój.

## Budowanie EXE na Windows

Zainstaluj PyInstaller przez `python -m pip install pyinstaller`, potem uruchom `python build.py`. Plik `dist/PWI-Runner.exe` zachowuje tryb `DEBUG` z chwili budowania. Przy `False` pomija folder `Development`.

## Przykłady

W folderze [Development](Development) znajdziesz przykłady, z których możesz się nauczyć, jak tworzyć poziomy i przeciwników.

- [TestRoom](Development/testRoom.py) pokazuje, jak rozmieścić platformy, gracza i przeciwników.
- [Blob](Development/blob.py) pokazuje, jak zaprogramować ruch przeciwnika i jego [animacje](Development/Sprites/Blob).

## Zapis gry

Postęp przechowuje [data.json](Funkcje/data.json), a zapis obsługuje [pamiec.py](Funkcje/pamiec.py). Pokój testowy nie zmienia postępu.
