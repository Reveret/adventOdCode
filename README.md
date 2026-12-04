# Advent of Code

Persönliche Lösungen für [Advent of Code](https://adventofcode.com/).

## Voraussetzungen

- Python 3.11 oder neuer
- ein Advent-of-Code-Account

## Installation

Virtuelle Umgebung anlegen und Abhängigkeiten installieren:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

Unter Windows kann die virtuelle Umgebung so aktiviert werden:

```powershell
.venv\Scripts\activate
```

## Advent-of-Code-Session einrichten

Die Inputs sind benutzerspezifisch. Der Abruf verwendet deshalb das
Session-Cookie deines Advent-of-Code-Logins. Das Cookie heißt `session` und
kann in den Entwicklerwerkzeugen des Browsers unter den Cookies von
`adventofcode.com` gefunden werden.

Für einen einzelnen Aufruf kann es als Umgebungsvariable gesetzt werden:

```bash
export AOC_SESSION="DEIN_SESSION_COOKIE"
```

Alternativ kann es dauerhaft lokal in dieser Datei gespeichert werden:

```text
~/.config/aocd/token
```

Die Datei darf niemals in Git eingecheckt oder mit anderen geteilt werden.
Das Session-Cookie funktioniert wie ein Passwort. `advent-of-code-data`
verwendet dieses Cookie außerdem zum lokalen Caching der bereits geladenen
Inputs.

## Lösungen ausführen

Der Runner lädt den Input für das angegebene Jahr und den Tag und ruft danach
beide Lösungsteile auf:

```bash
python -m aoc.runner 2026 1
```

Beide Teile eines Advent-of-Code-Tages verwenden denselben Input. Die Datei
`solutions/y2026/day01.py` enthält aktuell nur das Grundgerüst:

```python
def part1(data: str) -> int | None:
    ...


def part2(data: str) -> int | None:
    ...
```

Die eigentliche Logik kann am Tag der Veröffentlichung ergänzt werden. Der
Input wird als Text übergeben; `data.splitlines()` ist für viele Aufgaben ein
guter Ausgangspunkt.

## Einen weiteren Tag anlegen

Für Tag 2 im Jahr 2026:

```text
solutions/y2026/day02.py
```

```python
def part1(data: str) -> int | None:
    return ...


def part2(data: str) -> int | None:
    return ...
```

Danach kann die Lösung genauso gestartet werden:

```bash
python -m aoc.runner 2026 2
```

Für ein anderes Jahr wird ein neues Paket angelegt, zum Beispiel
`solutions/y2027/day01.py`.

## Tests

Tests werden mit `pytest` ausgeführt:

```bash
pytest
```

Die Tests für eine Lösung sollten die Beispiele aus der Aufgabenbeschreibung
verwenden und `part1` sowie `part2` direkt testen, ohne das Netzwerk zu
verwenden.
