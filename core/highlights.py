"""Zentrale Quelle der Release-Highlights fuer die What's-new-Box im UI (Task #16).

INHALTS-REGEL (User-Vorgabe 01.08.): NUR Key-Features, und der Inhalt wird vor
JEDEM Release MIT dem User abgestimmt — nie selbststaendig fuellen
(Memory whatsnew-inhalt-abstimmen; Runbook-Stufe-0-Halt). K3-Regel: die Box
liest AUSSCHLIESSLICH diese Liste. Das Gate prueft, dass der neueste Eintrag
der VERSION entspricht. Import-frei wie core/registry.py.

Stand .101 (User-Entscheid 01.08.): GENAU zwei Punkte — Learn-Modul und Areas.

Marke `seite` eines Eintrags (dict, Bauplan analysen/bauplan_feldnachzug_0110.md, Stufe FN5): ihr Wert ist ein Pfad
des Menues, etwa "/koerpernamen"; webui.whatsnew_block setzt den Menuenamen dieser Seite in der aktiven Sprache an
seiner ersten Fundstelle im Text als Verweis auf den Pfad, wie `readme` den Knopfnamen."""

# STAND = bis zu welcher VERSION der Box-Inhalt MIT dem User abgestimmt ist (das Gate
# prueft STAND == VERSION). NICHT jede Version bekommt einen Eintrag (User 02.08.:
# .104/.105 nur ins CHANGELOG) — ein Release ohne Box-Aenderung zieht NUR STAND hoch,
# die Box erscheint dann nicht neu. Eintraege bleiben Key-Features-only.
STAND = "0.1.1.123"   # 0.1.1.123: Box-Eintraege, Kapitel und CHANGELOG-Abschnitt von 0.1.1.122 (nie
                      # veroeffentlicht) stehen unveraendert unter 0.1.1.123 (Bauplan analysen/release3_modell.md,
                      # Stufe 6, Entscheid E5). Neu im Lauf sind die Stufen MN1 und HL1 des Bauplans
                      # analysen/bauplan_hinweis_messen.md (Knopf Measure now, gruener Knopf Clean up now,
                      # Hinweisleiste), Befunde des Eigentuemers vor Stufe 7 des Laufs 0.1.1.122 (befehle/2026-12-10.md).
                      # Davor 0.1.1.122: Box-Eintraege, Kapitel und CHANGELOG-Abschnitt von 0.1.1.121 (nie
                      # veroeffentlicht) stehen unveraendert unter 0.1.1.122 (Bauplan analysen/release3_modell.md,
                      # Stufe 6, Entscheid E5). Neu im Lauf ist nur die Stufe K12 des Sammelplans (Probe e3_158),
                      # Eigentuemer 10.12.2026 07:24:59 "Probe anpassen" (befehle/2026-12-10.md) nach dem Rot der
                      # Stufe 5 des Laufs 0.1.1.121.
                      # Davor 0.1.1.121: acht neue Box-Eintraege und ein neuer Text des Kapitels "Neu in dieser Version"
                      # (readme.neu.text in core/texte/*.py); der erste Eintrag verweist mit der Marke readme auf
                      # dieses Kapitel. Format vom Eigentuemer 09.12.2026 14:25:43, bestaetigt 14:45:13 "Ja, genau so";
                      # deutscher Wortlaut abgenommen 16:54:55 "Texte abnehmen" (befehle/2026-12-09.md, Texte in
                      # .suslik_tmp/release_0.1.1.121/text_entwurf.md). Neu im Lauf: Stufen PZ1 und PZ2, K10, PU1 bis
                      # PU3, MS1 und MS2, PB1 bis PB3, VA1 und VA3 bis VA5, K11.
                      # Davor 0.1.1.120: die beiden Box-Eintraege von 0.1.1.119 (nie veroeffentlicht) stehen
                      # unveraendert unter
                      # 0.1.1.120, der CHANGELOG-Abschnitt 0.1.1.119 wird ebenso unveraendert 0.1.1.120. Eigentuemer
                      # 06.12.2026 10:19:00 "für die box die 120 bekommt den text von der 119" und 10:19:17 "die 119
                      # taucht nicht auf" (befehle/2026-12-06.md). Neu im Lauf: Stufen K9 und RZ1 (Kachel Backlog).
                      # Davor 0.1.1.119: der Box-Eintrag von 0.1.1.118 (nie veroeffentlicht) steht unter 0.1.1.119, dazu ein
                      # zweiter Satz zur CPU-Version; der CHANGELOG-Abschnitt 0.1.1.118 wird 0.1.1.119 mit einem dritten
                      # Punkt (CPU threads). Deutscher Wortlaut vom Eigentuemer gewaehlt 05.12.2026 16:13:32 "Fassung 2,
                      # Nummer committen" (befehle/2026-12-05.md), nach "Für die what's New Box kürzer" 16:12:49.
                      # Davor 0.1.1.118: neuer Box-Eintrag (Warteschlange der Personenerkennung) und neuer CHANGELOG-Abschnitt
                      # mit zwei Punkten; deutscher Wortlaut vom Eigentuemer abgenommen 05.12.2026 09:52:23 "Passt"
                      # (befehle/2026-12-05.md).
                      # Davor 0.1.1.117: Box unveraendert, nur STAND (Stufe K6 des Sammelplans und die Uebernahme von Pull
                      # Request #47 stehen im CHANGELOG; der Eigentuemer 27.11.2026 20:14:29 "Unveraendert" zur Box,
                      # deutscher CHANGELOG-Text abgenommen 20:03:22 "Passt").
                      # Davor 0.1.1.116: Box unveraendert, nur STAND (Stufe K4 des Sammelplans analysen/bauplan_klein.md ist eine
                      # Fehlerkorrektur, kein Box-Thema); neuer CHANGELOG-Abschnitt mit einem Punkt, deutscher Text
                      # abgenommen mit "Nummer setzen und Doku committen / Lauf starten alle normal" des Eigentuemers
                      # 26.11.2026 13:27:46.
                      # Davor 0.1.1.115: Box-Eintrag und CHANGELOG-Abschnitt von 0.1.1.114 unveraendert unter der neuen
                      # Nummer (Bauplan analysen/release3_modell.md, Stufe 6, Entscheid E5); Nummer gesetzt auf
                      # "Nummer setzen und Doku committen" des Eigentuemers 26.11.2026. Neu nur die Probe aus Stufe K3
                      # (Sammelplan analysen/bauplan_klein.md), kein Box-Thema.
                      # Davor 0.1.1.114: Eigentuemer 25.11.2026 20:4x "whats new nemen wir small fixes from some issus . das
                      # passt doch oder ?", 21:32:18 "Ja, entwerfen", Box-Satz und CHANGELOG DE abgenommen 21:39:28
                      # "Texte abnehmen, Nummer setzen und Doku committen" (Texte in
                      # .suslik_tmp/release_0.1.1.114/text_changelog.md). Neuer Box-Eintrag 0.1.1.114 zuoberst. Im
                      # Produkt neu: die Speicherleiste, die Schwelle in der Karte und die roten Bilder (Bauplan
                      # analysen/bauplan_leiste_schwelle_bilder.md, Stufen SL1 bis SL3), Pushover-Grund, Rueckfall des
                      # Live-Waechters und die Aufbewahrung auf Erweitert mit Werkswert 14 (Bauplan
                      # analysen/bauplan_pr46_uebernahme.md, Stufen UE1 und UE2, Pull Request #46), die Koerper-Abfrage
                      # mit allen Abtastbildern zwischen erstem und letztem Wegpunkt (Sammelplan
                      # analysen/bauplan_klein.md, Stufen K1 und K2).
                      # Davor 0.1.1.113: Eigentuemer 24.11.2026 12:06:07 "Nimm mal als What's New Text Small Fixes mit
                      # drauf. Und zwar Small Fixes für das Speichern, also das Auswählen der Kamera, die Config und
                      # Personenerkennung.", 12:07:41 "Aber das mit Testversion davor lassen wir noch bestehen.",
                      # Box-Satz DE abgenommen 12:08:14 "Passt so", CHANGELOG-Text 12:13:07 "Passt so" (Texte in
                      # .suslik_tmp/release_0.1.1.113/text_changelog.md). Neuer Box-Eintrag 0.1.1.113 zuoberst. Im
                      # Produkt neu: die Kamerawahl (Bauplan analysen/bauplan_kamerawahl.md, Stufen KA1 und KA2, Commits
                      # 8605c2bb und 4edd302e, GitHub #45 und #44) und die feste Koerper-Schwelle mit Abschaltung zu
                      # aehnlicher Personen (Bauplan analysen/bauplan_koerper_schwelle.md, Stufen KF1 und KF2, Commits
                      # dab72317 und de92e36c).
                      # Davor 0.1.1.112: Eigentuemer 23.11.2026 19:39:13 "Können wir den Lauf starten ? Whats new würde
                      # ich nicht änder" und 19:40:58 "Heute" (auf die Vorlage des CHANGELOG-Textes durch die
                      # Hauptsession, Text in .suslik_tmp/release_0.1.1.112/text_changelog.md). Die Box bleibt
                      # unveraendert: kein neuer Eintrag, der Eintrag zuoberst steht weiter unter 0.1.1.111
                      # (veroeffentlicht), nur STAND geht hoch, die Box erscheint nicht neu. Im Produkt neu: die
                      # Koerpererkennung an der Spur, unabhaengig von der Zahl der Personen im Video (Bauplan
                      # analysen/bauplan_koerper_spur.md, Stufen KS1 und KS2, Commits cdcc8d10 und 6ea0a15b).
                      # Davor 0.1.1.111: Eigentuemer 23.11.2026 14:20:59 "Ja, mit Veröffentlichung" und 14:43:58 "Texte
                      # abnehmen" (Box-Satz, Satz im Kapitel Personenerkennung und CHANGELOG-Abschnitt, Ablage
                      # analysen/pruefungen/2026-11-23_1422_changelog_0111_entwurf/). Im Produkt neu: die Seite Benannte
                      # Personen mit Korrektur, die Einstellungen des Lernlaufs nur noch auf der Seite Erkennung, das
                      # einmalige Raeumen alter Waechter-Felder (Bauplan analysen/bauplan_feldnachzug_0110.md, Stufen
                      # FN1 bis FN6).
                      # Davor 0.1.1.110: Eigentuemer 22.11.2026 17:29:51 (Veroeffentlichung, Auftragszeile) und 19:31:37
                      # "passt" (neuer Text des CHANGELOG-Abschnitts, Ablage
                      # analysen/pruefungen/2026-11-22_1919_changelog_0110_entwurf/). Der Eintrag zuoberst steht unter
                      # 0.1.1.110 (vorher 0.1.1.109, davor 0.1.1.107), Wortlaut der Box unveraendert. 0.1.1.109 lief nur
                      # als lokales Image auf der Produktion des Eigentuemers und wurde nicht veroeffentlicht (Lauf
                      # 20261122_172936 rot, weil die Lesungen nicht gestartet wurden, solange der Text des CHANGELOG
                      # offen war). Im Produkt neu sind nur der Text des CHANGELOG und die Nummer.
                      # Davor 0.1.1.109: Eigentuemer 22.11.2026 17:09:04 "Ja, korrigieren" (auf die Frage, die Probe zu
                      # korrigieren und den Lauf als 0.1.1.109 neu zu starten). Die Box bleibt eingefroren nach dem Satz
                      # vom 21.11.2026 14:27:01 (er steht im Kommentar zu 0.1.1.105 darunter): nur STAND geht hoch, der
                      # Eintrag zuoberst steht seit dem Wort des Eigentuemers vom 22.11.2026 17:25:12 unter 0.1.1.109
                      # (vorher 0.1.1.107), der Text des CHANGELOG-Abschnitts bleibt. 0.1.1.108 lief nur
                      # als lokales Image auf der Produktion des Eigentuemers und wurde nicht veroeffentlicht (Stufe 5
                      # des Laufs 20261122_143725 rot, weil die Probe rq_papierkorb nicht nachgezogen war). Neu ist nur
                      # Punkt 12 der Stufe KW12 des Bauplans analysen/bauplan_koerperweg_neu.md (die Probe, am Produkt
                      # nichts).
                      # Davor 0.1.1.108: Eigentuemer 22.11.2026 14:05:04 "lauf starten alle normal". Die Box bleibt
                      # eingefroren nach dem Satz vom 21.11.2026 14:27:01 (er steht im Kommentar zu 0.1.1.105 darunter):
                      # nur STAND geht hoch, der Eintrag 0.1.1.107 bleibt zuoberst, der Text des CHANGELOG-Abschnitts
                      # bleibt. 0.1.1.107 lief nur als lokales Image auf der Produktion des Eigentuemers und wurde nicht
                      # veroeffentlicht. Neu im Code ist die Stufe EK1 des Bauplans analysen/bauplan_erkennung_karte.md
                      # (Karte Koerpererkennung mit allen Schaltern, Speicherleiste der Seite Erkennung).
                      # Davor 0.1.1.107: Eigentuemer 22.11.2026 09:52:46 "Lass uns das gpu Release starten". Die Box zeigt
                      # zuoberst den Eintrag 0.1.1.107 aus der Stufe KW15 des Bauplans analysen/bauplan_koerperweg_neu.md
                      # (Wortlaut abgenommen 21.11.2026 20:51:52, Satz zu den drei Bildern 22.11.2026 08:25:38), der
                      # Eintrag 0.1.1.104 ist mit KW15 entfallen. Der Text des CHANGELOG-Abschnitts bleibt nach dem
                      # Satz vom 21.11.2026 14:27:01 (er steht im Kommentar zu 0.1.1.105 darunter). 0.1.1.106 lief nur
                      # als lokales Image auf der Produktion des Eigentuemers und wurde nicht veroeffentlicht. Neu im
                      # Code sind die Stufen KW12 bis KW15 desselben Bauplans (Melde-Schalter, Automatik des
                      # Personen-Lernlaufs, Anwesenheit aus der Personenerkennung, Hinweistexte).
                      # Davor 0.1.1.106: Eigentuemer 21.11.2026 16:05:32 "Ja, Nummer 106" (Knopf auf die Frage, ob fuer die
                      # Stufe KW11 die Nummer 0.1.1.106 eingetragen werden soll). Die Box bleibt eingefroren nach seinem
                      # Satz vom 14:27:01 (er steht im Kommentar zu 0.1.1.105 darunter): nur STAND geht hoch, der Eintrag
                      # 0.1.1.104 bleibt, der Text des CHANGELOG-Abschnitts bleibt. 0.1.1.105 lief nur als lokales Image
                      # auf der Produktion des Eigentuemers und wurde nicht veroeffentlicht. Neu im Code ist die Stufe
                      # KW11 des Bauplans analysen/bauplan_koerperweg_neu.md (das Feld heisst "Wie viele Videos je
                      # Person untersuchen", ein Balken zeigt den Fortschritt des Personen-Lernlaufs).
                      # Davor 0.1.1.105: Eigentuemer 21.11.2026 14:27:01 (Befehlsbuch): "Also merke dir einmal fest, bis zur
                      # nächsten Version, die wir veröffentlichen wollen, brauchst du mich nach den Hinweistexten nicht
                      # zu fragen. Das WhatsApp bleibt eingefroren." und 14:28:20 "das whats new meine ich" (das Diktat
                      # schrieb WhatsApp, gemeint ist What's new). Box unveraendert: nur STAND geht hoch, der Eintrag
                      # 0.1.1.104 bleibt, der Text des CHANGELOG-Abschnitts bleibt. 0.1.1.104 wurde nicht
                      # veroeffentlicht (Lauf 20261121_093544 endete in Stufe 5 rot). Neu im Code sind die Stufen KW6
                      # Punkt 8, KW8, KW9 und KW10 des Bauplans analysen/bauplan_koerperweg_neu.md. Der Wortlaut von
                      # Box und CHANGELOG wird vor der naechsten Veroeffentlichung neu abgestimmt (die neue Funktion
                      # heisst in der Oberflaeche jetzt Personen-Lernlauf).
                      # Davor 0.1.1.104: neuer Box-Eintrag zum neuen Koerperweg (Vorschlag der Hauptsession 21.11.2026 09:18;
                      # Wortlaut DE und der CHANGELOG mit sieben Punkten abgenommen 21.11.2026 09:24:41 "Whats new keine
                      # Änderungen Release lauf starten"; Lesart der Hauptsession: der Vorschlag bleibt unveraendert).
                      # Dahinter steht der Bauplan analysen/bauplan_koerperweg_neu.md, Stufen TG1 und KW1 bis KW7.
                      # Davor 0.1.1.103: Box-Eintrag mit einem Satz zur roten Anzeige, wenn der Beschleuniger nicht
                      # arbeitet (Vorschlag der Hauptsession 18.11.2026 18:54; Wortlaut DE und der CHANGELOG mit vier
                      # Punkten abgenommen 19:32:51 "Passt so"; Bauplan analysen/bauplan_beschleuniger_lage.md, Stufen
                      # BL1 bis BL4).
                      # Davor 0.1.1.102: Box-Eintrag mit einem Satz zum Clip-Abruf (Wunsch des Eigentuemers 16.11.2026
                      # 14:38:28 "kurz und knapp was wir geändert haben, ein satz"; Wortlaut DE abgenommen 14:39:22
                      # "Passt so", Nummer und CHANGELOG mit dem Ketten-Go 14:43:11). Dahinter steht der Bauplan
                      # analysen/bauplan_clip_vollstaendig.md, Stufen CV1 und CV2; im CHANGELOG stehen drei Punkte.
                      # Davor 0.1.1.101: Box-Text unveraendert, der Eintrag traegt nur die neue Nummer; 0.1.1.100 wurde
                      # nie veroeffentlicht (Eigentuemer 11.11.2026 09:05:30: "als wenn die 100 gar nicht da ist, sondern
                      # nur die 101 in dem Textfeld"). Neu im CHANGELOG ist allein der Satz zum Video der
                      # Live-Meldungen in Safari (Bauplan analysen/bauplan_video_teilabruf.md, Stufe VT1).
                      # Davor 0.1.1.100: neuer Box-Eintrag mit drei Zeilen, die erste mit dem roten, fetten Kopf
                      # „Testversion“ (Wunsch des Eigentuemers 10.11.2026; Wortlaut DE abgenommen 22:16:06 "Passt so",
                      # Nummer 22:16:47 "0.1.1.100", CHANGELOG abgenommen 22:18:07 "Passt so"). 0.1.1.058 wurde nie
                      # veroeffentlicht und geht hier auf, ihr Box-Satz steckt in der zweiten Zeile.
                      # Davor 0.1.1.058: EIN neuer Box-Eintrag mit einem Satz (Eigentuemer 09.11.2026 21:16:59 "What's-new-Box, kurz und knapp, im Live-Wächter MQTT, Pushover und Telegram geändert", CHANGELOG mit vier Saetzen abgenommen 21:17:43 "Ja, Rest so"); Bauplaene mqtt_melden (MM1 bis MM5), push_melden (PW1 bis PW5), waechterseite (WS1, WS2, WS4), nvidia_wsl2 (NW1, NW2); 0.1.1.057: EIN neuer Box-Eintrag (Bauplan analysen/bauplan_stapel_abstand.md, Stufe SA1); CHANGELOG-Satz und Box-Zeile vom Eigentuemer 08.11.2026 09:26:05 abgenommen ("Changelog und What's New passen."); 0.1.1.056: EIN neuer Box-Eintrag (Kette Lebenszeichen, Bauplan analysen/bauplan_lebenszeichen.md, Stufen LZ1, LZ2, LZ4, LZ5, LZ2b, LZ6); CHANGELOG-Satz vom Eigentuemer 07.11.2026 17:41:46 abgenommen ("Ja, so"), Box-Zeile 17:42:32 ("ok"); 0.1.1.055: EIN neuer Box-Eintrag, Inhalt vom Eigentuemer 05.11.2026 20:4x ("text für waths new: weniger deuteifunktion, speziell für große installationen und cache für die beiden seiten"), Kurzfassung abgenommen 20:5x ("Ja, passt"); 0.1.1.054: kein neuer Box-Eintrag (Eigentuemer 05.11.2026 15:5x "Wir lassen uns mit Small", CHANGELOG nur "Small fixes."); 0.1.1.053: kein neuer Box-Eintrag (Eigentuemer 05.11.2026 07:2x "What's new packen wir nichts rein"); 0.1.1.052: kein neuer Box-Eintrag (Eigentuemer 04.11.2026 17:32:17 "Changelog wuerde ich jetzt nicht
                      # gross was reinpacken. What's new? Auch nichts. Weil das sind ja nur Fixes von Dingen, die wir schon
                      # gedacht haetten, haetten wir schon lange gefixt."). Box unveraendert: nur STAND geht hoch; Stufen D1
                      # bis D4 des Bauplans analysen/bauplan_lesen_drei_dateien.md, der CHANGELOG-Abschnitt hat einen Satz.
                      # Davor 0.1.1.051: neuer Box-Eintrag „Small fixes for large systems.“ (Eigentuemer 04.11.2026 09:15:33 "Und bei What's
                      # New nehmen wir als Text Small Fixes for Large Systems."); Stufen S2 und S2b des Bauplans
                      # analysen/bauplan_startlesung.md, der CHANGELOG-Abschnitt nennt sie.
                      # Davor 0.1.1.050: neuer Box-Eintrag „Small fixes.“ (Eigentuemer 03.11.2026 15:36:15 "Sorry, what's new, meine ich. Nur small fixes.");
                      # Stufen FX1 bis FX9, der CHANGELOG-Abschnitt nennt sie.
                      # Davor 0.1.1.049: kein neuer Box-Eintrag (Eigentuemer 02.11.2026 10:18:18 "Ja, Nummer vorbereiten" auf den Vorschlag
                      # ohne Eintrag); Stufe RS1, der CHANGELOG-Abschnitt nennt sie.
                      # Davor 0.1.1.048: neuer Box-Eintrag zum Schalter je Waechter aus Stufe EE1 (eigene_pruefen); Inhalt vom
                      # Eigentuemer 31.10.2026 13:34:30/13:34:31, Wortlaut DE/EN abgenommen 13:35:18 ("Passt, Lauf starten");
                      # dazu Stufe I1, der CHANGELOG-Abschnitt nennt beide.
                      # Davor 0.1.1.047: Box-Eintrag von 0.1.1.046 unveraendert; 0.1.1.046 blieb unveroeffentlicht (Lauf gestoppt,
                      # Eigentuemer 30.10.2026 "Ja, stoppen und fixen" wegen O953); dazu Stufe W1c (Meldewege beim
                      # Nachladen der Waechter), der CHANGELOG-Abschnitt nennt sie.
                      # Davor 0.1.1.046: Box-Eintrag zum Live-Waechter aus 0.1.1.045 (Eigentuemer 30.10.2026 21:03:14 "Ja, Box mit
                      # 0.1.1.046"; Anlass 21:00:49 "wir haben in 45 nicht den whatsnew test  vergessen anzupassen"), sonst
                      # keine Aenderung; Lauf auf das Wort 21:05:55 "wir machen einen neuen lauf damit wir den aktuellen text
                      # raus bekommen".
                      # Davor 0.1.1.045: KEIN Box-Eintrag wie bei 0.1.1.044 (Eigentuemer 30.10.2026 17:18:13 "Ohne Box-Eintrag");
                      # die Nummer traegt Stufe W1 und den Fix W1b, 0.1.1.044 blieb unveroeffentlicht (Release-Lauf rot).
                      # Der Text steht nur im CHANGELOG.
                      # Davor 0.1.1.043: Box-Eintrag und CHANGELOG-Texte wie 0.1.1.042, die nie veroeffentlicht wurde und hier aufgeht;
                      # Eigentuemer 28.10.2026 15:35:04 ("What's new und changelog lassen wir so. Das sind irrelevante
                      # Aenderungen."), im CHANGELOG nur die Klammer "(seen in a Proxmox VM)" gestrichen (15:35:40 "ja"; der
                      # Feldtester betreibt einen LXC-Container, keine VM). Neu in dieser Nummer: TS3 und TS4 (Randspalte).
                      # Davor 0.1.1.042: Box-Eintrag mit zwei Punkten (korrigierte Statistik der Seite Heute, automatisches Aufraeumen
                      # alter, ungenutzter Daten nach 7 Tagen), Wunsch des Eigentuemers 28.10.2026 13:06:44 ("korrigierte Statistik
                      # oder Fehlerfixes in der Statistik und automatisches Aufraeumen von alten Daten aelter als 7 Tage"), Wortlaut
                      # DE und EN abgenommen 13:09:58 ("Passt so"); Bauplaene analysen/bauplan_today_statistik.md (TS1, TS2),
                      # analysen/bauplan_datenordner_klein.md (DK1 bis DK5) und analysen/bauplan_kartenabfrage_start.md (KS1,
                      # nur CHANGELOG, Satz abgenommen 13:06:17).
                      # Davor 0.1.1.041: Box-Eintrag Lernlauf (Norm-Schritt mit voller Stunde, Erfolgszeilen nicht mehr als Fehler),
                      # Inhalt vom Eigentuemer 27.10.2026 19:03:21 ("Ja, 0.1.1.041 bekommt den Lernlauf-Eintrag, der Aufraeum-Eintrag
                      # kommt mit der naechsten Version."); Stufen N1 bis N3 des Bauplans analysen/bauplan_lernlauf_korrekturen.md.
                      # Davor 0.1.1.040: Box-Eintrag mit zwei Punkten (Seite Unbekannte, Namen bei mehreren Personen), Inhalt vom
                      # Eigentuemer 26.10.2026 17:48:16, abgenommen mit dem Ketten-Go 18:26:32 ("Nummer mit CHANGELOG und Box nach
                      # Entwurf"); der nie veroeffentlichte Eintrag 0.1.1.039 geht darin auf, CHANGELOG mit Buendel 0.1.1.038 und 0.1.1.039.
                      # Davor 0.1.1.039: Box-Eintrag Seite Unbekannte (abgenommen 26.10.2026), CHANGELOG mit FU1 und Buendel 0.1.1.038
                      # Lauf nur gpu, ohne Veroeffentlichung (Eigentuemer 25.10.2026). CHANGELOG-Abschnitt vom
                      # Eigentuemer 26.10.2026 abgenommen ("changelog passt"); Box unveraendert, nur STAND geht hoch.
                      # Am 24.10. war die Nummer fuer OA1 allein vorgesehen; ein Lauf damit fand nicht statt.
                      # Davor 0.1.1.036: Eigentuemer 24.10.2026 00:20:55 (Befehlsbuch): "Ja, What's-new fuer 0.1.1.036 so
                      # uebernehmen (Box unveraendert, CHANGELOG wie im Entwurf)". Box unveraendert: nur STAND geht hoch;
                      # neu im Code: PK1, PK1b, PK3, PK1c, LK1, PK2 (Katalog-Fortschreibung, Systemseite, Vorwaermen,
                      # Nutzungsjournal). Entwurf analysen/whatsnew_0_1_1_036_entwurf.md.
                      # Davor 0.1.1.035: Eigentuemer 23.10.2026 10:58:14 (Befehlsbuch): "Whatsnew bleibt wie bei der vor ersinne"
                      # (Lesart der Session: wie bei der Vorversion), Lauf 10:58:47 ("Lauf starten alle normal"). Box
                      # unveraendert: nur STAND geht hoch; neu im Code: TW1 (Abfragetakt und Clip-Wartezeit).
                      # Davor 0.1.1.034: Eigentuemer 22.10.2026 17:08:00 (Befehlsbuch): "Alles klar passt" auf Box-Zeile
                      # und CHANGELOG-Entwurf (Priorität je Kamera, Stufennamen je Sprache wie in core/texte); Nummer
                      # auf 20:05:26 ("die Nummer setzen und den Lauf starten,  ja"). Neu im Code: CL1/CL1b, SZ1, FL1, KG1,
                      # D1, D2, D3a, D3b.
                      # Davor 0.1.1.033: Eigentuemer 21.10.2026 15:17:31 (Befehlsbuch): "Box-Zeile und CHANGELOG-Entwurf für
                      # 0.1.1.033 passen so, LIFO-Absatz nach der LZ1-Bilanz gegen den Code prüfen." und 16:28:10 "Danach die
                      # Nummer 0.1.1.033 mit den freigegebenen Texten setzen und committen." Neuer Box-Eintrag 0.1.1.033
                      # (eine Zeile, Backlog FIFO auf LIFO); neu im Code sind KE1, VA1, LZ1 und NZ1 mit ihrer Doku.
                      # Davor 0.1.1.032: Eigentuemer 20.10.2026 21:21:23 (Befehlsbuch): "Ja, der CHANGELOG-Absatz passt, Box
                      # unverändert. Setz die Nummer 0.1.1.032 und committe sie." Box unveraendert: nur STAND geht hoch;
                      # neu im Code sind ET1 (ec18aafd), Doku ET2 (de38d63d).
                      # Davor 0.1.1.031: Eigentuemer 20.10.2026 15:05:24 (Befehlsbuch): "Wenn du mit Bauen bzw. Dem Kette Lauf
                      # durch bist starte den Lauf normal". Box unveraendert: nur STAND geht hoch; neu im Code sind UZ1
                      # (b9b461e4), ST1/ST1b (114ead40), VOD1 (d194b594), VOD2 (1ecdf237), VL1 (44fd4d76), HA1 (ef678d53)
                      # und HA2 (17efa93a).
                      # Davor 0.1.1.030: Eigentuemer 19.10.2026 17:21:56 (Befehlsbuch): "Commit L2, D1b und S1, Nummer 0.1.1.030".
                      # Box unveraendert: nur STAND geht hoch; 0.1.1.029 wurde nicht veroeffentlicht (Stufe 7 hielt an)
                      # und geht in 0.1.1.030 auf; neu im Code sind D1b (a4953ae2) und die Startlesung S1 (96769de2).
                      # Davor 0.1.1.029: Eigentuemer 19.10.2026 (Befehlsbuch): "wir machen hier aber nur ein comact vorher
                      # koennen wir doch schon den cuda lauf starten oder ?". Box unveraendert: nur STAND geht hoch;
                      # neu im Code sind die Debug-Stempel der Stufe D1 des Bauplans analysen/bauplan_vorlauf_diagnose.md
                      # (c2c928b8) und der Lesebrief-Absatz Migrationsphase (L1, 1d375938).
                      # Davor 0.1.1.028: Eigentuemer 19.10.2026 11:35:52 (Befehlsbuch): "ja" auf die Frage "Soll ich die
                      # Nummer 0.1.1.028 setzen und den Lauf fuer cuda und gpu vorbereiten?". Box unveraendert: nur
                      # STAND geht hoch, der Eintrag 0.1.1.021 bleibt; neu im Code ist die Namensliste je
                      # Referenz-Stand, Stufe N1 des Bauplans analysen/bauplan_namensliste.md (c5a734ca), mit dem
                      # Nachzug G1 an der Probe (160fef23).
                      # Davor 0.1.1.027: Eigentuemer 18.10.2026 21:43:03 (Befehlsbuch): "ok neuer cuda lauf mit neuer
                      # version". Box unveraendert: nur STAND geht hoch, der Eintrag 0.1.1.021 bleibt; neu im Code
                      # ist der Fix CUDA-Messpaare, Stufe MP1 des Bauplans analysen/bauplan_cuda_messpaare.md
                      # (3d96cc44); 0.1.1.026 lief mit dem Code davor rot (Lauf 20261018_202733).
                      # Davor 0.1.1.026: Eigentuemer 18.10.2026 20:24:58 (Befehlsbuch): "Ja, die Aenderungen an ED001 und
                      # ED004 aus 0b848748 sind so freigegeben; Nummer 0.1.1.026 setzen und committen, dann den
                      # cuda-Lauf starten." Box unveraendert: nur STAND geht hoch, der Eintrag 0.1.1.021 bleibt; neu
                      # im Code ist die CUDA-Messsteuerung MS1/MS2 des Bauplans analysen/bauplan_cuda_messsteuerung.md
                      # (0b848748, in einer Codex-Sitzung gebaut).
                      # Davor 0.1.1.025: Eigentuemer 18.10.2026 16:42:24 (Befehlsbuch; aus einer OpenCode-Sitzung ueber
                      # den Befehlsbuch-Hook eingetragen), Startzeile "Lauf starten cuda normal" mit Halt nach Stufe 4
                      # Teil 1, zum vorbereiteten Ablauf "Nummer wie bei .024, Box und CHANGELOG-Text bleiben". Box
                      # unveraendert: nur STAND geht hoch, der Eintrag 0.1.1.021 bleibt; neu im Code sind die Stufen
                      # GB1 und GB2 des Bauplans analysen/bauplan_geometrien_messbudget.md (2d517fe4).
                      # Davor 0.1.1.024: Eigentuemer 18.10.2026 13:50:35 "ja" (Befehlsbuch; aus einer OpenCode-Sitzung ueber
                      # den Befehlsbuch-Hook eingetragen) zum Ablauf "Box und CHANGELOG-Text bleiben, nur die Nummer
                      # ist neu". Box unveraendert: nur STAND geht hoch, der Eintrag 0.1.1.021 bleibt; neu im Code
                      # ist Stufe WP1 des Bauplans analysen/bauplan_worker_performance.md (62323e54).
                      # Davor 0.1.1.023: Eigentuemer 18.10.2026 09:38:20 (Befehlsbuch; aus einer OpenCode-Sitzung ueber
                      # den Befehlsbuch-Hook eingetragen): "starte den release lauf nochmal normal neue version, whats
                      # new und change log bleibt". Box unveraendert: nur STAND geht hoch, der Eintrag 0.1.1.021
                      # bleibt; gleicher Produktcode wie 0.1.1.022 (dessen Lauf 20261018_091126 endete nach Test 1).
                      # Davor 0.1.1.022: Eigentuemer 18.10.2026 09:03:38 (Befehlsbuch; aus einer OpenCode-Sitzung ueber
                      # den Befehlsbuch-Hook eingetragen): "0.1.1.022 passt, whatsnew und change log beluibt es geht
                      # nur um eine test". Box unveraendert: nur STAND geht hoch, der Eintrag 0.1.1.021 bleibt, die
                      # Box erscheint nicht neu; neu im Code ist der Bauplan analysen/bauplan_feldtempo.md (T1 bis T3).
                      # Davor 0.1.1.021: Eigentuemer 16.10.2026 18:48:02 (Befehlsbuch): "Ja, Nummer 0.1.1.021
                      # vorbereiten: Box unveraendert, CHANGELOG-Entwurf englisch und deutsch an mich". Der Eintrag
                      # 0.1.1.020 wandert unveraendert auf 0.1.1.021; neu im Code ist Stufe R6 (Startzeile Schritt 6,
                      # offene Liste O650).
                      # Davor 0.1.1.020: neuer Eintrag, Eigentuemer 16.10.2026 13:14:16 und 13:26:00 (Befehlsbuch;
                      # Wortlaut und Herkunft am Eintrag 0.1.1.021 unten).
                      # Davor 0.1.1.019: Eigentuemer 16.10.2026 09:06:26 (Befehlsbuch): "Ja, die Box wandert
                      # unveraendert auf 0.1.1.019, Nummer erhoehen und committen." Gleicher Produktcode wie
                      # .018; der Lauf der .018 (Debug im Testbett) wurde in Test 2 auf Wort des Eigentuemers
                      # abgebrochen (offene Liste O646), neue Nummer je Lauf (Eigentuemer 15.10.2026 14:27:11).
                      # Davor 0.1.1.018: Eigentuemer 15.10.2026 21:23:03 (Befehlsbuch): "Ja, die Box wandert
                      # unveraendert auf 0.1.1.018, Nummer erhoehen und committen. Danach Compact und Lauf
                      # wiederholen." Gleicher Code wie .017; der Lauf der .017 brach in Test 2 als Stillstand ab
                      # (offene Liste O646), neue Nummer je Lauf (Eigentuemer 15.10.2026 14:27:11).
                      # Davor 0.1.1.017: Eigentuemer 15.10.2026 20:45:52 (Befehlsbuch): "Ja, die Box wandert
                      # unveraendert auf 0.1.1.017, Nummer erhoehen und committen." Die .016 laeuft seit
                      # 15.10. 19:03 als lokaler Prod-Stand und blieb unveroeffentlicht; der Box-Eintrag
                      # wandert nur auf die neue Nummer, Text unveraendert, STAND wandert mit (Bauplan
                      # analysen/bauplan_aehnlich.md, Stufe AE6 Punkt 8).
                      # Davor 0.1.1.016: Eigentuemer 15.10.2026 16:54:44 (Befehlsbuch): "Ja, die What's-new-Box
                      # wandert unverändert auf 0.1.1.016, Nummer erhöhen und committen." Neue Nummer je
                      # Lauf (Eigentuemer 15.10.2026 14:27:11); die .015 lief nur als lokaler Prod-Stand vom
                      # 14.10. und blieb unveroeffentlicht; der Box-Eintrag wandert nur auf die neue Nummer,
                      # Text unveraendert, STAND wandert mit (Bauplan analysen/bauplan_aehnlich.md, Stufe AE5
                      # Punkt 7).
                      # Davor 0.1.1.015: Eigentuemer 13.10.2026 19:17:32 (Befehlsbuch): "Also wäre das
                      # die 15." Die .014 blieb nach rotem Lauf 13.10. 17:45 (Stufe 4 intel und
                      # cuda-nb, Modell-Sieb) unveroeffentlicht, Fix 0.1.1.015; der Box-Eintrag
                      # wandert nur auf die neue Nummer, Text unveraendert, STAND wandert mit.
                      # Davor 0.1.1.014: Eigentuemer 13.10.2026 15:45:08 (Befehlsbuch): "Stufe K2 bauen"
                      # als Startwort auf die Vorlage. Die .013 blieb nach rotem Lauf 13.10.
                      # 10:17 (Stufe 4 intel) unveroeffentlicht, Fix 0.1.1.014; der Box-Eintrag
                      # wandert nur auf die neue Nummer, Text unveraendert, STAND wandert mit.
                      # Davor 0.1.1.013: Eigentuemer 12.10.2026 22:13:53 (Befehlsbuch): "Ok" auf das
                      # Umhaengen. Die .012 blieb nach rotem Lauf 11.10. 21:25 (Stufe 4)
                      # unveroeffentlicht, Fix 0.1.1.013; der Box-Eintrag wandert nur auf die
                      # neue Nummer, Text unveraendert, STAND wandert mit.
                      # Davor 0.1.1.006: Eigentuemer 30.09.2026 ~12:44 (Befehlsbuch): "der Bereich
                      # What's New bleibt es aendert sich nur die Versionsnummer" — kein neuer
                      # Box-Eintrag, nur STAND wandert mit.
                      # Historie .547: Eigentuemer 25.09.2026 06:54:15 (Befehlsbuch): "Whausnew einfach
                      # test" — der erste Lauf des Release-Modells 3.0 (Stufen 1 bis 4) soll an
                      # 1a nicht haengen. KEIN neuer Box-Eintrag: die Box bleibt Wort fuer Wort
                      # die der .545, nur STAND wandert mit (Mechanik s. o.). Vor einer
                      # Veroeffentlichung der .547 wird der Box-Inhalt mit dem Eigentuemer
                      # abgestimmt (Memory whatsnew-inhalt-abstimmen).
                      # Davor: "0.1.0.546"   # .546: INTERNER Stand, kein Release — nur Messwerkzeug (Zeit und
                      # Warteschlangen-Tiefe je Inferenz im Log und in /health, Hang-Suche
                      # am Wirt). Nichts, was ein Nutzer an der Oberflaeche sieht, also
                      # KEIN neuer Box-Eintrag: die Box bleibt Wort fuer Wort die der .545,
                      # nur STAND wandert mit (Mechanik s. o.).
                      # Davor: "0.1.0.545"   # .545: Fix-forward-Release nach rotem Datenschutz-Gate der .544 (Testername im Docstring), Box unveraendert wie vom Inhaber fuer .544 entschieden (21.09.2026 ~09:20) — „What's New bleibt identisch mit
                      # der Version davor, nur die Versionsnummer wird angehoben." KEIN
                      # neuer Box-Eintrag (Simo-Korrekturen, Serien-Fix, Speicher-Paket
                      # bleiben ohne Box-Zeile), nur STAND hoch — Mechanik s. o.
                      # Davor: "0.1.0.543"   # .543 traegt ZWEI Box-Eintraege: den PERSOENLICHEN des
                      # Inhabers, Wortlaut DE+EN von ihm abgenommen (20.09.2026
                      # ~14:15 „perfekt"), woertlich uebernommen, ES/IT/FR/FI
                      # uebersetzt. NICHT konsolidiert — .542 ist bereits
                      # ausgeliefert, ein Umhaengen zeigte dieselben vier Saetze
                      # ein zweites Mal als „neu" (Herleitung am Eintrag).
                      # Die beiden FIX-Eintraege von .543 (Karten-Reserve
                      # Issue #32, GPU-Haenger-Heilung) hat der Inhaber am Abend
                      # des 20.09. ABGELEHNT — „Die beiden Fixes lassen wir raus.
                      # Max ganz unten als incl. small fixes."; ihre Entwuerfe
                      # sind ersatzlos raus, statt ihrer steht als LETZTER
                      # Eintrag die schlichte Sammel-Zeile („Also includes small
                      # fixes." / „Dazu kleinere Fixes."). Nichts selbststaendig
                      # gefuellt ([[whatsnew-inhalt-abstimmen]]).
                      # Davor: "0.1.0.542"   # .542 traegt den KONSOLIDIERTEN Box-Eintrag, INHALT VOM
                      # INHABER VORGEGEBEN (18.09.2026 vormittags). Dieser Entscheid
                      # ERSETZT den vom Vorabend („What's-new aendern wir nicht, nur
                      # Versionsnummer") — Anlass ist, dass .542 nicht mehr nur der
                      # cpu-Fix ist, sondern das Umbenennen von Personen mitbringt.
                      # Drei Vorgaben: (a) die TEST-MARKE („fuer den Feldtest, kein
                      # allgemeines Update") FAELLT WEG — mit .542 tragen wieder alle
                      # fuenf Varianten dasselbe `latest`, die Einschraenkung waere
                      # unwahr; (b) Kern-Neubau und Sample-Deckel wortgleich aus der
                      # .541-Box uebernommen; (c) NEU ein Satz zum Umbenennen, Auflage
                      # woertlich „kurz und knapp". Wie am Vorabend gilt: ALLES unter
                      # der EINEN aktuellen Nummer — der .541-Block ist deshalb nicht
                      # stehen geblieben, sondern auf 0.1.0.542 UMGEHAENGT (dasselbe
                      # Verfahren wie .540 -> .541). Der cpu-Fix selbst bleibt
                      # box-los: er loest die Zusage der Box ein, statt sie zu
                      # aendern (Details im CHANGELOG).
                      # Davor: "0.1.0.541"   # .541 traegt den Box-Eintrag des Sammel-Release, INHALT VOM
                      # INHABER VORGEGEBEN (17.09.2026 abends, zwei Entscheide).
                      # (a) KONSOLIDIERUNG: „alles unter der aktuellen Version, nicht
                      # aufgeteilt auf mehrere" — der .540-Eintrag ist deshalb nicht
                      # stehen geblieben, sondern auf 0.1.0.541 UMGEHAENGT; .541 ist
                      # die eine Nummer, unter der alle fuenf Varianten dieses Pakets
                      # ausgeliefert werden. Eintraege 1 (Test-Marke) und 2
                      # (Kern-Neubau) sind wortgleich uebernommen, in allen Sprachen.
                      # (b) EINTRAG 3 OHNE ZAHL („Nummer 1, Zahl raus"): seit der
                      # Werksstaffel je Variante (cpu 120 / gpu-legacy 180 / sonst 240,
                      # core.registry.SAMPLE_DECKEL_WERK) waere die feste „240" fuer
                      # zwei von fuenf Varianten schlicht falsch. Der neue Wortlaut
                      # nennt deshalb nur noch „Werkswert je Variante".
                      # Nichts selbststaendig ergaenzt ([[whatsnew-inhalt-abstimmen]]).
                      # Davor: "0.1.0.540"   # .540 traegt EINEN Box-Eintrag, INHALT VOM INHABER VORGEGEBEN
                      # (17.09.2026, per Nachsteuerung an den Legacy-Bauer, zweimal
                      # praezisiert): die Box wird KONSOLIDIERT — ALLES unter der
                      # EINEN aktuellen Nummer, nicht auf Zwischenversionen
                      # aufgeteilt, kurze Saetze. Inhalt: Test-Marke (fett/rot),
                      # Kern-Neubau der Erkennung samt Tempo (die Aussage der
                      # .537/.527-Box, an dieser Stelle neu formuliert wie
                      # vorgegeben) und NEU der Sample-Deckel. Der Deckel-Satz
                      # steht in der gekuerzten Zweitfassung des Inhabers. Nichts
                      # selbststaendig ergaenzt ([[whatsnew-inhalt-abstimmen]]);
                      # der Wortlaut geht vor der Veroeffentlichung noch einmal
                      # durch (Release-Runbook Stufe 0).
                      # Davor: "0.1.0.539"   # .539 traegt KEINEN Box-Eintrag — die Giftpillen-
                      # Klemme beim Watchdog-Schuss ist ein interner Fix; STAND war
                      # dort nicht mitgezogen worden und wird hier nachgeholt.
                      # Davor: "0.1.0.538"   # .538 traegt KEINEN Box-Eintrag — die MIGraphX-Engine der
                      # rocm-Variante (E6) ist ein interner Bauschritt, und ob
                      # davon ueberhaupt etwas in die Box gehoert, ist mit dem
                      # Inhaber NICHT abgestimmt ([[whatsnew-inhalt-abstimmen]]:
                      # Box-Inhalt wird nie selbstaendig gefuellt). Alles steht im
                      # CHANGELOG. STAND wandert nur mit, damit das Gate
                      # (STAND == VERSION) faehrt.
                      # Davor: "0.1.0.537"   # .537 traegt EINEN Box-Eintrag, INHALT VOM INHABER
                      # VORGEGEBEN (16.09.2026 21:0x): die Box wird
                      # KONSOLIDIERT — ein Eintrag unter 0.1.0.537 mit der
                      # Test-Marke, dem Worker-Umbau-Satz (.527) und dem
                      # Lernlauf-Satz (.526). .537 ist funktionsgleich zur .536
                      # und geht NUR als cuda und gpu raus (bewusste Ausnahme
                      # von der 5-Varianten-Regel, cpu/gpu-legacy/rocm werden
                      # geprueft und nachgezogen).
                      # Davor: "0.1.0.536"   # .536 traegt KEINEN Box-Eintrag — Inhaber-Entscheid
                      # 16.09.2026 woertlich: „Keine Aenderung an der Box, nur
                      # die Version anpassen, sonst nichts Neues." Der
                      # Vordertuer-Umbau der Vergabe (Analyseplaetze sind
                      # Rechenstraenge, Hintergrund-Arbeit haelt ihr eigenes
                      # Konto), das Sammeln in Haeppchen und die Umbenennung
                      # „Analysis slots" -> „Compute threads" stehen im
                      # CHANGELOG. Die Box bleibt Key-Features-only (User
                      # 01.08.); nur STAND wandert mit.
                      # Davor: "0.1.0.535"   # .535 traegt KEINEN Box-Eintrag: Sonde, Grundlinie und
                      # die angehobene Strang-Obergrenze sind Innenleben und
                      # Fehlerfixe zum Feldbefund vom 15.09. Die Box bleibt
                      # Key-Features-only (User 01.08.); nur STAND wandert mit.
                      # Davor: "0.1.0.534"   # .534 traegt KEINEN Box-Eintrag: die Preise des
                      # Kartenhaushalts kommen jetzt von der Karte, auf der die
                      # Anlage wirklich laeuft (statt von den Ankern einer
                      # 6-GB-Karte), die RAM-Wache skaliert mit den
                      # Rechenstraengen, und ein von Frigate nie beendetes
                      # Ereignis haelt die Anlage nicht mehr an. Innenleben und
                      # Fehlerfixe — die Box bleibt Key-Features-only (User
                      # 01.08.).
                      # Davor: "0.1.0.533"   # .533 ist der Aufrufpunkt-Fix zu .532 (die Plaetze wurden
                      # nie wirklich an die Rechenstraenge gebunden) — kein
                      # Box-Eintrag, dieselbe Begruendung wie .532.
                      # Davor: "0.1.0.532"   # .532 traegt KEINEN Box-Eintrag: es ist der Nachzug zum
                      # Feldtest der .531 (Arena-Deckel bekommt das ganze Budget,
                      # Memory-Pattern aus, Ausweg nach zwei eigenen Deckel-
                      # Treffern, Plaetze folgen den Rechenstraengen, die eigene
                      # Kartenbelegung steht im Log). Fehlerfix und Innenleben,
                      # und die Box bleibt Key-Features-only (User 01.08.).
                      # Davor: "0.1.0.531"   # .531 traegt KEINEN Box-Eintrag: der Kartenhaushalt des
                      # CUDA-Workers ist ein Fehlerfix und Innenleben, und die
                      # Box bleibt Key-Features-only (User 01.08.). Nur STAND
                      # wandert mit. Ein Satz dazu liegt dem Inhaber als ENTWURF
                      # vor — er entscheidet, ob die Box ihn bekommt.
                      # .529 ist der FELD-FIX zum Vorfall auf der Feldtester-Anlage vom
                      # 15.09.2026 (Kaltstart mit zwei Rechenstraengen, fuenf Live-
                      # Waechtern und 4K): Bauschritte des Worker-Dienstes laufen jetzt
                      # NACHEINANDER (Geometrie-Bau und Warmlauf unter EINEM Riegel, das
                      # Rechnen bleibt parallel), die Politik-Grenze der Speicher-Wache
                      # haengt bei lesbarem Maschinen-RAM an der MASCHINE statt an der
                      # Waechterzahl, und die Strang-Zahl rechnet gegen das real freie
                      # VRAM der Karte statt nur gegen die eigenen Posten.
                      # KEIN Box-Eintrag: die .527-Box steht unveraendert und ist die,
                      # die der Nutzer zu sehen bekommt; ein Fehlerfix bekommt keinen
                      # eigenen Key-Feature-Eintrag ([[whatsnew-inhalt-abstimmen]]).
                      # STAND wandert nur mit, damit das Gate (STAND == VERSION) faehrt.
                      # Davor: "0.1.0.528"   # .528 ist ein INTERNER FIX vor dem ersten Push von .527 (die .527
                      # ist nie veroeffentlicht worden): die Politik-Grenze der
                      # Speicher-Wache wird auf Backends ohne RAM-Messung aus
                      # gemessenen Container-Posten gerechnet, statt die konfigurierte
                      # Je-Worker-Zahl gegen ein Container-Mass zu stellen (sie schoss
                      # den Worker auf dem CUDA-Notebook alle 600 s ab), dazu die
                      # wiederhergestellte Decode-Meldung und eine gedaempfte
                      # Bibliotheks-Warnung. KEIN Box-Eintrag: die .527-Box steht
                      # unveraendert und ist die, die der Nutzer zu sehen bekommt —
                      # ein Fix an einer nie ausgelieferten Version hat in der Box
                      # nichts verloren ([[whatsnew-inhalt-abstimmen]]). STAND wandert
                      # nur mit, damit das Gate (STAND == VERSION) faehrt.
                      # Davor: "0.1.0.527"   # .527 ist das RELEASE des WORKER-NEUBAUS (E3-Schnitt: der Analyse-
                      # Weg rechnet im neuen worker_dienst auf der GPU). Box-Inhalt vom
                      # User vorgegeben (14.09.2026 ~14:4x, per Nachsteuerung): ZWEI
                      # Eintraege — der betonte Test-Release-Hinweis in der Form der
                      # frueheren Test-Boxen (Marke faerbt den Kopf bis zum ersten
                      # Gedankenstrich) und EIN Satz zum Worker. Der Tempo-Faktor darf
                      # in die Box, aber nur als ehrliche Spanne ohne Nachkommastellen:
                      # gemessen Intel ~4,7-5,1x gegen den Alt-Worker (End-Tempo
                      # Schlusszug C), CUDA 2,5-3,05x (NB-Abholung 14.09.) -> "3-5x".
                      # Keine weiteren Zahlen, keine Benchmarks in der Box.
                      # Davor: "0.1.0.526"   # .526 ist das RELEASE des Lernlauf-Umbaus (.512-.525). Box-Inhalt
                      # MIT dem User abgestimmt (10.09.2026 ~19:2x, "perfekt";
                      # Fassung tester/whatsnew_box_abgestimmt_525.md): VIER
                      # Eintraege, EN woertlich wie abgestimmt. Der .512-ENTWURF
                      # ist dabei ersetzt worden (nie veroeffentlicht, nie
                      # abgestimmt) — genau die Auflage, unter der er stand.
                      # Dazu die Renderer-Auflage des Users: die Marke faerbt nur
                      # den Kopf bis zum ersten Gedankenstrich rot/fett.
                      # Davor: "0.1.0.525"   # .525 ist eine LOG-/SCHALTER-POLITUR aus dem Prod-Pruefbericht
                      # des .523-Standes: der Auto-Export nach Frigate startet nicht
                      # mehr, wenn Frigates eigene Gesichtserkennung bekanntermassen
                      # aus ist (dann endete jede gelungene Uebernahme in einer
                      # `!! … FAILED`-Zeile); die rohen insightface-Init-Zeilen
                      # ("Applied providers: ['CPUExecutionProvider']") liegen im
                      # Dienst-Log hinter dem debug-Schalter; zwei Log-Etiketten
                      # stimmen wieder (Angebot statt Register, struktur-gesperrte
                      # Funde in der Achsen-Bilanz) und ein deutsches Wort ist
                      # englisch. Alles Darstellung/Hygiene, KEINE
                      # Verhaltensaenderung an der Erkennung — also KEIN Box-Eintrag
                      # ([[whatsnew-inhalt-abstimmen]]: Box-Inhalte nur mit
                      # User-Abstimmung). STAND wandert nur mit, damit das Gate
                      # (STAND == VERSION) faehrt.
                      # Davor: "0.1.0.524"   # .524 baut zwei Fixes AM PASS-KNOPF von .521 (User-Bestellung
                      # 10.09.): Abbrechen an der laufenden Anzeige (Fix 11) und
                      # hoechstens EIN interaktiver Klick-Lauf, weitere reihen sich
                      # FIFO ein (Fix 12). Beides betrifft einen Schritt, der noch
                      # NICHT veroeffentlicht ist — also KEIN Box-Eintrag
                      # ([[whatsnew-inhalt-abstimmen]]: Box-Inhalte nur mit
                      # User-Abstimmung, und die .521-Box steht noch aus). STAND
                      # wandert nur mit, damit das Gate (STAND == VERSION) faehrt.
                      # Davor: "0.1.0.523"   # .523 ist ein GATE-/PIN-ZUG: die fuenf compose-Pins auf die neue
                      # VERSION, die .257-Benenn-Stufe am AST statt am Text-Zaehler,
                      # und der Namen-Scrub der Zuschreibungs-Kommentare aus dem
                      # .515-.522-Bauzug. NICHTS davon ist Nutzer-sichtbar, also KEIN
                      # Box-Eintrag ([[whatsnew-inhalt-abstimmen]]: Box-Inhalte nur mit
                      # User-Abstimmung). STAND wandert nur mit, damit das Gate
                      # (STAND == VERSION) faehrt.
                      # Davor: "0.1.0.522"   # .522 ist ein REPARATUR-ZUG (Widerleger-Befunde des .521-Zugs:
                      # Puls-Luecke am Pass-Knopf, Altdaten-Falle im Norm-Schritt,
                      # rmtree neben laufender Ernte). KEIN Box-Eintrag — er behebt
                      # Fehler eines noch unveroeffentlichten Schritts, es gibt nichts
                      # Neues zu zeigen. STAND wandert nur mit, damit das Gate
                      # (STAND == VERSION) faehrt.
                      # Davor: "0.1.0.521"   # .521 PLATZHALTER, MIT DEM USER NICHT ABGESTIMMT. .521 macht den
                      # PASS-KNOPF zu einem MINI-ERNTELAUF (User-Go 10.09.): der Klick
                      # auf einen Durchgang holt sich die Clips, erntet alle Frames,
                      # siebt mit dem Register „Face catalog" der jeweiligen Kamera,
                      # misst die Feature-Norm gebuendelt nach — und filtert erst
                      # danach auf die Person. Damit urteilt am Knopf DASSELBE System
                      # wie im Lernlauf; die zwei Alt-Wege (Pixel-Latte am
                      # gespeicherten Ausschnitt bzw. Konsens + Vorrats-Linie) sind
                      # ersetzt, nicht danebengestellt. Sichtbar wird das als „mehr
                      # und bessere Vorschlaege je Durchgang". Fuer die Box waere das
                      # ein guter Eintrag; der Wortlaut wird vor der Veroeffentlichung
                      # mit dem User durchgegangen ([[whatsnew-inhalt-abstimmen]]),
                      # solange wandert STAND nur mit, damit das Gate (STAND ==
                      # VERSION) faehrt. Was .521 fachlich tut, steht im CHANGELOG.
                      # (.520 hat STAND nicht mitgezogen — der Regler-Zug war rein
                      # intern; nachgeholt mit diesem Zug.)
                      # Davor: "0.1.0.519"   # .519 PLATZHALTER, MIT DEM USER NICHT ABGESTIMMT. .519 ist FIX 10,
                      # die PRAESENZ-DARSTELLUNG (User-Zuschnitt 10.09.): Weiss auf der
                      # Anwesenheitsleiste heisst ab sofort ausschliesslich "der Dienst
                      # lief in dieser Viertelstunde nicht". Bis .518 hiess es zweierlei
                      # — das und "mindestens ein Ereignis irgendeiner Kamera wurde nicht
                      # analysiert" —, und die zweite Bedeutung war die haeufigere: eine
                      # Viertelstunde mit 106 gelungenen Analysen und 12 Luecken stand
                      # weiss da. Gelaufene Slots sind jetzt gruen, Teil-Luecken eine
                      # kleine Ecke auf der gruenen Kachel mit den Zahlen im Tooltip, und
                      # ein spaeter geglueckter Nachhol-Versuch nimmt seine eigene Luecke
                      # zurueck. Fuer die Box waere das ein guter Eintrag (es ist eine
                      # sichtbare Verhaltensaenderung an einer Seite, die Nutzer taeglich
                      # ansehen) — der Wortlaut wird vor der Veroeffentlichung mit dem
                      # User durchgegangen ([[whatsnew-inhalt-abstimmen]]); solange
                      # wandert STAND nur mit, damit das Gate (STAND == VERSION) faehrt.
                      # Was .519 fachlich tut, steht im CHANGELOG.
                      # Davor: "0.1.0.518"   # .518 PLATZHALTER, MIT DEM USER NICHT ABGESTIMMT. .518 ist der
                      # NORM-NACHMESS-JOB (User-Go 10.09. „so bauen"): der Lernlauf
                      # erntet mit den fuenf leichten Achsen und misst die Feature-Norm
                      # danach in EINEM gebuendelten Schritt statt in jedem Ernte-Job.
                      # Fuer den Betreiber aendert sich am ERGEBNIS nichts (dieselbe
                      # Messbasis, dieselben Latten, dieselben Entscheidungen) — es
                      # aendert sich, WAS ein Lauf an Speicher braucht: die
                      # Analyse-Plaetze bleiben gleich leicht, statt dass jeder von
                      # ihnen eine eigene 2,7-GB-Session bauen kann. Ein Box-Eintrag
                      # ist faellig, sobald der Zug veroeffentlicht wird; solange
                      # bleibt es ein LOKALER Bau, und STAND wandert nur mit, damit das
                      # Gate (STAND == VERSION) faehrt. Der Wortlaut wird vor der
                      # Veroeffentlichung mit dem User durchgegangen
                      # ([[whatsnew-inhalt-abstimmen]]); was .518 fachlich tut, steht
                      # im CHANGELOG.
                      # Davor: "0.1.0.517"   # .517 PLATZHALTER, MIT DEM USER NICHT ABGESTIMMT. .517 ist der
                      # NORM-ENTSCHEID (User 10.09. nach Sichtung am Norm-Schieber):
                      # der Grundwert der Norm-Achse im Register "Face catalog" ist
                      # jetzt 20 statt der geliehenen 22,0 (756 Ernte-Bilder, Median
                      # 20,7), und den Norm-Regler gibt es nur noch DORT — im Register
                      # "Recognition" wird die Feature-Norm nicht gemessen, ein Regler
                      # ohne Wirkung ist schlechter als keiner. Die Achse selbst bleibt
                      # in beiden Registern (je Kamera einstellbar und gespeichert).
                      # Ein Box-Eintrag ist faellig, sobald der Zug veroeffentlicht
                      # wird; solange bleibt es ein LOKALER Bau, und STAND wandert nur
                      # mit, damit das Gate (STAND == VERSION) faehrt. Der Wortlaut wird
                      # vor der Veroeffentlichung mit dem User durchgegangen
                      # ([[whatsnew-inhalt-abstimmen]]); was .517 fachlich tut, steht im
                      # CHANGELOG.
                      # Davor: "0.1.0.516"   # .516 PLATZHALTER, MIT DEM USER NICHT ABGESTIMMT. .516 ist die
                      # ALT-LATTEN-ABLOESUNG (User-Go 10.09., Sechs-Achsen-Verfassung
                      # "keine Altlasten mitschleppen"): die zwei GLOBALEN Guete-Regler
                      # samt ihrer Seite verschwinden, alle ihre Verbraucher lesen das
                      # Register "Face catalog" je Kamera, und die Norm-Achse des
                      # Katalog-Registers geht werksseitig AN. Das ist eine sichtbare
                      # Verhaltensaenderung fuer jeden, der den Lernlauf nutzt (die
                      # Gruppen-Flaeche verwarf bis .515 fast alles, was das Sieb
                      # durchliess) — ein Box-Eintrag ist faellig, sobald der Zug
                      # veroeffentlicht wird; solange bleibt es ein LOKALER Bau, und
                      # STAND wandert nur mit, damit das Gate (STAND == VERSION) faehrt.
                      # Der Wortlaut wird vor der Veroeffentlichung mit dem User
                      # durchgegangen ([[whatsnew-inhalt-abstimmen]]); was .516 fachlich
                      # tut, steht im CHANGELOG.
                      # Davor: "0.1.0.515"   # .515 PLATZHALTER, MIT DEM USER NICHT ABGESTIMMT. .515 baut die zwei
                      # weiteren Sensoren in den Worker ein (User-Go 10.09.): die FEATURE-NORM
                      # und die KANTEN-LATTE werden fuenfte und sechste Achse derselben
                      # Sieb-Mechanik, in beiden Registern, je Kamera und global. Die Norm kommt
                      # werksseitig AUS (0), die Kanten-Latte mit 25 px — also genau dem Wert,
                      # der bisher als Konstante im Stimmweg stand. Nach heutigem Stand aendert
                      # sich am Verhalten des Normalwegs damit NICHTS; im Lernlauf-Sieb ist die
                      # Kanten-Achse neu. Ein Box-Eintrag ist faellig, sobald der Zug
                      # veroeffentlicht wird; solange bleibt es ein LOKALER Bau, und STAND
                      # wandert nur mit, damit das Gate (STAND == VERSION) faehrt. Der Wortlaut
                      # wird vor der Veroeffentlichung mit dem User durchgegangen
                      # ([[whatsnew-inhalt-abstimmen]]); was .515 fachlich tut, steht im CHANGELOG.
                      # Davor: "0.1.0.514"   # .514 PLATZHALTER, MIT DEM USER NICHT ABGESTIMMT. .514 ist Etappe 3 des
                      # Lernlauf-Umbaus ("ein Sieb"): der Lernlauf siebt seitdem mit denselben
                      # vier Reglern wie die Erkennung, nur mit eigenen Werten, und das
                      # Register "Face catalog" bekommt dafuer die zwei fehlenden Regler.
                      # Anders als .513 ist das ausdruecklich KEINE verhaltensneutrale Etappe —
                      # ein Lernlauf behaelt danach anderes Material als vorher. Genau deshalb
                      # ist hier ein Box-Eintrag faellig, sobald der Zug veroeffentlicht wird;
                      # solange bleibt es ein LOKALER Bau auf der Werkbank, und STAND wandert
                      # nur mit, damit das Gate (STAND == VERSION) faehrt. Der Wortlaut wird vor
                      # der Veroeffentlichung mit dem User durchgegangen
                      # ([[whatsnew-inhalt-abstimmen]]); was .514 fachlich tut, steht im CHANGELOG.
                      # Davor: "0.1.0.513"   # .513 PLATZHALTER, MIT DEM USER NICHT ABGESTIMMT. .513 ist Etappe 1 des
                      # Lernlauf-Umbaus ("Messkern") und ausdruecklich VERHALTENSNEUTRAL: keine
                      # Latte, kein Sieb, kein Urteil aendert sich, es gibt also nichts, was ein
                      # Nutzer an seiner Anlage merken wuerde. Deshalb KEIN eigener Box-Eintrag
                      # (User-Entscheid 02.08.: nicht jede Version bekommt einen — abgestimmt sein
                      # muss aber jede, darum wandert STAND mit). Vor jeder Veroeffentlichung wird
                      # der Box-Inhalt mit dem User durchgegangen ([[whatsnew-inhalt-abstimmen]]);
                      # was .513 fachlich tut, steht im CHANGELOG.
                      # Davor: "0.1.0.512"   # .512 ACHTUNG: Box-Inhalt ist ein ENTWURF, NICHT abgestimmt. .512 ist ein
                      # rein LOKALER Bau (vier Fixes aus der Katalog-Diagnose 09.09., kein Push,
                      # kein Deploy); der Eintrag steht hier, damit das Gate (STAND == VERSION)
                      # faehrt, und wird vor jeder Veroeffentlichung mit dem User durchgegangen
                      # und ersetzt ([[whatsnew-inhalt-abstimmen]]).
                      # Davor: "0.1.0.511"   # .511 Box-Inhalt MIT dem User abgestimmt (08.09.2026, EN-Wortlaut vom
                      # User vorgegeben): DREI Eintraege — ROCm-Fix samt neuer Ladeprobe im
                      # Gate, die neu gebaute Katalog-Pruefung samt einmaliger Ruecksetzung
                      # der Katalog-Latte, und der Ausblick auf die Neu-Eichung des
                      # Lernlaufs. Der Ruecksetz-Satz steht ausdruecklich MIT drin: er
                      # ueberschreibt gesetzte Kalibrierwerte, das darf niemand erst am
                      # Verhalten merken.
                      # Davor: "0.1.0.510"   # .510 Box-Inhalt MIT dem User abgestimmt (07.09.2026 20:0x, Fassung in
                      # backups/bau_0510/whatsnew_0510.txt): EIN Eintrag, EN woertlich wie
                      # abgestimmt. Die Interna des Zugs (fail-closed Guete je Fund, Clip-Tor
                      # am Ereignis-Weg, haltende Schlange bei Frigate-Ausfall, Masken im
                      # Support-Export) bleiben BEWUSST draussen — sie stehen im CHANGELOG.
                      # Davor: "0.1.0.509"   # .509 = .508 + Clip-Download-Tor, Lernlauf-Haertung (J13) und die
                      # Review-Fixes. Box-Inhalt UNVERAENDERT (E-O3, User 06.09.: „What's-new-Text
                      # aendern wir nicht.") — der .508-Eintrag traegt jetzt die Nummer .509, wie
                      # schon von .505 auf .506 und von .507 auf .508. .508 wurde nie
                      # veroeffentlicht, verschmolzen verliert also niemand einen Hinweis.
                      # Davor: "0.1.0.508"   # .508 Box-Inhalt User 06.09. frueh: der Satz steht EINMAL. Bis .507 lag
                      # derselbe Wortlaut zweimal in der Liste (Eintrag .506 UND .507), und die
                      # Box zeigt die letzten zehn Eintraege — der Nutzer sah die Zeile also
                      # doppelt untereinander (Befund J3 des .507-Deploy-Zugs). Beide Eintraege
                      # sind zu EINEM ("0.1.0.508") verschmolzen, Text unveraendert in allen
                      # fuenf Sprachen (E-O3 gilt weiter: „What's-new-Text aendern wir nicht.").
                      # .507 wurde nie veroeffentlicht und wandert deshalb mit — genau das
                      # Muster, mit dem .506 den .505-Eintrag uebernommen hat.
                      # Davor: "0.1.0.507"   # .507 Box-Inhalt User 05.09. 23:30 (Entscheid E-O3, bauplan_0507.md §1.3):
                      # „What's-new-Text aendern wir nicht." Der .507-Eintrag traegt WOERTLICH
                      # denselben Text wie der .506-Eintrag in allen fuenf Sprachen, nur die
                      # Nummer wandert. Der Zug selbst (Klick hat Vorfahrt, keine automatische
                      # Pass-Ernte, Personenseite, Kettungs-Modus) bekommt also KEINEN eigenen
                      # Satz in der Box — abgestimmt ist er trotzdem, deshalb STAND hoch.
                      # Davor: "0.1.0.506"   # .506 = .505 + Fix aus dem Prod-Funktionstest (Ereignis-Tabelle lief bei
                      # 900 px in den Body; Gate S9 rot -> fix-forward, Version hoch, Box-Inhalt
                      # UNVERAENDERT: der .505-Eintrag traegt jetzt die Nummer .506, weil .505 nie
                      # veroeffentlicht wurde).
                      # Davor: "0.1.0.505"   # .505 Box-Inhalt User 05.09. ~14:00: EIN Punkt (parallele Analyse
                      # auf beiden Wegen + Lernlauf nutzt freie Plaetze fair mit), OHNE
                      # den "Testversion"-Punkt (User: "bleibt wie es ist nur ohne test").
                      # .505 laeuft zunaechst nur auf den eigenen Maschinen (Haus-Bauzug
                      # bauplan_0505.md), Box-Inhalt trotzdem abgestimmt, weil ins Image gebacken.
                      # Davor: "0.1.0.504"   # .504 = reiner STAND-Bump: Box-Inhalt UNVERAENDERT gegenueber
                      # .503 (der GPU-Schalter-Punkt + "Testversion", User-Wortlaut
                      # 04.09.). .504 traegt nur die drei Oberflaechen-Korrekturen an
                      # der GPU-Seite — Interna, kein Box-Eintrag.
                      # Davor: "0.1.0.503"   # .503 Box-Inhalt User 04.09.: EIN Punkt, der GPU-Schalter fuer
                      # Parallelverarbitung (Wortlaut vom User vorgegeben, s. Eintrag unten).
                      # Davor: "0.1.0.501"   # .501 = Release-Nummer (.500 lief nur intern auf den Testsystemen; der Support-Re-Analyse-Fix 62346ee kam danach — ein Image, ein Commit). Box-Inhalt User 03.09. ~23:55: ein Punkt "deutlich
                      # verbesserte Gesichtserkennung" + die zwei .414-Punkte
                      # (Anwesenheit, Today) unter DIESER Nummer — .414 ist
                      # zurueckgezogen und taucht nirgends mehr auf.
                      # Davor: .416 = reiner STAND-Bump (Haus-Stand Testbett-Einspielung:
                      # POST /support/einspielen schickt ein Szenario gezielt durch
                      # die Erkennung EINER Kamera — Werkzeug fuer die Nachstellung
                      # fremder Systeme, kein Box-Eintrag).
                      # Davor: .415 = reiner STAND-Bump (Hotfix: Deadlock im live_only-Uebersprung,
                      # Tester-Realfall 02.09. abends — kein Box-Eintrag, Bugfix).
                      # Davor: .414 Box-Inhalt User 02.09. 18:45 — RELEASE-Version: GENAU zwei
                      # Eintraege, "Einbau einer Anwesenheitserkennung" und "Neubau der
                      # Today-Seite". Sonst nichts (kein Systemstatus, keine Live-Texte,
                      # keine Bugfixes) — der Wortlaut ist so abgestimmt und wird nicht
                      # ohne neue Abstimmung ergaenzt.
                      # Davor: .413 = reiner STAND-Bump (Today: Live-Namen nur noch aus Stufe-2-
                      # Namensmeldungen, nur-live-Karte fuehrt auf den Live-Auftritt) —
                      # Box-Inhalt unveraendert, vor einem Release mit dem User abstimmen.
                      # Davor: .412 = reiner STAND-Bump (Today neu: Personenkarten mit Anwesenheits-
                      # Miniatur, gedeckelte Durchgaenge, keine Gruppenkachel/kein Live-Block;
                      # Live-Meldetexte kurz; Bilder lazy).
                      # Davor: .411 = reiner STAND-Bump (Marge im Live-Urteil T0c, Pushover-Leerlauf,
                      # tmp-Kollision core/atomar, Live-Einleitungssatz).
                      # Davor: .410 = reiner STAND-Bump (Systemstatus: RAM-Kachel Cache-Trennung, Queue nach
                      # Betriebsart, Backlog-Verlauf, Live-Schalter).
                      # Davor: .409 = reiner STAND-Bump (Anwesenheitsseite /anwesenheit, Z4).
                      # Davor: .408 = reiner STAND-Bump (Anwesenheits-Marken, unsichtbarer Vorlauf).
                      # Davor: Eintraege fuer .380 (Unknown-Umbau, Support-Vollzugriff) VOR Release mit User abstimmen (User 30.08.:
                      # "whatsnew bleibt wie es ist").
                      # Davor: .371 = reiner STAND-Bump (User 30.08.:
                      # "whatsnew bleibt wie es jetzt ist" — die Box
                      # erscheint dadurch nicht neu). Davor: .370 (Anzeige des
                      # Fern-Support-Schalters) — kein Box-Eintrag
                      # .369 = reiner STAND-Bump (Namen mit Apostroph im
                      # Lernlauf) — Box-Eintrag nach Abstimmung
                      # .368 = reiner STAND-Bump (Steckbriefe nur einmal je
                      # Kamera + Auffrisch-Knopf) — Box-Eintrag nach Abstimmung
                      # .367 = reiner STAND-Bump (harte Linien auch im Sieb) —
                      # Box-Eintrag erst nach Abstimmung mit dem User
                      # .366 = reiner STAND-Bump (ein Massstab je Bilderliste,
                      # Veto-Linie 21,75) — Box-Eintrag erst nach Abstimmung
                      # mit dem User, wir veroeffentlichen gerade nicht
                      # .365 = reiner STAND-Bump (Fortsetzungs-Haken
                      # nicht mehr vorbelegt)
                      # .364 = reiner STAND-Bump (intelligentes Lernen, beide
                      # Schalter AUS ausgeliefert — Box-Eintrag erst, wenn der
                      # User ihn abgestimmt hat und die Schalter an sind)
                      # .363 = reiner STAND-Bump (Support-Zugriff; Box-Eintrag
                      # kommt abgestimmt mit dem naechsten Release)
                      # .362 = reiner STAND-Bump (Waechter-Selbstheilung Nachruestung; Box-Eintrag
                      # kommt abgestimmt mit dem naechsten Release)
                      # .351 = reiner STAND-Bump (Kalibrierseite Phase 1b; Box
                      # wird beim naechsten Release MIT dem User abgestimmt).
                      # .350 = reiner STAND-Bump (Belichtungsachse; Box-Eintrag
                      # wird beim naechsten Release MIT dem User abgestimmt).
                      # .349 = reiner STAND-Bump (Issue-26-Fix Anker-Uebernahme);
                      # der .347-Eintrag bleibt der neueste.
                      # .348 = reiner STAND-Bump ohne Box-Aenderung (Feldtester-Fix
                      # self.cfg im /heute-Zweig); der .347-Eintrag (User-diktiert)
                      # bleibt der neueste.
                      # .340 = reiner STAND-Bump ohne Box-Eintrag (Start-Nachhol-
                      # Schalter; Box-Abstimmung mit dem naechsten Release).
                      # .333-.335 = reine STAND-Bumps ohne Box-Eintrag (UI-Fix
                      # Anker-Kacheln, Audit-Fixes, det-size-Logfilter; Box-Abstimmung
                      # kommt mit dem naechsten Release). .322 = RELEASE-KANDIDAT (.312-.319 gingen nie raus; .319 lief
                      # auf Prod, wurde aber nie veroeffentlicht — die Box-Aenderung
                      # vom 22.08. braucht ein eigenes Image, weil ein bereits
                      # gebauter Tag nie stillschweigend neuen Inhalt bekommt).
                      # ABSTIMMUNG 22.08. (User): Box bleibt inhaltlich wie sie
                      # ist, .316-.319 stehen nur im CHANGELOG. GEAENDERT wurde
                      # allein der Wortlaut des betonten Punktes, woertliche
                      # Auflagen: kuerzer (die Texte sind immer sehr lang), "mit
                      # Unterstuetzung gebaut" statt "wurde damit gebaut" (der User
                      # baut, die KI unterstuetzt — das muss klar sein), und die
                      # Bitte um Rueckmeldung mit der oeffentlichen Adresse
                      # suslik_dev@posteo.de (steht so im _PUBLIC_README).
                      # ZWEI NEUE Punkte gegenueber der .313-Abstimmung, beide vom
                      # User am 21.08. abends verlangt: (1) GANZ OBEN der Hinweis auf
                      # das andere Bau-Modell (Opus statt Fable 5) samt Fehler-Vorbehalt
                      # — woertlicher User-Auftrag; (2) der Sichtbarkeits-Fix des
                      # Lernlaufs. Die drei Alt-Punkte bleiben unveraendert.
                      # VEROEFFENTLICHUNG: am 21.08. ausdruecklich NICHT (User:
                      # "aber wir veroeffenlichen heute kein release") — die Box
                      # wirkt erst mit dem naechsten echten Release.
                      # Davor .312 = Release-Kandidat (Box-Eintrag abgestimmt, s. HIGHLIGHTS).
                      # Davor .311 = interner Stand (User 21.08.): Fortschritts-
                      # Balken beim refcache-Neuaufbau in der Gruppen-Benennung
                      # (Sichtung, Benenn-Pruefung, Pass-Check); kein Box-Eintrag.
                      # Davor .310 = interner Stand (User-Funde 21.08.): Fortschritts-
                      # Leiste der Bestands-QS ohne Seiten-Reload, Fremd-Pruefung
                      # der Unbekannt-Vorschlaege, ehrlicher Dauer-Text; kein
                      # Box-Eintrag.
                      # Davor .309 = interner Fix: Beiwert-Einpflege in den refcache
                      # ohne Embedder-Objekt (jede Vorrats-Uebernahme warf sonst
                      # den Cache weg -> Minuten-Neuaufbau; kein Box-Eintrag).
                      # Davor .308 = interner Prod-Stand (K3-Inventur des Norm-Regelwerks:
                      # Pass-Check-Bruecke ueber die neue Kette, Bestands-QS-
                      # Einstufung, Sichtungs-Vorauswahl/Reihung, Bestands-Suche
                      # — alle vier Reststellen auf der Norm) — kein Box-Eintrag.
                      # Davor .307 = interner Prod-Stand (Norm-Weg in der Benennungs-
                      # Sichtung: bild_stufe qualifiziert alternativ zur
                      # Pixel-Latte; Zwillings-Zusammenfassung im Vorrats-
                      # Angebot) — kein Box-Eintrag, nur STAND.
                      # Davor .306 = interner Prod-Stand (Lernvorrat nach Feature-Norm,
                      # Schritt 2: Sammel-Achsen in der Ernte, Szenario-Konsens,
                      # Katalog-Angebote auf /aehnliche, Beiwert-Referenzen;
                      # bauplan_vorrat.md) — kein neuer Box-Eintrag, nur STAND
                      # hochgezogen; der Release-Eintrag wird mit dem User
                      # abgestimmt (Memory whatsnew-inhalt-abstimmen).
                      # Davor .305 = interner Prod-Stand (Modularisierung ME1: Innenseiten
                      # event/unbekannte/setup/live_alerts aus verifyd nach routes/,
                      # -518 Z; /heute ehrlich zurueck in NOCH_ENGLISCH bis zum
                      # heute.*-Einzug).
                      # Davor .304 = interner Prod-Stand (/personlauf im Lauf-Design des
                      # Gesichts-Lernlaufs, CSS zentralisiert als bausteine.
                      # lauffluss_stil; User-Auftrag 20.08.).
                      # Davor .303 (Sprach-Stufe 4: Meldetexte
                      # Pushover/Telegram sprachfaehig, MQTT byte-unveraendert; plus
                      # Nachlade-Fix D1+D2: ehrliche Pass-Check-Begruendung mit Zahlen
                      # + PASS-CHECK-Logzeile; davor .302 Stufe 3, .301 Tranche D) —
                      # kein neuer Box-Eintrag, nur STAND hochgezogen; der naechste
                      # Release-Eintrag wird mit dem User abgestimmt.
                      # Davor .298 (Release 19.08. abends): die zwei
                      # ABGESTIMMTEN Punkte — Absturz-Fix (Wortlaut vom User diktiert)
                      # + Mehrsprachigkeit (EN-Wortlaut vom User abgenommen). Seit .298
                      # sind Eintraege MEHRSPRACHIG (§6.3): dict {en,de,es,it,fr
                      # [,betont]}, Alt-Eintraege bleiben str (= nur englisch);
                      # webui.whatsnew_block kann beides, das Gate prueft beide Formen.
                      # Davor .297 = Sprach-Stufe 1 (Sprachschalter live; kein
                      # Box-Eintrag).
                      # Davor .296 = Sprach-Stufe 0 komplett (alle 16 Anzeige-Routen lesen ihre
                      # Texte aus core/texte/en.py, byte-gleich bewiesen) + Recognized-
                      # live-Karten im Grid (kein Box-Eintrag).
                      # Davor .295 = verworfene Gruppen unsichtbar im Streifen (Sammelzeile), Zaehler ehrlich
                      # (kein Box-Eintrag).
                      # Davor .290 = Erzeugungs-Modus auch im ANALYZE-Weg — der
                      # Nachhol-Backlog alter Events leakte sonst weiter
                      # (Realbeleg 20:26 e16pp1); dazu settimeout-Griff
                      # gehaertet (kein Box-Eintrag).
                      # Davor .289 = Erzeugungs-Aufbau-Timeout
                      # (Haertungstest-Fang; kein Box-Eintrag).
                      # Davor .288 = Ernte-Haertung nach Leak-Beweis (Task #11,
                      # Serie E): Erzeugungs-Modus fuer Alt-Clips (Probe-
                      # Warte statt Leak-Abbruch), Vorlader-Serialisierung,
                      # Nachhol ohne clip.mp4-HEAD (kein Box-Eintrag).
                      # Davor .287 = Clip-Debug-Trace [clipdbg] hinter dem
                      # debug-Schalter (Frigate-Haenger-Beweissicherung,
                      # Task #11; kein Box-Eintrag).
                      # Davor .286 = RELEASE-Respin 2 (S9: Expert-Tabelle
                      # /qualitaet scrollt statt 785-px-Ueberlauf auf
                      # Handy-Breiten; Box-Text UNVERAENDERT). .285 ging nie raus.
                      # Davor .285 = Respin 1 (Betreiber-Genitiv in 2 Alt-
                      # Kommentaren, Image-Audit-Fang; Box-Text UNVERAENDERT).
                      # .284 ging nie raus.
                      # Davor .283 = Probe raeumt Fehler auch ohne Sperre
                      # (kein Box-Eintrag).
                      # Davor .282 = Galerie ohne Auto-Refresh, lauter qsStart
                      # (kein Box-Eintrag).
                      # Davor .281 = Banner-Entwarnung + Schoner-Probe-Loop
                      # (kein Box-Eintrag).
                      # Davor .280 = Kachel-Knoepfe oben, Galerie ersetzt
                      # Alt-Tabs (kein Box-Eintrag).
                      # Davor .279 = Galerie-Reiter + Faces-Kurztexte
                      # (kein Box-Eintrag).
                      # Davor .255 = Lernlauf-Feinschliff (Neulern-Schalter in der
                      # Kachel, Erklaer-Satz weg; kein Box-Eintrag).
                      # Davor .254 = Learn zurueck als Hauptmenue-Punkt (User-Wunsch;
                      # Startseite = neuer Lernfluss; kein Box-Eintrag).
                      # Davor .253 = HOTFIX /live-NameError (Lastzeile-Parameter
                      # erreichte _engine_karte nicht; Gate-Stufe ergaenzt).
                      # Davor .252 = CPU-Modus: Empfehlung statt Verbot (User-
                      # Entscheid; Warnungen, Lastzeile, Label-Fix).
                      # Davor .251 = Feinschliff (M6 Anwesenheits-Push: Score/Latenz
                      # nur noch im Zahlen-Stil; kein Box-Eintrag).
                      # Davor .250 = Feinschliff (Event-Zeile: no-match-Schwanz
                      # gezaehlt statt aufgezaehlt; kein Box-Eintrag).
                      # Davor .249 = interner Stand (Kosinus-raus Haeppchen 1:
                      # Wortstufen core/vertrauen in Meldetexten M1-M6,
                      # MQTT-stufe additiv, alert_stil-Option; Box unveraendert).
                      # Davor .248 = interner Fix (Quelltest nutzt guard.hoehe statt
                      # stur Default — Fund beim CPU-Setup; kein Box-Eintrag).
                      # Davor .247 = interner Stand (CPU-Runde: Live auf der cpu-
                      # Variante BEGRENZT erlaubt, 1 Waechter, ehrliche
                      # 1-2-s-Erwartung — User-Go nach Messung 17.08.).
                      # Davor .246 = interner Prod-Stand (Lernfluss-Redesign: Vier-
                      # Kachel-Fluss + Saeule + Zuweisungs-Flaeche), Box
                      # unveraendert. Davor .245 = Live-Journal ohne Meldekanal,
                      # .244 = Lernlauf-Lauf-Seite Teil 1+2.
                      # Davor: .243 = RELEASE (zweiter Respin: das Export-Gate fand
# nach dem Anlegen neuer Identitaeten weitere Namen in vier Alt-Kommentaren —
# mehrteilige Ordnernamen fielen aus der Audit-Namensliste, Audit um
# Segment-Zerlegung ergaenzt; die schon gepushten .242-Tags werden von GHCR
# entfernt. Davor .242 = Respin von .241: Bewohnername in drei Kommentaren +
# CHANGELOG-Beispiel. Box-Text durch beide Respins UNVERAENDERT; .241/.242
# gingen nie als Release raus).
# Box-Eintrag vom User diktiert: Zwischenversion, Vereinfachung/Klarheit,
# Feedback-Appell.
# Davor .240 = interner Prod-Schritt (Change-connection als
# Inline-Form — kein Box-Eintrag).
# Davor .239 = interner Prod-Schritt (Unbekannt-Klick = EIN Lauf,
# dritte Fassung — kein Box-Eintrag).
# Davor .238 = interner Prod-Schritt (Unbekannt-Sicht: Gruppen-
# Zusammenfuehrung + Layout-Paritaet — kein Box-Eintrag).
# Davor .237 = interner Prod-Schritt (Unbekannt-Tagessicht mit
# Zuweisen — kein Box-Eintrag).
# Davor .236 = interner Fix (refcache-Einpflege statt Verwerfen
# — kein Box-Eintrag).
# Davor .235 = interner Fix (Bruecke auf svc.embedder/OV
# — kein Box-Eintrag).
# Davor .234 = interner Prod-Schritt (Unbekannt-Karte = Link,
# EIN Klick-Gesetz — kein Box-Eintrag).
# Davor .233 = interner Prod-Schritt (Pass-Knopf-Optik mit Icons
# — kein Box-Eintrag).
# Davor .232 = interner Prod-Schritt (Vorwaermen+Leerlauf-Freigabe
# +Lade-Anzeige — kein Box-Eintrag).
# Davor .231 = interner Prod-Schritt (Grenzfaelle im Overlay,
# ehrliche Meldung — kein Box-Eintrag).
# Davor .230 = interner Fix (Embedder-Cache fuer Vorschlags-/
# Bruecken-Strecke — kein Box-Eintrag).
# Davor .229 = interner Prod-Schritt (Legende am gruenen Rand
# — kein Box-Eintrag).
# Davor .228 = interner Fix (eid ueberlebt refs_meta-Neuzeilen
# — kein Box-Eintrag).
# Davor .227 = interner Prod-Schritt (Referenz-Marker an den
# Thumbs — kein Box-Eintrag).
# Davor .226 = interner Prod-Schritt (Lern-Bruecke zweistufig
# mit Auswahl-Overlay — kein Box-Eintrag).
# Davor .225 = interner Prod-Schritt (Lern-Bruecke je Pass
# — kein Box-Eintrag).
# Davor .224 = interner Prod-Schritt (Benennungs-Karte mit
# Weiter-Automatik — kein Box-Eintrag).
# Davor .223 = interner Prod-Schritt (Lernlauf als gefuehrter
# Fluss — kein Box-Eintrag).
# Davor .222 = interner Prod-Schritt (Areas in die
# Property-set-up-Reihe der Configuration — kein Box-Eintrag).
# Davor .221 = interner Prod-Schritt (Faces-Anleitungen,
# Frigate-Feinschliff, Namens-Fix — kein Box-Eintrag).
# Davor .220 = interner Prod-Schritt (Faces-Startseite,
# People+Learn eingedampft — Box-Eintrag erst beim Release mit User-Abstimmung).
# Davor .219 = interner Prod-Schritt (Beta-Marke AI-vision-Kachel
# — kein Box-Eintrag).
# Davor .218 = interner Fix (Bewohnernamen aus .217-Kommentaren,
# Gate-Fang — kein Box-Eintrag).
# Davor .217 = interner Prod-Schritt (Vision-Diagnose-Paket V1-V3
# — kein Box-Eintrag).
# Davor .216 = interner Prod-Schritt (Frigate-Kachel-Startseite,
# Nav "Frigate sync" -> "Frigate" — Box-Eintrag erst beim Release mit User-Abstimmung).
# Davor .215 = interner Fix (Probe ohne Urteils-Anhang, roh=True —
# kein Box-Eintrag).
# Davor .214 = interner Fix (Probe-Deckel 512 — kein Box-Eintrag).
# Davor .213 = interner Prod-Schritt (Vision-Modell-ID von
# Hand eintragen, real am Endpunkt geprueft — kein Box-Eintrag).
# Davor .212 = interner Prod-Schritt (Hilfe-Links deutlich
# hervorgehoben — kein Box-Eintrag).
# Davor .211 = interner Prod-Schritt (think_aus Default AN fuer
# custom/lokal nach dem Token-Befund — kein Box-Eintrag).
# Davor .210 = interner Prod-Schritt (Reiter Configuration statt
# Settings, Ungespeichert-Warnung auf /erkennung — kein Box-Eintrag).
# Davor .209 = interner Prod-Schritt (Anleitungs-Feinschliff
# nach der Erst-Lektuere des Users — kein Box-Eintrag).
# Davor .208 = interner Prod-Schritt (In-progress-Hinweis in der
# Recognized-Zeile von /heute, Register-Knoepfe, Anleitungen — kein Box-Eintrag).
# Davor .207 = interner Prod-Schritt (/erkennung wird Settings-
# Startseite, Unterreiter nur-expert; Face-Zaehler-Fix — kein Box-Eintrag).
# Davor .206 = interner Prod-Schritt (Fix /erkennung-Crash +
# neue Gate-Stufe Seiten-Sweep im Image — kein Box-Eintrag).
# Davor .205 = interner Prod-Schritt (Vier-Saeulen-Seite
# /erkennung, erste Easy/Expert-Seite — Box-Eintrag kommt ERST mit dem Release
# und wird wie immer mit dem User abgestimmt).
# Davor .204 = interner Prod-Schritt (Easy/Expert-Schalter in der
# Kopfzeile, nur der Schalter — Box-Eintrag kommt ERST mit dem Release und wird
# wie immer mit dem User abgestimmt).
# Davor .203 = interner Prod-Schritt (Person-Backbone dinov2 ->
# Intel OMZ 0277 mit Selbst-Migration + person_backend-Schalter — Box-Eintrag
# kommt ERST mit dem Release und wird wie immer mit dem User abgestimmt).
# Davor .202 = interner Prod-Schritt (P1 Speicher-Redesign:
# personwork-Prozess, Budget-Gate scharf, Wellen als Schlange — Box-Eintrag
# kommt ERST mit dem Release und wird wie immer mit dem User abgestimmt).
# Davor .201 = interner Prod-Schritt: basis_url/Push-Link aus
# .200 wieder ENTFERNT (User-Entscheid 14.08.: erdachtes Personas-Beduerfnis, kein
# realer Nutzerwunsch), kein Box-Eintrag.
# Davor .200 = interner Prod-Schritt (Fix-Runde aus dem
# Usersicht-Review 14.08.: Save-400 frische Installation, Kategorien wirken
# auf alle Kanaele, Waechter-Kanal-Default aus konfigurierten Kanaelen,
# Pushover-Link in die UI, fuenf veraltete Texte, /live_alerts in der Nav),
# kein Box-Eintrag.
# Davor .199 = RELEASE (Buendel .184-.198), Box-Eintraege vom
# User diktiert + abgestimmt (13.08. ~18:20 "das passt").
# Davor .198 = Fix des .197-Start-Absturzes (livewached las den
# abgeschafften Haken; referenzen_noetig + S10-Drift-Wache), kein Box-Eintrag.
# Davor .197 = interner Prod-Schritt (Quick-verdict-Haken weg:
# jeder enabled-Waechter erkennt Namen; live_speichern Felder-Fix: fehlende
# Felder behalten Gespeichertes), kein Box-Eintrag.
# Davor .196 = interner Prod-Schritt (Vereinfachungs-Schnitt:
# Slot-Vergabe ohne Lastmodell — enabled = laeuft, Notbremsen nur harter
# Deckel + RAM-Boden; Ueberlast regelt die Drossel; Quelltest misst echte
# Lieferrate), kein Box-Eintrag.
# Davor .195 = interner Prod-Schritt (Auftritts-Sicht der Live-
# Alerts: Tagesansicht + Today-Karten zeigen je Auftritt ALLE Gesichts-Crops
# + Rueckblick-Videos, analog der Pass-Ansicht; Slot-Riegel rechnet mit der
# gemessenen Lieferrate statt Test-Durchsatz), kein Box-Eintrag.
# Davor .194 = interner Prod-Schritt (Verarbeitungshoehe je Kachel
# 360-2160, Default 1080; Beweisbild-Klick an Live-Karten), kein Box-Eintrag.
# Davor .193 = interner Prod-Schritt (kontinuierliches Namens-Voting:
# Stufe-2-Namens-Meldung nach NAME_STIMMEN konsistenten Treffern je Auftritt),
# kein Box-Eintrag.
# Davor .192 = interner Prod-Schritt (/live_alerts Tagesuebersicht
# aller Trigger als Klickziel der Sidebar-Zeile), kein Box-Eintrag.
# Davor .191 = interner Prod-Schritt (Recognized live zeigt NUR
# erkannte Trigger — unknown erschlaegt die Reihe nicht mehr), kein Box-Eintrag.
# Davor .190 = interner Prod-Schritt (Recognized-live-Kartenreihe
# auf Today mit Beweisbild + Schnell-Urteils-Name), KEIN Box-Eintrag.
# Davor .189 = interner Prod-Schritt (Recognition chain als vierter
# Settings-Menuepunkt, eigenes Blatt /kette), KEIN Box-Eintrag.
# Davor .188 = interner Prod-Schritt (Today zeigt Live-Alerts als
# separate Liste mit Meldetext), KEIN Box-Eintrag.
# Davor .187 = interner Prod-Schritt (Recognition-chain-Sektion in
# Settings, ersetzt die zwei generischen Dropdowns), KEIN Box-Eintrag.
# Davor .186 = interner Prod-Schritt (Zustands-Gruppen + Hide +
# Stream-Steckbrief-Probe + Area-Schalter im Live-Reiter), KEIN Box-Eintrag.
# Davor .185 = interner Prod-Schritt (Kachel-Vorschau + echte
# Kopf-Aufloesung im Live-Reiter), KEIN Box-Eintrag ohne Abstimmung.
# Davor .184 = interner Prod-Schritt (umask-022-Fix, Backup-
# Klasse root:600), KEIN Box-Eintrag — Box bleibt auf dem .183-Stand.
# BOX-DIKTAT fuers NAECHSTE Release (User 13.08. ~11:45, ERWEITERT ~14:15;
# vor dem Release nochmal bestaetigen lassen). Kern und WICHTIGSTER Punkt:
# der Appell um Rueckmeldung. Sinngemaess: Entwickeln macht Spass, aber es
# kommt viel zu wenig Rueckmeldung — ohne sie weiss der Autor nicht, ob das
# Gebaute wirklich Bedarf trifft und gewuenscht ist; die Downloads sieht er,
# Rueckmeldung fehlt. Positiv WIE negativ erwuenscht. Speziell: zu rocm und
# gpu-legacy kam bisher GAR NICHTS — dabei kann er diese Hardware nicht
# selbst testen und weiss deshalb nicht einmal, ob es funktioniert (gerne
# mit Log melden). Erreichbar auf ZWEI Wegen: suslik_dev@posteo.de und
# GitHub. Dazu: Version 1.0 ist geplant, wenn das so funktioniert.
# Davor: .183 = Live-Release (Respin von .182: Kameranamen-Leck
# in Code-Kommentaren gefixt, Audit-Stufe 8b ergaenzt; Box-Text unveraendert).
# Box-Inhalt vom User DIKTIERT und abgestimmt (12.08. ~22:50 im Chat):
# (1) BETONTER Hinweis ungetestete Zwischenversion/ganzer Live-Part neu,
# (2) die Live-Story mit den gemessenen 199-801 ms. Weitere Kandidaten
# (Unknown-Sichtbarkeit, Topic-Praefix .176) blieben BEWUSST draussen —
# nicht ohne neue Abstimmung ergaenzen.

# HERVORHEBUNG (0.1.0.168): ein Eintrag kann optisch herausstechen — genau EIN
# Fall ist dafuer vorgesehen, der Vorab-Hinweis am Anfang eines Releases. Die
# Markierung ist ein PRAEFIX am Text, kein neues Schema: die Eintraege bleiben
# Strings, damit Gate, Beweis und jeder Leser unveraendert weiterlaufen. Der
# Renderer nimmt das Praefix ab und setzt den Eintrag fett und in Warnfarbe;
# wer die Liste roh liest, sieht die Marke und weiss, was gemeint ist.
BETONT = "!! "
# .139/.140 (Erkennungs-Review Baustein 1, Fremd-Klasse + Schwellen-Eichung)
# bekommen BEWUSST keinen Box-Eintrag: interne Prod-Schritte, kein Release. Der
# Box-Inhalt der naechsten Veroeffentlichung wird wie immer vorher mit dem User
# abgestimmt — hier wird nur STAND nachgezogen, die Box bleibt unveraendert.
# .171 (Vision-Favorit aus Zellen-Stimmen, Analyse-Watchdog + RAM-Gate)
# bekommt BEWUSST keinen Box-Eintrag: interner Prod-Schritt, Box-Inhalt der
# naechsten Veroeffentlichung wird vorher mit dem User abgestimmt — hier wird
# nur STAND nachgezogen, die Box bleibt unveraendert.
# .172 (Tester-Paket: CPU-Thread-Kappung, Analyse-nice, Wanduhr-Serialisierung,
# Ketten-Schalter, In-Job-RSS-Wache, Vision-Stimme, Vision-Seiten-CSS) bekommt
# BEWUSST keinen Box-Eintrag: interner Prod-Schritt, Box-Inhalt der naechsten
# Veroeffentlichung wird vorher mit dem User abgestimmt — nur STAND nachgezogen.

# Neueste zuerst: (version, (eintraege ...)).
HIGHLIGHTS = (
    # 0.1.1.123 — die ACHT Eintraege von 0.1.1.122 (nie veroeffentlicht) unveraendert (Entscheid E5, siehe STAND).
    # Davor 0.1.1.122 — die ACHT Eintraege von 0.1.1.121 (nie veroeffentlicht) unveraendert (Entscheid E5).
    # Stand bei 0.1.1.121: ACHT Eintraege, MIT DEM EIGENTUEMER ABGESTIMMT 09.12.2026: sein Format 14:25:43 (ein Eintrag mit
    # dem Hinweis, dass unter Hilfe & Doku alles ausfuehrlich steht, mit Verweis dorthin, dann je Aenderung ein kurzer
    # Satz, der in eine Zeile passt), bestaetigt 14:45:13 "Ja, genau so"; Wortlaut DE abgenommen 16:54:55
    # "Texte abnehmen" (.suslik_tmp/release_0.1.1.121/text_entwurf.md). EN von der Hauptsession, ES, IT, FR und FI
    # nach EN. Der erste traegt den Kopf "Testversion —" (rot) und die Marke readme: der Knopfname readme.knopf der
    # Sprache steht woertlich im Text und wird Verweis auf das Kapitel "Neu in dieser Version" (Muster 0.1.1.021).
    ("0.1.1.123", (
        {"de": "Testversion — Alles Neue steht ausführlich unter Hilfe & Doku.",
         "en": "Test release — Everything new is described in detail under Help & docs.",
         "es": "Versión de prueba — Todas las novedades se describen en detalle en Ayuda y documentación.",
         "it": "Versione di prova — Tutte le novità sono descritte in dettaglio in Aiuto & documentazione.",
         "fr": "Version de test — Toutes les nouveautés sont décrites en détail dans Aide et documentation.",
         "fi": "Testiversio — Kaikki uudet asiat on kuvattu tarkemmin kohdassa Ohjeet ja dokumentaatio.",
         "betont": True, "readme": True},
        {"de": "Vision ist ausgebaut, der Weg über ein KI-Bildmodell ist entfernt.",
         "en": "Vision is removed; the path through an AI image model is gone.",
         "es": "Vision se ha eliminado; ya no existe la vía a través de un modelo de imagen de IA.",
         "it": "Vision è stato rimosso; la via tramite un modello di immagini IA non c'è più.",
         "fr": "Vision est supprimé ; la voie passant par un modèle d'image IA a disparu.",
         "fi": "Vision on poistettu; tunnistus tekoälykuvamallin kautta on poissa."},
        {"de": "Das Menü hat jetzt sechs statt zehn Hauptpunkte.",
         "en": "The menu now has six main items instead of ten.",
         "es": "El menú tiene ahora seis puntos principales en lugar de diez.",
         "it": "Il menu ha ora sei voci principali invece di dieci.",
         "fr": "Le menu compte désormais six entrées principales au lieu de dix.",
         "fi": "Valikossa on nyt kuusi pääkohtaa kymmenen sijaan."},
        {"de": "„Jetzt aufräumen“ unter System schafft mit einem Klick Platz.",
         "en": "\"Clean up now\" on System frees up space with one click.",
         "es": "«Limpiar ahora» en Sistema libera espacio con un clic.",
         "it": "«Pulisci ora» in Sistema libera spazio con un clic.",
         "fr": "« Nettoyer maintenant » dans Système libère de l'espace en un clic.",
         "fi": "”Siivoa nyt” Järjestelmä-sivulla vapauttaa tilaa yhdellä napsautuksella."},
        {"de": "Eine Tabelle unter System zeigt, was wie viel Platz belegt.",
         "en": "A table on System shows what uses how much space.",
         "es": "Una tabla en Sistema muestra qué ocupa cuánto espacio.",
         "it": "Una tabella in Sistema mostra cosa occupa quanto spazio.",
         "fr": "Un tableau dans Système montre ce qui occupe combien d'espace.",
         "fi": "Taulukko Järjestelmä-sivulla näyttää, mikä vie kuinka paljon tilaa."},
        {"de": "Bei vielen Ereignissen arbeitet die Erkennung mit weniger Last.",
         "en": "Recognition now works with less load when many events arrive.",
         "es": "El reconocimiento trabaja con menos carga cuando llegan muchos eventos.",
         "it": "Il riconoscimento lavora con meno carico quando arrivano molti eventi.",
         "fr": "La reconnaissance travaille avec moins de charge quand beaucoup d'événements arrivent.",
         "fi": "Tunnistus kuormittaa vähemmän, kun tapahtumia tulee paljon."},
        {"de": "Die Personenzahl eines Ereignisses kommt schon beim Abruf.",
         "en": "The person count of an event now comes with the fetch.",
         "es": "El número de personas de un evento llega ya con la descarga.",
         "it": "Il numero di persone di un evento arriva già con il download.",
         "fr": "Le nombre de personnes d'un événement arrive dès la récupération.",
         "fi": "Tapahtuman henkilömäärä tulee nyt jo haun yhteydessä."},
        {"de": "Ereignisse ohne Clip starten die Analyse nicht mehr unnötig neu.",
         "en": "Events without a clip no longer restart the analysis needlessly.",
         "es": "Los eventos sin clip ya no reinician el análisis sin necesidad.",
         "it": "Gli eventi senza clip non riavviano più l'analisi senza motivo.",
         "fr": "Les événements sans clip ne relancent plus l'analyse inutilement.",
         "fi": "Tapahtumat ilman leikettä eivät enää käynnistä analyysia turhaan uudelleen."},
    )),
    # 0.1.1.120 — dieselben ZWEI Eintraege wie unter 0.1.1.119, das nicht veroeffentlicht wurde (Eigentuemer 06.12.2026
    # 10:19:00 und 10:19:17, siehe STAND). Stand bei 0.1.1.119:
    # ZWEI Eintraege. Der erste stand unter 0.1.1.118 und steht jetzt unter der Nummer des Laufs, weil
    # 0.1.1.118 nicht veroeffentlicht wurde (Muster 0.1.1.110 und Entscheid E5): MIT DEM EIGENTUEMER ABGESTIMMT
    # 05.12.2026 (sein Wunsch 09:38:54 „mache einen vorschlag zu whats new, kurz, knapp“; Box-Satz DE und
    # CHANGELOG-Text abgenommen 09:52:23 „Passt“); EN von der Hauptsession, ES, IT, FR und FI nach EN, mit dem Wort
    # der Kachel fuer Rueckstau je Sprache (systemstat.kachel.rueckstau). Der zweite, MIT DEM EIGENTUEMER ABGESTIMMT
    # 05.12.2026 (16:12:49 „Für die what's New Box kürzer“, 16:13:32 „Fassung 2, Nummer committen“), steht ohne den
    # Kopf „Testversion —“, weil der erste ihn traegt (Muster 0.1.1.101); EN von der Hauptsession, ES, IT, FR und FI
    # nach EN. Was dahinter steht: analysen/bauplan_cpu_threads_regel.md, Stufen TR1 und TR2.
    ("0.1.1.120", (
        {"de": "Testversion — Bei Rückstau warten Ereignisse jetzt bis zu 24 Stunden auf die Personenerkennung, "
               "statt ohne Namen zu bleiben.",
         "en": "Test release — During a backlog, events now wait up to 24 hours for person recognition instead of "
               "staying without a name.",
         "es": "Versión de prueba — Con cola pendiente, los eventos ahora esperan hasta 24 horas al reconocimiento "
               "de personas en lugar de quedarse sin nombre.",
         "it": "Versione di prova — Con un arretrato, gli eventi ora aspettano fino a 24 ore il riconoscimento "
               "della persona invece di restare senza nome.",
         "fr": "Version de test — En cas de retard à rattraper, les événements attendent désormais jusqu'à 24 "
               "heures la reconnaissance de personne au lieu de rester sans nom.",
         "fi": "Testiversio — Ruuhkassa tapahtumat odottavat nyt henkilöntunnistusta enintään 24 tuntia sen "
               "sijaan, että jäisivät ilman nimeä.",
         "betont": True},
        {"de": "Die CPU-Version nutzt jetzt bei jedem Start die erlaubten Kerne.",
         "en": "The CPU version now uses the allowed cores on every start.",
         "es": "La versión para CPU ahora usa los núcleos permitidos en cada inicio.",
         "it": "La versione CPU ora usa i core consentiti a ogni avvio.",
         "fr": "La version CPU utilise désormais les cœurs autorisés à chaque démarrage.",
         "fi": "CPU-versio käyttää nyt jokaisella käynnistyskerralla sallittuja ytimiä."},
    )),
    # 0.1.1.115 (Eintrag von 0.1.1.114 unveraendert, Entscheid E5) — EIN Eintrag, MIT DEM EIGENTUEMER ABGESTIMMT
    # 25.11.2026 (sein Wunsch 20:4x: „small fixes from some issus“, 21:32:18 „Ja, entwerfen“; Box-Satz DE abgenommen
    # 21:39:28 „Texte abnehmen, Nummer setzen und Doku committen“, .suslik_tmp/release_0.1.1.114/text_changelog.md).
    # EN von der Hauptsession, ES, IT, FR und FI nach EN.
    ("0.1.1.115", (
        {"de": "Testversion — Die Personenerkennung vergleicht mehr Bilder, dazu kleine Korrekturen. Wichtig: suslik "
               "hebt Ereignisdaten jetzt 14 statt 60 Tage auf und löscht beim ersten Start ältere Ereignisordner ohne "
               "Grundwahrheit.",
         "en": "Test release — Person recognition compares more images, plus small fixes. Important: suslik now keeps "
               "event data for 14 days instead of 60 and deletes older event folders without ground truth at the first "
               "start.",
         "es": "Versión de prueba — El reconocimiento de personas compara más imágenes, además de pequeñas "
               "correcciones. Importante: suslik ahora guarda los datos de eventos 14 días en lugar de 60 y en el "
               "primer arranque borra las carpetas de eventos más antiguas sin ground truth.",
         "it": "Versione di prova — Il riconoscimento della persona confronta più immagini, più piccole correzioni. "
               "Importante: suslik ora conserva i dati degli eventi per 14 giorni invece di 60 e al primo avvio "
               "elimina le cartelle degli eventi più vecchie senza ground truth.",
         "fr": "Version de test — La reconnaissance de personne compare plus d'images, avec de petites corrections. "
               "Important : suslik conserve désormais les données d'événements 14 jours au lieu de 60 et supprime au "
               "premier démarrage les dossiers d'événements plus anciens sans vérité terrain.",
         "fi": "Testiversio — Henkilöntunnistus vertaa nyt useampia kuvia, lisäksi pieniä korjauksia. Tärkeää: suslik "
               "säilyttää tapahtumatiedot nyt 14 päivää 60 sijaan ja poistaa ensimmäisellä käynnistyksellä vanhemmat "
               "tapahtumakansiot ilman ground truthia.",
         "betont": True},
    )),
    # 0.1.1.113 — EIN Eintrag, MIT DEM EIGENTUEMER ABGESTIMMT 24.11.2026 (sein Wunsch 12:06:07: Small Fixes fuer das
    # Speichern, die Kamerawahl, die Config und die Personenerkennung, und 12:07:41: „Testversion“ davor bleibt;
    # Wortlaut DE abgenommen 12:08:14 „Passt so“, .suslik_tmp/release_0.1.1.113/text_changelog.md). EN von der
    # Hauptsession, ES, IT, FR und FI nach EN.
    ("0.1.1.113", (
        {"de": "Testversion — Kleine Korrekturen bei der Kamerawahl und bei der Personenerkennung.",
         "en": "Test release — Small fixes to camera selection and person recognition.",
         "es": "Versión de prueba — Pequeñas correcciones en la selección de cámaras y en el reconocimiento de "
               "personas.",
         "it": "Versione di prova — Piccole correzioni alla scelta delle telecamere e al riconoscimento della persona.",
         "fr": "Version de test — Petites corrections du choix des caméras et de la reconnaissance de personne.",
         "fi": "Testiversio — Pieniä korjauksia kameroiden valintaan ja henkilöntunnistukseen.",
         "betont": True},
    )),
    # 0.1.1.111 — EIN Eintrag, MIT DEM EIGENTUEMER ABGESTIMMT 23.11.2026 (sein Vorschlag 14:21:46 und 14:22:13:
    # „Testversion“ bleibt, dahinter ein Satz zur neuen Seite, der Seitenname als Verweis; Wortlaut DE abgenommen
    # 14:43:58, text_zur_abnahme.md der Ablage analysen/pruefungen/2026-11-23_1422_changelog_0111_entwurf/). EN von der
    # Hauptsession, ES, IT, FR und FI nach EN.
    # Am 07.12.2026 (Bauplan analysen/bauplan_menue_sechs.md, Stufe MS1 Punkt 5, Entscheide M6 und M7) wechselt in
    # jeder Sprache nur der Name der Seite auf den neuen Namen des Reiters (nav.koerpernamen), weil er der Verweis der
    # Marke `seite` ist; sonst ist der Satz unveraendert. Der Eigentuemer nimmt ihn vor der Veroeffentlichung ab.
    ("0.1.1.111", (
        {"de": "Testversion — Unter „Am Körper erkannt“ kannst du dir jetzt die Bilder ansehen, denen die "
               "Personenerkennung einen Namen gegeben hat.",
         "en": "Test release — Under “Recognized by body” you can now look at the images that person recognition gave "
               "a name to.",
         "es": "Versión de prueba — En «Reconocidos por el cuerpo» ahora puedes ver las imágenes a las que el "
               "reconocimiento de personas ha dado un nombre.",
         "it": "Versione di prova — In «Riconosciuti dal corpo» ora puoi vedere le immagini a cui il riconoscimento "
               "della persona ha dato un nome.",
         "fr": "Version de test — Sous « Reconnus par le corps », vous pouvez maintenant voir les images auxquelles la "
               "reconnaissance de personne a donné un nom.",
         "fi": "Testiversio — Kohdassa ”Kehosta tunnistetut” voit nyt katsoa kuvia, joille henkilöntunnistus on "
               "antanut nimen.",
         "betont": True,
         "seite": "/koerpernamen"},
    )),
    # 0.1.1.110 — EIN Eintrag, MIT DEM EIGENTUEMER ABGESTIMMT 21.11.2026 (Auftrag 18:38:19: „bis auf weiteres“ in Rot
    # „Testversion“, ein Satz zum Neubau der Personenerkennung, Verweis auf Read me first; Wortlaut DE abgenommen
    # 20:51:52 „Passt“, text_zur_abnahme.md der Ablage analysen/pruefungen/2026-11-21_2025_koerper_hinweistexte_entwurf/).
    # EN von der Hauptsession, gegengelesen 22.11.2026; ES, IT, FR und FI nach EN mit dem Kopf aus 0.1.1.101 und den
    # Begriffen der Oberflaeche (ES, IT und FI mit du, FR mit vous). Marke `betont`: der Teil vor dem Gedankenstrich
    # wird rot und fett; Marke `readme` "person": der Knopfname (readme.knopf, je Sprache woertlich im Text) wird zum
    # Link auf das Kapitel „Personenerkennung“ (core/readmefirst.py KAPITEL). Der Eintrag 0.1.1.104 (nie
    # veroeffentlicht, sein Satz „der Name wird nur angezeigt“ stimmt nach KW12 nicht mehr) entfaellt (Entscheid 2).
    # Was dahinter steht: analysen/bauplan_koerperweg_neu.md, Stufen KW1 bis KW14, Box und Kapitel Stufe KW15.
    # Bis 22.11.2026 stand der Eintrag unter 0.1.1.107, auf das Wort des Eigentuemers vom 22.11.2026 17:25:12 dann
    # unter 0.1.1.109; jetzt steht er unter der Nummer des Laufs 0.1.1.110, weil 0.1.1.107 bis 0.1.1.109 nicht
    # veroeffentlicht wurden (Stufe KW15 Punkt 1).
    ("0.1.1.110", (
        {"de": "Testversion — Die Personenerkennung ist neu gebaut. Sie ist optional und greift, wenn ein Gesicht "
               "nicht erkannt oder keines gefunden wurde, auf Wunsch auch immer. Nähere Informationen unter "
               "„Hilfe & Doku“.",
         "en": "Test release — Person recognition has been rebuilt. It's optional and steps in when a face wasn't "
               "recognized or none was found, or always if you choose. More details under “Help & docs”.",
         "es": "Versión de prueba — El reconocimiento de personas se ha rehecho. Es opcional y entra en acción "
               "cuando una cara no se ha reconocido o no se ha encontrado ninguna, o siempre si así lo eliges. Más "
               "detalles en «Ayuda y documentación».",
         "it": "Versione di prova — Il riconoscimento della persona è stato ricostruito. È facoltativo e interviene "
               "quando un volto non è stato riconosciuto o non ne è stato trovato nessuno, oppure sempre, se vuoi. "
               "Maggiori dettagli in «Aiuto & documentazione».",
         "fr": "Version de test — La reconnaissance de personne a été reconstruite. Elle est facultative et intervient "
               "quand un visage n'a pas été reconnu ou qu'aucun n'a été trouvé, ou toujours si vous le choisissez. "
               "Plus de détails sous « Aide et documentation ».",
         "fi": "Testiversio — Henkilöntunnistus on rakennettu uudelleen. Se on valinnainen ja tulee käyttöön, kun "
               "kasvoja ei tunnistettu tai niitä ei löytynyt, tai halutessasi aina. Lisätietoja kohdassa "
               "”Ohjeet ja dokumentaatio”.",
         "betont": True,
         "readme": "person"},
    )),
    # 0.1.1.103 — EIN Eintrag, MIT DEM EIGENTUEMER ABGESTIMMT 18.11.2026 (Vorschlag der Hauptsession 18:54; Wortlaut DE
    # abgenommen 19:32:51 „Passt so“). EN von der Hauptsession, ES, IT, FR und FI nach EN; Begriffe wie in den Texten
    # der Stufe BL3 (ui.lage.*, system.lage.grund.*: Seite System, Ursache und Abhilfe; FR mit vous, FI „image“ als
    # Lehnwort). Was dahinter steht: analysen/bauplan_beschleuniger_lage.md, Stufen BL1 bis BL4 (FAIL im Startlog,
    # Feld in /health, rote Zeile in der Kopfzeile, Ursache und Abhilfe unter der Kachel Backend); der
    # CHANGELOG-Abschnitt nennt vier Punkte.
    ("0.1.1.103", (
        {"de": "Wenn die GPU oder NPU, für die dein Image gebaut ist, nicht arbeitet, sagt suslik das jetzt in Rot "
               "auf jeder Seite, mit Ursache und Abhilfe auf der Systemseite.",
         "en": "If the GPU or NPU your image is built for is not working, suslik now says so in red on every page, "
               "with cause and fix on the System page.",
         "es": "Si la GPU o la NPU para la que está hecha tu imagen no funciona, suslik lo dice ahora en rojo en "
               "todas las páginas, con la causa y la solución en la página Sistema.",
         "it": "Se la GPU o la NPU per cui è fatta la tua immagine non funziona, suslik ora lo dice in rosso su ogni "
               "pagina, con causa e rimedio nella pagina Sistema.",
         "fr": "Si le GPU ou le NPU pour lequel votre image est faite ne fonctionne pas, suslik le signale désormais "
               "en rouge sur chaque page, avec la cause et la solution sur la page Système.",
         "fi": "Jos GPU tai NPU, jota varten imagesi on tehty, ei toimi, suslik kertoo sen nyt punaisella jokaisella "
               "sivulla; syy ja korjaus ovat Järjestelmä-sivulla."},
    )),
    # 0.1.1.102 — EIN Eintrag, MIT DEM EIGENTUEMER ABGESTIMMT 16.11.2026 (Vorschlag der Hauptsession auf seinen Wunsch
    # nach einem kurzen Satz dazu, was sich geaendert hat; Wortlaut DE abgenommen 14:39:22 „Passt so“). EN von der
    # Hauptsession, ES, IT, FR und FI nach EN; Begriffe nach begriffe_tabellen.md (IT clip=video, FR clip=séquence).
    # Was dahinter steht: analysen/bauplan_clip_vollstaendig.md, Stufen CV1 und CV2 (suslik fragt Frigate vor dem
    # Clip-Abruf, ob die Aufnahme bis zum Ereignisende eingetragen ist); der CHANGELOG-Abschnitt nennt drei Punkte.
    ("0.1.1.102", (
        {"de": "Ereignis-Clips: suslik wartet jetzt, bis Frigate die Aufnahme bis zum Ende eines Ereignisses "
               "gespeichert hat, und holt erst dann den Clip. Das Ende fehlt damit nicht mehr, weil zu früh "
               "geholt wurde.",
         "en": "Event clips: suslik now waits until Frigate has stored the recording up to the end of an event "
               "before it fetches the clip, so the end is no longer cut off by fetching too early.",
         "es": "Clips de eventos: suslik espera ahora a que Frigate haya guardado la grabación hasta el final de un "
               "evento antes de obtener el clip, por lo que el final ya no se corta por obtenerlo demasiado pronto.",
         "it": "Video degli eventi: suslik ora attende che Frigate abbia salvato la registrazione fino alla fine di "
               "un evento prima di recuperare il video, così la fine non viene più tagliata da un recupero troppo "
               "anticipato.",
         "fr": "Séquences d'événements : suslik attend désormais que Frigate ait sauvegardé l'enregistrement jusqu'à "
               "la fin d'un événement avant de récupérer la séquence, de sorte que la fin n'est plus coupée par une "
               "récupération trop précoce.",
         "fi": "Tapahtumaleikkeet: suslik odottaa nyt, kunnes Frigate on tallentanut tallenteen tapahtuman loppuun "
               "asti, ennen kuin se hakee leikkeen, joten loppu ei enää katkea liian aikaisen haun vuoksi."},
    )),
    # 0.1.1.100 — DREI Zeilen, MIT DEM EIGENTUEMER ABGESTIMMT 10.11.2026 (Vorschlag der Hauptsession auf seinen Wunsch
    # nach einem kurzen Text mit rotem, fettem „Testversion“ davor; Wortlaut DE abgenommen 22:16:06 „Passt so“). Die
    # erste Zeile traegt `betont`: der Teil vor dem Gedankenstrich wird rot und fett gesetzt (webui.whatsnew_block).
    # Der Eintrag 0.1.1.058 (nie veroeffentlicht) geht in der zweiten Zeile auf. EN von der Hauptsession, ES, IT, FR
    # und FI nach EN. Was dahinter steht: die Bauplaene der 058 (mqtt_melden, push_melden, waechterseite,
    # nvidia_wsl2), dazu analysen/bauplan_abruffenster.md, bauplan_live_seite.md, bauplan_messwerte_speichern.md,
    # bauplan_zweiter_blick.md und bauplan_today_seite.md; der CHANGELOG-Abschnitt nennt alles.
    # Seit 11.11.2026 traegt der Eintrag die Nummer 0.1.1.101, der Text ist derselbe (0.1.1.100 nie veroeffentlicht).
    ("0.1.1.101", (
        {"de": "Testversion — Heute zeigt die Personen als Kacheln, die Durchgänge stehen im eigenen Reiter. "
               "Unbekannte des Live-Wächters erscheinen dort jetzt auch.",
         "en": "Test release — Today shows people as cards, passes have their own tab. "
               "Unknown people seen by a live watcher now appear there too.",
         "es": "Versión de prueba — Hoy muestra a las personas como tarjetas, los pasos tienen su propia pestaña. "
               "Los desconocidos vistos por una vigilancia en vivo ahora también aparecen allí.",
         "it": "Versione di prova — Oggi mostra le persone come schede, i passaggi hanno una scheda propria. "
               "Ora vi compaiono anche gli sconosciuti visti da una sentinella live.",
         "fr": "Version de test — Aujourd'hui affiche les personnes sous forme de cartes, les passages ont leur "
               "propre onglet. Les inconnus vus par une surveillance en direct y apparaissent désormais aussi.",
         "fi": "Testiversio — Tänään näyttää henkilöt kortteina, käynnit ovat omalla välilehdellään. "
               "Live-vahdin näkemät tuntemattomat näkyvät nyt myös siellä.",
         "betont": True},
        {"de": "Live-Wächter: eine Seite mit Plätzen; MQTT, Pushover und Telegram melden anders "
               "(siehe „Hilfe & Doku“).",
         "en": "Live watchers: one page with slots; MQTT, Pushover and Telegram report differently "
               "(see “Help & docs”).",
         "es": "Vigilancia en vivo: una página con plazas; MQTT, Pushover y Telegram avisan de otra forma "
               "(véase «Ayuda y documentación»).",
         "it": "Sentinelle live: una pagina con posti; MQTT, Pushover e Telegram segnalano in modo diverso "
               "(vedi «Aiuto & documentazione»).",
         "fr": "Surveillance en direct : une page avec des emplacements ; MQTT, Pushover et Telegram signalent "
               "autrement (voir « Aide et documentation »).",
         "fi": "Live-vahdit: yksi sivu, jolla on paikat; MQTT, Pushover ja Telegram ilmoittavat toisin "
               "(katso ”Ohjeet ja dokumentaatio”)."},
        {"de": "Neuer Filter gegen Fehlalarme durch Blätter und Büsche.",
         "en": "New filter against false alarms from leaves and bushes.",
         "es": "Nuevo filtro contra falsas alarmas por hojas y arbustos.",
         "it": "Nuovo filtro contro i falsi allarmi dovuti a foglie e cespugli.",
         "fr": "Nouveau filtre contre les fausses alertes dues aux feuilles et aux buissons.",
         "fi": "Uusi suodatin lehtien ja pensaiden aiheuttamia vääriä hälytyksiä vastaan."},
    )),
    # 0.1.1.057 — EIN Punkt, INHALT VOM EIGENTUEMER 08.11.2026 09:2x (kurz und knapp: Abstandsregel eingebaut,
    # wie das Feld heisst, welcher Wert, ueber die Config aenderbar); Box-Zeile EN und DE von der Hauptsession
    # vorgeschlagen, abgenommen 09:26:05 („Changelog und What's New passen.“). ES, IT, FR und FI nach EN uebersetzt.
    # Was dahinter steht: Stufe SA1 des Bauplans analysen/bauplan_stapel_abstand.md (core.stapel.zu_knapp).
    ("0.1.1.057", (
        {"de": "Neue Abstandsregel stapel_abstand (0,075, in der Config änderbar): ein Gesicht zählt nur, wenn sein "
               "bester Name den zweitbesten um mindestens diesen Wert übertrifft.",
         "en": "New margin rule stapel_abstand (0.075, adjustable in the config): a face only counts if its best name "
               "leads the second best by at least this value.",
         "es": "Nueva regla de margen stapel_abstand (0,075, ajustable en la configuración): una cara solo cuenta si "
               "su mejor nombre supera al segundo en al menos este valor.",
         "it": "Nuova regola di margine stapel_abstand (0,075, modificabile nella configurazione): un volto conta "
               "solo se il suo nome migliore supera il secondo di almeno questo valore.",
         "fr": "Nouvelle règle d'écart stapel_abstand (0,075, réglable dans la configuration) : un visage ne compte "
               "que si son meilleur nom dépasse le deuxième d'au moins cette valeur.",
         "fi": "Uusi erotussääntö stapel_abstand (0,075, muutettavissa asetuksissa): kasvot lasketaan vain, jos "
               "paras nimi ylittää toiseksi parhaan vähintään tällä arvolla."},
    )),
    # 0.1.1.056 — EIN Punkt, INHALT ABGESTIMMT: CHANGELOG-Satz und Box-Zeile (EN) von der Hauptsession vorgeschlagen,
    # Eigentuemer 07.11.2026 17:41:46 („Ja, so“) und 17:42:32 („ok“). DE, ES, IT, FR und FI nach EN uebersetzt; „health“
    # bleibt in jeder Sprache das Wort der Abfrage /health. Was dahinter steht: Stufen LZ1, LZ2, LZ4, LZ5, LZ2b und LZ6
    # des Bauplans analysen/bauplan_lebenszeichen.md (Selbstwache fragt /lebenszeichen, Webserver-Neustart, Sammler).
    ("0.1.1.056", (
        {"de": "Die Selbstwache prüft, ob der Dienst lebt, statt zu messen, wie lange health braucht; der Webserver "
               "startet sich selbst neu; health ist eine Momentaufnahme.",
         "en": "Self-watch checks liveness instead of health timing; the web server restarts on its own; health is a "
               "snapshot.",
         "es": "La autovigilancia comprueba si el servicio sigue vivo en vez de medir cuánto tarda health; el servidor "
               "web se reinicia solo; health es una instantánea.",
         "it": "L'autosorveglianza controlla se il servizio è vivo invece di misurare quanto impiega health; il server "
               "web si riavvia da solo; health è un'istantanea.",
         "fr": "L'auto-surveillance vérifie que le service est vivant au lieu de mesurer la durée de health ; le "
               "serveur web redémarre tout seul ; health est un instantané.",
         "fi": "Itsevalvonta tarkistaa, että palvelu on elossa, sen sijaan että mittaisi health-vastauksen kestoa; "
               "verkkopalvelin käynnistyy itse uudelleen; health on tilannekuva."},
    )),
    # 0.1.1.055 — EIN Punkt, INHALT VOM INHABER: Eigentuemer 05.11.2026 20:4x („text für waths new: weniger deuteifunktion,
    # speziell für große installationen und cache für die beiden seiten“), Kurzfassung DE und EN von der Hauptsession
    # vorgeschlagen, abgenommen 20:5x („Ja, passt“). ES, IT, FR und FI nach EN uebersetzt; die Seitennamen je Sprache wie
    # in core/texte/<sprache>.py (nav.heute, anwesenheit.titel). Was dahinter steht: Stufen D1 und D3 des Bauplans
    # analysen/bauplan_weniger_schreiben_d.md und RC1/RC2 des Bauplans analysen/bauplan_render_cache.md (0.1.1.054).
    ("0.1.1.055", (
        {"de": "Weniger Dateizugriffe, besonders bei großen Installationen; „Heute“ und „Anwesenheit“ kommen aus dem "
               "Speicher.",
         "en": "Fewer file accesses, especially for large installations; Today and Presence are served from memory.",
         "es": "Menos accesos a archivos, sobre todo en instalaciones grandes; «Hoy» y «Presencia» se sirven desde la "
               "memoria.",
         "it": "Meno accessi ai file, soprattutto nelle installazioni grandi; «Oggi» e «Presenza» arrivano dalla "
               "memoria.",
         "fr": "Moins d'accès aux fichiers, surtout pour les grandes installations ; « Aujourd'hui » et « Présence » "
               "sont servies depuis la mémoire.",
         "fi": "Vähemmän tiedostokäyttöjä, erityisesti suurissa asennuksissa; Tänään ja Läsnäolo tulevat muistista."},
    )),
    # 0.1.1.051 — EIN Punkt, INHALT VOM INHABER: Eigentuemer 04.11.2026 09:15:33 („Und bei What's New nehmen wir als Text
    # Small Fixes for Large Systems.“). DE, ES, IT, FR und FI nach EN uebersetzt, das Wort fuer die Systeme je Sprache wie
    # im Eintrag zum GPU-Schalter.
    ("0.1.1.051", (
        {"de": "Kleine Korrekturen für große Systeme.",
         "en": "Small fixes for large systems.",
         "es": "Pequeñas correcciones para sistemas grandes.",
         "it": "Piccole correzioni per grandi impianti.",
         "fr": "Petites corrections pour les grandes installations.",
         "fi": "Pieniä korjauksia suuriin järjestelmiin."},
    )),
    # 0.1.1.050 — EIN Punkt, INHALT VOM INHABER: Eigentuemer 03.11.2026 15:36:15 („Sorry, what's new, meine ich. Nur small
    # fixes.“). DE, ES, IT, FR und FI von der Hauptsession (Opus) nach EN uebersetzt.
    ("0.1.1.050", (
        {"de": "Kleine Korrekturen.",
         "en": "Small fixes.",
         "es": "Pequeñas correcciones.",
         "it": "Piccole correzioni.",
         "fr": "Petites corrections.",
         "fi": "Pieniä korjauksia."},
    )),
    # 0.1.1.048 — EIN Punkt, INHALT VOM INHABER: Eigentuemer 31.10.2026 13:34:30 („What's new? Nehmen wir kurz auf, dass wir
    # einen Schalter haben …“) und 13:34:31 („Aber das gekürzt in einem kurzen Satz.“); Wortlaut DE und EN von der Hauptsession
    # vorgeschlagen, abgenommen 13:35:18 („Passt, Lauf starten“). ES, IT, FR und FI von der Hauptsession (Opus) nach EN
    # uebersetzt, das Wort fuer den Waechter je Sprache wie im Eintrag 0.1.1.047.
    ("0.1.1.048", (
        {"de": "Neuer Schalter je Wächter: Ereignisse, die der Live-Wächter erkannt hat, auf Wunsch zusätzlich von der "
               "Ereignis-Analyse prüfen lassen.",
         "en": "New per-watcher switch: optionally let the event analysis re-check events the live watcher has "
               "recognised.",
         "es": "Nuevo interruptor por vigilancia: si se desea, el análisis de eventos vuelve a comprobar los eventos que la "
               "vigilancia en directo ha reconocido.",
         "it": "Nuovo interruttore per sentinella: a scelta, l'analisi degli eventi ricontrolla gli eventi che la "
               "sentinella live ha riconosciuto.",
         "fr": "Nouvel interrupteur par surveillance : au choix, l'analyse des événements revérifie les événements que la "
               "surveillance en direct a reconnus.",
         "fi": "Uusi vahtikohtainen kytkin: halutessasi tapahtumien analyysi tarkistaa uudelleen tapahtumat, jotka "
               "live-vahti on tunnistanut."},
    )),
    # 0.1.1.047 — Eintrag unveraendert aus dem nie veroeffentlichten 0.1.1.046 (Lauf gestoppt wegen O953). Herkunft: EIN Punkt,
    # INHALT VOM INHABER: Eigentuemer 30.10.2026 21:03:14 („Ja, Box mit 0.1.1.046“) auf den Vorschlag der Hauptsession: DE
    # woertlich sein Satz vom 30.10.2026 18:34:12 (CHANGELOG-Wortlaut von 0.1.1.045), EN der CHANGELOG-Satz von 0.1.1.045.
    # ES, IT, FR und FI von der Hauptsession (Opus) nach EN uebersetzt, das Wort fuer den Waechter je Sprache wie nav.live
    # in core/texte/<sprache>.py, die Merkmalsnorm wie im Eintrag 0.1.1.041.
    ("0.1.1.047", (
        {"de": "Der Wächter erkennt Gesichter jetzt mit derselben Rechnung wie die Ereignis-Analyse: dieselben Modelle, "
               "Güte-, Kopfhaltungs- und Merkmalsnorm-Prüfungen und derselbe Stimmen-Stapel, in voller Auflösung, auf allen "
               "Hardware-Varianten.",
         "en": "Live watcher: the watcher now recognises faces with the same computation as the event analysis (the same "
               "models, quality, head-pose and feature-norm checks and the same vote stack) at full camera resolution, on "
               "every hardware variant.",
         "es": "Vigilancia en directo: la vigilancia reconoce ahora los rostros con el mismo cálculo que el análisis de "
               "eventos (los mismos modelos, las mismas comprobaciones de calidad, pose de la cabeza y norma de rasgos y la "
               "misma pila de votos), a la resolución completa de la cámara, en todas las variantes de hardware.",
         "it": "Sentinelle live: la sentinella riconosce ora i volti con lo stesso calcolo dell'analisi degli eventi (gli "
               "stessi modelli, gli stessi controlli di qualità, posa della testa e norma delle caratteristiche e la stessa "
               "pila di voti), alla piena risoluzione della telecamera, su ogni variante hardware.",
         "fr": "Surveillance en direct : la surveillance reconnaît désormais les visages avec le même calcul que l'analyse "
               "des événements (les mêmes modèles, les mêmes contrôles de qualité, de pose de la tête et de norme des "
               "caractéristiques et la même pile de votes), à la pleine résolution de la caméra, sur toutes les variantes "
               "matérielles.",
         "fi": "Live-vahdit: vahti tunnistaa nyt kasvot samalla laskennalla kuin tapahtumien analyysi (samat mallit, samat "
               "laadun, pään asennon ja piirrenormin tarkistukset sekä sama äänipino) kameran täydellä resoluutiolla "
               "kaikissa laitteistovarianteissa."},
    )),
    # 0.1.1.043 — Texte unveraendert aus dem nie veroeffentlichten Eintrag 0.1.1.042 (Eigentuemer 28.10.2026 15:35:04 „What's
    # new und changelog lassen wir so“). Herkunft der Texte von 0.1.1.042: ZWEI Punkte, INHALT VOM INHABER: Wunsch 28.10.2026 13:06:44 („korrigierte Statistik oder Fehlerfixes in der
    # Statistik und automatisches Aufräumen von alten Daten älter als 7 Tage“), Wortlaut DE und EN abgenommen 13:09:58; der
    # Seitenname je Sprache wie nav.heute in core/texte/<sprache>.py. ES, IT, FR und FI von der Hauptsession (Opus) nach EN
    # uebersetzt, das Wort fuer die Kandidaten wie in core/texte/<sprache>.py.
    ("0.1.1.043", (
        {"de": "Seite Heute: korrigierte Statistik, die Randspalte zeigt jetzt, wie viele Ereignisse mindestens ein Gesicht "
               "hatten.",
         "en": "Today page: corrected statistics, the side column now shows how many events had at least one face.",
         "es": "Página Hoy: estadística corregida, la columna lateral muestra ahora cuántos eventos tuvieron al menos un rostro.",
         "it": "Pagina Oggi: statistica corretta, la colonna laterale mostra ora quanti eventi hanno avuto almeno un volto.",
         "fr": "Page Aujourd'hui : statistiques corrigées, la colonne latérale indique désormais combien d'événements "
               "comportaient au moins un visage.",
         "fi": "Tänään-sivu: korjattu tilasto, sivupalkki näyttää nyt, kuinka monessa tapahtumassa oli vähintään yhdet kasvot."},
        {"de": "Automatisches Aufräumen: alte, ungenutzte Daten wie nie gewählte Gesichts-Kandidaten werden nach 7 Tagen "
               "weggeräumt, zuerst in einen Papierkorb, der eine Woche später geleert wird.",
         "en": "Automatic cleanup: old, unused data such as face candidates nobody picked is cleared out after 7 days, first "
               "into a trash folder that is emptied a week later.",
         "es": "Limpieza automática: los datos antiguos sin usar, como las candidatas de rostro que nadie eligió, se retiran a "
               "los 7 días, primero a una papelera que se vacía una semana después.",
         "it": "Pulizia automatica: i dati vecchi e inutilizzati, come i candidati volto che nessuno ha scelto, vengono rimossi "
               "dopo 7 giorni, prima in un cestino che viene svuotato una settimana dopo.",
         "fr": "Nettoyage automatique : les données anciennes et inutilisées, comme les candidats visage que personne n'a "
               "choisis, sont retirées au bout de 7 jours, d'abord dans une corbeille vidée une semaine plus tard.",
         "fi": "Automaattinen siivous: vanhat, käyttämättömät tiedot, kuten kasvoehdokkaat, joita kukaan ei valinnut, "
               "poistetaan 7 päivän jälkeen, ensin roskakoriin, joka tyhjennetään viikkoa myöhemmin."},
    )),
    # 0.1.1.041 — EIN Punkt, INHALT VOM INHABER: Anlass 27.10.2026 („nur einen kleinen neuen Eintrag … Kurz und knapp“), Wortlaut DE
    # und EN abgenommen 19:03:21; ES, IT, FR und FI von der Hauptsession (Opus) nach EN uebersetzt, das Wort fuer den Lernlauf je
    # Sprache wie in core/texte/<sprache>.py.
    ("0.1.1.041", (
        {"de": "Lernlauf: Der Norm-Schritt bekommt jetzt immer eine volle Stunde, große Läufe brechen den Worker nicht mehr "
               "mittendrin ab. Seine Erfolgsmeldungen stehen nicht mehr als Fehler im Log, echte Probleme bekommen eine eigene "
               "Warnung.",
         "en": "Learning run: the feature-norm step now always gets a full hour, so large runs no longer stop the worker "
               "halfway through. Its success messages are no longer logged as errors; real problems get their own warning.",
         "es": "Ciclo de aprendizaje: el paso de la norma de rasgos dispone ahora siempre de una hora completa, así que las "
               "ejecuciones grandes ya no detienen el worker a mitad de camino. Sus mensajes de éxito ya no se registran como "
               "errores; los problemas reales reciben su propio aviso.",
         "it": "Ciclo di apprendimento: il passo della norma delle caratteristiche ha ora sempre un'ora intera, così i cicli "
               "grandi non fermano più il worker a metà. I suoi messaggi di successo non vengono più registrati come errori; i "
               "problemi reali ricevono un avviso proprio.",
         "fr": "Passe d'apprentissage : l'étape de norme des caractéristiques dispose désormais toujours d'une heure entière, "
               "les grandes passes n'arrêtent donc plus le worker en plein milieu. Ses messages de réussite ne sont plus "
               "journalisés comme erreurs ; les vrais problèmes reçoivent leur propre avertissement.",
         "fi": "Oppimisajo: piirrenormin vaihe saa nyt aina täyden tunnin, joten suuret ajot eivät enää pysäytä workeria "
               "kesken. Sen onnistumisviestejä ei enää kirjata virheinä; todelliset ongelmat saavat oman varoituksensa."},
    )),
    # 0.1.1.040 — ZWEI Punkte, INHALT VOM INHABER: Anlass 26.10.2026 17:48:16 (die neu gebaute Seite Unbekannte und die Namen
    # in Frigate bei mehreren Personen, "Alle kurz knapp"), Wortlaut DE und EN abgenommen mit dem Ketten-Go 18:26:32 ("Nummer
    # mit CHANGELOG und Box nach Entwurf"; Entwurf backups/release_0_1_1_040/whatsnew_entwurf.md). ES, IT, FR und FI von der
    # Hauptsession (Opus) nach EN uebersetzt, Seitennamen wie im Eintrag 0.1.1.039, das Wort fuer den Durchgang aus
    # areas.kettung der jeweiligen Sprache. Der Eintrag 0.1.1.039 ging nie hinaus und geht hierin auf.
    ("0.1.1.040", (
        {"de": "Neue Seite Unbekannte (ersetzt „Zum Benennen“): Gesichter der letzten sieben Tage als Karten, gute Bilder "
               "anhaken und benennen.",
         "en": "New Unknown page (replaces \"To label\"): faces of the last seven days as cards; tick the good pictures and "
               "name them.",
         "es": "Nueva página Desconocidos (sustituye a «Por etiquetar»): los rostros de los últimos siete días como tarjetas; "
               "marca las buenas imágenes y ponles nombre.",
         "it": "Nuova pagina Sconosciuti (sostituisce «Da etichettare»): i volti degli ultimi sette giorni come schede; spunta "
               "le immagini buone e assegna loro un nome.",
         "fr": "Nouvelle page Inconnus (remplace « À étiqueter ») : les visages des sept derniers jours sous forme de cartes ; "
               "cochez les bonnes images et nommez-les.",
         "fi": "Uusi sivu Tuntemattomat (korvaa sivun ”Nimettävät”): viimeisen seitsemän päivän kasvot kortteina; valitse "
               "hyvät kuvat ja anna niille nimi."},
        {"de": "Mehrere Personen in einem Durchgang: suslik ordnet jetzt jedem Frigate-Ereignis den Namen seiner eigenen "
               "Person zu; bisher bekamen oft alle denselben.",
         "en": "Several people in one pass: suslik now gives each Frigate event the name of its own person; before, they "
               "often all got the same one.",
         "es": "Varias personas en un mismo recorrido: suslik da ahora a cada evento de Frigate el nombre de su propia "
               "persona; antes, a menudo todos recibían el mismo.",
         "it": "Più persone nello stesso passaggio: suslik ora assegna a ogni evento di Frigate il nome della sua persona; "
               "prima spesso ricevevano tutti lo stesso.",
         "fr": "Plusieurs personnes dans un même passage : suslik donne désormais à chaque événement Frigate le nom de sa "
               "propre personne ; auparavant, ils recevaient souvent tous le même.",
         "fi": "Useita henkilöitä samalla käynnillä: suslik antaa nyt jokaiselle Frigate-tapahtumalle sen oman henkilön "
               "nimen; aiemmin ne saivat usein kaikki saman."},
    )),
    # 0.1.1.034 — EIN Eintrag, INHALT VOM INHABER: abgenommen 22.10.2026 17:08:00 (Befehlsbuch: "Alles klar passt"), Anlass
    # 16:58:29 (Priorisierung je Kamera; der Umbau des Disponenten bleibt ungenannt). Stufennamen je Sprache wie in
    # core/texte/<sprache>.py (kameras.prio.*); Wortlaut in backups/release_0_1_1_034/whatsnew_changelog_freigegeben.md.
    ("0.1.1.034", (
        {"de": "Priorität je Kamera: In den Kamera-Einstellungen bekommt jede Kamera die Stufe niedrig, mittel oder "
               "hoch; Ereignisse von Kameras mit höherer Stufe werden zuerst abgearbeitet.",
         "en": "Priority per camera: in the camera settings each camera gets the level Low, Mid or High; events from "
               "cameras with a higher level are analyzed first.",
         "es": "Prioridad por cámara: en los ajustes de cámaras, cada cámara recibe la prioridad baja, media o alta; "
               "los eventos de las cámaras con una prioridad más alta se analizan primero.",
         "it": "Priorità per telecamera: nelle impostazioni delle telecamere ogni telecamera riceve la priorità bassa, "
               "media o alta; gli eventi delle telecamere con priorità più alta vengono analizzati per primi.",
         "fr": "Priorité par caméra : dans les réglages des caméras, chaque caméra reçoit la priorité basse, moyenne "
               "ou haute ; les événements des caméras de priorité plus élevée sont analysés en premier.",
         "fi": "Prioriteetti kameroittain: kamera-asetuksissa jokaiselle kameralle valitaan prioriteetti matala, keski "
               "tai korkea; korkeamman prioriteetin kameroiden tapahtumat analysoidaan ensin."},
    )),
    # 0.1.1.033 — EIN Eintrag, INHALT VOM INHABER: Wortlaut DE und EN abgenommen 21.10.2026 15:17:31 (Befehlsbuch:
    # "Box-Zeile und CHANGELOG-Entwurf für 0.1.1.033 passen so, LIFO-Absatz nach der LZ1-Bilanz gegen den Code prüfen."),
    # Anlass 10:43:34 (eine kurze Zeile zur Umstellung des Backlogs von FIFO auf LIFO). ES, IT, FR und FI von der
    # Hauptsession (Opus) nach EN übersetzt; Wortlaut in backups/release3_bau/nummer_033/changelog_entwurf.md.
    # Nicht betont, ohne Gedankenstrich. Die Eintraege darunter bleiben stehen.
    ("0.1.1.033", (
        {"de": "Backlog von FIFO auf LIFO umgestellt: Stauen sich Ereignisse, kommt jetzt das neueste zuerst dran.",
         "en": "Backlog switched from FIFO to LIFO: when events pile up, the newest one is now analyzed first.",
         "es": "La cola de eventos pendientes pasa de FIFO a LIFO: cuando se acumulan eventos, ahora se analiza "
               "primero el más reciente.",
         "it": "La coda degli eventi in attesa passa da FIFO a LIFO: quando gli eventi si accumulano, ora viene "
               "analizzato per primo il più recente.",
         "fr": "La file des événements en attente passe de FIFO à LIFO : quand les événements s'accumulent, le plus "
               "récent est désormais analysé en premier.",
         "fi": "Odottavien tapahtumien jono vaihtui FIFO:sta LIFO:on: kun tapahtumia kertyy, uusin analysoidaan nyt "
               "ensin."},
    )),
    # ####################################################################
    # 0.1.1.021 — EIN Eintrag, INHALT VOM INHABER, unveraendert von 0.1.1.020 umgehaengt (Eigentuemer 16.10.2026
    # 18:48:02, "Box unveraendert"): Wortlaut DE und EN abgenommen 16.10.2026 13:14:16 (Befehlsbuch:
    # "Ja, der Text der Whats-new-Box fuer 0.1.1.020 so, deutsch und englisch wie vorgeschlagen, dazu die vier anderen
    # Sprachen."); der Schlusssatz zeigt auf „Bitte zuerst lesen“ in suslik (13:24:24 und 13:25:35), die Entwuerfe als
    # Ganzes 13:26:00 "ja so"; Wortlaut in backups/release3_bau/rueckweg_010/texte_020.md. ES, IT, FR und FI von der
    # Hauptsession (Opus) nach EN uebersetzt, der Knopfname je Sprache woertlich wie readme.knopf. Marke readme: der
    # Knopfname wird zum Link auf das Kapitel „Neu in dieser Version“ (webui whatsnew_block, Bauplan
    # analysen/bauplan_rueckweg_010.md Stufe R4). Der Eintrag ersetzt den unveroeffentlichten Eintrag der 0.1.1.011 bis
    # 0.1.1.019 (neues Speichern der Gesichter, sein Inhalt steht hier mit drin). Nicht betont, ohne Gedankenstrich.
    # Nummer 0.1.1.020 nach Bauplan analysen/bauplan_rueckweg_010.md Stufe R2 Schritt 2, Nummer 0.1.1.021 nach Stufe R6
    # Punkt 4.
    # Die Eintraege darunter bleiben stehen.
    ("0.1.1.021", (
        {"de": "Diese Version bringt viele Neuerungen. Gesichter werden neu gespeichert, das ist die "
               "Grundlage für eine bessere Vorauswahl und bessere Empfehlungen. Unbekannte Gesichter "
               "werden besser erkannt und zugeordnet, und Unbekannte, die einer bekannten Person ähneln,"
               " stehen gesammelt unter „Vermutlich erkannt“. Was alles neu ist und was beim Update "
               "wichtig ist, steht unter „Hilfe & Doku“.",
         "en": "This version brings a lot of changes. Faces are stored in a new way, which is the basis "
               "for better pre-selection and better recommendations. Unknown faces are recognized and "
               "assigned better, and unknowns that look like a known person are grouped under \"Probably "
               "recognized\". What's new, and what matters when you update, is under \"Help & docs\".",
         "es": "Esta versión trae muchas novedades. Las caras se guardan de una forma nueva, que es la "
               "base para una mejor preselección y mejores recomendaciones. Las caras desconocidas se "
               "reconocen y se asignan mejor, y los desconocidos que se parecen a una persona conocida "
               "aparecen agrupados en «Probablemente reconocidos». Todo lo nuevo y lo que importa al "
               "actualizar está en «Ayuda y documentación».",
         "it": "Questa versione porta molte novità. I volti vengono salvati in un modo nuovo, che è la "
               "base per una preselezione migliore e consigli migliori. I volti sconosciuti vengono "
               "riconosciuti e assegnati meglio, e gli sconosciuti che somigliano a una persona "
               "conosciuta sono raccolti sotto «Probabilmente riconosciuti». Tutte le novità e ciò che "
               "conta durante l'aggiornamento sono in «Aiuto & documentazione».",
         "fr": "Cette version apporte beaucoup de nouveautés. Les visages sont enregistrés d'une "
               "nouvelle façon, c'est la base d'une meilleure présélection et de meilleures "
               "recommandations. Les visages inconnus sont mieux reconnus et mieux attribués, et les "
               "inconnus qui ressemblent à une personne connue sont regroupés sous « Probablement "
               "reconnus ». Tout ce qui est nouveau et ce qui compte lors de la mise à jour se trouve "
               "dans « Aide et documentation ».",
         "fi": "Tämä versio tuo paljon uutta. Kasvot tallennetaan uudella tavalla, ja se on pohja "
               "paremmalle esivalinnalle ja paremmille suosituksille. Tuntemattomat kasvot tunnistetaan "
               "ja kohdistetaan paremmin, ja tuntemattomat, jotka muistuttavat tunnettua henkilöä, on "
               "koottu kohtaan ”Todennäköisesti tunnistetut”. Kaikki uudet asiat ja se, mikä "
               "päivityksessä on tärkeää, löytyvät kohdasta ”Ohjeet ja dokumentaatio”.",
         "readme": True},
    )),
    # ####################################################################
    # 0.1.1.010 — EIN Eintrag, INHALT VOM INHABER: Wortlaut EN und DE abgenommen
    # (Befehlsbuch 04.10.2026 17:03:24: "Der Text zu What's New passt."), dass er mit
    # dieser Version kommt: 17:47:46. Woertlich aus tester/entwurf_readme_whatsnew_k3.md,
    # ES, IT, FR und FI uebersetzt nach EN wie in den Eintraegen davor; der Name des
    # Knopfs ist je Sprache readme.knopf. Der Satz "More under Read me first" zeigt auf
    # das neue erste Kapitel von Read me first (core/readmefirst.py, KAPITEL "neu").
    # Nicht betont, ohne Gedankenstrich. Bauplan analysen/bauplan_pruefmaterial_k3.md,
    # Stufe PM6. Der Eintrag der 0.1.1.005 bleibt darunter stehen.
    ("0.1.1.010", (
        {"de": "Neue Gesichtserkennung. Erreicht ein Gesicht bei einer bekannten Person "
               "einen bestimmten Wert, werden die nächsten 20 Bilder einzeln geprüft. "
               "Grün wird ein Name nach drei Treffern. Jede Version läuft jetzt vor der "
               "Veröffentlichung durch einen neuen Testlauf. Mehr dazu unter „Hilfe "
               "& Doku“. Ich freue mich über jede Rückmeldung, besonders wenn die "
               "neue Erkennung danebenliegt.",
         "en": "New face recognition. When a face reaches a certain score for a known "
               "person, the next 20 frames are checked one by one. A name turns green "
               "after three hits. Every version now goes through a new test run before "
               "release. More under Help & docs. I am happy about any feedback, "
               "especially if the new recognition gets something wrong.",
         "es": "Nuevo reconocimiento facial. Cuando una cara alcanza cierta puntuación "
               "para una persona conocida, las 20 imágenes siguientes se revisan una por "
               "una. Un nombre se pone verde tras tres coincidencias. Ahora cada versión "
               "pasa por una nueva prueba antes de publicarse. Más en «Ayuda y documentación». "
               "Me alegra recibir cualquier comentario, sobre todo si el nuevo "
               "reconocimiento se equivoca.",
         "it": "Nuovo riconoscimento facciale. Quando un volto raggiunge un certo "
               "punteggio per una persona conosciuta, i 20 fotogrammi successivi vengono "
               "controllati uno per uno. Un nome diventa verde dopo tre corrispondenze. "
               "Ora ogni versione passa per un nuovo test prima della pubblicazione. "
               "Maggiori dettagli in «Aiuto & documentazione». Mi fa piacere ogni riscontro, "
               "soprattutto se il nuovo riconoscimento sbaglia.",
         "fr": "Nouvelle reconnaissance faciale. Quand un visage atteint un certain "
               "score pour une personne connue, les 20 images suivantes sont vérifiées "
               "une par une. Un nom passe au vert après trois correspondances. Chaque "
               "version passe maintenant par un nouveau test avant sa publication. Plus "
               "de détails dans « Aide et documentation ». Tout retour me fait "
               "plaisir, surtout si la nouvelle reconnaissance se trompe.",
         "fi": "Uusi kasvontunnistus. Kun kasvot saavuttavat tunnetun henkilön kohdalla "
               "tietyn arvon, seuraavat 20 kuvaa tarkistetaan yksitellen. Nimi muuttuu "
               "vihreäksi kolmen osuman jälkeen. Jokainen versio käy nyt ennen julkaisua "
               "läpi uuden testiajon. Lisää kohdassa ”Ohjeet ja dokumentaatio”. Kaikki "
               "palaute ilahduttaa minua, varsinkin jos uusi tunnistus menee pieleen."},
    )),
    # ####################################################################
    # 0.1.1.005 — erstes Release ueber den Release-Lauf nach Modell 3.0 (die .001 und .002 blieben nach
    # roten Laeufen 28.09. unveroeffentlicht, die .003 nach rotem Lauf 28.09. und Fixes 29.09., die
    # .004 nach dem angehaltenen Lauf 29.09. und dem Fix Zweiter Versuch; Stufe 6: neue Nummer;
    # Eintrag umgehaengt, Text unveraendert nach Befehlsbuch 29.09.2026 15:07:18: "whats new bleibt
    # wie es ist nur aktuelle versionsnummer" und 17:38:52: "Whatsnew bleibt"). INHALT VOM
    # INHABER: der Text der Testversion .549 (Befehlsbuch 27.09.2026 20:11:19) ohne
    # den Testversion-Marker, Befehlsbuch 28.09.2026 14:07:27: "Whats New hatten wir
    # uns auch schon committed. Nur dieses Mal ohne Testversion." Ohne Marke betont:
    # der Kopf hat keinen Gedankenstrich mehr, die Marke faerbte sonst den ganzen
    # Eintrag rot (Fallback webui/__init__.py). Die .549 war ein Testbau (nur cuda,
    # kein Release) und behaelt keinen eigenen Eintrag, sie steckt in dieser Version.
    ("0.1.1.005", (
        {"de": "Die Veröffentlichung (Release-Lauf) und die Log-Systematik sind neu gebaut, "
               "um Fehler im Code besser zu finden. Dazu einige Fixes aus dem Feldtest "
               "und von GitHub.",
         "en": "The release process and the log system were rebuilt to find errors in the "
               "code better. Plus a few fixes from the field test and from GitHub."},
    )),
    # ####################################################################
    # 0.1.0.543 — ZWEI Eintraege, INHALT VOM INHABER, WOERTLICH UEBERNOMMEN:
    # sein PERSOENLICHER Eintrag und darunter die Sammel-Zeile (s. unten).
    # Er hat den Wortlaut des persoenlichen Eintrags am 20.09.2026 gegen
    # ~14:15 abgenommen („perfekt"),
    # DE und EN im Wortlaut vorgegeben; ES/IT/FR/FI sind die Uebersetzung
    # davon (Praxis seit .298/§6.3), Finnisch im Stil der
    # Muttersprachler-Korrekturen von Simo (b673846f, 20.09.).
    #
    # NICHT KONSOLIDIERT, und das ist eine bewusste Entscheidung mit einer
    # Rueckfrage daran: .540 -> .541 -> .542 wurden je auf die neue Nummer
    # UMGEHAENGT, weil dort jeweils EIN Paket unter EINER Nummer ausgeliefert
    # wurde. Hier ist der Fall ein anderer — .542 IST draussen (alle fuenf
    # Varianten, alle `latest`), ein Nutzer hat diese Box also schon gesehen.
    # Ein Umhaengen wuerde ihm dieselben vier Saetze ein zweites Mal als
    # „neu" zeigen. Die Box stellt ohnehin die letzten zehn Eintraege
    # versionsweise untereinander (webui.whatsnew_block), .542 bleibt also
    # sichtbar. Wenn der Inhaber trotzdem konsolidieren will, ist es ein
    # Verschieben der vier .542-Eintraege in diesen Block.
    #
    # NICHT BETONT, ebenfalls bewusst: die Marke faerbt seit .526 nur den Kopf
    # BIS ZUM ERSTEN GEDANKENSTRICH rot — fehlt der Strich, faellt sie auf
    # „ganzer Eintrag rot" zurueck (webui/__init__.py, Fallback). Der
    # abgenommene Wortlaut hat keinen Gedankenstrich; betont gesetzt stuende
    # eine freundliche persoenliche Zeile komplett in Warnfarbe und laese sich
    # als Alarm. Der persoenliche Eintrag von .199 trug die Marke noch, dort
    # gab es die Kopf-Faerbung aber auch noch nicht.
    #
    # DIE BEIDEN FIX-EINTRAEGE (.543) SIND ENTSCHIEDEN: der Inhaber hat sie am
    # 20.09.2026 abends ABGELEHNT — „Die beiden Fixes lassen wir raus. Max ganz
    # unten als incl. small fixes." Ihre Entwuerfe (Karten-Reserve Issue #32,
    # GPU-Haenger-Heilung) sind deshalb ERSATZLOS aus diesem Kommentar entfernt;
    # an ihre Stelle tritt der ZWEITE Eintrag unten, die schlichte Sammel-Zeile.
    # Sie steht bewusst als LETZTE des Blocks, ohne Marke und ohne Details — der
    # Wortlaut EN/DE ist vom Inhaber, ES/IT/FR/FI die Uebersetzung davon, mit den
    # Begriffen der .510-Box (Small fixes / Pequenas correcciones / Piccole
    # correzioni / Petites corrections). Was die beiden Fixes wirklich tun, steht
    # im CHANGELOG. ([[whatsnew-inhalt-abstimmen]])
    # ####################################################################
    ("0.1.0.543", (
        {"de": "In eigener Sache: Ich bin wirklich glücklich und stolz, was "
               "aus diesem Programm geworden ist, und dass wir inzwischen eine "
               "kleine Community haben, von der so viele Rückmeldungen kommen. "
               "Das freut mich total. Nur wie ich das Ganze weiter verbreite, "
               "davon habe ich ehrlich gesagt keine Ahnung. Wenn jemand eine "
               "Idee hat oder Lust, irgendwo zu posten, was ich hier gebaut "
               "habe: Ich würde mich sehr freuen.",
         "en": "A personal note: I'm really happy and proud of what this "
               "program has become, and that there's a small community now "
               "sending me so much feedback. That genuinely makes my day. But "
               "I honestly have no idea how to spread the word about it. If "
               "anyone has an idea, or feels like posting somewhere about what "
               "I built here, I'd be really happy.",
         "es": "Una nota personal: estoy realmente contento y orgulloso de lo "
               "que se ha convertido este programa, y de que ahora haya una "
               "pequeña comunidad que me envía tantos comentarios. Eso me "
               "alegra mucho. Pero, sinceramente, no tengo ni idea de cómo "
               "darlo a conocer. Si alguien tiene una idea, o le apetece "
               "publicar en algún sitio lo que he construido aquí, me haría "
               "mucha ilusión.",
         "it": "Una nota personale: sono davvero contento e orgoglioso di ciò "
               "che è diventato questo programma, e del fatto che ormai ci sia "
               "una piccola comunità che mi manda così tanti riscontri. Mi fa "
               "davvero piacere. Ma onestamente non ho idea di come farlo "
               "conoscere di più. Se qualcuno ha un'idea, o ha voglia di "
               "scrivere da qualche parte di quello che ho costruito qui, ne "
               "sarei molto contento.",
         "fr": "Un mot personnel : je suis vraiment heureux et fier de ce "
               "qu'est devenu ce programme, et qu'il y ait maintenant une "
               "petite communauté qui m'envoie autant de retours. Ça me fait "
               "très plaisir. Mais honnêtement, je n'ai aucune idée de la "
               "façon de le faire connaître. Si quelqu'un a une idée, ou a "
               "envie de publier quelque part ce que j'ai construit ici, j'en "
               "serais très heureux.",
         "fi": "Henkilökohtainen huomio: olen todella iloinen ja ylpeä siitä, "
               "mitä tästä ohjelmasta on tullut, ja siitä että ympärillä on "
               "nyt pieni yhteisö, jolta tulee näin paljon palautetta. Se "
               "ilahduttaa minua kovasti. En vain rehellisesti sanottuna "
               "tiedä, miten saisin sitä levitettyä laajemmalle. Jos "
               "jollakulla on idea tai halua kirjoittaa jossakin siitä, mitä "
               "olen tänne rakentanut, olisin siitä hyvin iloinen."},
        # Sammel-Zeile, Inhaber-Entscheid 20.09.2026 abends („Max ganz unten als
        # incl. small fixes."): EN/DE von ihm, ES/IT/FR/FI uebersetzt mit den
        # Begriffen der .510-Box. Keine Marke, keine Details — genau so gewollt.
        {"de": "Dazu kleinere Fixes.",
         "en": "Also includes small fixes.",
         "es": "Incluye también pequeñas correcciones.",
         "it": "Include anche piccole correzioni.",
         "fr": "Inclut aussi de petites corrections.",
         "fi": "Lisäksi pieniä korjauksia."},
    )),
    # ####################################################################
    # 0.1.0.542 — INHALT VOM INHABER VORGEGEBEN (18.09.2026 vormittags, er
    # ersetzt damit seinen Entscheid vom Vorabend „What's-new aendern wir
    # nicht"). Wieder KONSOLIDIERT: ALLES unter der EINEN aktuellen Nummer,
    # nicht auf Zwischenversionen aufgeteilt — der Eintrag ist deshalb nicht
    # unter 0.1.0.541 stehen geblieben, sondern auf 0.1.0.542 UMGEHAENGT
    # (dasselbe Verfahren wie .540 -> .541 am Vorabend). .542 ist die eine
    # Nummer, unter der alle fuenf Varianten dieses Pakets rausgehen.
    # Drei Aenderungen, jede einzeln vorgegeben:
    #   (a) Die TEST-MARKE (fett/rot, erster Eintrag der .541-Box) ist
    #       ENTFERNT. Sie sagte „fuer den Feldtest, kein allgemeines Update" —
    #       mit .542 tragen wieder alle fuenf Varianten dasselbe `latest`, die
    #       Einschraenkung waere also unwahr geworden.
    #   (b) Kern-Neubau und Sample-Deckel sind WORTGLEICH uebernommen, in allen
    #       fuenf Sprachen (kein Wort geaendert, auch nicht die Bezugsversion
    #       0.1.0.526 — sie ist der abgestimmte Vergleichspunkt).
    #   (c) NEU der dritte Eintrag: Personen umbenennen. Auflage woertlich
    #       „kurz und knapp" — daher EIN Satz, der sagt, dass es geht und wo
    #       der Knopf sitzt, und kein Wort ueber die Migration darunter (die
    #       Teil-Luecken stehen im Dialog und im CHANGELOG, nicht in der Box).
    #       Der Seitenname ist je Sprache der ECHTE Titel der Seite
    #       (gesichter.titel: Known people / Bekannte Personen / Personnes
    #       connues / Personas conocidas / Persone conosciute) — ein
    #       erfundener Name waere ein Hinweis ins Leere.
    # EN ist der vorgegebene Wortlaut; DE/ES/IT/FR sind die Uebersetzung davon
    # (Praxis seit .298/§6.3). Nichts selbststaendig ergaenzt
    # ([[whatsnew-inhalt-abstimmen]]); der Wortlaut des neuen Eintrags liegt
    # dem Inhaber zur Sicht vor (Einspruch bis zum latest-Promote moeglich).
    # ####################################################################
    ("0.1.0.542", (
        {"de": "Der Erkennungs-Kern ist neu gebaut. Alle Analyse-Stufen laufen "
               "jetzt als eine Kette auf der GPU. Die Analyse ist deutlich "
               "schneller als 0.1.0.526.",
         "en": "The recognition core has been rebuilt. All analysis stages now "
               "run on the GPU as one pipeline. Analysis is significantly "
               "faster than 0.1.0.526.",
         "es": "El núcleo de reconocimiento se ha reconstruido. Todas las "
               "etapas del análisis funcionan ahora en la GPU como una sola "
               "cadena. El análisis es mucho más rápido que en 0.1.0.526.",
         "it": "Il nucleo di riconoscimento è stato ricostruito. Tutte le fasi "
               "dell'analisi ora girano sulla GPU come un'unica catena. "
               "L'analisi è molto più veloce della 0.1.0.526.",
         "fr": "Le cœur de reconnaissance a été reconstruit. Toutes les étapes "
               "de l'analyse tournent maintenant sur le GPU en une seule "
               "chaîne. L'analyse est nettement plus rapide que la 0.1.0.526.",
        "fi": "Tunnistuksen ydin on rakennettu uudelleen. Kaikki analyysin "
               "vaiheet ajetaan nyt GPU:lla yhtenä ketjuna. Analyysi on "
               "selvästi nopeampi kuin 0.1.0.526."},
        {"de": "Neu: ein Analyse-Budget je Ereignis, gleichmäßig über den Clip "
               "verteilt. Werkswert je Variante (Advanced, 0 = aus).",
         "en": "New: a per-event analysis budget, spread evenly over the clip. "
               "Factory default depends on the variant (Advanced, 0 = off).",
         "es": "Nuevo: un presupuesto de análisis por evento, repartido "
               "uniformemente por el clip. El valor de fábrica depende de la "
               "variante (Advanced, 0 = desactivado).",
         "it": "Novità: un budget di analisi per evento, distribuito "
               "uniformemente sul clip. Il valore di fabbrica dipende dalla "
               "variante (Advanced, 0 = disattivato).",
         "fr": "Nouveau : un budget d'analyse par événement, réparti "
               "uniformément sur le clip. La valeur d'usine dépend de la "
               "variante (Advanced, 0 = désactivé).",
        "fi": "Uutta: tapahtumakohtainen analyysibudjetti, jaettuna "
               "tasaisesti leikkeen yli. Tehdasarvo riippuu variantista "
               "(Advanced, 0 = pois)."},
        {"de": "Neu: Personen lassen sich umbenennen — der Stift neben dem "
               "Namen unter „Bekannte Personen“.",
         "en": "New: you can rename a person — the pencil next to the name on "
               "“Known people”.",
         "es": "Nuevo: ahora se puede renombrar una persona — el lápiz junto "
               "al nombre en «Personas conocidas».",
         "it": "Novità: ora si può rinominare una persona — la matita accanto "
               "al nome in «Persone conosciute».",
         "fr": "Nouveau : vous pouvez renommer une personne — le crayon à côté "
               "du nom dans « Personnes connues ».",
        "fi": "Uutta: henkilön voi nimetä uudelleen — kynä nimen vieressä "
               "sivulla \u201dTunnetut henkilöt\u201d."},
        # .542 vierter Eintrag (Inhaber-Entscheid 18.09. vormittags, nachgereicht):
        # kurzer Hinweis auf die sechste Oberflaechen-Sprache, in ALLEN sechs
        # Fassungen — auch der finnische Nutzer soll ihn lesen koennen.
        {"de": "Neu: die Oberfläche gibt es jetzt auch auf Finnisch.",
         "en": "New: the interface is now also available in Finnish.",
         "es": "Nuevo: la interfaz también está disponible en finés.",
         "it": "Novità: l'interfaccia è ora disponibile anche in finlandese.",
         "fr": "Nouveau : l'interface est désormais disponible aussi en "
               "finnois.",
        "fi": "Uutta: käyttöliittymä on nyt saatavilla myös suomeksi."},
    )),
    # ####################################################################
    # 0.1.0.537 — INHALT VOM USER VORGEGEBEN (16.09.2026 21:0x): die Box wird
    # KONSOLIDIERT. DREI Eintraege unter EINER Nummer, alle drei Wortlaute sind
    # bereits abgestimmt und stehen hier UNVERAENDERT: die Test-Marke aus der
    # .527-Box (sie faerbt seit .526 nur den Kopf bis zum ersten Gedankenstrich),
    # der Worker-Satz aus der .527-Box und der Lernlauf-Satz aus der .526-Box —
    # dort trug er die Marke, hier steht er ohne sie als eigener Punkt, weil die
    # Marke schon der erste Eintrag ist. Nichts selbststaendig ergaenzt
    # ([[whatsnew-inhalt-abstimmen]]). Die Alt-Eintraege .527/.526 bleiben
    # unveraendert in der Historie darunter stehen.
    # ####################################################################
    ("0.1.0.537", (
        {"betont": True,
         "de": "Testversion — für den Feldtest, kein allgemeines Update.",
         "en": "Test release — for field testing, not a general update.",
         "es": "Versión de prueba — para pruebas de campo, no es una "
               "actualización general.",
         "it": "Versione di prova — per il test sul campo, non è un "
               "aggiornamento generale.",
         "fr": "Version de test — pour les essais sur le terrain, pas une mise "
               "à jour générale."},
        {"de": "Kompletter Umbau des Analyse-Workers: in unseren Tests 3-5x "
               "schneller, je nach Hardware.",
         "en": "Complete rebuild of the analysis worker: 3-5x faster in our "
               "tests, depending on hardware.",
         "es": "Reconstrucción completa del motor de análisis: 3-5 veces más "
               "rápido en nuestras pruebas, según el hardware.",
         "it": "Ricostruzione completa del motore di analisi: 3-5 volte più "
               "veloce nei nostri test, a seconda dell'hardware.",
         "fr": "Reconstruction complète du moteur d'analyse : 3-5 fois plus "
               "rapide dans nos tests, selon le matériel."},
        {"de": "Der Lernlauf ist ganz neu. Bitte teste ihn und melde alles, was "
               "falsch aussieht.",
         "en": "The learning run is brand new. Please test it and report "
               "anything that looks wrong.",
         "es": "El ciclo de aprendizaje es completamente nuevo. Pruébalo y "
               "avisa de todo lo que parezca mal.",
         "it": "Il ciclo di apprendimento è completamente nuovo. Provalo e "
               "segnala tutto ciò che sembra sbagliato.",
         "fr": "Le cycle d'apprentissage est tout nouveau. Testez-le et "
               "signalez tout ce qui vous semble anormal."},
    )),
    # ####################################################################
    # 0.1.0.527 — INHALT VOM USER VORGEGEBEN (14.09.2026 ~14:4x, per Nachsteuerung
    # an den E3.5-Bauer). ZWEI Eintraege. Der erste traegt die Marke `betont`;
    # sie faerbt seit .526 nur den Kopf bis zum ersten Gedankenstrich rot/fett
    # (Renderer webui.whatsnew_block) — deshalb steht "Test release" vor dem
    # Gedankenstrich und die Einordnung dahinter, genau wie in der .526-Box.
    # Der zweite Eintrag nennt den Tempo-Gewinn als SPANNE: der User hat die
    # gemessenen Faktoren ausdruecklich freigegeben (Intel ~4,7-5,1x gegen den
    # Alt-Worker, CUDA 2,5-3,05x), aber "keine anderen Zahlen, keine
    # Nachkommastellen in der Box" — daraus wird ehrlich "3-5x ... depending on
    # hardware". EN ist der Vorgabe-Wortlaut, DE ebenfalls vorgegeben;
    # ES/IT/FR sind die Uebersetzung davon (Praxis seit .298/§6.3).
    # ####################################################################
    ("0.1.0.527", (
        {"betont": True,
         "de": "Testversion — für den Feldtest, kein allgemeines Update.",
         "en": "Test release — for field testing, not a general update.",
         "es": "Versión de prueba — para pruebas de campo, no es una "
               "actualización general.",
         "it": "Versione di prova — per il test sul campo, non è un "
               "aggiornamento generale.",
         "fr": "Version de test — pour les essais sur le terrain, pas une mise "
               "à jour générale."},
        {"de": "Kompletter Umbau des Analyse-Workers: in unseren Tests 3-5x "
               "schneller, je nach Hardware.",
         "en": "Complete rebuild of the analysis worker: 3-5x faster in our "
               "tests, depending on hardware.",
         "es": "Reconstrucción completa del motor de análisis: 3-5 veces más "
               "rápido en nuestras pruebas, según el hardware.",
         "it": "Ricostruzione completa del motore di analisi: 3-5 volte più "
               "veloce nei nostri test, a seconda dell'hardware.",
         "fr": "Reconstruction complète du moteur d'analyse : 3-5 fois plus "
               "rapide dans nos tests, selon le matériel."},
    )),
    # ####################################################################
    # 0.1.0.526 — INHALT MIT DEM USER ABGESTIMMT (10.09.2026 ~19:2x, "perfekt";
    # Fassung tester/whatsnew_box_abgestimmt_525.md). VIER Eintraege, der
    # englische Wortlaut steht WOERTLICH so, wie er abgestimmt wurde;
    # DE/ES/IT/FR sind die Uebersetzung davon (Praxis seit .298/§6.3).
    # Der ENTWURF-Eintrag "0.1.0.512" (Qualitaetsseite/Papierkorb, nie
    # veroeffentlicht, nie abgestimmt) ist damit ERSETZT — genau das war seine
    # Auflage ([[whatsnew-inhalt-abstimmen]]: vor jedem Release durchgehen und
    # ersetzen). Der erste Eintrag traegt die Marke; sie faerbt seit .526 nur
    # den Kopf bis zum ersten Gedankenstrich ("Test release"), nicht mehr den
    # ganzen Satz (User-Auflage zur Box, Renderer webui.whatsnew_block).
    # ####################################################################
    ("0.1.0.526", (
        {"betont": True,
         "de": "Testversion — der Lernlauf ist ganz neu. Bitte teste ihn und "
               "melde alles, was falsch aussieht.",
         "en": "Test release — the learning run is brand new. Please test it "
               "and report anything that looks wrong.",
         "es": "Versión de prueba — el ciclo de aprendizaje es completamente "
               "nuevo. Pruébalo y avisa de todo lo que parezca mal.",
         "it": "Versione di prova — il ciclo di apprendimento è completamente "
               "nuovo. Provalo e segnala tutto ciò che sembra sbagliato.",
         "fr": "Version de test — le cycle d'apprentissage est tout nouveau. "
               "Testez-le et signalez tout ce qui vous semble anormal."},
        {"de": "Der Lernlauf wurde neu gebaut und vereinheitlicht. Ein "
               "Güte-Sieb, überall dieselben Regeln. Im Kern: eine Prüfung auf "
               "einen Klick für jeden Durchgang. Sie erntet die Ereignisse, "
               "filtert auf die Person und bietet die besten Bilder an.",
         "en": "The learning run was rebuilt and harmonised. One quality "
               "sieve, the same rules everywhere. At its core: a one-click "
               "check on any pass. It harvests the events, filters for the "
               "person and offers the best pictures.",
         "es": "El ciclo de aprendizaje se ha reconstruido y unificado. Un "
               "solo tamiz de calidad, las mismas reglas en todas partes. En "
               "su núcleo: una comprobación con un clic para cualquier pasada. "
               "Recoge los eventos, filtra por la persona y ofrece las mejores "
               "imágenes.",
         "it": "Il ciclo di apprendimento è stato ricostruito e uniformato. Un "
               "solo setaccio di qualità, le stesse regole ovunque. Al centro: "
               "un controllo con un clic su qualsiasi passaggio. Raccoglie gli "
               "eventi, filtra sulla persona e propone le immagini migliori.",
         "fr": "Le cycle d'apprentissage a été reconstruit et harmonisé. Un "
               "seul tamis de qualité, les mêmes règles partout. Au cœur : un "
               "contrôle en un clic sur n'importe quel passage. Il récolte les "
               "événements, filtre sur la personne et propose les meilleures "
               "images."},
        {"de": "Die vorgeschlagenen Bilder sind noch nicht eingestellt. "
               "Besser: schau selbst und wähle die Gesichter, die dir am "
               "besten gefallen.",
         "en": "The suggested pictures are not tuned yet. Better: look for "
               "yourself and pick the faces that look best to you.",
         "es": "Las imágenes propuestas todavía no están ajustadas. Mejor: "
               "mira tú mismo y elige las caras que mejor te parezcan.",
         "it": "Le immagini proposte non sono ancora tarate. Meglio: guarda tu "
               "stesso e scegli i volti che ti sembrano migliori.",
         "fr": "Les images proposées ne sont pas encore réglées. Mieux : "
               "regardez vous-même et choisissez les visages qui vous semblent "
               "les meilleurs."},
        {"de": "Wenn dir mein Programm nützt, freue ich mich über einen Stern "
               "auf GitHub.",
         "en": "If my program is useful to you, I would be happy about a star "
               "on GitHub.",
         "es": "Si mi programa te resulta útil, me alegraría una estrella en "
               "GitHub.",
         "it": "Se il mio programma ti è utile, sarei felice di una stella su "
               "GitHub.",
         "fr": "Si mon programme vous est utile, une étoile sur GitHub me "
               "ferait plaisir."},
    )),
    # 0.1.0.511 — INHALT MIT DEM USER ABGESTIMMT (08.09.2026, Wortlaut vom User
    # vorgegeben). DREI Eintraege, der englische Text steht WOERTLICH so, wie er
    # abgestimmt wurde; DE/ES/IT/FR sind die Uebersetzung davon, Begriffe wie in
    # den bisherigen Eintraegen (Katalog-Latte / listón / asticella / barre).
    # Der dritte Eintrag ist bewusst ein AUSBLICK — der Lernlauf ist auf die
    # neue Guete-Skala noch nicht neu geeicht, und das steht in der Box statt
    # dass es jemand aus dem Verhalten erraten muss.
    # Nichts selbststaendig ergaenzt (Memory whatsnew-inhalt-abstimmen): die
    # Interna des Zugs — punktuelle Bericht-/refcache-Pflege, Mess-Sidecar,
    # warmer Worker, Store-Kameras auf der Kalibrier-Uebersicht — stehen im
    # CHANGELOG, nicht hier.
    ("0.1.0.511", (
        {"de": "Das AMD/ROCm-Image nutzt jetzt wirklich die GPU. Zwei fehlende "
               "Bibliotheken verhinderten, dass der Erkennungs-Provider lud — "
               "AMD-Systeme rechneten still auf der CPU. Behoben; und jedes Image "
               "muss vor der Freigabe nachweisen, dass es laden kann, was es "
               "mitbringt.",
         "en": "AMD/ROCm image actually uses the GPU now. Two missing libraries "
               "kept the recognition provider from loading, so AMD systems "
               "silently computed on the CPU. Fixed — and every image now has to "
               "prove it can load what it ships before it leaves the gate.",
         "es": "La imagen AMD/ROCm ya usa la GPU de verdad. Dos bibliotecas "
               "ausentes impedían que se cargara el proveedor de reconocimiento, "
               "así que los sistemas AMD calculaban en la CPU sin decirlo. "
               "Corregido; y ahora cada imagen debe demostrar que puede cargar lo "
               "que trae antes de salir.",
         "it": "L'immagine AMD/ROCm ora usa davvero la GPU. Due librerie mancanti "
               "impedivano il caricamento del provider di riconoscimento, così i "
               "sistemi AMD calcolavano sulla CPU senza dirlo. Risolto; e ora ogni "
               "immagine deve dimostrare di poter caricare ciò che porta con sé "
               "prima di uscire.",
         "fr": "L'image AMD/ROCm utilise enfin vraiment le GPU. Deux bibliothèques "
               "manquantes empêchaient le chargement du fournisseur de "
               "reconnaissance, les systèmes AMD calculaient donc sur le "
               "processeur sans le dire. Corrigé ; et chaque image doit désormais "
               "prouver qu'elle peut charger ce qu'elle embarque avant de sortir."},
        {"de": "Die Qualitätsprüfung des Gesichterkatalogs ist neu gebaut. Sie "
               "urteilt mit der kalibrierten Güte-Skala, gruppiert ihre Funde "
               "(schwache Bilder, identische Kopien, kein Gesicht gefunden, "
               "möglicherweise verwechselte Gesichter) und schlägt Entfernungen "
               "vor — gelöscht wird nichts ohne deinen Klick. Ein Bild zu löschen "
               "geht jetzt sofort, statt den ganzen Katalog neu zu prüfen. Die "
               "Katalog-Latte stand viel zu streng und wird auf allen "
               "Installationen einmalig zurückgesetzt — das automatische Lernen "
               "sammelt wieder Material.",
         "en": "Face catalogue quality check rebuilt. It judges with the "
               "calibrated quality scale, groups its findings (weak pictures, "
               "identical copies, no face found, possibly mixed-up faces) and "
               "suggests removals — nothing is deleted without your click. "
               "Deleting a picture is instant now instead of re-checking the whole "
               "catalogue. The catalogue bar was set far too strict and is reset "
               "once on all installations — automatic learning collects material "
               "again.",
         "es": "El control de calidad del catálogo de caras se ha rehecho. Juzga "
               "con la escala de calidad calibrada, agrupa sus hallazgos "
               "(imágenes débiles, copias idénticas, ninguna cara encontrada, "
               "caras posiblemente confundidas) y propone eliminaciones: no se "
               "borra nada sin tu clic. Borrar una imagen es ahora inmediato en "
               "lugar de revisar todo el catálogo. El listón del catálogo estaba "
               "demasiado estricto y se restablece una vez en todas las "
               "instalaciones: el aprendizaje automático vuelve a reunir material.",
         "it": "Il controllo qualità del catalogo dei volti è stato ricostruito. "
               "Giudica con la scala di qualità calibrata, raggruppa i suoi rilievi "
               "(immagini deboli, copie identiche, nessun volto trovato, volti "
               "forse scambiati) e propone rimozioni: nulla viene cancellato senza "
               "il tuo clic. Cancellare un'immagine è ora immediato invece di "
               "ricontrollare l'intero catalogo. L'asticella del catalogo era "
               "troppo severa e viene reimpostata una volta su tutte le "
               "installazioni: l'apprendimento automatico raccoglie di nuovo "
               "materiale.",
         "fr": "Le contrôle qualité du catalogue de visages a été reconstruit. Il "
               "juge avec l'échelle de qualité calibrée, regroupe ses constats "
               "(images faibles, copies identiques, aucun visage trouvé, visages "
               "peut-être confondus) et propose des suppressions : rien n'est "
               "supprimé sans votre clic. Supprimer une image est maintenant "
               "immédiat au lieu de recontrôler tout le catalogue. La barre du "
               "catalogue était bien trop stricte et est réinitialisée une fois sur "
               "toutes les installations : l'apprentissage automatique récolte de "
               "nouveau du matériel."},
        {"de": "Als Nächstes: der Lernlauf wird auf die neue Güte-Skala neu "
               "geeicht.",
         "en": "Still ahead: recalibrating the learning run on the new quality "
               "scale.",
         "es": "Lo siguiente: recalibrar el ciclo de aprendizaje con la nueva "
               "escala de calidad.",
         "it": "Prossimo passo: ritarare il ciclo di apprendimento sulla nuova "
               "scala di qualità.",
         "fr": "Prochaine étape : réétalonner le cycle d'apprentissage sur la "
               "nouvelle échelle de qualité."},
    )),
    # 0.1.0.510 — INHALT MIT DEM USER ABGESTIMMT (07.09.2026 20:0x; die abgenommene
    # Fassung liegt in backups/bau_0510/whatsnew_0510.txt). GENAU EIN Eintrag, der
    # englische Wortlaut steht WOERTLICH so, wie abgestimmt — DE/ES/IT/FR sind die
    # Uebersetzung davon (DE deckt sich mit der Mitlese-Zeile der Abstimmung),
    # Begriffe wie in den bisherigen Eintraegen (Plaetze / plazas / posti / places).
    # Nichts selbststaendig ergaenzt (Memory whatsnew-inhalt-abstimmen): die Interna
    # des Zugs — fail-closed Guete je Fund (B1/B6), Klick-Suche im warmen Worker
    # (B3/J18), Clip-Tor auch am Ereignis-Weg (B4/J15), haltende Schlange bei
    # Frigate-Ausfall (B5/J16), maskierte Zugangsdaten im Support-Export (B7) —
    # bleiben BEWUSST draussen und stehen im CHANGELOG.
    ("0.1.0.510", (
        {"de": "Bessere Erkennung: die Bestätigungsschwelle wurde nach einer Feldmessung "
               "gesenkt, dadurch bekommen mehr echte Auftritte einen Namen. Alle "
               "Analyse-Plätze bleiben jetzt unter Last ausgelastet. Kleine Fixes.",
         "en": "Better recognition: the confirmation threshold was lowered after a field "
               "measurement, so more real appearances get named. All analysis slots now "
               "stay busy under load. Small fixes.",
         "es": "Mejor reconocimiento: el umbral de confirmación se ha bajado tras una "
               "medición sobre el terreno, así más apariciones reales reciben un nombre. "
               "Todas las plazas de análisis se mantienen ocupadas bajo carga. Pequeñas "
               "correcciones.",
         "it": "Riconoscimento migliore: la soglia di conferma è stata abbassata dopo una "
               "misurazione sul campo, così più comparse reali ricevono un nome. Tutti i "
               "posti di analisi restano ora occupati sotto carico. Piccole correzioni.",
         "fr": "Meilleure reconnaissance : le seuil de confirmation a été abaissé après "
               "une mesure sur le terrain, davantage d'apparitions réelles reçoivent donc "
               "un nom. Toutes les places d'analyse restent occupées en charge. Petites "
               "corrections."},
    )),
    # 0.1.0.509 — EIN Eintrag fuer .505 bis .509. Der Wortlaut ist der des
    # .505-Zugs ("whats new bleibt wie es ist nur ohne test", User 05.09.2026) und
    # bleibt unveraendert (E-O3, User 05.09. 23:30: "What's-new-Text aendern wir
    # nicht.") — nur die Nummer wandert, wie schon von .505 auf .506.
    # Warum EIN Eintrag statt zweier gleichlautender: bis .507 standen .506 UND .507
    # mit demselben Satz in der Liste, und die Box zeigt die letzten zehn Eintraege
    # (webui/__init__.whatsnew_block) — der Nutzer sah die Zeile also zweimal
    # untereinander (Befund J3 des .507-Deploy-Zugs, B7-Bericht Punkt 1). .507 war nie
    # veroeffentlicht; verschmolzen verliert also niemand einen Hinweis, den er schon
    # gesehen hat. Der .507-Zug selbst (Klick hat Vorfahrt, keine automatische
    # Pass-Ernte, Personenseite, Kettungs-Modus je Area) bekommt weiterhin KEINEN
    # eigenen Satz in der Box — er steht im CHANGELOG. Dasselbe gilt fuer .509
    # (Clip-Download-Tor, Lernlauf-Haertung, Review-Fixes): Interna und
    # Fehlerbehebungen, keine Key-Features.
    ("0.1.0.509", (
        {"de": "Parallele Analyse jetzt auf beiden Wegen (Poll und MQTT). Der Lernlauf "
               "nutzt freie Plätze mit, ohne die laufende Erkennung zu verdrängen.",
         "en": "Parallel analysis now on both paths (poll and MQTT). The learning run "
               "uses free slots without pushing the running recognition aside.",
         "es": "Análisis en paralelo ahora en ambas vías (sondeo y MQTT). El aprendizaje "
               "aprovecha las plazas libres sin desplazar el reconocimiento en curso.",
         "it": "Analisi in parallelo ora su entrambe le vie (polling e MQTT). "
               "L'apprendimento usa i posti liberi senza scalzare il riconoscimento in corso.",
         "fr": "Analyse en parallèle désormais sur les deux voies (interrogation et MQTT). "
               "L'apprentissage utilise les places libres sans écarter la reconnaissance "
               "en cours."},
    )),
    # 0.1.0.503 — Box-Inhalt User 04.09.2026, Wortlaut vom User vorgegeben:
    # "Umstellung oder Einbau eines GPU-Schalters, damit Parallelverarbeitung von
    # mehreren Workern und Live moeglich ist, fuer groessere Kamerasysteme."
    # GENAU EIN Eintrag. Alles andere aus diesem Zug (Waechter ueber die Plaetze,
    # Haertung der Broker-Worker-Kommunikation, Lernlauf am Broker) bleibt BEWUSST
    # draussen — Interna, keine Key-Features.
    ("0.1.0.503", (
        # User 04.09.: "Testversion" hervorgehoben voran, danach der normale Text.
        # `betont` faerbt den Punkt rot und fett (webui: li.wn-betont) — dieselbe
        # Marke wie beim Mehr-Personen-Hinweis in .501, keine zweite Mechanik.
        {"betont": True,
         "de": "Testversion.",
         "en": "Test version.",
         "es": "Versión de prueba.",
         "it": "Versione di prova.",
         "fr": "Version de test."},
        {"de": "Neu: ein GPU-Schalter. Damit lassen sich mehrere Worker und die "
               "Live-Wächter parallel auf der Grafikkarte betreiben — gedacht für "
               "größere Kamerasysteme.",
         "en": "New: a GPU switch. It lets several workers and the live watchers run "
               "in parallel on the graphics card — meant for larger camera systems.",
         "es": "Nuevo: un interruptor de GPU. Permite ejecutar varios trabajadores y "
               "los vigilantes en vivo en paralelo en la tarjeta gráfica, pensado para "
               "sistemas de cámaras más grandes.",
         "it": "Novità: un interruttore GPU. Consente di eseguire più worker e le "
               "sentinelle live in parallelo sulla scheda grafica, pensato per impianti "
               "di telecamere più grandi.",
         "fr": "Nouveau : un commutateur GPU. Il permet de faire tourner plusieurs "
               "workers et les veilleurs directs en parallèle sur la carte graphique, "
               "pensé pour les installations de caméras plus grandes."},
    )),
    # .414 — Inhalt vom User festgelegt (02.09. 18:45): GENAU zwei Eintraege,
    # "Einbau einer Anwesenheitserkennung" und "Neubau der Today-Seite". Alles
    # andere aus .407-.413 (Systemstatus, kurze Live-Meldetexte, Marge, lazy)
    # bleibt BEWUSST draussen — nicht ohne neue Abstimmung ergaenzen.
    # EN ist die Quelle, DE/ES/IT/FR wortgleich uebersetzt.
    # 0.1.0.500 — Box-Inhalt User 03.09. ~23:55: EIN neuer Punkt ("bessere
    # Gesichtserkennung, deutlich verbessert, mehr nicht") PLUS die zwei
    # abgestimmten .414-Punkte hierher gezogen — die Zwischenversion .414
    # wurde zurueckgezogen (von GitHub/GHCR entfernt) und darf NIRGENDS mehr
    # auftauchen (User: "alles in dieser Version").
    ("0.1.0.501", (
        {"de": "Deutlich verbesserte Gesichtserkennung.",
         "en": "Greatly improved face recognition.",
         "es": "Reconocimiento facial muy mejorado.",
         "it": "Riconoscimento facciale nettamente migliorato.",
         "fr": "Reconnaissance faciale nettement améliorée."},
        # Betonter Hinweis (User 04.09. frueh, Wortlaut "nur begrenzt funktioniert"):
        # Mehr-Personen-Erkennung im Bild ist in Arbeit (Blockraster/Logbuch, s. stand.md).
        # Mehrsprachige Eintraege tragen die Marke als Feld "betont" (Renderer
        # webui: dict -> txt.get("betont")); das BETONT-Praefix gilt nur fuer
        # englische Alt-Strings.
        {"betont": True,
         "de": "Die Erkennung mehrerer Personen in einem Bild funktioniert derzeit nur "
               "begrenzt — daran arbeite ich.",
         "en": "Recognising several people in one picture works only to a limited extent "
               "for now — I am working on it.",
         "es": "El reconocimiento de varias personas en una misma imagen funciona por "
               "ahora solo de forma limitada — estoy trabajando en ello.",
         "it": "Il riconoscimento di più persone nella stessa immagine per ora funziona "
               "solo in modo limitato — ci sto lavorando.",
         "fr": "La reconnaissance de plusieurs personnes sur une même image ne fonctionne "
               "pour l'instant que de façon limitée — j'y travaille."},
        {"de": "Neu: Anwesenheitserkennung. Die Seite Anwesenheit zeigt je Person den "
               "Tag in Viertelstunden — rot war da, grün nicht da, leer heißt das "
               "System lief nicht. Umschaltbar nach Kamera oder Bereich, 30 Tage "
               "zurückblätterbar. Die Marken kommen aus der Ereignis-Analyse und "
               "vom Live-Wächter gleichermaßen.",
         "en": "New: presence detection. The Presence page shows each person's day "
               "in quarter hours — red was there, green was not, empty means the "
               "system was not running. Switch between all cameras, one camera or "
               "an area, page back 30 days. Marks come from event analysis and the "
               "live watcher alike.",
         "es": "Nuevo: detección de presencia. La página Presencia muestra el día de "
               "cada persona en cuartos de hora: rojo estuvo, verde no estuvo, vacío "
               "significa que el sistema no estaba en marcha. Conmutable por cámara "
               "o zona, con 30 días hacia atrás. Las marcas vienen tanto del análisis "
               "de eventos como del vigilante en vivo.",
         "it": "Novità: rilevamento della presenza. La pagina Presenza mostra la "
               "giornata di ogni persona in quarti d'ora: rosso era presente, verde "
               "no, vuoto significa che il sistema non era in funzione. Selezionabile "
               "per telecamera o area, con 30 giorni indietro. I segni arrivano sia "
               "dall'analisi degli eventi sia dal guardiano live.",
         "fr": "Nouveau : détection de présence. La page Présence montre la journée "
               "de chaque personne par quart d'heure : rouge présent, vert absent, "
               "vide signifie que le système ne tournait pas. Bascule par caméra ou "
               "par zone, 30 jours en arrière. Les marques viennent aussi bien de "
               "l'analyse des événements que du gardien en direct."},
        {"de": "Die Today-Seite ist neu gebaut: eine Karte je erkannter Person mit "
               "Anwesenheits-Miniatur, keine Gruppen-Kacheln mehr, kompakte "
               "Durchgangszeilen, Bilder laden erst beim Scrollen. Live erkannte "
               "Personen stehen als normale Karte mit dem Vermerk „live“.",
         "en": "The Today page is rebuilt: one card per recognized person with a "
               "presence mini-bar, no more group tiles, compact pass rows, images "
               "load as you scroll. People recognized live appear as normal cards "
               "with a “live” badge.",
         "es": "La página Hoy está reconstruida: una tarjeta por persona reconocida "
               "con una mini barra de presencia, sin mosaicos de grupo, filas de "
               "paso compactas, las imágenes se cargan al desplazarse. Las personas "
               "reconocidas en vivo aparecen como tarjetas normales con la marca "
               "“live”.",
         "it": "La pagina Oggi è stata ricostruita: una scheda per persona "
               "riconosciuta con una mini barra di presenza, niente più riquadri di "
               "gruppo, righe dei passaggi compatte, le immagini si caricano "
               "scorrendo. Le persone riconosciute live compaiono come schede "
               "normali con l'etichetta “live”.",
         "fr": "La page Aujourd'hui est reconstruite : une carte par personne "
               "reconnue avec une mini-barre de présence, plus de tuiles de groupe, "
               "des lignes de passage compactes, les images se chargent au "
               "défilement. Les personnes reconnues en direct apparaissent comme "
               "des cartes normales avec la mention “live”."},
    )),
    # .387/.402 — Inhalt vom User abgestimmt (31.08. diktiert; 01.09.: der
    # rote Zwischenversions-Hinweis fliegt wieder raus, "Rest kann alles so
    # bleiben"). Versions-Key beim Release-Lauf auf die finale Nummer ziehen,
    # falls bis dahin weitere Builds kommen.
    ("0.1.0.408", (
        # Zwei Feature-Punkte vom User nachgereicht (31.08.: "neue Kalibrierung
        # pro Kamera und neue Unbekannt-Seite muessen mit rein").
        {"de": "Neu: Kalibrierung pro Kamera. Ein eigener Knopf oben in der "
               "Leiste führt zur Übersicht; je Kamera stellst du an echten "
               "Bildern ein, welche Qualität für Anzeige, Meldung und Lernen "
               "zählt. Fehlt Material, sucht die Kamera auf Knopfdruck selbst "
               "in den letzten Aufnahmen.",
         "en": "New: per-camera calibration. A dedicated button in the top "
               "bar opens the overview; for each camera you use real "
               "pictures to set which quality counts for display, alerts and "
               "learning. If material is missing, the camera searches its "
               "recent recordings at the push of a button.",
         "es": "Nuevo: calibración por cámara. Un botón propio en la barra "
               "superior abre el resumen; en cada cámara ajustas con "
               "imágenes reales qué calidad cuenta para la vista, los avisos "
               "y el aprendizaje. Si faltan imágenes, la cámara busca por sí "
               "misma en las grabaciones recientes con un botón.",
         "it": "Novità: calibrazione per telecamera. Un pulsante dedicato "
               "nella barra superiore apre la panoramica; per ogni "
               "telecamera imposti con immagini reali quale qualità conta "
               "per la visualizzazione, gli avvisi e l'apprendimento. Se "
               "manca materiale, la telecamera cerca da sola nelle "
               "registrazioni recenti con un pulsante.",
         "fr": "Nouveau : calibrage par caméra. Un bouton dédié dans la "
               "barre supérieure ouvre la vue d'ensemble ; pour chaque "
               "caméra, tu règles sur de vraies images quelle qualité "
               "compte pour l'affichage, les alertes et l'apprentissage. "
               "S'il manque des images, la caméra cherche elle-même dans "
               "les enregistrements récents d'un simple bouton."},
        {"de": "Die Unbekannt-Seite ist neu gebaut: Sie bleibt auch bei "
               "großen Beständen schnell, mit Seiten, Filtern und "
               "Sortierung, und mehrere Unbekannte lassen sich in einem Zug "
               "zusammenführen.",
         "en": "The Unknown page is rebuilt: it stays fast even with large "
               "collections, with paging, filters and sorting, and several "
               "unknowns can be merged in one go.",
         "es": "La página de desconocidos está reconstruida: sigue siendo "
               "rápida incluso con colecciones grandes, con páginas, "
               "filtros y ordenación, y varios desconocidos se pueden "
               "fusionar de una vez.",
         "it": "La pagina degli sconosciuti è ricostruita: resta veloce "
               "anche con raccolte grandi, con pagine, filtri e "
               "ordinamento, e più sconosciuti si possono unire in un solo "
               "passaggio.",
         "fr": "La page des inconnus est reconstruite : elle reste rapide "
               "même avec de grandes collections, avec pagination, filtres "
               "et tri, et plusieurs inconnus peuvent être fusionnés en une "
               "fois."},
    )),
    # .377 — INHALT VOM USER ABGESTIMMT (30.08. abends: "zwei Dinge gehen in
    # die What's new, die Kalibrierungsfunktion und der Bug, dass die
    # Personenermittlung bei 17.2 nicht funktioniert hat, sondern erst bei
    # 18"). GENAU diese zwei Punkte, nichts selbststaendig ergaenzt (Memory
    # whatsnew-inhalt-abstimmen). DE ist die Vorlage, EN daraus; ES/IT/FR mit
    # den etablierten Begriffen der Sprachdateien.
    ("0.1.0.377", (
        {"de": "Neu: Kalibrierung. Du stellst an den Bildern deines eigenen "
               "Lernlaufs mit zwei Reglern ein, welche Bildqualität dir zum "
               "Lernen reicht — der Knopf dafür sitzt an der Benennen-Karte "
               "des Lernlaufs.",
         "en": "New: calibration. Using the pictures of your own learning "
               "run, two sliders let you set which picture quality is good "
               "enough for learning — the button sits on the naming card of "
               "the learning run.",
         "es": "Nuevo: calibración. Con las imágenes de tu propio "
               "aprendizaje, dos controles te permiten definir qué calidad "
               "de imagen basta para aprender; el botón está en la tarjeta "
               "de nombres del aprendizaje.",
         "it": "Novità: calibrazione. Con le immagini del tuo apprendimento, "
               "due cursori ti permettono di stabilire quale qualità "
               "d'immagine basta per imparare; il pulsante si trova sulla "
               "scheda dei nomi dell'apprendimento.",
         "fr": "Nouveau : calibrage. À partir des images de votre propre "
               "apprentissage, deux curseurs vous permettent de définir "
               "quelle qualité d'image suffit pour apprendre ; le bouton se "
               "trouve sur la carte de nommage de l'apprentissage."},
        {"de": "Fehler behoben: das Personen-Lernen (Ganzkörper) lieferte "
               "mit Frigate bis 0.17 nie Bilder — es brauchte ein Feld, das "
               "erst Frigate 0.18 kennt. Jetzt lernt es dort aus dem "
               "Schnappschuss je Ereignis.",
         "en": "Fixed: person learning (full body) never produced pictures "
               "with Frigate up to 0.17 — it needed a field only Frigate "
               "0.18 provides. It now learns from the snapshot per event "
               "there.",
         "es": "Corregido: el aprendizaje de personas (cuerpo entero) nunca "
               "producía imágenes con Frigate hasta 0.17 — necesitaba un "
               "campo que solo existe desde Frigate 0.18. Ahora aprende allí "
               "de la instantánea de cada evento.",
         "it": "Corretto: l'apprendimento delle persone (corpo intero) non "
               "produceva mai immagini con Frigate fino alla 0.17 — serviva "
               "un campo che esiste solo da Frigate 0.18. Ora lì impara "
               "dall'istantanea di ogni evento.",
         "fr": "Corrigé : l'apprentissage des personnes (corps entier) ne "
               "produisait jamais d'images avec Frigate jusqu'en 0.17 — il "
               "lui fallait un champ qui n'existe que depuis Frigate 0.18. "
               "Il y apprend désormais à partir de l'instantané de chaque "
               "événement."},
    )),
    # .352 — INHALT VOM USER DIKTIERT (26.08. abends: "Nehmen wir auf, dass wir
    # auf GitHub eine extra Seite erstellt haben, wie man auf einem Proxmox-LXC-
    # Server am besten die CUDA oder die GPU durchreicht", praezisiert:
    # "allgemein unter lxc die gut optimal durchreicht an frigate und suslik").
    # GENAU dieser eine Punkt, nichts selbststaendig ergaenzt (Memory
    # whatsnew-inhalt-abstimmen). Gedeckt: docs/proxmox.md geht seit .352 zum
    # ersten Mal mit raus (Export-Whitelist) und belegt beide Verbraucher —
    # derselbe Render-Knoten kann an mehrere Container gehen, Frigate im einen,
    # suslik im anderen. DE ist die Vorlage, EN daraus; ES/IT/FR
    # Opus-Muttersprachler-Agent nach begriffe_tabellen.md FINAL (FR vous).
    # .359 — INHALT VOM USER FREIGEGEBEN (27.08. abends, "viel viel kuerzer,
    # ein satz pro thema"): genau die zwei abgenommenen Saetze, nichts ergaenzt
    # (Memory whatsnew-inhalt-abstimmen). Eintrag 2 ist der Anlass-Fall der
    # Vorrang-Regel (.356) samt Distanz-Zusatz (.359) und roter Kennzeichnung.
    # DE/EN vom User abgenommen; ES/IT/FR nach den Begriffen der Sprachdateien
    # (recorrido/passaggio/passage, Desconocido/Sconosciuto/Inconnu).
    # .369 — INHALT VOM USER ABGENOMMEN (29.08.: "Lernlauf neu und intelligent
    # gemacht, kurzer Satz, aber besser ausformuliert"). GENAU dieser eine
    # Punkt, nichts selbststaendig ergaenzt (Memory whatsnew-inhalt-abstimmen).
    # Gedeckt sind .364-.369: Qualitaets-Sieb vor der Identitaet, automatische
    # Benennung sicher erkannter Personen, keine Gruppen mehr ohne anzeigbares
    # Bild. DE ist die Vorlage, EN daraus; ES/IT/FR mit den etablierten
    # Begriffen der Sprachdateien (busqueda/ricerca/recherche d'apprentissage).
    ("0.1.0.369", (
        {"de": "Der Lernlauf ist neu gebaut: Er sortiert zuerst nach "
               "Bildqualität, benennt Personen, die er sicher wiedererkennt, "
               "von selbst, und zeigt dir nur noch Gruppen, in denen wirklich "
               "etwas Brauchbares steckt.",
         "en": "The learning run has been rebuilt: it sorts by picture quality "
               "first, names people it recognises with confidence on its own, "
               "and only shows you groups that actually contain something "
               "usable.",
         "es": "La búsqueda de aprendizaje se ha reconstruido: primero ordena "
               "por calidad de imagen, nombra por sí misma a las personas que "
               "reconoce con seguridad y solo te muestra grupos que realmente "
               "contienen algo aprovechable.",
         "it": "La ricerca di apprendimento è stata ricostruita: prima ordina "
               "per qualità dell'immagine, nomina da sola le persone che "
               "riconosce con certezza e ti mostra solo gruppi che contengono "
               "davvero qualcosa di utilizzabile.",
         "fr": "La recherche d'apprentissage a été reconstruite : elle trie "
               "d'abord par qualité d'image, nomme elle-même les personnes "
               "qu'elle reconnaît avec certitude et ne vous montre plus que "
               "des groupes contenant vraiment quelque chose d'exploitable."},
    )),
    ("0.1.0.359", (
        {"de": "Im Lernlauf lassen sich jetzt eine oder mehrere Kameras "
               "auswählen.",
         "en": "A learning run can now be limited to one or more cameras.",
         "es": "En la búsqueda de aprendizaje ahora se pueden elegir una o "
               "varias cámaras.",
         "it": "Nella ricerca di apprendimento ora si possono scegliere una o "
               "più telecamere.",
         "fr": "Lors d'une recherche d'apprentissage, vous pouvez désormais "
               "choisir une ou plusieurs caméras."},
        {"de": "Fehler behoben: die Personenerkennung konnte einem Fremden "
               "einen bekannten Namen geben — solche Durchgänge heißen jetzt "
               "Unbekannt.",
         "en": "Fixed: person recognition could give a stranger a known name "
               "— such passes now stay Unknown.",
         "es": "Corregido: el reconocimiento de personas podía dar a un "
               "extraño un nombre conocido; esos recorridos ahora quedan como "
               "Desconocido.",
         "it": "Corretto: il riconoscimento delle persone poteva dare a un "
               "estraneo un nome conosciuto; questi passaggi ora restano "
               "Sconosciuto.",
         "fr": "Corrigé : la reconnaissance de personnes pouvait donner à un "
               "inconnu un nom connu ; ces passages restent désormais "
               "Inconnu."},
    )),
    ("0.1.0.353", (
        {"de": "Neue Anleitung auf GitHub: wie man auf einem Proxmox-Server "
               "GPU oder CUDA in einen LXC-Container durchreicht, für suslik "
               "und Frigate.",
         "en": "New guide on GitHub: how to pass a GPU or CUDA through to an "
               "LXC container on a Proxmox server, for suslik and Frigate.",
         "es": "Nueva guía en GitHub: cómo pasar la GPU o CUDA a un contenedor "
               "LXC en un servidor Proxmox, para suslik y Frigate.",
         "it": "Nuova guida su GitHub: come passare la GPU o CUDA a un "
               "container LXC su un server Proxmox, per suslik e Frigate.",
         "fr": "Nouveau guide sur GitHub : comment donner accès au GPU ou à "
               "CUDA dans un conteneur LXC sur un serveur Proxmox, pour suslik "
               "et Frigate."},
    )),
    # .347 — INHALT VOM USER DIKTIERT (26.08. nachts: "nimm ins whats new auf,
    # dass wir jetzt eine systemstatistik haben und die erkennung fuer das
    # lernen deutlich beschleunigt") — GENAU diese zwei Punkte, nichts
    # selbststaendig ergaenzt (Memory whatsnew-inhalt-abstimmen). DE ist die
    # Vorlage, EN daraus; ES/IT/FR Opus-Muttersprachler-Agent nach
    # begriffe_tabellen.md FINAL (FR vous). Wortlaut-Abnahme beim Release-Halt.
    # Die Tempo-Zahl "etwa doppelt" ist gemessen (.342: 36-38 s -> 20-24 s).
    ("0.1.0.347", (
        {"de": "Neue Seite Systemstatistik: CPU, Arbeitsspeicher, Platte, GPU "
               "und NPU deiner Maschine auf einen Blick, zu finden oben im "
               "Menü.",
         "en": "New system stats page: CPU, memory, disk, GPU and NPU of your "
               "machine at a glance, found at the top of the menu.",
         "es": "Nueva página Estadísticas del sistema: CPU, memoria RAM, "
               "disco, GPU y NPU de tu equipo de un vistazo, la encuentras "
               "arriba en el menú.",
         "it": "Nuova pagina Statistiche di sistema: CPU, memoria RAM, disco, "
               "GPU e NPU della tua macchina a colpo d'occhio, la trovi in "
               "alto nel menu.",
         "fr": "Nouvelle page Statistiques système : CPU, mémoire vive, "
               "disque, GPU et NPU de votre machine d'un coup d'œil, elle se "
               "trouve en haut du menu."},
        {"de": "Das Einsammeln der Gesichter fürs Lernen ist deutlich "
               "schneller geworden, auf unserem System etwa doppelt so "
               "schnell: Gesichter ohne Chance werden aussortiert, bevor die "
               "teuren Rechenschritte laufen.",
         "en": "Collecting faces for learning got a lot faster, about twice "
               "as fast on our system: faces without a chance are dropped "
               "before the expensive computing steps run.",
         "es": "La extracción de rostros para el aprendizaje se ha vuelto "
               "mucho más rápida, en nuestro sistema aproximadamente el "
               "doble: los rostros que no tienen ninguna posibilidad se "
               "descartan antes de que empiecen los pasos de cálculo "
               "costosos.",
         "it": "L'estrazione dei volti per l'apprendimento è diventata molto "
               "più veloce, sul nostro sistema circa il doppio: i volti senza "
               "possibilità vengono scartati prima delle fasi di calcolo "
               "costose.",
         "fr": "La collecte des visages pour l'apprentissage est bien plus "
               "rapide, environ deux fois plus vite sur notre système : les "
               "visages qui n'ont aucune chance sont écartés avant les "
               "étapes de calcul coûteuses."},
    )),
    # .339 — MIT USER ABGESTIMMT (24.08. ~23:10, Wortlaut-Freigabe "go" nach zwei
    # Kuerzungsrunden: Log-Hygiene-Details und der 3-GB-Erststart-Hinweis flogen
    # raus — "so etwas gehoert doch nicht ins whats new"). ZWEI Punkte: der
    # Feld-Fix (betont, Tester-Dank ohne Namen) und die Start-Rechenpruefung
    # samt FP32-Rettung aelterer GPUs. DE ist die Vorlage; EN/ES/IT/FR von
    # Muttersprachler-Agenten nach begriffe_tabellen.md FINAL.
    ("0.1.0.339", (
        {"betont": True,
         "de": "Auf Maschinen mit wenig Arbeitsspeicher startete der "
               "Analyse-Prozess immer wieder neu, und die Erkennung stand "
               "still — behoben. Gefunden hat es ein Tester im Feld, danke "
               "dafür.",
         "en": "On machines with little memory the analysis process kept "
               "restarting and recognition stood still. Fixed. A tester out "
               "in the field found it, thanks for that.",
         "es": "En equipos con poca memoria RAM, el proceso de análisis se "
               "reiniciaba una y otra vez y el reconocimiento se quedaba "
               "parado. Ya está corregido. Lo encontró un usuario que lo "
               "estaba probando en su instalación, gracias.",
         "it": "Su macchine con poca memoria RAM il processo di analisi si "
               "riavviava di continuo e il riconoscimento restava fermo. Ora "
               "è risolto. L'ha trovato una persona che lo sta provando sul "
               "campo, grazie.",
         "fr": "Sur les machines avec peu de mémoire vive, le processus "
               "d'analyse redémarrait sans arrêt et la reconnaissance restait "
               "à l'arrêt. C'est corrigé. C'est un testeur sur le terrain qui "
               "l'a trouvé, merci à lui."},
        {"de": "Beim Start prüft suslik jetzt, ob GPU und NPU wirklich "
               "richtig rechnen, nicht nur ob sie vorhanden sind. Rechnet "
               "eine ältere GPU ungenau, nutzt suslik sie in einem genaueren "
               "Modus weiter, statt sie zu verwerfen.",
         "en": "At startup suslik now checks whether GPU and NPU really "
               "compute correctly, not just whether they are there. If an "
               "older GPU computes imprecisely, suslik keeps using it in a "
               "more precise mode instead of dropping it.",
         "es": "Al arrancar, suslik ahora comprueba si la GPU y la NPU "
               "calculan bien de verdad, no solo si están presentes. Si una "
               "GPU antigua calcula con poca precisión, suslik la sigue "
               "usando en un modo más preciso en lugar de dejar de usarla.",
         "it": "All'avvio suslik controlla ora se GPU e NPU calcolano davvero "
               "in modo corretto, non solo se ci sono. Se una GPU più vecchia "
               "calcola in modo impreciso, suslik continua a usarla in una "
               "modalità più precisa invece di rinunciarci.",
         "fr": "Au démarrage, suslik vérifie maintenant si le GPU et le NPU "
               "calculent vraiment correctement, et pas seulement s'ils sont "
               "présents. Si un GPU plus ancien calcule de façon imprécise, "
               "suslik continue de l'utiliser dans un mode plus précis au "
               "lieu de l'abandonner."},
    )),
    # .313 (als .312 vorbereitet, 21.08.) — MIT USER ABGESTIMMT (21.08. mittags): drei Punkte, deutscher
    # Wortlaut vom User freigegeben ("das passt, go"), Vorgabe "kürzer, kein
    # KI-Stil, kurz und knapp" (Humanizer-Durchgang); EN daraus, ES/IT/FR
    # von Opus-Muttersprachlern (Begriffe nach begriffe_tabellen.md FINAL;
    # FR bewusst vous, Tabellen-Entscheid). Keine Interim-Zeile (User).
    # .320 — MIT USER ABGESTIMMT (22.08.): Auflage "weniger im Detail, die Leute
    # werden erschlagen von den ganzen Informationen — Oberbegriffe statt jedem
    # einzelnen kleinen Punkt". Aus den fuenf Punkten der .315-Abstimmung wurden
    # deshalb VIER: die alten 2/3 und der Qualitaetswert aus 4 sind EIN Punkt
    # (Lernen), der Platten-Rest aus 4 ein eigener. Rausgefallen als Detail:
    # Fortschrittsbalken, Vorsortierung der Gruppenbenennung, die Ursache der
    # leeren Gruppen, "angehakt sind sie nicht" — alles steht im CHANGELOG.
    # 91 statt 186 Woerter. DE ist die Vorlage, EN/ES/IT/FR daraus abgeleitet;
    # Begriffe nach begriffe_tabellen.md FINAL (IT clip=video, FR clip=sequence,
    # live = en directo / in diretta / en direct), FR bewusst vous.
    ("0.1.0.331", (
        # Der KI-Modell-Hinweis (betonter Kopf-Eintrag der .331-Box: "mit
        # Unterstuetzung eines anderen KI-Modells gebaut ... mehr Fehler als
        # sonst") ist seit .336 ENTFERNT — User-Entscheid 24.08. abends
        # ("whats new nehmen wir den ki hinweis raus"): .336 behebt genau die
        # Regression jener Phase, gebaut wird wieder mit dem Stamm-Modell,
        # der Vorbehalt waere irrefuehrend. Das VEROEFFENTLICHTE .331-Image
        # behaelt seine Box unveraendert (ein gebauter Tag bekommt nie
        # stillschweigend neuen Inhalt); nur Images ab .336 zeigen die Box
        # ohne den Eintrag.
        # EIN Punkt fuer den ganzen Lern-Strang (.299-.318).
        {"en": "Learning faces got better: after every pass suslik looks for "
               "usable pictures on its own, rates their quality, and no longer "
               "drops a group without asking you.",
         "de": "Gesichter lernen geht besser: suslik sucht nach jedem Durchgang "
               "selbst nach brauchbaren Bildern, bewertet ihre Qualität und "
               "nimmt dir keine Gruppe mehr von allein weg.",
         "es": "Aprender rostros funciona mejor: después de cada recorrido por "
               "la propiedad, suslik busca por su cuenta imágenes utilizables, "
               "valora su calidad y ya no descarta ningún grupo por sí solo.",
         "it": "Imparare i volti funziona meglio: dopo ogni passaggio suslik "
               "cerca da solo le immagini utilizzabili, ne valuta la qualità e "
               "non scarta più un gruppo di propria iniziativa.",
         "fr": "L'apprentissage des visages s'est amélioré : après chaque "
               "passage, suslik cherche tout seul les images utilisables, "
               "évalue leur qualité et n'écarte plus un groupe de lui-même."},
        # User 22.08. abends, Wortlaut von ihm gekuerzt ("das reicht"): EIN Satz,
        # kein Doppelpunkt-Zusatz. Gemeint ist die Vergangenheitsbetrachtung
        # (Struktur-Test .322), nicht das laufende Lernen aus dem Punkt darueber.
        # Die Uebersetzungen nehmen den PRODUKTBEGRIFF aus core/texte
        # (nav.lernlauf), nicht eine freie Neuschoepfung.
        {"en": "The learning run over past recordings got a lot better.",
         "de": "Der Lernlauf über vergangene Aufnahmen ist deutlich besser "
               "geworden.",
         "es": "El aprendizaje sobre las grabaciones anteriores ha mejorado "
               "bastante.",
         "it": "La sessione di apprendimento sulle registrazioni passate è "
               "migliorata parecchio.",
         "fr": "La session d'apprentissage sur les enregistrements passés "
               "s'est nettement améliorée."},
        # Platten-Hausarbeit: Clip-Cache (.313) + live/-Raeumer (.315).
        {"en": "suslik keeps the disk clear: it now trims clips and live "
               "pictures on its own before space gets tight.",
         "de": "suslik hält die Platte frei: Clips und Live-Bilder räumt es "
               "jetzt selbst auf, bevor es eng wird.",
         "es": "suslik mantiene el disco despejado: ahora limpia por su cuenta "
               "los clips y las imágenes en directo antes de que se quede sin "
               "sitio.",
         "it": "suslik tiene libero il disco: ora alleggerisce da solo i video "
               "e le immagini in diretta prima che lo spazio si riduca.",
         "fr": "suslik garde de la place sur le disque : il allège maintenant "
               "tout seul les séquences et les images en direct avant que "
               "l'espace ne manque."},
        # User 22.08.: der zweite Satz ("Nur auf der Heute-Seite stehen noch ein
        # paar englische Reste") kann raus — Oberbegriff statt Detail.
        {"en": "Almost everything is translated now.",
         "de": "Fast alles ist übersetzt.",
         "es": "Ya está casi todo traducido.",
         "it": "Ormai è tradotto quasi tutto.",
         "fr": "Presque tout est traduit."},
    )),
    # .298 — MIT USER ABGESTIMMT (19.08. abends): Punkt 1 Wortlaut vom User
    # diktiert (stand.md What's-new-Kandidaten, "kurz, ohne Frigate-Details");
    # Punkt 2 EN-Wortlaut vom User abgenommen ("Wortlaut ok"). Uebersetzungen
    # laufen durch dieselbe Muttersprachler-QS wie core/texte (Stufe-2-Runde).
    ("0.1.0.298", (
        # User 19.08. spaetabends: Interim-Hinweis wie .286 vorangestellt
        # ("ok incl dem interims hinweis"); Rest-Wortlaut unveraendert diktiert.
        {"en": "Interim release — found and fixed a bug that could cause a "
               "crash of Frigate during very large, long learning runs with many events.",
         "de": "Zwischenversion — einen Fehler gefunden und behoben, der bei sehr großen, "
               "langen Lernläufen mit vielen Events zum Absturz von Frigate führen konnte.",
         "es": "Versión intermedia: encontrado y corregido un fallo que podía provocar un cierre "
               "inesperado de Frigate en ejecuciones de aprendizaje muy grandes y largas "
               "con muchos eventos.",
         "it": "Versione intermedia — trovato e corretto un errore che poteva causare un crash di Frigate "
               "durante sessioni di apprendimento molto grandi e lunghe, "
               "con molti eventi.",
         "fr": "Version intermédiaire — un bug pouvant provoquer un plantage de Frigate lors de sessions "
               "d'apprentissage très longues et de grande ampleur, avec de "
               "nombreux événements, a été trouvé et corrigé."},
        {"en": "suslik now speaks five languages — English, German, Spanish, "
               "Italian and French. Pick yours in the header; pages not yet "
               "translated say so and follow with the next releases.",
         "de": "suslik spricht jetzt fünf Sprachen — Englisch, Deutsch, "
               "Spanisch, Italienisch und Französisch. Wähle deine Sprache "
               "in der Kopfleiste. Noch nicht übersetzte Seiten sagen es "
               "dir; die Übersetzung folgt mit den nächsten Versionen.",
         "es": "suslik ahora habla cinco idiomas: inglés, alemán, español, "
               "italiano y francés. Elige el tuyo en la cabecera; las páginas "
               "aún sin traducir lo indican y llegarán con las próximas "
               "versiones.",
         "it": "suslik ora parla cinque lingue: inglese, tedesco, spagnolo, "
               "italiano e francese. Scegli la tua nell’intestazione; le "
               "pagine non ancora tradotte lo segnalano e arriveranno con le "
               "prossime versioni.",
         "fr": "suslik parle désormais cinq langues : anglais, allemand, "
               "espagnol, italien et français. Choisissez la vôtre dans "
               "l'en-tête ; les pages pas encore traduites l'indiquent et "
               "arriveront avec les prochaines versions."},
    )),
    # .284 — MIT USER ABGESTIMMT (18.08. nachmittags, Inhalt von ihm
    # diktiert: "Zwischenversion; fokussiert an den Lernmoeglichkeiten
    # fuer Gesichter gearbeitet, am Zuweisen, an der Qualitaet der
    # Gesichtserkennung, an der Konfiguration wie man Kameras hinterlegt";
    # drei englische Zeilen im Chat abgenommen: "die zeilen passen").
    ("0.1.0.286", (
        "Interim release — focused work on face learning: guided learning "
        "runs and easier assigning of faces to people.",
        "Picture quality: a one-click check finds weak, duplicate and "
        "mixed-up reference pictures for you.",
        "Clearer camera setup and configuration.",
    )),
    # .243 — MIT USER ABGESTIMMT (16./17.08. nachts, Inhalt von ihm diktiert:
    # "Zwischenversion, Fokus auf Vereinfachung und Klarheit. Mittendrin,
    # Umbau easy/expert, gerne mal auf Config, Today etc. schauen und gerne
    # Rueckmeldung ob ich auf dem richtigen Weg bin per E-Mail" — englische
    # Fassung im Chat bestaetigt, Adresse die oeffentliche posteo.
    # Respin von .241/.242, Text identisch).
    ("0.1.0.243", (
        "Intermediate release — focus on simplification and clarity. We are "
        "mid-way through the Easy/Expert rebuild: have a look at the new "
        "Configuration start page, the Faces area, the Today cards and the "
        "guided learning flow. Honest feedback on whether this direction "
        "feels right is very welcome — suslik_dev@posteo.de.",
    )),
    # .202 — MIT USER ABGESTIMMT (15.08. abends, "go aber nehme ergaenzend
    # mit auf ..."): Speicherfix-Eintrag wie vorgeschlagen + Ausblick
    # Easy/Expert-Mode + Feedback-Mail.
    ("0.1.0.202", (
        BETONT + "Important memory fix — please update. A burst of events "
        "could exhaust memory and freeze the whole service; body recognition "
        "now runs in its own supervised, memory-capped process. If suslik "
        "ever felt sluggish or died on you, this is why.",
        "Next up I'm working on a simpler Easy mode (with an Expert mode "
        "keeping every control) — the current UI simply grew too complex. "
        "Feedback keeps making a real difference and is very welcome: "
        "suslik_dev@posteo.de.",
    )),
    # .199 — User-DIKTAT (13.08. ~11:45, erweitert ~14:15, deutscher Entwurf
    # abgestimmt "das passt" ~18:20): TOP = Feedback-Appell (rocm/gpu-legacy
    # ungetestet, zwei Kontaktwege, 1.0-Plan), dann die fuenf Feature-Kerne
    # des .184-.198-Buendels.
    ("0.1.0.199", (
        BETONT + "A personal note from the author: I can see the downloads, "
        "but I get almost no feedback. Building this is fun — yet without "
        "feedback I don't know whether it actually meets a need. Positive "
        "and negative reports are equally welcome. Especially the rocm and "
        "gpu-legacy variants: not a single report so far, and I cannot test "
        "that hardware myself — I don't even know whether they work (a short "
        "note with a log would be great). If this works out, version 1.0 is "
        "the next step. You can reach me at suslik_dev@posteo.de or on "
        "GitHub.",
        "Recognized live, with a name: watchers now send a preliminary name "
        "verdict seconds after the trigger, with a proof picture — several "
        "people in the same pass are reported individually.",
        "Appearance view: the live day view bundles each pass into one card "
        "with all face pictures and recap videos; Today links straight to "
        "it.",
        "Per-camera processing resolution (360p-2160p, default 1080p) — "
        "measurably faster name recognition than before.",
        "Simpler and predictable: enabled means running — no load model "
        "refuses a watcher anymore, overload is handled by the runtime "
        "throttle; the source test now shows the camera's real delivery "
        "rate.",
        "A tidier Live tab: preview through the agent's eyes, real stream "
        "resolution, grouping by state and area; recognition chain as its "
        "own settings page.",
    )),
    # .183 — User-DIKTAT (12.08. ~22:50, Text im Chat abgestimmt; HALT-Gate
    # dafuer abgegolten): betonter Zwischenversions-Hinweis + Live-Story.
    # (.182 wurde nie als Release beworben — Respin wegen Kameranamen-Leck,
    # der Eintrag wandert mit auf die ausgelieferte Version.)
    ("0.1.0.183", (
        BETONT + "Untested in-between release: the entire live-watcher part "
        "is brand new in this version and has not seen wider testing yet — "
        "expect rough edges and please report what breaks.",
        "Live watchers: pick cameras to watch directly on the live stream — "
        "first face to verified signal in under one second (measured "
        "199-801 ms), e.g. to trigger Home Assistant via MQTT.",
    )),
    # .173 — mit dem User abgestimmt (11.08., Auswahl-Frage + Diktat-Ergaenzung):
    # der BETONTE Test-Release-Hinweis fuer cpu/gpu-legacy plus der Auto-Default;
    # #19/#9/#10 bleiben bewusst nur im CHANGELOG.
    ("0.1.0.173", (
        BETONT + "This build doubles as a test release for small machines: it "
        "ships as version tags for the cpu and gpu-legacy variants, so "
        "low-power boxes and older Intel iGPUs (5th–10th gen Core) can try "
        "it. The recent load cuts — thread caps on every model session, "
        "per-path recognition switches, conservative defaults on weak "
        "hardware — are aimed exactly at that hardware. Feedback welcome.",
        "Weak machines now default themselves: on the first start of this "
        "version every install measures its usable physical cores, and below "
        "the floor the recognition chain and the CPU thread cap are pre-set "
        "conservatively — loud in the start log, explained next to the "
        "settings, and never touching values you set yourself.",
    )),
    # .170 — Release-Eintrag, mit dem User abgestimmt (10.08.): die
    # KI-/Vision-Geschichte bleibt der Kern der Box (.168), .170 traegt NUR den
    # kurzen Fix-Hinweis zur Galerie; der fruehere .169-Block ging darin auf.
    ("0.1.0.170", (
        "Fixes for the gallery comparison: the candidate grid now uses up to "
        "12 cells (matching your reference galleries), the exact grid shown "
        "to the model is saved and visible on the walk-through's page, and "
        "the recognition test shows the face pictures alongside person and "
        "vision.",
    )),
    # .168 — mit dem User abgestimmt (09.08.); der fruehere Betont-Punkt
    # "early working version" wurde am 10.08. auf User-Anweisung ENTFERNT
    # (kein Arbeitsversions-Hinweis mehr in der Box).
    ("0.1.0.168", (
        "Vision detect: a third, independent recognition path — each "
        "walk-through is judged as one candidate grid against your approved "
        "galleries (local llama.cpp or your own API endpoint).",
        "Gallery wizard with automatic curation: proposals are scored on face "
        "visibility, lighting and completeness, with a reason line per cell.",
        "Recognition test: face, person and vision side by side for any past "
        "walk-through, with a live narrative log.",
    )),
    # .138 mit User abgestimmt 06.08. ("go" auf den Zwei-Punkte-Vorschlag).
    ("0.1.0.138", (
        "New \"Frigate sync\" page: a full reconciliation of your reference "
        "library with Frigate — see what is on both sides and what is "
        "missing where, pick exactly which images to send, and get a "
        "per-image result, including Frigate's own reason when it refuses "
        "one. Images you deleted in Frigate become explicit decisions "
        "instead of silent re-uploads.",
        "Sync problems now explain themselves: the export never stops on a "
        "single bad image, a live status line shows whether Frigate's face "
        "recognition is on, and a one-click diagnosis bundles the suslik "
        "report together with Frigate's log — ready to attach to a bug "
        "report.",
    )),
    ("0.1.0.129", (
        "Clean up your learning area: runs can now be deleted completely "
        "— per run or all old ones with a single click. Dismissed "
        "clusters are remembered, so re-harvests of the same events stay "
        "quiet.",
        "\"Looks like\" suggestions now also recognize people already in "
        "your system — resident clusters no longer show up unlabeled.",
        "Events without any person in them can be marked as false triggers "
        "— they get their own silent class and stop cluttering the "
        "label flow.",
    )),
    ("0.1.0.118", (
        "Recognition got a lot faster: video decoding now runs on the GPU "
        "(Intel via VAAPI, NVIDIA via NVDEC) and only the frames that matter "
        "leave the decoder. On the author's machine a learning run dropped "
        "from 6.6 to 2.9 seconds per event.",
        "Face and person recognition now work together on Today: a pass with "
        "no usable face is attributed to the person the body path recognized "
        "\u2014 clearly marked 'via person recognition, no face'.",
        "Full backup: one portable archive with everything you taught your "
        "installation (settings, face references, learned person material, "
        "models) and a restore that brings it all back \u2014 made for moving "
        "to another machine.",
        "The person path's decision threshold is now measured from your own "
        "material after every training, and the fire rule (window, supporting "
        "events, cool-down) is configurable under Person \u2192 Model status.",
    )),
    ("0.1.0.113", (
        "Person learn (preview): a second recognition path that learns "
        "residents by their whole appearance — start under Learn → Person "
        "learn, harvest full-body images and review every picture. Body "
        "recognition stays off until at least one person is learned and "
        "reviewed, and you arm it yourself under Person → Model status.",
        "A note on speed: this new path still runs on the CPU, so learning "
        "runs take a while (roughly 15–30 s per event) — please bear with "
        "it. Moving it to the GPU/NPU is planned for a later version.",
    )),
    ("0.1.0.103-alpha", (
        "Learning module: run guided learning over your past events — harvest faces, group recurring people, name them and adopt them into recognition.",
        "Camera areas: group cameras into parts of your property and use them as views on Today, Appearances and Events.",
    )),
)
