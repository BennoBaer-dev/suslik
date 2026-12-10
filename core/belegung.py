"""core/belegung — wie viel Platz die Daten je Art belegen, fuer die Tabelle „What uses the space" der Seite System.

Herkunft: Bauplan analysen/bauplan_plattenbelegung.md, Stufe PB2 Punkt 1 (Wunsch eines Nutzers, offene Liste O1629).
Zweck: ein Durchgang mit os.scandir je Ort summiert die Dateigroessen und zaehlt die Dateien; Verweisen innerhalb des
Ordners folgt er nicht, ein Ort, der selbst ein Verweis ist, wird gemessen. Ein Ordner, den es nicht gibt, zaehlt als
leer; was waehrend des Durchgangs verschwindet, wird uebergangen. Jeder andere Lesefehler macht nur die Zeile, zu der
der Ort gehoert, zu „nicht gemessen" (None) und ist eine WARNING-Zeile mit Zeile, Fehlerklasse und Grund, ohne Pfad:
im Archiv des Personenordners tragen Ordner die Namen von Personen (Pruefung des Baus PB2, Codex B2).
Die Orte kennt der Aufrufer (Dienst, `Service.disk_usage_measure`); dieses Modul kennt keinen Pfad der Daten.
Ehrliche Grenzen: gezaehlt werden Dateigroessen, nicht die belegten Bloecke; ein Verweis zaehlt weder als Datei noch
als Ordner; liegen zwei Orte einer Zeile ineinander, zaehlt der innere doppelt.
"""
import os
import time

from core import logbuch as _logbuch

_log = _logbuch.logger(__name__)


def tree_size(path):
    """Summiert die Dateigroessen unter einem Ordner in einem Durchgang mit os.scandir; Verweisen innerhalb des Ordners
    folgt er nicht, ist `path` selbst ein Verweis, wird sein Ziel gemessen.
    -> (Bytes, Dateizahl); ein fehlender Ordner ergibt (0, 0); jeder andere Lesefehler wirft OSError"""
    total = files = 0
    stack = [path]
    while stack:
        try:
            entries = os.scandir(stack.pop())
        except FileNotFoundError:
            continue                              # fehlt, oder waehrend des Durchgangs verschwunden
        with entries:
            for entry in entries:
                try:
                    if entry.is_dir(follow_symlinks=False):
                        stack.append(entry.path)
                    elif entry.is_file(follow_symlinks=False):
                        total += entry.stat(follow_symlinks=False).st_size
                        files += 1
                except FileNotFoundError:
                    continue                      # waehrend des Durchgangs verschwunden
    return total, files


def measure(rows):
    """Misst benannte Zeilen, je Zeile eine Folge von Orten; ein Lesefehler trifft nur seine Zeile (WARNING).
    -> {Name: {"bytes": int|None, "files": int|None, "seconds": float}} in der Reihenfolge von rows"""
    result = {}
    for name, places in rows.items():
        t0 = time.monotonic()
        total = files = 0
        try:
            for place in places:
                size, count = tree_size(place)
                total += size
                files += count
        except OSError as e:
            # ohne Pfad und ohne str(e): beide tragen den Pfad, und der kann einen Personennamen enthalten
            _log.warning(f"disk usage: row {name} not measured "
                         f"({type(e).__name__}: {getattr(e, 'strerror', None) or 'not readable'})")
            total = files = None
        result[name] = {"bytes": total, "files": files, "seconds": time.monotonic() - t0}
    return result
