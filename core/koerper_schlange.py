"""Die Schlange der Koerper-Abfragen im Speicher (Bauplan analysen/bauplan_koerper_rueckstau.md, Stufe KR1 Punkt 1).

HERKUNFT: Konzept analysen/konzept_koerper_rueckstau.md, Abschnitte 4.1 bis 4.6. Der Eigentuemer 28.11.2026 09:34:41:
„Es muss also analog dem anderen ein Backlog geben, das auch dargestellt wird.“ Vorher startete jede Koerper-Abfrage
einen eigenen Faden und verfiel, wenn sie in 180 Sekunden keinen Hintergrundplatz bekam.

ZWECK: Jede Koerper-Abfrage wartet hier, bis der eine Abarbeiter des Dienstes (verifyd.Service._koerper_runde) sie
nimmt. Das Modul haelt nur Zustand: Eintraege, Auswahl, Dedup, Altern, Zaehler und Stand fuer /health. Es rechnet nicht,
liest keine Datei und fragt kein Netz.

DIE SCHLOSSREGEL (Konzept 4.2): jede Methode nimmt das private Schloss selbst, kein Aufrufer haelt es, und unter ihm
geschieht nichts ausser Speicher. So wartet die Analyse, die unter ihrer Klammer einreiht, nie auf den Abarbeiter, eine
Datei oder das Netz. Die Probe tools/proben/e3_152_koerper_schlange.py prueft das am Syntaxbaum (nur threading und time).

REIHENFOLGE (Entscheid E2): zuerst Eintraege „auf Wunsch“ (Nachanalyse eines Durchgangs), dann das Ereignis mit dem
juengsten Beginn. ALTER (Entscheide E3 und F7): ein Eintrag, der laenger als ALTER_MAX_S in der Schlange wartet, wird
ausgetragen; gezaehlt ab dem Einreihen, nicht ab dem Ereignisbeginn. NEUSTART (Entscheid E1): nichts auf der Platte,
ein Neustart leert die Schlange.

EHRLICHE GRENZEN: die Schlange hat keinen Mengendeckel, das Alter begrenzt sie (Konzept 4.6); Auswahl und Pflege gehen je
Aufruf einmal durch die ganze Schlange.
"""
import threading

# Entscheid E3 (Eigentuemer 01.12.2026 12:01:18) und F7 (03.12.2026 08:37:22, „Ja, ab Einreihen“): 24 Stunden ab dem
# Einreihen, feste Groesse an dieser einen Stelle, keine Einstellung.
ALTER_MAX_S = 24 * 3600

# Worauf der Abarbeiter wartet (/health `wartet_auf`, Konzept 4.7).
WARTE_DRAWER = "drawer"
WARTE_POSE = "pose_model"
WARTE_LERNLAUF = "learning_run"
WARTE_FRIGATE = "frigate"
WARTE_SLOT = "slot"
WARTE_PAUSE = "pause"

# Ergebnisse eines Laufs (Tabelle 4.4 des Konzepts) und das Ende „zurueck“ von abschliessen.
ERLEDIGT = "erledigt"
AUFGEGEBEN = "aufgegeben"
KEIN_PLATZ = "kein_platz"
KEINE_BILDER = "keine_bilder"
FEHL_FRIGATE = "fehl_frigate"
FEHL_ANTWORT = "fehl_antwort"
ZURUECK = "zurueck"


def _vereinigen(alt, neu_entry, auf_wunsch, nachhol):
    """Einen Anstoss in einen vorhandenen Eintrag derselben Kennung uebernehmen (Regeln von einreihen); nur unter dem
    Schloss der Schlange gerufen. -> None"""
    alt["entry"] = neu_entry
    alt["auf_wunsch"] = alt["auf_wunsch"] or auf_wunsch
    alt["nachhol"] = alt["nachhol"] and nachhol


class Schlange:
    """Die Schlange der Koerper-Abfragen (Kopf des Moduls); thread-sicher, jede Methode nimmt ihr Schloss selbst."""

    def __init__(self):
        self._schloss = threading.Lock()
        self._wartend = {}                    # Kennung -> Eintrag
        self._in_arbeit = None                # der Eintrag, den nehmen zuletzt herausgab
        self._zaehler = {"erledigt": 0, "aufgegeben": 0, "zu_alt": 0, "verworfen": 0}
        self._warten = (None, None)           # (Grund, seit)
        self._schritt = (None, None)          # (Name, seit)

    def einreihen(self, eid, entry, nachhol, jetzt):
        """Eine Abfrage einreihen; wartet die Kennung schon, ersetzt die neue Akte-Zeile die alte, auf_wunsch alt oder neu,
        nachhol alt und neu, Zaehler und Zeit des Einreihens bleiben. -> None"""
        e = entry or {}
        beginn = e.get("start") or e.get("ts") or jetzt
        with self._schloss:
            alt = self._wartend.get(eid)
            if alt is not None:
                _vereinigen(alt, entry, bool(nachhol), nachhol)
                return
            self._wartend[eid] = {"eid": eid, "beginn": beginn, "eingereiht": jetzt, "auf_wunsch": bool(nachhol),
                                  "nachhol": nachhol, "frigate": 0, "antwort": 0, "entry": entry}

    def nehmen(self):
        """Den Eintrag mit dem groessten Schluessel (auf_wunsch, Ereignisbeginn) herausnehmen und als „in Arbeit“ merken.
        -> Eintrag (dict, nur lesen) oder None bei leerer Schlange"""
        with self._schloss:
            if not self._wartend:
                return None
            eid = max(self._wartend, key=lambda k: (self._wartend[k]["auf_wunsch"], self._wartend[k]["beginn"]))
            self._in_arbeit = self._wartend.pop(eid)
            return self._in_arbeit

    def abschliessen(self, eintrag, ergebnis, frigate_max, antwort_max):
        """Den Eintrag in Arbeit nach dem Ergebnis abschliessen (Tabelle 4.4); zurueck vereinigt ihn mit einem inzwischen
        neuen derselben Kennung. -> ZURUECK, ERLEDIGT oder AUFGEGEBEN"""
        if ergebnis not in (ERLEDIGT, AUFGEGEBEN, KEIN_PLATZ, KEINE_BILDER, FEHL_FRIGATE, FEHL_ANTWORT):
            raise ValueError(f"unknown body query result {ergebnis!r}")    # Programmierfehler des Aufrufers, laut
        with self._schloss:
            if self._in_arbeit is eintrag:
                self._in_arbeit = None
            ende = ergebnis if ergebnis in (ERLEDIGT, AUFGEGEBEN) else ZURUECK
            if ergebnis in (FEHL_FRIGATE, FEHL_ANTWORT):
                feld, grenze = ("frigate", frigate_max) if ergebnis == FEHL_FRIGATE else ("antwort", antwort_max)
                eintrag[feld] += 1
                ende = ZURUECK if eintrag[feld] < grenze else AUFGEGEBEN
            if ende != ZURUECK:
                self._zaehler[ende] += 1
                return ende
            neu = self._wartend.get(eintrag["eid"])
            if neu is not None:
                _vereinigen(eintrag, neu["entry"], neu["auf_wunsch"], neu["nachhol"])
            self._wartend[eintrag["eid"]] = eintrag
            return ZURUECK

    def altern(self, jetzt):
        """Alle wartenden Eintraege austragen, die vor jetzt - ALTER_MAX_S eingereiht wurden (F7), ueber die ganze
        Schlange. -> Zahl der ausgetragenen Eintraege"""
        grenze = jetzt - ALTER_MAX_S
        with self._schloss:
            alt = [k for k, e in self._wartend.items() if e["eingereiht"] < grenze]
            for k in alt:
                del self._wartend[k]
            self._zaehler["zu_alt"] += len(alt)
            return len(alt)

    def verwerfen(self):
        """Alle wartenden Eintraege ausser denen auf Wunsch verwerfen (Entscheid E6).
        -> Zahl der verworfenen Eintraege"""
        with self._schloss:
            weg = [k for k, e in self._wartend.items() if not e["auf_wunsch"]]
            for k in weg:
                del self._wartend[k]
            self._zaehler["verworfen"] += len(weg)
            return len(weg)

    def warten(self, grund, jetzt):
        """Den Wartegrund setzen (derselbe Grund behaelt seine Zeit, None beendet ihn).
        -> der vorige Grund oder None"""
        with self._schloss:
            vorher = self._warten[0]
            if grund != vorher:
                self._warten = (grund, jetzt if grund is not None else None)
            return vorher

    def schritt(self, name, jetzt):
        """Den laufenden Schritt des Abarbeiters setzen (None beendet ihn).
        -> None"""
        with self._schloss:
            self._schritt = (name, jetzt if name is not None else None)

    def anzahl(self):
        """Wie viele Eintraege warten, samt dem in Arbeit.
        -> int"""
        with self._schloss:
            return len(self._wartend) + (self._in_arbeit is not None)

    def stand(self, jetzt):
        """Der Stand fuer /health (Konzept 4.7); aeltester_s ab dem Einreihen, der Eintrag in Arbeit zaehlt mit.
        -> dict wartend, in_arbeit, aeltester_s, zaehler, wartet_auf, wartet_seit_s, schritt, schritt_seit_s"""
        with self._schloss:
            alle = list(self._wartend.values()) + ([self._in_arbeit] if self._in_arbeit is not None else [])
            aeltester = min((e["eingereiht"] for e in alle), default=None)
            (grund, seit), (name, ab) = self._warten, self._schritt
            return {"wartend": len(self._wartend), "in_arbeit": int(self._in_arbeit is not None),
                    "aeltester_s": round(max(0.0, jetzt - aeltester), 1) if aeltester is not None else 0.0,
                    "zaehler": dict(self._zaehler), "wartet_auf": grund,
                    "wartet_seit_s": round(max(0.0, jetzt - seit), 1) if seit is not None else None,
                    "schritt": name, "schritt_seit_s": round(max(0.0, jetzt - ab), 1) if ab is not None else None}
