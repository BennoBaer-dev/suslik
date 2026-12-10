"""core/lernlauf — Zustand des Anlern-Laufs (E1, Lern-Bauplan; Konzept §3-§6).

Zwei Persistenzen, beide unter <data_dir>/state/:
  lernlauf.json  EIN Lauf-Zustand (Wizard-Parameter, Phase, Fortschritts-Zaehler,
                 Resume-Punkt) — atomar geschrieben (tmp+fsync+rename, das
                 placement.json-/Store-Muster), damit ein Absturz nie einen halben
                 Zustand hinterlaesst.
  anker.jsonl    Anker-Datensaetze (Konzept §5, VOLLSTAENDIGES Schema) — JSONL;
                 jeder Datensatz wird VOR dem Schreiben validiert (ein
                 Schema-Drift faellt sofort, nicht erst beim Leser). Seit E4a
                 gibt es GENAU EINEN Update-Weg fuer Einzel-Saetze
                 (anker_aktualisieren, in place + atomar + store_lock) — die
                 Benennung ist der erste Read-Modify-Write-Schreiber dieses
                 Stores (Widerleger-MUSS 01.08.).

Kontrakt wie auftritte.py: reine Funktionen, Pfade/Daten als Parameter, kein
Dienst-Import. KEINE anlagenspezifischen Konstanten (Allgemeinheits-Wache §2.4b) —
Schwellen/Benchmarks kommen vom Aufrufer aus Config/Messung.
"""
import errno
import json
import re
import time
import os
import shutil
import tempfile

SCHEMA_VERSION = 1

# Konzept §3: die Phasen-Kette des Laufs (P2b/Anzeige haengt sich hieran).
PHASEN = ("vorbereitung", "ernte", "anker", "benennung", "neben_ansichten",
          "ganzkoerper", "uebernahme", "fertig")

# .509 (Feldbefund 06.09.): der HALT. Endet der Ernte-Thread aus einem anderen
# Grund als regulaerem Abschluss oder Nutzer-Abbruch, schreibt er als letzte
# Handlung diesen Phasenwert mit Grund und Stand — vorher blieb „ernte" stehen
# und der Wizard zeigte „running" ohne dass noch jemand rechnete.
#
# WARUM ER NICHT IN `PHASEN` STEHT (bewusster Entscheid, nicht Vergesslichkeit):
# `PHASEN` ist die ETAPPEN-KETTE — Reihenfolge, Fortschritts-Anteil, Haken je
# Zeile haengen daran (routes/lernwizard). `unterbrochen` ist keine neunte
# Etappe, sondern ein Halt IN einer; in der Kette wuerde er eine Zeile
# „Interrupted" hinter „Done" erzeugen und jeden Lauf, der ihn erreicht, als
# „alle Etappen durch" ausweisen. Die Etappe, in der es passierte, steht
# stattdessen im Zustand (`unterbrochen_in`).
# Geprueft wird deshalb gegen `PHASEN_ALLE` (Kette + Halt) — EINE Quelle, aus
# der Kette abgeleitet, kein zweites Phasen-Literal (K3-Regel). Wer die Kette
# durchlaeuft, nimmt `PHASEN`; wer einen GESPEICHERTEN Wert prueft,
# `PHASEN_ALLE`.
UNTERBROCHEN = "unterbrochen"
PHASEN_ALLE = PHASEN + (UNTERBROCHEN,)

# .509 Blink-Wache (Feldbefund 06.09.): auf manchen Dateisystemen ist das
# Umbenennen der Zustandsdatei NICHT atomar — sie fehlt fuer einen Moment,
# obwohl niemand sie geloescht hat. Drei Feld-Laeufe endeten deshalb 39/72/39 s
# nach Erntestart als vermeintlicher Nutzer-Abbruch. Wer die Datei nicht findet,
# prueft deshalb `BLINK_VERSUCHE` mal im Abstand `BLINK_PAUSE_S` nach, bevor er
# ein Urteil faellt. Mechanik-Konstanten, keine Anlagen-Schwellen (Modul-
# Kontrakt §2.4b): der Aufrufer darf sie ueberschreiben.
BLINK_VERSUCHE = 3
BLINK_PAUSE_S = 0.3

# .509: die EXPLIZITE Abbruch-Marke. Ein Nutzer-Abbruch ist ab jetzt nicht mehr
# „die Datei ist weg" (das kann auch ein Blink oder ein Infrastruktur-Fehler
# sein), sondern diese Marke — `/lernlauf_abbruch` legt sie an, BEVOR es die
# Zustandsdatei entfernt.
ABBRUCH_MARKE = "lernlauf.abbruch"

# Konzept §5: Pflichtfelder des Anker-Datensatzes (Typ-Skelett; None = beliebiger Typ).
_ANKER_PFLICHT = {
    "anker_id": str, "person": None, "status": str, "mitglieder": list,
    "durchgaenge": list, "qualitaet": dict, "quell_videos": list,
    "pose_abdeckung": dict, "mehrdeutig": list, "ganzkoerper": list,
    "groesse_bytes": int, "lauf": dict,
    # E4a-Datengrundlage (Widerleger-MUSS 01.08.): der Cluster-Zentroid wird
    # persistiert statt verworfen — Personen-Ebenen-Dedup und U-Zuordnung
    # rechnen rein lesend. Alt-Zeilen ohne das Feld bleiben lesbar (Pruefung
    # laeuft nur am Schreibweg); das UI weist dort "duplicate check
    # unavailable" aus, nie stumm "0 Duplikate".
    "zentroid": list,
}
_MITGLIED_PFLICHT = ("event", "datei", "t", "kamera", "front", "sharp", "det",
                     "kante", "pose",
                     # E4a: physischer Dedup-Schluessel (kamera+bbox, cross-event
                     # wie stuetz_phys) + Zeitbezug. E3a-1c (Bauplan Referenz-Quelle
                     # einbauen, J1): statt des Embeddings die ref_id des Satzes —
                     # Fingerabdruck und Bild liest jeder Leser ueber core/refquelle
                     # (fingerabdruecke/mit_fingerabdruecken unten); `datei` traegt
                     # seitdem dieselbe ref_id als Kennung des Mitglieds.
                     "bbox", "ts", "ref_id")
ANKER_STATUS = ("unbenannt", "benannt", "uebernommen", "verworfen")

# E4a Namens-Ebene (Widerleger-MUSS): EINZIGE Namensquelle des Projekts —
# anlernen/verifyd ziehen bei ihrer naechsten Anfassung hierher nach, kein
# fuenftes Streu-Regex. Normalform: trimmen + Mehrfach-Leerzeichen buendeln.
# .369 (Tester-Fund 29.08., Feldtester A): DIESES Modul fuehrte ein EIGENES, strengeres
# Namensmuster — ohne Apostroph und ohne Klammern. Die zentrale Fassung in
# core.registry erlaubt beides ausdruecklich ("O'Neill", "Anna (Nachbarin)"), weil
# echte Namen so aus dem Frigate-Import kommen. Folge des Auseinanderlaufens: eine
# Person mit Apostroph im Nachnamen liess sich im Lernlauf nicht benennen
# (/lernlauf/benennen antwortete "name invalid"), und ein trotzdem gesetzter Name
# machte den Anker-Satz fuer die Wache ungueltig ("status benannt aber person
# leer/ungueltig") — die Bilder verschwanden aus der Ansicht. Betroffen war beim
# Tester genau eine von 31 Personen, naemlich die mit dem Apostroph.
# Jetzt EINE Quelle. Der Alias bleibt, damit bestehende Aufrufer nichts merken.
from core.registry import PERSON_RE as _REGISTRY_PERSON_RE
from core.registry import LAUF_ID_RE as _REGISTRY_LAUF_ID_RE      # is_face_run_id (Bauplan plattenbelegung PB1)
from core import logbuch as _logbuch
_log = _logbuch.logger(__name__)
PERSON_RE = rf"^{_REGISTRY_PERSON_RE}$"


def person_norm(s):
    return " ".join(str(s or "").split())


def _pfad(data_dir, name):
    return os.path.join(data_dir, "state", name)


DURCHSUCHT_DATEI = "lernlauf_durchsucht.jsonl"


def durchsucht_merken(data_dir, eid, ausgang):
    """.262 Fortsetzungs-Suche (User 17.08.: '5 x 100 statt 1 x 500'): jedes
    geerntete Event dauerhaft vermerken (ok UND fehler — ein Clip, der heute
    stallt/fehlt, ist morgen erst recht weg). 'Weiter zurueck'-Laeufe
    ueberspringen vermerkte Events und wandern so je Lauf tiefer in die
    Vergangenheit. Ueberlebt Lauf-Loeschungen BEWUSST: der Zweck ist das
    Gedaechtnis, nicht der Lauf."""
    p = _pfad(data_dir, DURCHSUCHT_DATEI)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "a", encoding="utf-8") as f:
        f.write(json.dumps({"eid": str(eid), "ausgang": str(ausgang),
                            "ts": round(time.time(), 1)},
                           ensure_ascii=False) + "\n")
        f.flush()


def durchsucht_lesen(data_dir):
    """-> (set der vermerkten Event-IDs, unlesbare Zeilen GEZAEHLT — nie
    still verworfen, aber der Lauf scheitert nicht an einer kaputten Zeile:
    schlimmstenfalls wird ein Event erneut durchsucht, nie eines verloren)."""
    p = _pfad(data_dir, DURCHSUCHT_DATEI)
    eids, kaputt = set(), 0
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            for z in f:
                if not z.strip():
                    continue
                try:
                    eids.add(str(json.loads(z)["eid"]))
                except Exception:
                    kaputt += 1
    return eids, kaputt


def lauf_abgeschlossen(lauf):
    """Abschluss-Kriterium des Face-Lernlaufs — ZENTRALE QUELLE (.125, Review-
    MUSS): 'fertig' steht zwar in PHASEN, wird vom Lernlauf aber nie geschrieben;
    abgeschlossen heisst real: Anker-Phase durch (Status 'anchors ready …' oder
    'anchors: none …'). Zweit-Nutzer desselben Kriteriums (verifyd-Neustart-Gate
    ~4883, lernwizard-Phasenleiste :158) ziehen bei ihrer naechsten Anfassung
    hierher nach — nie lokal nachbauen (QS-Ebenen-Regel: kein Streu-Literal).

    .509: ein `unterbrochen`-Lauf ist ausdruecklich NICHT abgeschlossen — er
    wartet auf „Resume" oder auf den Abbruch-Knopf und blockt bis dahin
    (gewollt) einen neuen Lauf."""
    if not lauf:
        return False
    if lauf.get("phase") == "fertig":
        return True
    st = str((lauf.get("fortschritt") or {}).get("status", ""))
    return (lauf.get("phase") == "anker"
            and st.startswith(("anchors ready", "anchors: none")))


def lauf_lesen(data_dir):
    """Lauf-Zustand oder None (kein Lauf). Kaputte Datei -> None + Fehlertext
    (der Aufrufer entscheidet laut; NIE stilles Weiterlaufen auf halbem Zustand).

    WER AUS DEM `None` AUF „ABGEBROCHEN" SCHLIESST, nimmt seit .509
    `lauf_lesen_geduldig` — auf manchen Dateisystemen fehlt die Datei fuer
    einen Moment, ohne dass jemand sie geloescht hat (s. Kopf BLINK_VERSUCHE)."""
    p = _pfad(data_dir, "lernlauf.json")
    if not os.path.exists(p):
        return None, None
    try:
        with open(p, encoding="utf-8") as f:
            d = json.load(f)
        if d.get("schema") != SCHEMA_VERSION:
            return None, f"lernlauf.json schema {d.get('schema')!r} != {SCHEMA_VERSION}"
        if d.get("phase") not in PHASEN_ALLE:
            return None, f"unbekannte phase {d.get('phase')!r}"
        return d, None
    except OSError as e:
        # .509 Review-MUSS (gemessen 06.09.): zwischen `os.path.exists` und
        # `open` liegt ein zweiter Syscall. Faellt das Blink-Fenster GENAU
        # dazwischen, wirft `open` ENOENT — und das ist „Datei fehlt", nicht
        # „Datei kaputt". Als FEHLERTEXT kippte es jede Geduld: die geduldigen
        # Leser kehren bei einem Fehler sofort zurueck, der Ernte-Koordinator
        # stoppte mit `art="fehler"`, und weil das kein `infra` ist, fuhr auch
        # der Auto-Resume nicht an. Gemessen: 75 solche Treffer auf 1,9 Mio
        # Leseversuche, mit Dauerblinker 1013 „unlesbar" gegen 120 „fehlt" —
        # ein harter Fehl-Stopp pro langem Lauf.
        if isinstance(e, FileNotFoundError) or e.errno == errno.ENOENT:
            return None, None
        return None, f"{type(e).__name__}: {e}"
    except Exception as e:
        _logbuch.swallowed(_log, _logbuch.WARNING, "returning (None, f'{type(e).__name__}: {e}')")
        return None, f"{type(e).__name__}: {e}"


def lauf_lesen_geduldig(data_dir, versuche=BLINK_VERSUCHE,
                        pause_s=BLINK_PAUSE_S, melde=None, mit_lock=False):
    """Wie `lauf_lesen`, aber ein einzelner leerer MOMENT ist kein Urteil
    (.509, Feldbefund 06.09.): fehlt die Datei, wird bis zu `versuche` mal im
    Abstand `pause_s` nachgeprueft. `melde(versuch, versuche)` wird GENAU
    EINMAL je Vorfall gerufen (beim ersten Nachschlag) — daraus entsteht die
    Log-Zeile, an der ein Nutzer-Log spaeter die Haeufigkeit zeigt.

    Ein UNLESBARER Inhalt wird nicht wiederholt: der ist ein echter Befund und
    kommt sofort als Fehlertext zurueck. Wiederholt wird nur das FEHLEN.
    -> (zustand, fehler) wie lauf_lesen; (None, None) heisst: die Datei fehlt
    auch nach allen Nachpruefungen.

    `mit_lock=True` (.509 Review-MUSS, der ROBUSTE Weg): unter `store_lock`
    lesen. ALLE produktiven Schreiber halten es waehrend ihres
    tmp+fsync+rename, und der Abbruch loescht darunter — ein Leser mit Lock
    kann das Blink-Fenster eines fremden Renames damit by construction nicht
    mehr beobachten; die Nachpruefungen bleiben als Rueckfall fuer echte
    Fremd-Effekte. VORSICHT, deshalb NICHT der Default: `store_lock` nimmt je
    Aufruf einen frischen fd, ein zweites LOCK_EX aus demselben Thread waere
    ein Deadlock. Nur aus Wegen setzen, die das Lock nachweislich nicht schon
    halten (heute: der Ernte-Koordinator und seine Lebensprobe)."""
    import contextlib as _cl
    with (store_lock(data_dir) if mit_lock else _cl.nullcontext()):
        for i in range(int(versuche) + 1):
            zustand, fehler = lauf_lesen(data_dir)
            if zustand is not None or fehler:
                return zustand, fehler
            if i >= int(versuche):
                break
            if i == 0 and melde:
                melde(1, int(versuche))
            time.sleep(float(pause_s))
    return None, None


def lauf_fortschreiben_geduldig(data_dir, updates, versuche=BLINK_VERSUCHE,
                                pause_s=BLINK_PAUSE_S, melde=None,
                                abbruch=None):
    """`lauf_fortschreiben` mit der Blink-Wache aus `lauf_lesen_geduldig` —
    fuer die Schreiber im Ernte-Weg, die aus einem `None` bisher „abgebrochen"
    schlossen. Die Nachpruefung laeuft INNERHALB von store_lock: wer wirklich
    abbricht, haelt dasselbe Lock und kommt danach dran, nie mittendrin.

    `abbruch` ist die (g)-Wache: eine Funktion, die True sagt, sobald der Lauf
    gestoppt wurde. Sie wird VOR jedem Versuch UND unmittelbar vor dem Schrieb
    gefragt — sonst schriebe ein Aufruf, der beim Wegblinken der Datei ins
    Warten geriet, hinterher doch noch „laeuft" in eine inzwischen
    zurueckgekehrte Datei. Genau das war der Wizard-Zombie.
    -> neuer Zustand oder None (Datei fehlt dauerhaft oder Lauf gestoppt)."""
    with store_lock(data_dir):
        for i in range(int(versuche) + 1):
            if abbruch and abbruch():
                return None
            zustand, fehler = lauf_lesen(data_dir)
            if zustand is not None or fehler:
                if abbruch and abbruch():
                    return None
                return _fortschreiben_ungeschuetzt(data_dir, updates)
            if i >= int(versuche):
                return None
            if i == 0 and melde:
                melde(1, int(versuche))
            time.sleep(float(pause_s))
    return None


def abbruch_marke_setzen(data_dir, lauf_id):
    """Nutzer-Abbruch EXPLIZIT machen (.509): die Marke wird geschrieben, BEVOR
    `/lernlauf_abbruch` die Zustandsdatei entfernt. Der Ernte-Koordinator
    unterscheidet daran „der Nutzer wollte das" von „die Datei ist weg,
    obwohl niemand sie geloescht hat". Atomar wie jeder Zustands-Schrieb."""
    p = _pfad(data_dir, ABBRUCH_MARKE)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(p), prefix=".abbruch-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump({"ts": round(time.time(), 1),
                       "lauf_id": str(lauf_id or "")}, f, ensure_ascii=False)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, p)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)
    return p


def abbruch_marke_lesen(data_dir, lauf_id=None):
    """Die Marke dieses Laufs oder None. Eine Marke OHNE lauf_id gilt fuer
    jeden Lauf (sie entstand, als der Zustand nicht mehr lesbar war); eine
    Marke mit fremder lauf_id gilt NICHT — sonst risse der Abbruch von gestern
    den Lauf von heute mit. Unlesbar = keine Marke: der Zweifelsfall darf nie
    als Nutzer-Abbruch durchgehen, dann lieber `unterbrochen` mit Grund."""
    p = _pfad(data_dir, ABBRUCH_MARKE)
    if not os.path.exists(p):
        return None
    try:
        with open(p, encoding="utf-8") as f:
            d = json.load(f)
    except Exception:
        _logbuch.swallowed(_log, _logbuch.WARNING, "returning None")
        return None
    m_id = str((d or {}).get("lauf_id") or "")
    if lauf_id is not None and m_id and m_id != str(lauf_id):
        return None
    return d


def abbruch_marke_raeumen(data_dir):
    """Alte Marke wegnehmen (neuer Lauf, Koordinator-Start, Wiederaufnahme) —
    idempotent. -> True, wenn wirklich eine lag."""
    p = _pfad(data_dir, ABBRUCH_MARKE)
    try:
        os.remove(p)
        return True
    except OSError:
        return False


def _stand_aus_fortschritt(f):
    """„12/672" aus der Fortschritts-Zeile -> {"n": 12, "m": 672} | None.
    .509 Review-SOLL: der HALT soll den Stand von JETZT nennen. Bis eben gab
    ihn nur EINE der sieben Aufrufstellen mit, und `unterbrochen_schreiben`
    liess ohne ihn den alten stehen — nach einem Resume behauptete die
    Kopfzeile „interrupted after 29 of 672", waehrend die Zaehlerzeile
    darunter 312/672 zeigte (und genau an dieser Zahl haengt die Entscheidung
    Resume/Abbruch)."""
    try:
        n, m = str((f or {}).get("event") or "").split("/", 1)
        return {"n": int(n.strip()), "m": int(m.strip())}
    except (ValueError, AttributeError):
        return None


def unterbrochen_schreiben(data_dir, grund, stand=None, rueckfall=None,
                           versuche=BLINK_VERSUCHE, pause_s=BLINK_PAUSE_S,
                           melde=None, lauf_id=None, auto_resume_faehig=None):
    """Der Lauf haelt an, ohne fertig zu sein und ohne dass der Nutzer
    abgebrochen hat (.509 (b), Zombie-Riegel): phase -> `unterbrochen`, mit
    `grund` (englischer Kurztext) und `stand` (dict {n, m}). Vorher blieb in
    genau diesem Fall `phase: ernte` stehen und der Wizard zeigte „running"
    ohne dass noch ein Thread rechnete.

    Fehlt die Datei dauerhaft (der Infrastruktur-Fall), wird sie aus
    `rueckfall` NEU angelegt — das ist der EINZIGE Weg, auf dem der
    Ernte-Thread nach einem Stopp noch schreibt (Auftrag (g)); ohne ihn
    haette der Lauf gar keinen Zustand mehr, den ein Nutzer fortsetzen kann.

    `lauf_id` (.509 Review-SOLL) ist die ID, DEREN Halt geschrieben werden
    soll. Steht in der Datei inzwischen ein ANDERER Lauf, wird nichts
    geschrieben (-> None): der Aufrufer ist u. a. der Zweig „die
    Zustandsdatei gehoert jetzt einem anderen Lauf" — der haette den neuen,
    gesunden Lauf angehalten. None = kein Abgleich (Alt-Verhalten).
    -> der geschriebene Zustand oder None (kein Zustand und kein Rueckfall,
    unlesbar, oder fremder Lauf)."""
    with store_lock(data_dir):
        zustand = None
        for i in range(int(versuche) + 1):
            zustand, fehler = lauf_lesen(data_dir)
            if zustand is not None:
                break
            if fehler:                 # unlesbar: nie ueberschreiben, nur melden
                return None
            if i >= int(versuche):
                break
            if i == 0 and melde:
                melde(1, int(versuche))
            time.sleep(float(pause_s))
        if zustand is not None and lauf_id is not None:
            _da = str(zustand.get("lauf_id") or "")
            if _da and _da != str(lauf_id):
                return None            # fremder Lauf: nie stempeln
        if zustand is None:
            if not rueckfall:
                return None
            zustand = dict(rueckfall)
        if not stand:
            # Ohne mitgegebenen Stand den aus der Fortschritts-Zeile nehmen —
            # sonst bliebe der (womoeglich vor-Resume-alte) alte stehen.
            stand = _stand_aus_fortschritt(zustand.get("fortschritt"))
        vorher = zustand.get("phase")
        zustand["phase"] = UNTERBROCHEN
        # In WELCHER Etappe es passierte — die Anzeige-Kette braucht das
        # (`unterbrochen` ist keine Etappe, sondern ein Halt in einer).
        zustand["unterbrochen_in"] = (vorher if vorher in PHASEN
                                      else zustand.get("unterbrochen_in") or "ernte")
        zustand["grund"] = str(grund)
        zustand["unterbrochen_ts"] = round(time.time(), 1)
        if auto_resume_faehig is not None:
            # .509 Review-SOLL: „darf dieser Halt automatisch fortgesetzt
            # werden?" gehoert in den ZUSTAND. Vorher lebte der eine zugesagte
            # Versuch nur als Prozess-Faden (time.sleep(60)) — ein
            # Container-Neustart in diesen 60 s verschluckte ihn, und der
            # Nachtlauf stand bis zum naechsten Seitenbesuch.
            zustand["auto_resume_faehig"] = bool(auto_resume_faehig)
        f = dict(zustand.get("fortschritt") or {})
        if stand:
            zustand["stand"] = {"n": int(stand.get("n") or 0),
                                "m": int(stand.get("m") or 0)}
            # Musste die Datei neu angelegt werden, ist der Fortschritt darin
            # der von vorhin — der Stand ist die frischere Wahrheit.
            f["event"] = f"{zustand['stand']['n']}/{zustand['stand']['m']}"
        f["status"] = f"interrupted: {grund}"
        f.pop("analysing", None)       # .87: die aktuelles-Event-Zeile raeumen
        f.pop("waiting for", None)     # .509: kein klebender Warte-Text
        zustand["fortschritt"] = f
        zustand["aktualisiert"] = round(time.time(), 1)
        lauf_schreiben(data_dir, zustand)
        return zustand


def lauf_puls(data_dir, zustand):
    """Frischer Ernte-Puls des laufenden Lauf-Ordners, oder None. EIN Weg fuer
    den /lernlauf-Seiten-Render UND den /lernlauf_status-Poll (.345) — die
    Frische-Regel wohnt in ernte.puls_lesen, dieselbe wie am Pass-Check."""
    if not (zustand and zustand.get("lauf_id")):
        return None
    from core import ernte
    return ernte.puls_lesen(os.path.join(data_dir, "state", "lernlauf",
                                         str(zustand["lauf_id"])))


def lauf_schreiben(data_dir, zustand):
    """Atomar (tmp + fsync + rename ins selbe Verzeichnis). zustand MUSS phase
    aus PHASEN_ALLE tragen; schema wird gesetzt."""
    if zustand.get("phase") not in PHASEN_ALLE:
        raise ValueError(f"phase {zustand.get('phase')!r} nicht in {PHASEN_ALLE}")
    zustand = dict(zustand, schema=SCHEMA_VERSION)
    p = _pfad(data_dir, "lernlauf.json")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(p), prefix=".lernlauf-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(zustand, f, ensure_ascii=False, indent=1)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, p)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)
    return p


def anker_pruefen(a):
    """Schema-Validierung eines Anker-Datensatzes (Konzept §5) -> Fehlerliste
    (leer = gueltig). Prueft Pflichtfelder+Typen, status-Werte, Mitglieds-Felder
    und die ECHTE-Vorzeichen-Pose (Liste [pitch, yaw, roll] aus Zahlen — die
    analyze.py:242-Falle [Betraege/vertauscht] soll hier frueh auffallen: drei
    nicht-negative Ganzzahl-Betraege in Folge sind verdaechtig, echte Winkel
    tragen Vorzeichen; das ist eine WARNUNG, kein Fehler)."""
    fehler = []
    for k, typ in _ANKER_PFLICHT.items():
        if k not in a:
            fehler.append(f"feld fehlt: {k}")
        elif typ is not None and not isinstance(a[k], typ):
            fehler.append(f"feld {k}: {type(a[k]).__name__} statt {typ.__name__}")
    if a.get("status") not in ANKER_STATUS:
        fehler.append(f"status {a.get('status')!r} nicht in {ANKER_STATUS}")
    if a.get("status") in ("unbenannt", "verworfen") and a.get("person") is not None:
        fehler.append(f"status {a['status']} aber person gesetzt")
    # E4a (Widerleger-MUSS): die Wache greift in BEIDE Richtungen — benannt/
    # uebernommen verlangt einen gueltigen Namen in Normalform, nicht nur
    # unbenannt verbietet einen.
    if a.get("status") in ("benannt", "uebernommen"):
        import re as _re
        p = a.get("person")
        if not (isinstance(p, str) and person_norm(p)
                and _re.match(PERSON_RE, person_norm(p))):
            fehler.append("status benannt aber person leer/ungueltig")
    for i, m in enumerate(a.get("mitglieder") or []):
        for k in _MITGLIED_PFLICHT:
            if k not in m:
                fehler.append(f"mitglied[{i}]: feld fehlt: {k}")
        pose = m.get("pose")
        if not (isinstance(pose, (list, tuple)) and len(pose) == 3
                and all(isinstance(x, (int, float)) for x in pose)):
            fehler.append(f"mitglied[{i}]: pose muss [pitch, yaw, roll] aus Zahlen sein")
    return fehler


def benannte_zaehlen(data_dir, lauf_id):
    """Zeilen DIESES Laufs mit Nutzer-Benennung (status != unbenannt) — Grundlage
    des Resume-/Abbruch-Schutzes (E4a). Unlesbare Zeilen zaehlen nicht (sie
    tragen beweisbar keine Benennung, die verloren gehen koennte)."""
    p = _pfad(data_dir, "anker.jsonl")
    n = 0
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            for zeile in f:
                try:
                    d = json.loads(zeile)
                except Exception:
                    _logbuch.swallowed(_log, _logbuch.WARNING, "skipped")
                    continue
                if ((d.get("lauf") or {}).get("lauf_id") == lauf_id
                        and d.get("status") not in (None, "unbenannt")
                        # Phase 3 des intelligenten Lernens benennt SELBST. Solche
                        # Zeilen duerfen den E4a-Resume-/Abbruch-Schutz nicht
                        # ausloesen — er schuetzt Nutzer-ARBEIT, und die steckt
                        # hier nicht drin. Wer eine Auto-Benennung bestaetigt oder
                        # korrigiert, laeuft ueber /lernlauf/benennen und setzt
                        # art auf "nutzer" — ab da zaehlt die Zeile wieder.
                        and (d.get("zuweisung") or {}).get("art") != "auto"):
                    n += 1
    return n


def anker_aktualisieren(data_dir, anker_id, **felder):
    """E4a-Schreibweg (Widerleger-MUSS): GENAU EIN Satz in state/anker.jsonl in
    place ersetzen — nie anhaengen (anker_id bleibt eindeutig), atomar
    (mkstemp+os.replace) und UNTER store_lock; unlesbare Zeilen werden roh
    weitergefuehrt (dieselbe .83-Regel wie anker_lauf_schreiben). Der geaenderte
    Satz wird VOR dem Schreiben validiert (anker_pruefen; person laeuft durch
    person_norm). KeyError, wenn die anker_id nicht existiert.
    -> der aktualisierte Satz (dict)."""
    p = _pfad(data_dir, "anker.jsonl")
    if "person" in felder and felder["person"] is not None:
        felder["person"] = person_norm(felder["person"])
    with store_lock(data_dir):
        if not os.path.exists(p):
            raise KeyError(f"anker.jsonl fehlt — {anker_id} nicht aktualisierbar")
        zeilen, neu, gefunden = [], None, False
        with open(p, encoding="utf-8") as f:
            for zeile in f:
                z = zeile.rstrip("\n")
                if not z.strip():
                    continue
                try:
                    d = json.loads(z)
                except Exception:
                    zeilen.append(z)               # unlesbar => roh erhalten
                    continue
                if d.get("anker_id") == anker_id:
                    gefunden = True
                    d.update(felder)
                    fehler = anker_pruefen(d)
                    if fehler:
                        raise ValueError(f"{anker_id}: " + "; ".join(fehler))
                    neu = d
                    zeilen.append(json.dumps(d, ensure_ascii=False, allow_nan=False))
                else:
                    zeilen.append(z)
        if not gefunden:
            raise KeyError(f"anker_id {anker_id} nicht in anker.jsonl")
        fd, tmp = tempfile.mkstemp(dir=os.path.dirname(p), prefix=".anker.", suffix=".tmp")
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                f.write("\n".join(zeilen) + "\n")
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp, p)
        except Exception:
            try:
                os.unlink(tmp)
            except OSError:
                pass
            raise
    return neu


GRUND_ANKER_VERWORFEN = "the group was dismissed in the learning run"


def anker_saetze_verwerfen(data_dir, satz):
    """Die Saetze der Mitglieder eines verworfenen Ankers bekommen die Statuszeile verworfen (J3, E3a-1c):
    fremde Gesichter bleiben nicht liegen (Dismiss-Entscheid User 05.08.), aber geloescht wird nicht
    selbst — der Verfall nach aufbewahrung_tage raeumt sie; Bilddateien alter Laeufe bleiben bis E4.
    -> Zahl der Saetze, die verworfen wurden (nur Kandidaten ohne Bindung)."""
    ids = [m.get("ref_id") for m in satz.get("mitglieder") or [] if m.get("ref_id")]
    return saetze_verwerfen(datenort_cfg(data_dir), ids, GRUND_ANKER_VERWORFEN) if ids else 0


def anker_verwerfen(data_dir, anker_id):
    """Dismiss mit Gedaechtnis (User-Entscheid 05.08., nicht-loeschen-Prinzip):
    Status -> verworfen (Zeile+Zentroid BLEIBEN, damit Wiederernten derselben
    Events still erben statt erneut zu fragen); die Saetze der Mitglieder
    bekommen die Statuszeile verworfen (seit E3a-1c statt Loeschen der Crops).
    -> (satz, verworfene_saetze)."""
    satz = anker_aktualisieren(data_dir, anker_id,
                               status="verworfen", person=None)
    return satz, anker_saetze_verwerfen(data_dir, satz)


def lauf_loeschen(data_dir, lauf_id):
    """EINEN Lauf KOMPLETT loeschen (User-Entscheid 05.08., zweite Fassung:
    'ganz loeschen, kein Papierkorb' — Entwicklungs-Realitaet: die Ernte aendert
    sich, ein neuer Lauf ersetzt den alten mitsamt Daten). Entfernt ALLE
    Anker-Zeilen dieses Laufs (unbenannt, verworfen, benannt, uebernommen) aus
    dem Store und den ganzen Lauf-Ordner (crops, kandidaten, Logs) HART von der
    Platte — kein trash/. Bewusste Folgen, die der Knopf-Dialog dem User sagt:
      - bereits UEBERNOMMENE Referenzen bleiben (uebernehmen() KOPIERT nach
        faces/<person>/ — der Lauf-Ordner ist nicht ihr Speicherort),
      - benannt-aber-noch-nicht-uebernommenes Material ist danach WEG,
      - das Dismiss-Gedaechtnis DIESES Laufs ist WEG (Erbschafts-Zeilen in
        neueren Laeufen bleiben, sie gehoeren dem neueren Lauf).
    Unlesbare Zeilen werden ROH weitergefuehrt (keinem Lauf zuordenbar — nie
    stiller Verlust im Store). Zeigt lernlauf.json auf diesen Lauf und der ist
    abgeschlossen (lauf_abgeschlossen — NICHT das nie geschriebene 'fertig'),
    wird sie mit entfernt (Wizard wieder frei; laufende Laeufe blockt der
    Aufrufer). store_lock + atomar (mkstemp+replace), idempotent. Die Ordner-
    Loeschung wird NACHGEZAEHLT (Review .125: nie eine Loeschung behaupten, die
    nicht stattfand) -> dateien = wirklich entfernt, rest = liegen geblieben,
    ordner = Ordner ist weg.
    -> {entfernt, benannt, verworfen, kaputt, dateien, rest, ordner,
        marken_frei, marken_geteilt} (.334: Dauermarken-Freigabe der
        Datei-Importe, s. Block am Ende)."""
    p = _pfad(data_dir, "anker.jsonl")
    zaehl = {"entfernt": 0, "benannt": 0, "verworfen": 0, "kaputt": 0,
             "dateien": 0, "rest": 0, "ordner": True}
    with store_lock(data_dir):
        if os.path.exists(p):
            bleib = []
            with open(p, encoding="utf-8") as f:
                for zeile in f:
                    z = zeile.rstrip("\n")
                    if not z.strip():
                        continue
                    try:
                        d = json.loads(z)
                    except Exception:
                        zaehl["kaputt"] += 1
                        bleib.append(z)            # unlesbar => IMMER erhalten
                        continue
                    if str((d.get("lauf") or {}).get("lauf_id") or "") != str(lauf_id):
                        bleib.append(z)
                        continue
                    zaehl["entfernt"] += 1
                    st = d.get("status")
                    if st in ("benannt", "uebernommen"):
                        zaehl["benannt"] += 1
                    elif st == "verworfen":
                        zaehl["verworfen"] += 1
            if zaehl["entfernt"]:
                fd, tmp = tempfile.mkstemp(dir=os.path.dirname(p),
                                           prefix=".anker.", suffix=".tmp")
                try:
                    with os.fdopen(fd, "w", encoding="utf-8") as f:
                        f.write(("\n".join(bleib) + "\n") if bleib else "")
                        f.flush()
                        os.fsync(f.fileno())
                    os.replace(tmp, p)
                except Exception:
                    try:
                        os.unlink(tmp)
                    except OSError:
                        pass
                    raise
        # lernlauf.json mit entfernen, wenn sie auf DIESEN abgeschlossenen Lauf
        # zeigt — sonst zeigte der Wizard einen Lauf, dessen Daten weg sind.
        lauf, _f = lauf_lesen(data_dir)
        if (lauf and str(lauf.get("lauf_id") or "") == str(lauf_id)
                and lauf_abgeschlossen(lauf)):
            try:
                os.remove(_pfad(data_dir, "lernlauf.json"))
            except OSError:
                _logbuch.swallowed(_log, _logbuch.WARNING, "ignored")
    # Lauf-Ordner HART loeschen (nach dem Store-Schreiben; Containment: lauf_id
    # ist vom Aufrufer regex-geprueft, zusaetzlich realpath-Wache gegen Ausbruch).
    # Ehrliche Bilanz per NACHZAEHLUNG statt Vorher-Zaehlung.
    basis = os.path.realpath(os.path.join(data_dir, "state", "lernlauf"))
    ordner = os.path.realpath(os.path.join(basis, str(lauf_id)))
    if ordner.startswith(basis + os.sep) and os.path.isdir(ordner):
        vorher = sum(len(dateien) for _w, _d, dateien in os.walk(ordner))
        shutil.rmtree(ordner, ignore_errors=True)
        zaehl["rest"] = (sum(len(dateien) for _w, _d, dateien in os.walk(ordner))
                         if os.path.isdir(ordner) else 0)
        zaehl["dateien"] = vorher - zaehl["rest"]
        zaehl["ordner"] = not os.path.isdir(ordner)
    # .334 (Audit-Befund 24.08.): Dauermarken eingespeister Clips DIESES Laufs
    # freigeben — vorher blieben Datei-Importe fuer immer vom Aufraeumer
    # ausgenommen (die Marke sperrt Alter- UND Size-Zweig, behalten_loesen
    # hatte keinen Aufrufer). Refcount: eine Marke, die ein ANDERER Lauf
    # mittraegt, bleibt stehen (frames.behalten_freigeben_lauf).
    from core import frames as _fr
    zaehl["marken_frei"], zaehl["marken_geteilt"] = \
        _fr.behalten_freigeben_lauf(data_dir, lauf_id)
    return zaehl


def laeufe_nach_alter_loeschen(data_dir, tage):
    """Laeufe loeschen, die AELTER als `tage` sind (Nachtjob, User 25.08.:
    "wir sollten wirklich aufraeumen und nicht irgendwelchen alten Muell mit
    dem System rumschleppen"). Anlass: state/lernlauf war auf der Prod-Maschine
    auf 973 MB in 88 Laeufen gewachsen, aeltester 20 Tage — der Nachtjob raeumte
    events/ und Clips, Lernlaeufe standen auf keiner Liste. Es gab nur den
    manuellen Sammel-Knopf (alte_laeufe_loeschen), und der loescht ALLES ausser
    dem neuesten; als taeglicher Automatismus waere das zu grob.

    Drei Dinge bleiben deshalb IMMER stehen, unabhaengig vom Alter:
    der neueste Lauf (wie beim Sammel-Knopf), der gerade laufende, und alles,
    was juenger als `tage` ist. tage <= 0 schaltet die Regel ab.
    Alter kommt aus der lauf_id (L<JJJJMMTT_HHMMSS>) — dieselbe Quelle, die
    auch die Sortierung traegt, kein zweiter Zeitbegriff.
    -> (bilanz wie alte_laeufe_loeschen, geloeschte_ids)."""
    import datetime as _dt
    gesamt = {"entfernt": 0, "benannt": 0, "verworfen": 0, "kaputt": 0,
              "dateien": 0, "rest": 0, "ordner": True, "laeufe": 0,
              "marken_frei": 0, "marken_geteilt": 0}
    if not tage or int(tage) <= 0:
        return gesamt, []
    saetze, _k = anker_lesen(data_dir)
    ids = sorted({str((s.get("lauf") or {}).get("lauf_id") or "") for s in saetze} - {""})
    if len(ids) < 2:
        return gesamt, []
    lauf, _f = lauf_lesen(data_dir)
    aktiv = (str(lauf.get("lauf_id") or "")
             if lauf and not lauf_abgeschlossen(lauf) else None)
    grenze = _dt.datetime.now() - _dt.timedelta(days=int(tage))
    weg = []
    for lid in ids[:-1]:                              # der neueste bleibt immer
        if lid == aktiv:
            continue
        try:
            wann = _dt.datetime.strptime(lid[1:16], "%Y%m%d_%H%M%S")
        except (ValueError, IndexError):
            continue                                  # unlesbare id: nie raten, stehen lassen
        if wann >= grenze:
            continue
        z = lauf_loeschen(data_dir, lid)
        for k in ("entfernt", "benannt", "verworfen", "dateien", "rest",
                  "marken_frei", "marken_geteilt"):
            gesamt[k] += z[k]
        gesamt["kaputt"] = z["kaputt"]
        gesamt["ordner"] = gesamt["ordner"] and z["ordner"]
        gesamt["laeufe"] += 1
        weg.append(lid)
    return gesamt, weg


def alte_laeufe_loeschen(data_dir):
    """ALLE Laeufe ausser dem NEUESTEN komplett loeschen (User 05.08.: ein
    Sammel-Knopf mit EINEM OK statt Knopf je Lauf; der neueste Lauf bleibt
    IMMER stehen). Neuester = groesste lauf_id im Store (L<JJJJMMTT_HHMMSS>
    sortiert lexikalisch = chronologisch). Ein AKTIVER, nicht abgeschlossener
    Lauf wird uebersprungen, nie geloescht (auch wenn er nicht der neueste im
    Store ist — z.B. frisch gestartet, noch ohne Anker-Zeilen).
    -> (gesamt_bilanz wie lauf_loeschen + 'laeufe', geloeschte_ids, behalten_id)."""
    saetze, _k = anker_lesen(data_dir)
    ids = sorted({str((s.get("lauf") or {}).get("lauf_id") or "") for s in saetze} - {""})
    gesamt = {"entfernt": 0, "benannt": 0, "verworfen": 0, "kaputt": 0,
              "dateien": 0, "rest": 0, "ordner": True, "laeufe": 0,
              "marken_frei": 0, "marken_geteilt": 0}
    if len(ids) < 2:
        return gesamt, [], (ids[-1] if ids else None)
    lauf, _f = lauf_lesen(data_dir)
    aktiv = (str(lauf.get("lauf_id") or "")
             if lauf and not lauf_abgeschlossen(lauf) else None)
    weg = []
    for lid in ids[:-1]:
        if lid == aktiv:
            continue                               # laufenden Lauf NIE anfassen
        z = lauf_loeschen(data_dir, lid)
        for k in ("entfernt", "benannt", "verworfen", "dateien", "rest",
                  "marken_frei", "marken_geteilt"):
            gesamt[k] += z[k]
        gesamt["kaputt"] = z["kaputt"]             # Stand nach letztem Lauf, keine Summe
        gesamt["ordner"] = gesamt["ordner"] and z["ordner"]
        gesamt["laeufe"] += 1
        weg.append(lid)
    return gesamt, weg, ids[-1]


def store_lock(data_dir):
    """.87 (Forensik-Fund 5/6): flock-Sidecar um JEDEN Store-Zugriff der Klasse
    lesen+mischen+schreiben bzw. loeschen — lauf_fortschreiben war ein ungesichertes
    Read-Modify-Write ueber den KOMPLETTEN Store (Interleave zweier Threads konnte
    einen frisch angelegten Lauf mit dem alten Zustand ueberschreiben; der Abbruch
    konnte ins Schreib-Fenster eines Arbeits-Threads fallen und als Zombie
    wiederauferstehen). Context-Manager; die Lock-Datei lebt neben dem Store."""
    import contextlib
    import fcntl

    @contextlib.contextmanager
    def _cm():
        p = _pfad(data_dir, "lernlauf.lock")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w") as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            try:
                yield
            finally:
                fcntl.flock(f, fcntl.LOCK_UN)
    return _cm()


def lauf_fortschreiben(data_dir, **updates):
    """Teil-Update des Lauf-Zustands (liest, mischt, schreibt atomar UNTER store_lock).
    fortschritt-Dicts werden GEMISCHT statt ersetzt; .87: ein fortschritt-Wert None
    LOESCHT den Schluessel (Forensik-Fund 7: 'analysing' klebte am fertigen Lauf,
    weil es keinen Loesch-Weg gab). -> neuer Zustand oder None (kein Lauf)."""
    with store_lock(data_dir):
        return _fortschreiben_ungeschuetzt(data_dir, updates)


def _fortschreiben_ungeschuetzt(data_dir, updates):
    zustand, fehler = lauf_lesen(data_dir)
    if zustand is None:
        return None
    for k, v in updates.items():
        if k == "fortschritt" and isinstance(v, dict):
            f = zustand.setdefault("fortschritt", {})
            for fk, fv in v.items():
                if fv is None:
                    f.pop(fk, None)
                else:
                    f[fk] = fv
        else:
            zustand[k] = v
    # .86: jeder Fortschritts-Schrieb stempelt 'aktualisiert' (working-Puls).
    zustand["aktualisiert"] = round(time.time(), 1)
    lauf_schreiben(data_dir, zustand)
    return zustand


def anker_warnungen(a):
    """WARNUNGEN (kein Fehler) zum Anker-Datensatz — vor allem die pose-Betrags-Wache
    (Widerleger F1.7: war nur angekuendigt): drei nicht-negative GANZZAHLEN in Folge
    sehen nach dem analyze.py:242-Altmuster aus (Betraege, vertauscht) — echte Winkel
    tragen Vorzeichen und Streuung. Heuristik, deshalb Warnkanal statt Ablehnung."""
    warn = []
    for i, m in enumerate(a.get("mitglieder") or []):
        pose = m.get("pose")
        if (isinstance(pose, (list, tuple)) and len(pose) == 3
                and all(isinstance(x, int) and x >= 0 for x in pose)
                and any(x > 0 for x in pose)):
            warn.append(f"mitglied[{i}]: pose {list(pose)} — nur nicht-negative "
                        f"Ganzzahlen (Betrags-Altmuster analyze.py:242?)")
    return warn


def anker_anhaengen(data_dir, a):
    """Validieren + als JSONL-Zeile anhaengen (geflusht). Ungueltig -> ValueError
    mit Fehlerliste (nichts wird geschrieben)."""
    fehler = anker_pruefen(a)
    if fehler:
        raise ValueError("anker ungueltig: " + "; ".join(fehler))
    p = _pfad(data_dir, "anker.jsonl")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "a", encoding="utf-8") as f:
        f.write(json.dumps(a, ensure_ascii=False) + "\n")
        f.flush()
        os.fsync(f.fileno())
    return p


def alte_anker_aufraeumen(data_dir, aktueller_lauf):
    """UNBENANNTE Gruppen aelterer Laeufe aus state/anker.jsonl entfernen
    (User 28.08.: "alte Laeufe koennen immer weg, also beim Start der Ernte
    aufraeumen"). Laeuft VOR einem neuen Lauf, damit die Akte nicht mit jedem
    Lauf weiterwaechst — am eigenen Bestand gemessen: 157 Gruppen aus 31
    Laeufen, 29,7 MB, davon 82 unbenannte aus alten Laeufen mit 2532
    Mitglieds-Eintraegen.

    NICHT angetastet werden drei Sorten, weil sie im laufenden Betrieb
    gebraucht werden:
      benannt      speist laufuebergreifend die Namensvorschlaege
                   (core.benennung.personen_quelle liest genau diese Zeilen)
      uebernommen  belegt, welche Bilder schon gelernt wurden
      verworfen    ist das Gedaechtnis des Dismiss-Knopfes; ohne die Zeile
                   schlaegt ein spaeterer Lauf dasselbe wieder vor

    Atomar und unter store_lock wie jeder Schreibweg auf diese Datei;
    unlesbare Zeilen werden ROH weitergefuehrt, nie vernichtet (.83).
    -> (entfernt, behalten)"""
    import tempfile
    p = _pfad(data_dir, "anker.jsonl")
    if not os.path.exists(p):
        return 0, 0
    with store_lock(data_dir):
        behalten, entfernt = [], 0
        with open(p, encoding="utf-8") as f:
            for zeile in f:
                roh = zeile.strip()
                if not roh:
                    continue
                try:
                    d = json.loads(roh)
                except Exception:
                    behalten.append(roh)      # unlesbar: roh weiterfuehren
                    continue
                lid = (d.get("lauf") or {}).get("lauf_id")
                if (d.get("status") == "unbenannt" and not d.get("person")
                        and lid and str(lid) != str(aktueller_lauf)):
                    entfernt += 1
                    continue
                behalten.append(roh)
        if not entfernt:
            return 0, len(behalten)
        fd, tmp = tempfile.mkstemp(dir=os.path.dirname(p), suffix=".tmp")
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                for roh in behalten:
                    f.write(roh + "\n")
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp, p)
        except Exception:
            if os.path.exists(tmp):
                os.unlink(tmp)
            raise
    return entfernt, len(behalten)


def anker_lesen(data_dir):
    """Alle Anker-Datensaetze; kaputte Zeilen werden GEZAEHLT zurueckgegeben,
    nie still uebersprungen (Leitprinzip 3: nichts verschwindet still)."""
    p = _pfad(data_dir, "anker.jsonl")
    saetze, kaputt = [], 0
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            for zeile in f:
                zeile = zeile.strip()
                if not zeile:
                    continue
                try:
                    saetze.append(json.loads(zeile))
                except Exception:
                    kaputt += 1
    return saetze, kaputt


def is_face_run_id(name):
    """Ist der Name die Lauf-ID eines Gesichts-Lernlaufs (Muster core.registry.LAUF_ID_RE, kein Pass-Check)?
    -> bool"""
    n = str(name or "")
    # LAUF_ID_RE deckt L (Gesichts-Lernlauf) und B (Pass-Check, Ordnername "B" + Pruefsumme, verifyd.py
    # _bruecke_*); die Pass-Checks fasst der Knopf „Clean up now" nicht an.
    return bool(re.fullmatch(_REGISTRY_LAUF_ID_RE, n)) and not n.startswith("B")


def face_run_ids(data_dir):
    """Die Lauf-IDs der Gesichts-Lernlaeufe aus den Ankerzeilen und den Ordnern unter state/lernlauf, je nur, was
    is_face_run_id annimmt (Bauplan analysen/bauplan_plattenbelegung.md PB1 Punkt 4(c)). -> Menge der Lauf-IDs"""
    saetze, _kaputt = anker_lesen(data_dir)
    names = {str((s.get("lauf") or {}).get("lauf_id") or "") for s in saetze}
    root = _pfad(data_dir, "lernlauf")
    if os.path.isdir(root):
        names |= {n for n in os.listdir(root) if os.path.isdir(os.path.join(root, n))}
    return {n for n in names if is_face_run_id(n)}


# ------------------------------------------------------------------ Saetze der Laeufe (E3a-1c)
# Bauplan analysen/bauplan_refquelle_einbau.md, Stufe E3 Punkt 1, Schnitt E3a-1c (J1, J3 mit der
# Ergaenzung O562 a): die Lauf-Listen tragen seit E3a-1c die ref_id statt Bilddatei und
# Fingerabdruck; Fingerabdruck und Bild liest jeder Leser ueber core/refquelle. Diese Helfer sind die
# EINE Stelle dafuer im Lernlauf (Ernte, Norm-Schritt, Anker, Benennung, Vorrat, Raeumen).
DATENORT_ENV = "VERIFY_DATA_DIR"      # verifyd.py setzt es aus cfg["data_dir"] (Muster core/frames)
SATZ_LAUF_STATUS = ("kandidat", "referenz")   # was ein Anker-Mitglied als Satz sein kann


def datenort_cfg(data_dir=None):
    """Die Config fuer core/refquelle: data_dir vom Aufrufer, sonst aus VERIFY_DATA_DIR (Worker-Jobs
    und reine Funktionen ohne Dienst-Config). -> {"data_dir": ...}; fehlt beides, RuntimeError laut."""
    ort = data_dir or os.environ.get(DATENORT_ENV)
    if not ort:
        _log.error(f"reference source: no data folder known (neither passed nor {DATENORT_ENV})")
        raise RuntimeError(f"no data folder for the reference source ({DATENORT_ENV} not set)")
    return {"data_dir": ort}


def saetze_verwerfen(cfg, ref_ids, grund):
    """Saetzen die Statuszeile verworfen schreiben (J3), aber nur solchen mit Status kandidat, ohne
    Bindung und ohne aktive Unbekannt-Bindung; referenz und altbestand nie. -> Zahl der geschriebenen Statuszeilen."""
    from core import refquelle as _rq                       # noqa: PLC0415  spaet wie im Haus
    eintraege = _rq.read_catalog(cfg)["eintraege"]
    n = gebunden = 0
    for rid in sorted({r for r in ref_ids if r}):
        e = eintraege.get(rid)
        if e is None or e["status"].get("status") != "kandidat" or e["bindung"].get("person"):
            continue
        # Bauplan analysen/bauplan_verbraucher_unbekannt.md Stufe V1a Punkt 1, Entscheid 10: einen an eine
        # Unbekannt-Identitaet gebundenen Satz verwerfen weder Aufbewahrung noch Raeumen; die Wiederholungsanalyse
        # loest die Bindung vorher (core/unbekannt_verbraucher).
        if _rq.unknown_bound(e):
            gebunden += 1
            continue
        _rq.append(cfg, rid, "status", {"status": "verworfen", "grund": grund})
        n += 1
    if gebunden:
        _log.info(f"reference source: {gebunden} candidate set(s) bound to an unknown identity kept, "
                  f"not set to discarded ({grund})")
    if n:
        _log.info(f"reference source: {n} candidate set(s) set to discarded ({grund})")
    return n


def lauf_saetze_verwerfen(cfg, lauf_ids, grund):
    """Allen Kandidaten-Saetzen der genannten Laeufe (Herkunft lauf_id) die Statuszeile verworfen
    schreiben, nach den Regeln von saetze_verwerfen. -> Zahl der geschriebenen Statuszeilen."""
    from core import refquelle as _rq                       # noqa: PLC0415
    ids = {str(x) for x in lauf_ids or [] if x}
    if not ids:
        return 0
    eintraege = _rq.read_catalog(cfg)["eintraege"]
    return saetze_verwerfen(cfg, [r for r, e in eintraege.items()
                                  if str(e["herkunft"].get("lauf_id")) in ids], grund)


def _lauf_kennung(cfg, ref_ids):
    """Die Rechenwerk-Kennung, mit der die Saetze eines Laufs geschrieben sind (die des ersten Satzes
    nach ref_id): der Dienst haelt kein Rechenwerk, Lese-Stufe a braucht eine. -> dict oder None."""
    from core import refquelle as _rq                       # noqa: PLC0415
    for rid in sorted(ref_ids):
        s = _rq.read_set(cfg, rid)
        if s is not None and isinstance((s["quelle"] or {}).get("rechenwerk"), dict):
            return s["quelle"]["rechenwerk"]
    return None


def fingerabdruecke(cfg, lauf_id, status=SATZ_LAUF_STATUS):
    """Die Fingerabdruecke der Saetze eines Laufs ueber Lese-Stufe a (Filter Status und Lauf-ID, J1).
    -> dict vek {ref_id: float32}, fremd (ref_ids mit anderer Kennung), ausgelassen, kennung."""
    from core import refquelle as _rq                       # noqa: PLC0415
    st = (status,) if isinstance(status, str) else tuple(status)
    eintraege = _rq.read_catalog(cfg)["eintraege"]
    ids = [r for r, e in eintraege.items() if e["status"].get("status") in st
           and e["herkunft"].get("lauf_id") == lauf_id]
    kennung = _lauf_kennung(cfg, ids) if ids else None
    if kennung is None:
        return {"vek": {}, "fremd": [], "ausgelassen": [], "kennung": None}
    m = _rq.read_matrix(cfg, kennung, status=st, run_id=lauf_id)
    fremd = [r for r, z in zip(m["ref_ids"], m["zustand"]) if z == "fremd"]
    if fremd or m["ausgelassen"]:
        _log.warning(f"learning run {lauf_id}: {len(fremd)} set(s) computed on another engine than the "
                     f"rest of the run, {len(m['ausgelassen'])} set(s) without a readable fingerprint")
    return {"vek": dict(zip(m["ref_ids"], m["matrix"])), "fremd": fremd,
            "ausgelassen": m["ausgelassen"], "kennung": kennung}


def mitglieder_fingerabdruecke(cfg, ref_ids):
    """Die Fingerabdruecke bestimmter Saetze, gelesen je Lauf ihrer Herkunft ueber Lese-Stufe a (J1).
    -> {ref_id: float32}; ein Satz ohne lesbaren Fingerabdruck fehlt darin (der Aufrufer zaehlt ihn)."""
    from core import refquelle as _rq                       # noqa: PLC0415
    wanted = {r for r in ref_ids if r}
    if not wanted:
        return {}
    eintraege = _rq.read_catalog(cfg)["eintraege"]
    laeufe = {eintraege[r]["herkunft"].get("lauf_id") for r in wanted if r in eintraege}
    vek = {}
    for lid in sorted(laeufe, key=str):
        vek.update(fingerabdruecke(cfg, lid)["vek"])
    return {r: v for r, v in vek.items() if r in wanted}


def mit_fingerabdruecken(cfg, satz):
    """Ein Anker-Satz, dessen Mitglieder (ref_id) ihren Fingerabdruck als Feld emb im Speicher tragen,
    fuer Leser, die ihn so erwarten (anlernen-Sichtung, E3b). -> Kopie des Satzes; nichts geschrieben."""
    import copy                                             # noqa: PLC0415
    neu = copy.deepcopy(satz)
    mitglieder = neu.get("mitglieder") or []
    if not any(m.get("ref_id") for m in mitglieder):
        return neu
    vek = mitglieder_fingerabdruecke(cfg, [m.get("ref_id") for m in mitglieder])
    for m in mitglieder:
        v = vek.get(m.get("ref_id"))
        if v is not None:
            m["emb"] = [round(float(x), 5) for x in v]
    return neu


def bild_url(datei, lauf_id):
    """Die Bild-Route eines Lauf-Funds: seit E3a-1c traegt `datei` eines Mitglieds die ref_id (Bild aus
    dem Satz, Route /lernlauf/satz/), aeltere Laeufe einen Dateinamen unter crops/. -> URL-Pfad (roh)"""
    name = str(datei or "").rsplit("/", 1)[-1]
    if name and not os.path.splitext(name)[1]:          # ohne Endung: eine ref_id
        return f"/lernlauf/satz/{name}"
    return f"/lernlauf/crop/{lauf_id}/{name}"
