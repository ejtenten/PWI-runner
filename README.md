# PWI-runner
Project for PWI @ UWr

## Uruchomienie

```bash
python -m pip install -r requirements.txt
python Poziomy/testRoom.py
```

`A` i `D` lub strzałki w lewo i w prawo sterują ruchem, a `W`, strzałka w górę lub spacja wywołują skok. `F4` i `F11` przełączają pełny ekran, a `Esc` zamyka pokój testowy.

## Pokoje i elementy

- `Poziomy/testRoom.py` uruchamia pokój testowy z graczem, podłogą, ścianami i bloczkiem do przeskoczenia.
- `Menu.py` oraz `Poziomy/poziom1.py`, `Poziomy/poziom2.py` i `Poziomy/poziom3.py` są pustymi plikami na dalsze prace.
- `Funkcje/controls.py` obsługuje skróty okna i dopasowuje obraz do ekranu.
- `Funkcje/player.py` udostępnia `Player`. Poziom tworzy obiekt, wywołuje `update(dt, klawisze, przeszkody)` i rysuje gracza przez `draw(ekran)`. `dt` podaje się w sekundach, a przeszkody to obiekty `pygame.Rect`.
- `Funkcje/Wall.py` udostępnia `Wall(x, y, width, height)` do budowy podłóg, ścian i platform. Pokój rysuje bloczki i przekazuje ich prostokąty do gracza jako przeszkody.

`Player((100, 386))` umieszcza stopy gracza w punkcie `(100, 386)` i ładuje animacje z `Sprites/Player`. Parametr `animations` pozwala podmienić stany `idle`, `run`, `jump` lub `fall`. Każda klatka to para `(powierzchnia, czas_w_sekundach)` z postacią zwróconą w prawo.
