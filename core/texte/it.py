# Muttersprachler-QS durchlaufen 19.08.2026 (Opus-Pruefagent je Sprache, Bericht im
# Session-Transkript); aktiv erst mit Registrierung in core/sprache.py (Stufe 1).
"""Italienische Uebersetzung der Referenz-Texte (gleiche Schluessel und
Reihenfolge wie en.py; verbindliche Vorlage: begriffe_tabellen.md, IT-Abschnitt;
Schluessel-Konvention <modul>.<block>.<rolle>, konzept_sprache.md v2)."""
T = {
    # ------------------------------------------------ routes/gesichter ---
    "gesichter.titel": "Persone conosciute",
    "gesichter.kopf.knopf_lernen": "Apprendi le persone",
    "gesichter.kopf.hinweis_lernen":
        "sessione di apprendimento guidata sulle tue registrazioni "
        "(fase di base)",
    "gesichter.kopf.satz":
        "Tutte le persone apprese e le loro immagini di riferimento. Puoi "
        "rimuovere singole immagini, assegnarne altre dai volti sconosciuti "
        "con il pulsante di ogni persona, oppure caricare una foto qui "
        "sotto, anche per una persona del tutto nuova.",
    # Stufe 0 = byte-treu: das Original sagt auch bei 1 "images"; der
    # Plural-Feinschliff (eins/viele via t_n) ist eine BEWUSSTE spaetere
    # Verhaltensaenderung, nie Teil des Einzugs.
    "gesichter.galerie.bildzahl": "{n} immagini",
    "gesichter.galerie.gemischt": "il catalogo sembra misto",
    "gesichter.galerie.vorschlag": "{n} proposta/e di rimozione",
    "gesichter.galerie.knopf_entfernen": "Rimuovi foto",
    "gesichter.galerie.knopf_entfernen_aria": "Rimuovi foto {ref} di {person}",
    "gesichter.galerie.knopf_aehnliche": "Trova corrispondenze",
    "gesichter.galerie.knopf_qs": "Controlla qualità",
    "gesichter.galerie.knopf_loeschen": "Elimina persona",
    "gesichter.galerie.knopf_umbenennen": "Rinomina persona",
    "gesichter.galerie.hinweis_leer": "ancora nessuna immagine",
    "gesichter.upload.titel": "Carica foto",
    "gesichter.upload.attr_person": "persona esistente…",
    "gesichter.upload.attr_neu": "o nuova persona",
    "gesichter.upload.knopf": "Carica",
    "gesichter.upload.hinweis":
        "Nuova persona: scrivi il nome nel campo di testo libero. "
        "Requisito: buffalo_l deve trovare un volto (altrimenti compare "
        "una richiesta per forzare il caricamento).",
    "gesichter.import.titel": "Importazione / risincronizzazione da Frigate",
    "gesichter.import.knopf": "Sincronizza i volti da Frigate",
    "gesichter.import.hinweis":
        "Recupera le immagini di riferimento che Frigate ha e questo "
        "archivio ancora no — incrementale, si può eseguire in "
        "qualsiasi momento senza rischi (niente di locale viene "
        "eliminato). La stessa importazione della procedura guidata "
        "iniziale, ora raggiungibile senza doverla rifare (ad es. dopo "
        "il ripristino delle impostazioni).",
    # .507 B4: Weg zurueck aus der gefilterten Sicht (/gesichter?person=),
    # die der Klick im Avatar-Gitter von /faces oeffnet.
    "gesichter.alle_zeigen": "mostra tutti i volti",
    # ------------------------------------------------- routes/kameras ---
    "kameras.steckbrief.knopf": "Ricontrolla lo stream",
    "kameras.steckbrief.hinweis":
        "La risoluzione dello stream viene rilevata una volta per telecamera e poi ricordata. Usa questo se hai cambiato lo stream di una telecamera o se una risulta irraggiungibile.",
    "kameras.steckbrief.stand": "{n} di {ges} telecamera(e) rilevate, {fehler} irraggiungibili",
    "kameras.steckbrief.laeuft": "controllo in corso \u2026",
    "kameras.steckbrief.fertig": "verr\u00e0 rilevato di nuovo al prossimo riavvio",
    "readme.einleitung": 'Ho scritto questo perché queste domande tornavano di continuo.',
    "readme.kontakt": 'Mi fa piacere ricevere riscontri:',
    "readme.titel": 'Aiuto & documentazione',
        "readme.knopf": 'Aiuto & documentazione',
        "readme.schliessen": 'Chiudi',
    "readme.zurueck": 'Indietro',
        "readme.fuss": 'Questo testo compare una volta dopo ogni riavvio.',
        "readme.inhalt": 'Contenuto',
    "readme.neu.titel": "Novità di questa versione",
    "readme.neu.text":
        "Note su questa versione di prova. Il riconoscimento della persona resta un'anteprima.\n\n"
        "• Vision è stato rimosso\n\n"
        "La via di riconoscimento tramite un modello di immagini IA è stata rimossa del tutto; era già disattivata. Le "
        "sue pagine, impostazioni e notifiche non esistono più; i valori salvati restano inutilizzati.\n\n"
        "• Menu con sei voci principali\n\n"
        "La barra principale mostra ora Attività, Persone, Live, Frigate, Configurazione e Sistema. Volti, "
        "Apprendimento dei volti e le pagine del corpo sono schede sotto Persone; Sconosciuti si trova sotto Attività.\n\n"
        "• Liberare spazio con «Pulisci ora»\n\n"
        "Il pulsante nel riquadro Spazio su disco della pagina Sistema svuota il cestino ed elimina tutte le "
        "esecuzioni di apprendimento dei volti con i volti che non hai adottato, oltre ai clip in cache che ora non "
        "servono a nulla. I tuoi riferimenti restano; i video degli eventi passati non si possono più riprodurre in "
        "suslik dopo.\n\n"
        "• Cosa occupa lo spazio\n\n"
        "Sotto il pulsante, una tabella mostra quanto spazio occupano clip, dati di riferimento, cestino ed esecuzioni "
        "di apprendimento. Viene misurato a ogni avvio, ogni giorno alle 06:00 e dopo ogni pulizia.\n\n"
        "• Meno carico con molti eventi\n\n"
        "Se un passaggio è già confermato da un volto, suslik lo verifica ora con le righe aggiunte più di recente al "
        "registro degli eventi invece che con l'intero registro. Il risultato è lo stesso; il lavoro è molto minore.\n\n"
        "• Numero di persone già al download\n\n"
        "Quante persone ci sono in un evento live, suslik lo chiede ora a Frigate subito quando scarica il clip. "
        "L'analisi non deve più chiederlo da sé.\n\n"
        "• Eventi senza clip\n\n"
        "Se Frigate non fornisce alcun clip per un evento, per esempio dopo un'interruzione, questo non conta più come "
        "analisi fallita. Per questo suslik non riavvia più la sua analisi senza motivo.",
    "readme.person.titel": "Riconoscimento della persona",
    "readme.person.text":
        "Il riconoscimento della persona dà un nome a una persona quando il suo volto non è stato riconosciuto o non "
        "si vedeva alcun volto. È facoltativo. Nella pagina Riconoscimento (scheda Riconoscimento del corpo) lo "
        "attivi e scegli se funziona sempre o solo quando non è stato riconosciuto alcun volto.\n\n"
        "Impara da video in cui il riconoscimento facciale ha identificato la persona con certezza. Da questa "
        "versione, suslik annota per ogni nuovo video se è adatto a questo scopo. I video più vecchi non contano. "
        "Nella pagina Riconoscimento scegli se l'apprendimento parte a mano, una volta al giorno o subito.\n\n"
        "Di fabbrica, un nome vale quando tre immagini dei video di uno stesso passaggio corrispondono alla stessa "
        "persona. "
        "Compare in Oggi e in Apparizioni e, se vuoi, anche in Frigate, nella pagina Presenza e come notifica a "
        "parte tramite Pushover, Telegram e Home Assistant. Queste vie le attivi una per una; di fabbrica sono "
        "spente.\n\n"
        "Ho ricostruito tutto. Non ho potuto riprendere il modello e le immagini di addestramento del vecchio "
        "apprendimento delle persone; i volti appresi restano. Se usavi il vecchio apprendimento, il riconoscimento "
        "della persona deve imparare di nuovo. Grazie per la comprensione.",
        "readme.generell.titel": 'Generale',
    "readme.generell.text": "Il mio riconoscimento dei passaggi dipende dal rilevamento persone di Frigate. Appena Frigate segnala una persona, recupero l'intero evento persona. Un evento del genere dura a volte pochi secondi, a volte diversi minuti. Lo esamino dall'inizio alla fine, per trovare tutte le persone che contiene.\n\nChe il riconoscimento facciale di Frigate sia attivo non ha importanza. Serve solo se vuoi sincronizzare i volti con Frigate.\n\nIl controllo non usa mai lo stream di rilevamento, ma la registrazione, cioè il miglior stream che la telecamera consegna a Frigate.\n\nUn controllo parte in due modi. Dall'evento persona di Frigate, cioè la via del passaggio. Oppure dal guardiano live: prende lo stream in corso, direttamente dalla telecamera o tramite il proxy di Frigate, ci cerca volti e parte da lì.\n\nUna persona viene riconosciuta in due modi. Dal volto. Dalla persona intera, solo dall'immagine, senza volto.\n\nQui uso telecamere 4K con il frame rate più alto possibile, almeno 15 fotogrammi al secondo. Il bitrate altrettanto alto. Un bitrate basso lascia sfocati i volti in movimento.",
    "readme.aktuell.titel": 'A cosa sto lavorando',
    "readme.aktuell.text": 'Riconoscimento quando in un evento ci sono più persone. Il sistema deve capire dove si trova ogni persona nell’immagine ed eseguire il riconoscimento facciale separatamente per l’area di ciascuna — così due persone vicine non si fondono più in un unico verdetto.',
    "readme.lernen.titel": 'Come gli insegno volti nuovi?',
    "readme.lernen.text": "Al mio sistema insegno i volti così:\n\nApprendimento dei volti. Su un sistema nuovo è la prima cosa. A seconda dell'hardware gli ultimi 500 eventi, con margine 1000. Il programma prende gli eventi persona, li raggruppa e mette insieme le immagini. I conosciuti li assegna da solo. Gli sconosciuti li raccoglie come gruppo, e al gruppo do un nome. Questo dà la base. Vale solo per i volti rilevati in modo pulito.\n\nOggi. Con la base pronta, il nuovo si aggiunge da qui: cliccare sull'evento o sulla persona, acquisire il volto.\n\nConosciuti. Scegliere la persona, poi trova volti corrispondenti. Qui rinomino anche una persona, quando nel nome c'è un errore di battitura. Il programma riporta il nome nuovo nei dati archiviati, anche negli eventi vecchi. Registri e backup mantengono il nome vecchio.\n\nApprendimento della persona. Esiste anche questo, per le persone senza un volto leggibile. Ne scriverò più avanti.\n\nQualità. Questa scheda la uso regolarmente. Mostra quanto sono buone davvero le immagini di una persona, quali sono troppo deboli e quali si sovrappongono a un'altra persona. Quelle troppo simili le tolgo.\n\nLa scheda Sconosciuti è rimasta da una versione precedente. Io non la uso.",
    "readme.mqtt.titel": "Messaggi MQTT",
    "readme.mqtt.text": "Dalla 0.1.1.058 ogni messaggio della sentinella live ha il campo event. Le automazioni filtrano su di esso. faces_recognized e appearance_ended sono nuovi, i campi vecchi restano.\n\nTopic [prefisso]/live/[telecamera], QoS 0, senza retain. Ciò che il broker perde non viene reinviato.\n\nPer apparizione arrivano in quest'ordine:\n\nface_found: primo volto valido. Con score e, se c'è già, un nome provvisorio in schnell_urteil.\n\nface_recognized: un nome ha abbastanza voti. Una volta per nome, con stufe in schnell_urteil.\n\nfaces_recognized: subito dopo. faces contiene tutti i nomi dell'apparizione finora, ciascuno con name e stufe.\n\nappearance_ended: l'apparizione è finita. reason è no_face quando il tempo di \"La visita finisce dopo\" è scaduto, o stopped quando si ferma la sentinella o il motore. In più faces e duration_s dal primo all'ultimo volto.\n\ndisturbance: sentinella disturbata con state disturbed, ritorno alla normalità con state recovered. Al massimo uno per sentinella e 10 minuti, l'ultimo stato arriva dopo.\n\nstufe: clear ben sopra la soglia, narrow appena sopra, below appena sotto, none molto sotto o non misurabile.\n\n\"Pausa push\" frena Pushover e Telegram, mai MQTT.",
    "readme.persoenlich.titel": 'Personale',
    "readme.persoenlich.text": "Questo è puro hobby. Da architetto IT senior, mi diverte sviluppare qualcosa con l'IA. È sviluppato interamente con Claude Code, soprattutto con Fable 5, e con Opus 5 per gli agenti.\n\nQuello che desidero sono i riscontri, e mi fa piacere se qualcuno usa il sistema. Questa è la mia paga.",
    "kameras.titel": "Telecamere",
    "kameras.sub":
        "Letto dal vivo dalla config di Frigate, niente è scritto fisso "
        "nel codice. Se <b>spegni</b> una telecamera, suslik non scarica né "
        "controlla nulla da essa, nemmeno i nomi assegnati da Frigate. "
        "Spunta una o più <b>zone</b> per controllare solo gli eventi che "
        "vi sono entrati (nessuna spuntata = tutti gli eventi); se Frigate "
        "ha già assegnato un nome, suslik lo controlla comunque. Una "
        "telecamera spenta in Frigate non invia eventi; la tua scelta vale "
        "non appena è di nuovo accesa lì. "
        '<a href="/kameras?refresh=1">Aggiorna</a>.',
    "kameras.banner.config_fehler":
        "Impossibile leggere la config di Frigate: {fehler}",
    "kameras.karte.verwenden": "usa questa telecamera",
    "kameras.karte.zonen_hinweis": "nessuna spuntata = tutti gli eventi",
    "kameras.karte.zonen_keine":
        "nessuna zona definita in Frigate — tutti gli eventi",
    "kameras.karte.rec_an": "rec ✓",
    "kameras.karte.rec_aus": "niente rec",
    "kameras.karte.pill_aus": "spenta in Frigate",
    "kameras.karte.pill_keine_detektion_titel":
        "Frigate non esegue alcun rilevamento persone su questo stream, quindi qui non possono arrivare eventi "
        "persona. Attiva il rilevamento in Frigate o utilizza un altro stream.",
    "kameras.karte.pill_keine_detektion": "nessun rilevamento in Frigate",
    "kameras.karte.prio": "priorità",
    "kameras.prio.low": "bassa",
    "kameras.prio.mid": "media",
    "kameras.prio.high": "alta",
    "kameras.leer.titel": "Nessuna telecamera trovata in Frigate.",
    "kameras.leer.hinweis":
        "Controlla che suslik possa raggiungere l’API di Frigate.",
    "kameras.fuss.knopf_speichern": "Salva telecamere",
    # -------------------------------------------------- routes/lernen ---
    "lernen.titel": "Suggerimenti — persone da registrare",
    "lernen.kopf.titel_offen": "Suggerimenti ({n})",
    "lernen.leer.titel": "Nessun suggerimento di registrazione in sospeso.",
    "lernen.leer.hinweis":
        "I volti nuovi di buona qualità (grandi, nitidi, frontali, "
        "riconosciuti con sicurezza o chiaramente estranei) compaiono "
        "qui automaticamente dopo l’analisi.",
    # {sharp} kommt vorformatiert (:.0f) aus der Route — Formatspezifika
    # gehoeren nicht in Textwerte (Gate-Formatprobe kennt nur {name}).
    "lernen.karte.metrik_voll":
        "punteggio {score} · novità {novelty} · {bw}×{bh}px · frontalità "
        "{front} · nitidezza {sharp}",
    "lernen.karte.metrik_kurz": "punteggio {score}",
    "lernen.karte.link_video": "Video",
    "lernen.karte.knopf_add_person": "Aggiungi come {person}",
    "lernen.karte.knopf_ablehnen": "Rifiuta",
    "lernen.galerie.titel": "Archivio di riferimento (Master)",
    # Stufe 0 = byte-treu: das Original sagt auch bei 1 "references" —
    # Plural-Feinschliff (t_n) ist eine BEWUSSTE spaetere Aenderung.
    "lernen.galerie.bildzahl": "{n} riferimenti",
    "lernen.upload.titel_abschnitt": "Caricamento",
    "lernen.upload.titel": "Carica una tua foto nel Master",
    "lernen.upload.attr_person": "persona esistente…",
    "lernen.upload.attr_neu": "o nuova persona",
    "lernen.upload.knopf": "Carica",
    "lernen.upload.hinweis":
        "Nuova persona (ad es. Alex): scrivi il nome nel campo di testo "
        "libero. Requisito: buffalo_l deve trovare un volto (altrimenti "
        "compare una richiesta per forzare il caricamento). I PNG vengono "
        "convertiti in JPEG. Carica più foto da angolazioni diverse, una "
        "dopo l’altra.",
    # --------------------------------------------------- routes/areas ---
    # NICHT eingezogen (bewusst, Stufe-0-Grenzen): die Chip-Texte "All"/
    # "Default" sind zugleich Sicht-KENNUNGEN (Vergleich gegen aktiv +
    # URL-Wert aus core/areas.sicht_aufloesen) — Anzeige==Kennung ist erst
    # mit einer Entkopplung uebersetzbar; dazu zwei Absaetze mit Inline-
    # Markup mitten im Satz (<b>Default</b>, <b>view</b> + konditionalem
    # Satzteil), die auf den t_html-Weg spaeterer Stufen warten.
    "areas.titel": "Aree",
    "areas.kopf.sprung": "Vai a una vista:",
    "areas.verwaltung.titel": "Gestisci le aree",
    # echter Plural schon im Original — t_n loest .eins/.viele auf.
    "areas.verwaltung.camzahl.eins": "{n} telecamera",
    "areas.verwaltung.camzahl.viele": "{n} telecamere",
    "areas.verwaltung.attr_entfernen":
        "rimuovi quest’area — le sue telecamere tornano in Default",
    "areas.verwaltung.attr_neu": "nome della nuova area",
    "areas.verwaltung.knopf_anlegen": "Aggiungi area",
    "areas.verwaltung.titel_zuweisen": "Assegna le telecamere",
    "areas.verwaltung.satz_zuweisen":
        "Ogni telecamera appartiene esattamente a un'area; le telecamere non assegnate rimangono in \"Default\". Il "
        "salvataggio viene applicato senza riavvio.",
    "areas.verwaltung.pill_nicht_gesehen": "non vista",
    "areas.verwaltung.attr_nicht_gesehen":
        "assegnata in passato, al momento non presente in Frigate",
    "areas.verwaltung.hinweis_keine_kameras":
        "Nessuna telecamera nota — collega prima Frigate (Impostazioni).",
    "areas.verwaltung.knopf_speichern": "Salva aree",
    # .507 B3b — Kettungs-Modus je Area (Werte aus core/areas.KETTUNG_MODI).
    "areas.kettung.titel": "Fin dove arriva un passaggio",
    "areas.kettung.satz":
        "Un passaggio è un percorso attraverso la proprietà: gli eventi si "
        "concatenano finché l'intervallo tra loro resta sotto il tuo "
        "intervallo di scena. Scegli per ogni area fin dove può arrivare "
        "questa catena. Cambia solo il raggruppamento — l'analisi guarda "
        "sempre ogni telecamera per sé e la vista resta raggruppata per area.",
    "areas.kettung.grundstueck": "un passaggio per tutta la proprietà",
    "areas.kettung.area": "un passaggio per area",
    "areas.kettung.kamera": "ogni telecamera per sé",
    # -------------------------------------- routes/benachrichtigungen ---
    # NICHT eingezogen (bewusst): der Einleitungs-Absatz (<b>/data</b>,
    # <b>Test</b>) und der Topic-Praefix-Hinweis (<b>verifyd</b>) tragen
    # Inline-Markup mitten im Satz (t_html-Weg spaeterer Stufen); die
    # Karten-Titel Pushover/Telegram/MQTT sind reine Produktnamen; die
    # Option-WERTE aus/ha/direkt/beide und video/bild sind Config-Werte
    # (technische Bezeichner), nur ihre Erklaerzeile ist Text.
    "benachrichtigungen.titel": "Notifiche",
    "benachrichtigungen.felder.secret_gesetzt":
        "•••• memorizzato — lascia vuoto per mantenerlo",
    "benachrichtigungen.felder.secret_leer": "non impostato",
    "benachrichtigungen.felder.option_an": "attivo",
    "benachrichtigungen.felder.option_aus": "disattivato",
    "benachrichtigungen.alerts.titel": "Avvisi",
    "benachrichtigungen.alerts.hinweis":
        "Quali categorie di esito generano un avviso — su ogni canale "
        "(Pushover, Telegram, topic di scena MQTT). La notifica push "
        "della persona riconosciuta è governata dall’interruttore "
        "Presenza qui sotto; i topic dati MQTT (erkennung, heartbeat) "
        "pubblicano sempre finché la pubblicazione MQTT è attiva.",
    "benachrichtigungen.kategorien.widerspruch":
        "suslik conferma una persona diversa da quella di Frigate",
    "benachrichtigungen.kategorien.frigate_nur":
        "Frigate ha etichettato qualcuno, suslik non ha visto alcun "
        "volto utilizzabile",
    "benachrichtigungen.kategorien.wir_nur":
        "suslik ha riconosciuto qualcuno, Frigate no",
    "benachrichtigungen.kategorien.beide_unknown":
        "nessuna delle due parti ha identificato un volto",
    "benachrichtigungen.kategorien.erkannt":
        "è stata riconosciuta una persona conosciuta",
    "benachrichtigungen.kategorien.fremd_verdacht":
        "un volto utilizzabile, ma nessuna conferma (possibile estraneo)",
    "benachrichtigungen.kategorien.unbekannt_schwach":
        "un volto troppo debole o piccolo per identificarlo",
    "benachrichtigungen.alerts.stil_label": "Stile del testo degli avvisi:",
    "benachrichtigungen.alerts.stil_worte": "parole semplici",
    "benachrichtigungen.alerts.stil_worte_zahlen": "parole + punteggi grezzi",
    "benachrichtigungen.alerts.stil_hinweis":
        "come gli avvisi descrivono una corrispondenza (parole semplici "
        "è l’impostazione predefinita; numeri grezzi di coseno/punteggio "
        "solo se li rivuoi)",
    "benachrichtigungen.alerts.label_anwesenheit_push": "Push di presenza:",
    "benachrichtigungen.alerts.label_alert_cooldown":
        "Pausa tra gli avvisi (s):",
    "benachrichtigungen.alerts.label_anwesenheit_cooldown":
        "Pausa presenza (s):",
    "benachrichtigungen.alerts.label_szene_karenz": "Tolleranza scena (s):",
    "benachrichtigungen.pushover.label_token": "Token:",
    "benachrichtigungen.pushover.label_user": "Chiave utente:",
    "benachrichtigungen.pushover.knopf_test": "Prova Pushover",
    "benachrichtigungen.pushover.zustand_an": "Attivo: token e chiave utente impostati.",
    "benachrichtigungen.pushover.zustand_aus":
        "Spento: manca il token o la chiave utente, su questo canale non viene inviato nulla.",
    "benachrichtigungen.pushover.zustand_pause":
        "In pausa: Pushover ha rifiutato {n} messaggi di seguito. Salva le impostazioni o "
        "invia un test riuscito per riprendere.",
    "benachrichtigungen.telegram.label_modus": "Modalità:",
    "benachrichtigungen.telegram.hinweis_modus":
        "aus=disattivato · ha=tramite Home Assistant · direkt=bot "
        "diretto · beide=entrambi",
    "benachrichtigungen.telegram.label_inhalt": "Allegato:",
    "benachrichtigungen.telegram.hinweis_inhalt":
        "video=breve video, immagine se non disponibile · bild=solo "
        "immagine (nessuna transcodifica — più leggero su hardware "
        "modesto)",
    "benachrichtigungen.telegram.label_bot_token": "Token del bot:",
    "benachrichtigungen.telegram.label_chat_id": "Chat ID:",
    "benachrichtigungen.telegram.label_cooldown": "Pausa sconosciuti (s):",
    "benachrichtigungen.telegram.knopf_test": "Prova Telegram",
    "benachrichtigungen.mqtt.label_publish":
        "Pubblica i topic di riconoscimento:",
    "benachrichtigungen.mqtt.label_host": "Host:",
    "benachrichtigungen.mqtt.label_port": "Porta:",
    "benachrichtigungen.mqtt.label_user": "Utente:",
    "benachrichtigungen.mqtt.label_password": "Password:",
    "benachrichtigungen.mqtt.label_topic_praefix": "Prefisso topic:",
    "benachrichtigungen.mqtt.knopf_test": "Prova MQTT",
    "benachrichtigungen.fuss.knopf_speichern": "Salva + riavvia",
    # ----------------------------------------------- routes/aehnliche ---
    # {sim} kommt vorformatiert (:.2f) aus der Route (wie lernen.{sharp}).
    "aehnliche.kopf.titel": "Volti corrispondenti per {person}",
    "aehnliche.kopf.satz":
        "Due fonti: volti sconosciuti che somigliano a {person} e volti "
        "nuovi da eventi in cui il riconoscimento di {person} era già "
        "sicuro. Seleziona e applica.",
    "aehnliche.kopf.link_zurueck": "indietro",
    "aehnliche.unbekannt.titel": "Dai volti sconosciuti",
    "aehnliche.unbekannt.hinweis_leer":
        "Nessun volto sconosciuto simile in archivio.",
    "aehnliche.unbekannt.aehnlichkeit": "somiglianza {sim}",
    "aehnliche.unbekannt.knopf_hinzu": "Aggiungi i selezionati a {person}",
    "aehnliche.vorschlaege.titel":
        "Volti nuovi da eventi riconosciuti (7 giorni)",
    "aehnliche.vorschlaege.suche_titel":
        "Ricerca in corso — scansione degli eventi riconosciuti.",
    "aehnliche.vorschlaege.nie_gesucht":
        "Non ancora cercato.",
    "aehnliche.vorschlaege.nie_gesucht_hinweis":
        "La ricerca negli eventi riconosciuti parte con un clic, non in "
        "sottofondo.",
    "aehnliche.vorschlaege.stand_leer": "ultima ricerca {stand}",
    "aehnliche.suche.rechnet":
        "La ricerca è in corso; la pagina si ricarica da sola appena il "
        "risultato è pronto.",
    "aehnliche.suche.wartet_platz":
        "In attesa di un posto di analisi libero ({belegt} di {plaetze} "
        "occupati); la pagina si ricarica da sola appena il risultato è "
        "pronto.",
    "aehnliche.vorschlaege.kachel_zeile": "{wann} · {kamera} · sim {sim}",
    "aehnliche.vorschlaege.titel_empfohlen": "Consigliati",
    "aehnliche.vorschlaege.titel_neutral":
        "Neutri — controlla l’immagine prima di applicare",
    "aehnliche.vorschlaege.hinweis_neutral":
        "Chiaramente questa persona, ma la corrispondenza è sotto la "
        "soglia di confidenza oppure il ritaglio è più piccolo o meno "
        "nitido — decide un’occhiata.",
    "aehnliche.vorschlaege.knopf_alle": "Applica tutti i consigliati ({n})",
    "aehnliche.vorschlaege.knopf_gewaehlt": "Applica i selezionati a {person}",
    "aehnliche.vorschlaege.knopf_neu": "Cerca di nuovo",
    "aehnliche.vorschlaege.fuss":
        "aggiornato al {stand} · consigliato = {person} con sicurezza + "
        "qualità da riferimento",
    "aehnliche.vorschlaege.hinweis_leer":
        "Nessuna corrispondenza trovata negli eventi riconosciuti.",
    "aehnliche.vorschlaege.hinweis_leer_kriterien":
        "Criteri: senza dubbio questa persona, nuovo rispetto "
        "all’archivio, abbastanza grande e nitido.",
    "aehnliche.vorrat.titel": "Novità dal materiale di apprendimento",
    "aehnliche.vorrat.hinweis":
        "Volti di alta qualità raccolti dalla sessione di apprendimento, "
        "valutati con la misura di qualità senza riferimenti e il consenso "
        "dello scenario. Restano in locale e non vengono mai esportati a Frigate.",
    "aehnliche.vorrat.kachel_zeile": "{wann} · {kamera} · corrispondenza {sim} · qualità {norm}",
    "aehnliche.vorrat.auch_anker": "anche in un gruppo di volti",
    "aehnliche.vorrat.knopf_gewaehlt": "Applica la selezione a {person}",
    # ------------------------------------------------- routes/frigate ---
    # NICHT eingezogen (bewusst, Stufe-0-Grenzen): die Beweis-Zeilen der
    # Verbindungs-, Kamera- und FR-Kachel (bis auf "state unknown") tragen
    # <b>/<br>/<a>/<code> mitten im Satz — t_html-Weg spaeterer Stufen;
    # ebenso der Seiten-Einleitungssatz (Link im Satz) und die Expert-
    # Zeilen. Der h2 "Frigate" ist reiner Produktname. Zwei JS-Statustexte
    # tragen \\u-Escape-Folgen im JS-Quelltext und warten auf den
    # window.T-Weg (Stufe 1). HTML-Entities (&mdash; &rsquo; &amp;) in
    # Werten sind Byte-Treue zum Original.
    "frigate.titel": "Frigate",
    "frigate.verbindung.titel": "Connessione",
    "frigate.verbindung.satz":
        "Il mio programma legge eventi e istantanee dal tuo Frigate "
        "tramite la sua API HTTP — non viene installato nulla sul lato "
        "Frigate.",
    "frigate.verbindung.knopf_aendern": "Cambia connessione",
    "frigate.verbindung.knopf_speichern": "Salva &amp; riavvia",
    "frigate.verbindung.knopf_abbrechen": "Annulla",
    "frigate.verbindung.hinweis_speichern":
        "il salvataggio riavvia brevemente il servizio; questo riquadro "
        "mostra poi in diretta se il nuovo indirizzo risponde",
    "frigate.kameras.titel": "Telecamere",
    "frigate.kameras.satz":
        "Quali telecamere di Frigate questo programma osserva e quali "
        "zone contano. Tutto il resto viene ignorato.",
    "frigate.kameras.beweis_keine_auswahl":
        "nessuna selezione di telecamere salvata — vengono usate tutte "
        "le telecamere offerte da Frigate",
    "frigate.kameras.knopf": "Gestisci telecamere",
    "frigate.sync.titel": "Sincronizzazione",
    "frigate.sync.satz":
        "Confronta i due archivi di volti: invia a Frigate i volti rivisti e importa quelli che ha solo Frigate. "
        "Questo è il passo di revisione manuale; l'esportazione automatica dopo nuovi riferimenti (impostazione "
        "frigate_sync, se attiva) gira separatamente.",
    "frigate.sync.knopf": "Rivedi &amp; sincronizza",
    "frigate.fr.titel": "Il riconoscimento facciale di Frigate",
    "frigate.fr.satz":
        "Frigate ha il proprio riconoscimento facciale. suslik funziona con o senza di esso. L'interruttore è nella "
        "config di Frigate (letta qui in diretta) e decide se gli upload di riferimento sono accettati.",
    "frigate.fr.beweis_unbekannt": "stato sconosciuto — {detail}",
    "frigate.js.url_fehlt": "inserisci l’URL di Frigate",
    "frigate.js.fehler": "errore:",
    # ------------------------------------------- routes/ereignisliste ---
    # NICHT eingezogen (bewusst, Stufe-0-Grenzen): die Tabellen-Kopfzellen
    # "Frigate" und "suslik" sind reine Produktnamen; die Kategorie-Labels
    # kommen aus webui.bausteine.KAT_LABELS (zentrale Quelle, eigene
    # Tranche); das Datumsformat %d.%m bleibt in der Route (B19-Stufe).
    "ereignisliste.blaettern.neuer": "← più recenti",
    "ereignisliste.blaettern.aelter": "più vecchi →",
    "ereignisliste.titel": "Eventi",
    "ereignisliste.filter.alle_areas": "tutte le aree",
    "ereignisliste.filter.alle_kameras": "tutte le telecamere",
    "ereignisliste.filter.alle_personen": "tutte le persone",
    "ereignisliste.filter.alle_kategorien": "tutte le categorie",
    "ereignisliste.filter.knopf": "Filtra",
    "ereignisliste.filter.reset": "azzera",
    "ereignisliste.tabelle.blaettern_stand":
        "Pagina {seite}/{max} ({n} eventi)",
    "ereignisliste.tabelle.kopf_zeit": "Ora",
    "ereignisliste.tabelle.kopf_kamera": "Telecamera",
    "ereignisliste.tabelle.kopf_kategorie": "Categoria",
    "ereignisliste.tabelle.kopf_crop": "Ritaglio",
    "ereignisliste.tabelle.kopf_gt": "Conferma o correggi (GT)",
    # {score} vorformatiert; {cos} bleibt roh (Original druckt auch None).
    "ereignisliste.tabelle.frigate_zelle": "{label} {score} (cos {cos})",
    "ereignisliste.tabelle.link_log": "log",
    "ereignisliste.tabelle.link_video": "video",
    "ereignisliste.tabelle.attr_unvollstaendig":
        "video incompleto — giudicato dalla parte leggibile",
    "ereignisliste.tabelle.attr_kein_crop":
        "per questo evento non è stato conservato nessun volto utilizzabile",
    # ------------------------------------------- routes/konfiguration ---
    # NICHT eingezogen (bewusst, Stufe-0-Grenzen): die Status-Zeile
    # 'status: <b>armed</b> — runs by itself' und die drei Absaetze mit
    # <a>-Links mitten im Satz (Kopf-Absatz, Kette-Blatt-Rest, Fussnote
    # Cameras-Seite) tragen Inline-Markup (t_html-Weg spaeterer Stufen);
    # die Whitelist-Erklaertexte und auto_hinweis-Saetze kommen als
    # Parameter vom Dienst (eigene Tranche); Parametergrenzen ({lo}–{hi})
    # und Read-only-Werte sind Daten. Das Config-Token
    # "nur_wenn_gesicht_leer" im Ketten-Satz bleibt in jeder Sprache
    # wortgleich (§8.7).
    "konfiguration.kette.gesicht_titel": "Volto",
    "konfiguration.kette.gesicht_kosten":
        "analisi di base sul video registrato — sempre attiva",
    "konfiguration.kette.gesicht_zeitpunkt": "per evento",
    "konfiguration.kette.person_titel": "Persona (corpo)",
    "konfiguration.kette.person_kosten":
        "il passo locale più costoso (embedding del corpo sul tuo "
        "hardware)",
    "konfiguration.kette.person_zeitpunkt":
        "per evento, deciso sull’esito del passaggio",
    "konfiguration.kette.immer_an": "sempre",
    "konfiguration.kette.immer_hinweis": "(oggi non disattivabile)",
    "konfiguration.kette.gesicht_erkl":
        "il percorso del volto è la spina dorsale di ogni analisi — "
        "persona dipende dal suo esito sul passaggio",
    "konfiguration.kette.grund_person_vorrat":
        "ancora nessuna immagine valida nella pagina Immagini del corpo",
    "konfiguration.kette.grund_person_pose":
        "manca il modello della posa, quindi non si può ritagliare nessuna immagine del corpo",
    "konfiguration.kette.grund_aus": "disattivato qui",
    "konfiguration.kette.status_aus": "stato: non in funzione ({grund})",
    "konfiguration.kette.zeile_kosten": "costo: {kosten}",
    "konfiguration.kette.titel": "Catena di riconoscimento",
    "konfiguration.kette.satz":
        "Quali riconoscitori sono attivi e in quale ordine. La condizione "
        "\"nur_wenn_gesicht_leer\" significa: il passo si attiva solo "
        "quando il percorso del volto NON è riuscito a confermare tutti "
        "nel passaggio — deciso sull’intero passaggio, mai su un singolo "
        "evento. Cambiare l’ordine è una fase futura; oggi la catena "
        "parte sempre dal percorso del volto.",
    "konfiguration.knopf_speichern": "Salva + riavvia",
    "konfiguration.kette_blatt.hinweis":
        "Le modifiche vengono tracciate (config_audit.jsonl); dopo il "
        "salvataggio il servizio si riavvia in modo pulito.",
    "antwort.support_token_neu": "nuovo token di supporto creato — il vecchio non vale piu; copialo adesso, viene mostrato solo questa volta",
    "konfiguration.neustart.titel": "Riavvia il servizio di elaborazione",
    "konfiguration.neustart.satz":
        "Riavvia questo servizio in loco (il container resta attivo; i dati rimangono). Usalo se l'elaborazione sembra "
        "bloccata; gli eventi in sospeso riprendono dopo il riavvio.",
    "konfiguration.neustart.knopf": "Riavvia elaborazione",
    "konfiguration.neustart.frage": "Riavviare il servizio adesso? L'elaborazione si ferma per qualche secondo.",
    "antwort.neustart": "Riavvio in corso — questa pagina risponde di nuovo tra pochi secondi.",
    "konfiguration.support.titel": "Accesso remoto di supporto",
    "konfiguration.support.satz":
        "Il token di supporto può scaricare l'intera cartella dei dati (config mascherata) e consente sei azioni "
        "remote: riavvio, reinvio degli eventi, misura fine, debug acceso o spento, prova dei file e svuotamento della "
        "cache. Le aree volti e corpo contengono immagini di persone reali. L'interruttore support_zugriff sta nella "
        "tabella qui sotto, spento di default. suslik usa HTTP in chiaro; senza un reverse proxy TLS il token viaggia "
        "senza cifratura. Trattalo come una password.",
    "konfiguration.support.token_gesetzt": "Un token di supporto e impostato.",
    "konfiguration.support.token_fehlt": "Nessun token di supporto ancora.",
    "konfiguration.support.knopf_token": "Crea nuovo token",
    "konfiguration.support.einmal_hinweis":
        "Il token appare qui esattamente una volta dopo la creazione. Copialo ora — non può essere recuperato; in "
        "seguito viene mostrato solo •••.",
    "konfiguration.titel": "Impostazioni avanzate",
    "konfiguration.kopf.satz1":
        "Le modifiche vengono tracciate (config_audit.jsonl); dopo il "
        "salvataggio il servizio si riavvia in modo pulito (attende la "
        "fine di un’analisi in corso).",
    "konfiguration.feld.option_an": "attivo",
    "konfiguration.feld.option_aus": "disattivato",
    "konfiguration.frigate_auth.titel": "Accesso a Frigate (facoltativo)",
    "konfiguration.frigate_auth.satz":
        "Serve solo se la vostra Frigate chiede di accedere \u2014 succede sulla sua "
        "porta autenticata (8971), non su quella interna (5000). Lasciando entrambi i "
        "campi vuoti non cambia nulla: suslik parla con Frigate esattamente come "
        "prima.",
    "konfiguration.frigate_auth.erkl_user":
        "nome utente di un account Frigate. Vuoto = nessun accesso; svuotandolo si "
        "cancella anche la password salvata",
    "konfiguration.frigate_auth.label_user": "Nome utente Frigate",
    "konfiguration.frigate_auth.label_password": "Password Frigate",
    "konfiguration.frigate_auth.erkl_password":
        "password di quell'account. Viene salvata insieme alle altre impostazioni in "
        "/data e non viene pi\u00f9 mostrata \u2014 lasciate il campo vuoto per mantenerla",
    "konfiguration.frigate_auth.erkl_tls":
        "verificare il certificato TLS di Frigate. La porta autenticata di Frigate (8971) ha di fabbrica un "
        "certificato autofirmato: disattivate qui se la raggiungete via https e non avete sostituito quel certificato",
    "konfiguration.frigate_auth.pw_gesetzt": "salvata \u2014 lasciate vuoto per mantenerla",
    "konfiguration.frigate_auth.pw_leer": "nessuna password salvata",
    "konfiguration.abschnitt_alle": "Tutti i parametri",
    "konfiguration.tabelle.kopf_parameter": "Parametro",
    "konfiguration.tabelle.kopf_wert": "Valore",
    "konfiguration.tabelle.kopf_bedeutung": "Significato",
    "konfiguration.knopf_setup": "Riesegui la procedura guidata iniziale",
    "konfiguration.abschnitt_readonly": "Sola lettura (console/yaml)",
    # ----------------------------------------------- routes/lernanker ---
    # NICHT eingezogen (bewusst, Stufe-0-Grenzen): die Pills mit <b> mitten
    # im Satz (adopted as <b>X</b> …, named <b>X</b> …, looks like <b>X</b>
    # …) und die Kaputt-Warnzeile (<b>-Satzteil) tragen Inline-Markup
    # (t_html-Weg spaeterer Stufen; die _bek-Halbsaetze darin sind schon
    # Schluessel); die JS-Texte mit \u-/\n-Escape-Folgen warten auf
    # window.T (Stufe 1) — nur die drei escape-freien JS-Kurztexte sind
    # nach dem frigate.js-Muster eingezogen. Eimer-/Bin-Tokens bleiben
    # unberuehrt, nur ihre Anzeige-Map ist Schluessel (Funktion statt
    # Modul-Konstante, t() zur Render-Zeit). "(s)"-Klammer-Plurale sind
    # Byte-Treue zum Original, kein t_n.
    "lernanker.eimer.ok": "pulito",
    "lernanker.eimer.unbestaetigt": "non confermato",
    "lernanker.eimer.zu_duenn": "scarso",
    "lernanker.eimer.hart": "misto",
    "lernanker.bin.frontal": "Frontale",
    "lernanker.bin.links": "Sguardo a sinistra",
    "lernanker.bin.rechts": "Sguardo a destra",
    # {kamera} kommt je Kontext vorbehandelt aus der Route (attr_clip:
    # einzeln escaped; attr_kurz: Gesamtwert wird danach escaped).
    "lernanker.kachel.attr_clip": "{kamera} · det {det} · un clic apre il video",
    "lernanker.kachel.attr_kurz": "{kamera} · det {det}",
    "lernanker.kachel.attr_klick": "apri il video",
    "lernanker.kachel.grund_fehlt": "non giudicato",
    "lernanker.detail.gruppe": "Gruppo {pos} di {gesamt}",
    "lernanker.detail.frage": "Chi è?",
    "lernanker.badge.stuetz": "{n} volti ({phys} fisici)",
    "lernanker.badge.faces": "{n} volti",
    "lernanker.badge.durchgaenge": "{n} passaggi",
    "lernanker.badge.tage": "{n} giorno/i: {spanne}",
    "lernanker.badge.marge": "margine {marge}",
    "lernanker.link_zurueck": "torna a tutti i gruppi",
    "lernanker.detail.hinweis_klick":
        "fai clic su un volto per aprirne il video",
    "lernanker.detail.hinweis_auswahl":
        "fai clic su un’immagine per selezionarla o deselezionarla",
    "lernanker.detail.hinweis_pfeil": "il piccolo &#9654; apre il video",
    "lernanker.detail.weiter": "Prossimo gruppo &#8230;",
    "lernanker.detail.pflege_hinweis":
        "la cura dei riferimenti sta nella pagina Qualità",
    "lernanker.detail.verworfen":
        "eliminato da te — le immagini non ci sono più; il gruppo resta solo come voce",
    "lernanker.detail.dublette_hinweis":
        "controllo duplicati non disponibile (l’ancora precede la "
        "persistenza degli embedding) — i duplicati fisici vengono "
        "comunque filtrati",
    "lernanker.bekannt.system": "già nel tuo sistema",
    "lernanker.bekannt.anker": "nominato in un altro gruppo",
    "lernanker.detail.empfohlen": "Consigliati — {bin} ({n})",
    "lernanker.detail.nicht_empfohlen":
        "Non consigliati ({n}) — restano visibili, motivo su ogni "
        "immagine",
    "lernanker.detail.gewaehlt": "Selezionati — {bin} ({n})",
    "lernanker.detail.nicht_gewaehlt":
        "Non selezionati ({n}) — restano visibili",
    "lernanker.grund.bildpruefung":
        "non ha superato il controllo dell'immagine",
    "lernanker.grund.zu_dunkel":
        "troppo scuro (luminosità {luma} — servono {min}+)",
    "lernanker.grund.ueberbelichtet":
        "sovraesposto (luminosità {luma} — al massimo {max})",
    "lernanker.grund.dublette_phys":
        "rilevamento doppio (stessa telecamera e stesso riquadro)",
    "lernanker.grund.fast_gleich": "quasi identico a {datei}",
    "lernanker.grund.bin_limit":
        "limite per prospettiva raggiunto ({k} tenuti)",
    "lernanker.detail.skip_weiter": "Salta questo gruppo",
    "lernanker.detail.skip_zurueck": "Salta — torna ai gruppi",
    "lernanker.detail.knopf_ja": "Conferma {name}",
    "lernanker.detail.knopf_andere": "Scegli un'altra persona",
    "lernanker.detail.knopf_benennen_easy":
        "Dai un nome a questo gruppo",
    "lernanker.detail.knopf_alle": "Seleziona tutti i consigliati",
    "lernanker.detail.knopf_keine": "Deseleziona tutto",
    "lernanker.detail.attr_name": "nome della persona (nuovo o esistente)",
    "lernanker.detail.knopf_benennen": "Dai un nome a questo gruppo",
    "lernanker.detail.knopf_adopt": "Acquisisci nel riconoscimento",
    "lernanker.js.fehler": "errore:",
    "lernanker.js.nicht_uebernommen": "non acquisito",
    "lernanker.js.nicht_gespeichert": "non salvato",
    "lernanker.liste.frage_lauf":
        "Eliminare la sessione {lid} e tutti i suoi dati? Questo rimuove "
        "definitivamente i suoi {n} gruppi — inclusi quelli nominati e "
        "scartati — e tutte le immagini estratte. I riferimenti già "
        "acquisiti nel riconoscimento restano. Non si può annullare.",
    "lernanker.liste.frage_alle":
        "Eliminare TUTTE le {alt} vecchie sessioni con i loro {n} gruppi "
        "e tutte le immagini estratte? Resta solo la sessione più "
        "recente {neuester}. I riferimenti già acquisiti nel "
        "riconoscimento restano. Non si può annullare.",
    "lernanker.liste.knopf_alte":
        "Elimina vecchie esecuzioni",
    "lernanker.liste.lauf_zeile":
        "Elimina una sessione — rimuove definitivamente tutti i suoi "
        "gruppi e le immagini estratte (i riferimenti già acquisiti "
        "restano):",
    "lernanker.liste.verworfen":
        "{n} gruppi eliminati da te (immagini rimosse, restano solo come voce)",
    "lernanker.titel": "Gruppi di ancore",
    "lernanker.liste.leer":
        "Non ci sono ancore — le costruisce una sessione di "
        "apprendimento (Preparazione → Estrazione → Raggruppamento).",
    "lernanker.liste.leer_link":
        "Apri la pagina della sessione di apprendimento",
    "lernanker.liste.kopf":
        "{n} gruppi da {ges} volti adatti come ancora — {ok} puliti, "
        "{rest} da rivedere (attenuati, con il motivo sul badge). Apri "
        "un gruppo per rivederlo e dargli un nome — i gruppi nominati "
        "vengono acquisiti nel riconoscimento lì stesso (pulsante "
        "Acquisisci).",
    "lernanker.liste.kopf_link": "Torna alla sessione di apprendimento",
    "lernanker.liste.mehr": "+{n} altri volti",
    "lernanker.liste.dublette":
        "stesso gruppo di {anker} — estratto di nuovo da una sessione "
        "più recente; dagli un nome lì",
    "lernanker.liste.knopf_review": "Rivedi la denominazione",
    "lernanker.liste.knopf_view": "Vedi il gruppo",
    "lernanker.liste.knopf_benennen": "Dai un nome a questi {n} volti",
    "lernanker.liste.frage_verwerfen":
        "Eliminare questo gruppo? Le sue immagini vengono rimosse. Non si può annullare.",
    "lernanker.liste.frage_verwerfen_benannt":
        "Eliminare questo gruppo? Le sue immagini vengono rimosse e la denominazione in sospeso viene annullata. Non si può annullare.",
    "lernanker.liste.knopf_verwerfen": "Elimina",
    # ---------------------------------------------- routes/syncauswahl ---
    # NICHT eingezogen (bewusst, Stufe-0-Grenzen): FR_AUS_HINWEIS kommt aus
    # sync_refs (zentrale Quelle, eigene Tranche); die Satzreste mit
    # <a>-Link mitten im Satz (Read-only-Karte, "… more (full list in the
    # diagnosis)") bleiben literal; die Zaehler-Hauptzeile beginnt nach
    # der <b>-Zahl (Split an der Markup-Grenze — neue Gattung §8).
    "syncauswahl.titel": "Rivedi &amp; sincronizza — riferimenti verso Frigate",
    "syncauswahl.kopf.satz":
        "Frigate rifiuta i riferimenti senza un volto rilevabile. Questa pagina lo controlla prima, mostra i candidati "
        "e invia solo quelli selezionati. La sincronizzazione automatica usa la stessa lista di esclusione.",
    "syncauswahl.fehler.titel": "Candidati non disponibili",
    "syncauswahl.fehler.satz":
        "La lista dei candidati richiede un Frigate raggiungibile — il "
        "suo archivio di volti è una metà del confronto.",
    "syncauswahl.link_diagnose_auf": "apri la diagnosi",
    "syncauswahl.link_diagnose": "diagnosi",
    "syncauswahl.link_system": "Torna a Sistema",
    "syncauswahl.kachel.frigate_abgelehnt": "Frigate ha rifiutato: {fehler}",
    "syncauswahl.kachel.pruefe": "controllo in corso …",
    "syncauswahl.kachel.vorpruefung_ok": "controllo preliminare ok",
    "syncauswahl.kachel.wohl_abgelehnt":
        "probabilmente verrebbe rifiutata: {grund}",
    "syncauswahl.kachel.kein_gesicht": "nessun volto rilevabile",
    "syncauswahl.kachel.kein_grund": "nessun motivo indicato",
    "syncauswahl.kachel.senden": "invia",
    "syncauswahl.kachel.knopf_skip": "Salta",
    "syncauswahl.kachel.attr_skip":
        "Non inviare mai questa immagine — memorizzata, anche la "
        "sincronizzazione automatica la salta",
    "syncauswahl.kachel.knopf_restore": "Ripristina",
    "syncauswahl.kachel.attr_restore":
        "Rimetti questa immagine nella lista dei candidati",
    "syncauswahl.geloescht.satz_import":
        "proveniva da Frigate e lì ora non c’è più",
    "syncauswahl.geloescht.satz_export":
        "era stata inviata esattamente con questo nome e lì ora non "
        "c’è più",
    "syncauswahl.geloescht.badge": "eliminata in Frigate",
    "syncauswahl.knopf_anbieten": "Proponi di nuovo",
    "syncauswahl.geloescht.attr_anbieten":
        "Rimettila nella lista dei candidati — la prossima "
        "sincronizzazione (manuale o automatica) la invia di nuovo",
    "syncauswahl.geloescht.knopf_respekt": "rispetta l’eliminazione",
    "syncauswahl.geloescht.attr_respekt":
        "Ricorda che questa immagine deve restare fuori da Frigate",
    "syncauswahl.api.badge": "{person} — inviata in precedenza",
    "syncauswahl.api.attr_anbieten":
        "Rimettila nella lista dei candidati (invia una seconda copia "
        "se Frigate ha ancora la prima)",
    "syncauswahl.fr.titel_unbekannt":
        "Riconoscimento facciale di Frigate: sconosciuto",
    "syncauswahl.fr.satz_unbekannt":
        "suslik non è riuscito a leggerlo da Frigate in questo momento "
        "— {detail}. L’invio potrebbe comunque funzionare; in ogni caso "
        "l’ultima parola spetta a Frigate.",
    "syncauswahl.fr.titel_an": "Riconoscimento facciale di Frigate: attivo",
    "syncauswahl.fr.satz_an":
        "(letto da Frigate al caricamento di questa pagina) — accetta "
        "il caricamento dei riferimenti.",
    "syncauswahl.fr.titel_aus": "Riconoscimento facciale di Frigate: DISATTIVATO (caricamenti rifiutati)",
    "syncauswahl.bilanz.titel": "Bilancio",
    "syncauswahl.bilanz.hauptzeile":
        "immagini di riferimento · {beide} già in Frigate · {bereit} "
        "pronte al trasferimento",
    "syncauswahl.bilanz.abgelehnt": "{n} rifiutate da Frigate",
    "syncauswahl.bilanz.geloescht": "{n} eliminate in Frigate",
    "syncauswahl.bilanz.exportiert":
        "{n} inviate in precedenza (Frigate le ha rinominate)",
    "syncauswahl.bilanz.abgewaehlt": "{n} deselezionate",
    "syncauswahl.bilanz.vorrat": "{n} riferimento/i solo locali (basati su embedding, non trasferibili)",
    "syncauswahl.bilanz.nur_frigate": "{n} immagine/i di riferimento solo in Frigate",
    "syncauswahl.bilanz.je_person": "In Frigate, per persona:",
    # echter Plural schon im Original — t_n loest .eins/.viele auf.
    "syncauswahl.bilanz.kandidaten.eins": "{n} candidato",
    "syncauswahl.bilanz.kandidaten.viele": "{n} candidati",
    "syncauswahl.bilanz.vorpruefung": "{n} superano il controllo preliminare",
    "syncauswahl.bilanz.gewaehlt_wort": "selezionati",
    "syncauswahl.bilanz.wohl_abgelehnt":
        "{n} verrebbero probabilmente rifiutati da Frigate "
        "(deselezionati, ma puoi comunque inviarli).",
    "syncauswahl.bilanz.frueher_abgelehnt":
        "{n} erano già stati rifiutati da Frigate (deselezionati; "
        "selezionandone uno si riprova).",
    "syncauswahl.pruef.fehler":
        "il controllo preliminare non è partito: {fehler} — le immagini "
        "senza esito restano selezionate.",
    "syncauswahl.pruef.laeuft.eins":
        "controllo di {n} immagine … {fertig}/{gesamt} (questa pagina "
        "si ricarica al termine)",
    "syncauswahl.pruef.laeuft.viele":
        "controllo di {n} immagini … {fertig}/{gesamt} (questa pagina "
        "si ricarica al termine)",
    "syncauswahl.sperre.titel": "La modalità sola lettura è attiva",
    "syncauswahl.sperre.satz":
        "suslik al momento non scrive su Frigate.",
    "syncauswahl.knopf_alle": "Seleziona tutto",
    "syncauswahl.knopf_keine": "Deseleziona tutto",
    "syncauswahl.knopf_transfer": "Invia {n} a Frigate",
    "syncauswahl.leer.titel": "Niente da inviare",
    "syncauswahl.leer.satz":
        "Ogni riferimento è già arrivato a Frigate oppure è deselezionato.",
    "syncauswahl.leer.zusatz":
        "Le sezioni qui sotto elencano ciò che non si può semplicemente "
        "trasferire.",
    "syncauswahl.gruppe.wohl_abgelehnt": "{n} probabilmente rifiutati",
    "syncauswahl.gruppe.prueft": "{n} ancora in controllo",
    "syncauswahl.geloescht.zusatz": "— decidi tu",
    "syncauswahl.geloescht.satz":
        "Queste sono ancora nel tuo archivio, ma Frigate non le ha più "
        "con il nome con cui erano state salvate. suslik non le rinvia "
        "mai senza una tua decisione: eliminare un volto in Frigate può "
        "essere una scelta voluta. Proponila di nuovo per farne di "
        "nuovo un candidato normale — da quel momento la prossima "
        "sincronizzazione, anche quella automatica, la carica. Rispetta "
        "l’eliminazione per tenerla fuori definitivamente.",
    "syncauswahl.aufklapp": "— mostra",
    "syncauswahl.api.titel":
        "{n} esportate in precedenza — Frigate le conserva con nomi "
        "suoi",
    "syncauswahl.api.satz":
        "Queste sono state caricate tramite l’API di Frigate, e Frigate "
        "rinomina ogni riferimento che accetta. suslik quindi non può "
        "capire dal nome se ci sono ancora — nessun conteggio su questa "
        "pagina può dimostrarlo. Non viene rinviato nulla in automatico; "
        "se sai che una manca, proponila di nuovo (questo invia una "
        "seconda copia se la prima c’è ancora).",
    "syncauswahl.api.vergleich":
        "{person}: {n} inviate per questa via · Frigate al momento ha "
        "{bestand} immagini",
    "syncauswahl.import.zeile.eins": "{n} immagine:",
    "syncauswahl.import.zeile.viele": "{n} immagini:",
    "syncauswahl.import.mehr": "… e altre {n}",
    "syncauswahl.import.satz":
        "Frigate ha queste immagini di riferimento, suslik no. "
        "L’importazione le copia nel tuo archivio; in Frigate non "
        "cambia nulla.",
    "syncauswahl.import.warnung":
        "Attenzione: l'importazione può duplicare i volti che già possiedi, perché Frigate rinomina i caricamenti e "
        "suslik non può distinguerli. Controlla prima dell'importazione.",
    "syncauswahl.import.knopf": "Importa in suslik le immagini presenti solo in Frigate",
    "syncauswahl.raus.satz":
        "Memorizzate di proposito: restano nel tuo archivio ma non "
        "vengono mai inviate a Frigate, nemmeno dalla sincronizzazione "
        "automatica. Ripristina ne rimette una nella lista dei "
        "candidati.",
    "syncauswahl.alter.unbekannt": "età sconosciuta",
    "syncauswahl.alter.sekunden": "{s} s fa",
    "syncauswahl.alter.minuten": "{m} min fa",
    "syncauswahl.alter.stunden": "{h} h {m} min fa",
    "syncauswahl.ergebnis.titel": "Ultimo trasferimento",
    "syncauswahl.ergebnis.stopp": "interrotto:",
    "syncauswahl.ergebnis.wand":
        "stesso errore tre volte di fila: {fehler}",
    "syncauswahl.ergebnis.hochgeladen": "caricata — {bild}",
    "syncauswahl.ergebnis.zaehler": "{hoch} caricate · {weg} non accettate",
    "syncauswahl.ergebnis.auswahl": "su {n} selezionate",
    "syncauswahl.ergebnis.uebersprungen": "{n} deselezionate (saltate)",
    "syncauswahl.ergebnis.dauer": "durata {n} s",
    # ---------------------------------------------------- routes/live ---
    # NICHT eingezogen (bewusst, Stufe-0-Grenzen): drei Saetze mit
    # <b>Measure load</b> bzw. <a>-Link mitten im Satz (Messung-fehlt-
    # Zeile, CPU-Sperrkarten-Rest, Aufloesungs-Absatz, Credentials-Zeile)
    # bleiben literal; die Kanal-Haekchen pushover/telegram/mqtt sind
    # Anzeige==Kennung und bleiben literal; LIVE_ZUSTAENDE-Labels kommen
    # aus core/registry (zentrale Quelle, eigene Tranche); die unbenutzte
    # Modul-Konstante _PHASEN bleibt unberuehrt. {tage}/{mb}/{kerne}
    # kommen vorformatiert aus der Route (§8.8). Seit LS2 (Bauplan
    # live_seite) gibt es keine Kachel-Uebersicht, keine Gruppen und keinen
    # Erklaer-Kasten mehr; deren Schluessel sind entfallen.
    "live.hinweis_cpu":
        "Modalità CPU: qui le sentinelle costano caro — il controllo "
        "rapido richiede in genere 1–2 s (una build GPU reagisce in "
        "meno di un secondo) e più sentinelle si rallentano a vicenda. "
        "Quante attivarne decidi tu; consigliamo di iniziare con una.",
    "live.zeile.alter": "({tage} giorno/i fa)",
    "live.test.zeile":
        "test sorgente {wann}: {aufloesung} → {skala}, {bilder_s} frame/s",
    "live.test.durchsatz":
        "(portata, non frequenza di consegna — riesegui il test sorgente)",
    "live.test.provider": "provider {provider}",
    "live.test.sw": "(decodifica software)",
    "live.test.entwertet":
        "— INVALIDATO: la sorgente è cambiata dopo questo test",
    "live.test.veraltet_bitte":
        "Questo controllo ha {tage} giorni — rilancia il test della sorgente "
        "così i numeri descrivono quello che la telecamera dà oggi.",
    "live.test.fehlgeschlagen":
        "ultimo test sorgente FALLITO ({wann}): {fehler}",
    "live.messung.zeile": "carico misurato il {wann}: {text}",
    "live.messung.veraltet":
        "— OBSOLETA: la sorgente è cambiata dopo questa misurazione, "
        "misura di nuovo",
    "live.messung.fehlgeschlagen":
        "ultima misurazione del carico FALLITA ({wann}): {fehler}",
    "live.zaehler.auftritte": "{n} visite",
    "live.zaehler.funde": "{n} volti",
    "live.zaehler.trigger": "{n} trigger",
    "live.zaehler.alerts": "{n} segnalati",
    "live.zaehler.letzter": "ultimo {zeit}",
    "live.zaehler.kopf": "Dall’avvio:",
    "live.engine.titel_aus": "Motore live: fermo",
    "live.engine.satz_aus": "Nessun heartbeat dal processo del motore. I posti mostrano le impostazioni salvate; attivazione, prova contro una sentinella in funzione e misurazioni del carico richiedono il motore — il servizio lo avvia automaticamente appena almeno una sentinella è attivata.",
    "live.engine.cpu_mit_limit":
        "CPU di suslik adesso: {kerne} di {limit} core consentiti "
        "(intero container: sentinelle, analisi, servizio)",
    "live.engine.cpu_ohne_limit":
        "CPU di suslik adesso: {kerne} core (intero container: "
        "sentinelle, analisi, servizio)",
    "live.engine.rss": "RSS del motore {rss} MB",
    "live.engine.grundkosten": "costo base {mb} MB",
    "live.engine.je_stream": "{mb} MB per stream ({quelle})",
    "live.engine.je_stream_fehlt":
        "RAM per stream non ancora misurata su questa macchina",
    "live.engine.ram_frei": "{mb} MB di RAM liberi ({quelle})",
    "live.engine.ram_unlesbar": "RAM: nessun limite del container leggibile",
    "live.engine.detektor": "rilevatore {ms} ms/frame ({quelle})",
    "live.engine.drossel":
        "livello di rallentamento {stufe}, utilizzo {auslastung}",
    "live.engine.rest":
        "con un altro stream: resterebbero ~{mb} MB di RAM",
    "live.engine.rest_warnung":
        "— SOTTO la soglia di sicurezza, nessun altro posto",
    "live.engine.kapazitaet":
        "capacità: fino a {n} sentinella/e (tetto rigido {hart}) — "
        "limitata da: {grund}",
    "live.engine.hart": "tetto rigido {hart} sentinelle",
    "live.engine.titel_standalone":
        "Motore live: in funzione (rilevato motore autonomo)",
    "live.engine.titel_an": "Motore live: in funzione",
    "live.kachel.attr_fremd":
        "impostata qui, ma questa telecamera al momento non è in Frigate",
    "live.kachel.pill_fremd": "non in Frigate",
    "live.knopf_test": "Esegui test sorgente",
    "live.knopf_enable": "Attiva",
    "live.knopf_disable": "Disattiva",
    "live.banner.kameraliste":
        "Impossibile leggere l’elenco telecamere di Frigate: {fehler}",
    "live.sperre.cpu_titel": "Modalità CPU",
    "live.sperre.titel": "Non disponibile su questa build",
    "live.sperre.satz":
        "Le sentinelle live richiedono una build GPU — vanno bene la "
        "grafica integrata Intel (immagini gpu / gpu-legacy), una "
        "scheda NVIDIA (immagine cuda) o una scheda AMD (immagine "
        "rocm).",
    "live.sperre.cpu_only":
        "Non sono disponibili sull’immagine solo CPU.",
    "live.titel": "Sentinelle live",
    "live.intro": "Una sentinella guarda una telecamera dal vivo e segnala un volto mentre la persona è ancora nell’immagine.",
    "live.intro_link": "Come funzionano le sentinelle",
    "live.marke.aktiv": "{n} attive",
    "live.platz.name": "Live {n}",
    "live.platz.frei": "libero",
    "live.frei.titel": "Live {n} è libero",
    "live.frei.satz": "Assegna una telecamera a questo posto. Poi imposti qui cosa segnala e la accendi.",
    "live.frei.keine": "Ogni telecamera ha già un posto.",
    "live.knopf_zuweisen": "Assegna telecamera",
    "live.knopf_leeren": "Svuota posto",
    "live.kopf.kamera": "Telecamera",
    "live.ungespeichert": "modifiche non salvate",
    "live.warnung.satz": "Live {n} ha modifiche non salvate.",
    "live.warnung.speichern": "Salva e cambia",
    "live.warnung.verwerfen": "Scarta",
    "live.warnung.bleiben": "Continua a modificare",
    "live.kein_platz": "{kamera} non ha un posto e tutti i posti sono occupati. Svuota prima un posto.",
    "live.abschnitt.engine": "Motore e carico",
    "live.leer.titel": "Nessuna telecamera trovata.",
    "live.leer.hinweis": "Imposta prima la connessione a Frigate.",
    "live.knopf_speichern": "Salva",
    "live.abschnitt.quelle": "Connessione",
    "live.quelle.proxy":
        "restream go2rtc tramite Frigate (predefinito, consigliato)",
    "live.quelle.direct": "URL producer della telecamera scoperto via go2rtc",
    "live.quelle.url": "un URL di stream che inserisci tu",
    "live.detail.url_label": "URL dello stream",
    "live.detail.url_hinweis": "Solo per url; le credenziali salvate restano mascherate.",
    "live.detail.quelle_hinweis": "Cambiare sorgente richiede un nuovo test sorgente.",
    "live.abschnitt.aufloesung": "Risoluzione di elaborazione",
    "live.hoehe.default": "predefinita (1080p)",
    "live.hoehe.h360":
        "360p — ripiego per GPU deboli, il nome scatta più tardi di "
        "tutte (misurato)",
    "live.hoehe.h720": "720p — decodifica più leggera, il nome scatta più tardi",
    "live.hoehe.h1080":
        "1080p — punto ideale (misurato: nome ~2,4 s prima rispetto a 720p)",
    "live.hoehe.alt_hinweis":
        "Salvato: {alt}p. Quel livello non c\u2019è più (misurato: nessun "
        "guadagno rispetto a {jetzt}p) — questa sentinella lavora a {jetzt}p. "
        "Il valore salvato e il test della sorgente restano validi; scegli "
        "uno dei livelli qui sopra per cambiare.",
    "live.detail.ende_label": "La visita finisce dopo",
    "live.detail.ende_hinweis": "Secondi senza volto.",
    "live.detail.scharf_label": "Pausa push",
    "live.pause.kopf": "Dal primo volto di una visita segnalata c’è silenzio per questo tempo:",
    "live.pause.besuche": "Le visite che iniziano in questo tempo non ricevono video né «Persona sconosciuta».",
    "live.pause.name": "Lo stesso nome torna al più presto dopo lo stesso numero di secondi.",
    "live.detail.scharf_hinweis": "Home Assistant (MQTT) non va mai in pausa.",
    "live.abschnitt.test": "Test sorgente",
    "live.detail.gesperrt_hinweis":
        "prova e misurazione non sono disponibili finché le sentinelle "
        "live sono bloccate su questa macchina — la nota in cima a "
        "questa pagina spiega il perché.",
    "live.knopf_messung_lang": "Misura il carico (15–30 s)",
    "live.detail.messung_hinweis":
        "durante la misurazione del carico le altre sentinelle vengono "
        "messe in pausa",
    # --- Live-Umbau 31.08. (s. en.py)
    "live.detail.kein_bild": "Nessuna immagine dal vivo — questa sentinella non è in funzione.",
    "live.detail.kein_bild_test":
        "L\u2019ultimo test della sorgente ha visto {aufloesung}, elaborato come {skala}.",
    "live.detail.kein_bild_ohne_test": "Nessun test della sorgente è ancora riuscito, quindi di questo flusso non si sa niente.",
    "live.abschnitt.frigate": "Frigate (facoltativo)",
    "live.abschnitt.erweitert": "Avanzate",
    "live.abschnitt.abtastung": "Risparmio",
    "live.abtastung.schalter": "Guardare solo col movimento",
    "live.abtastung.erklaerung": "Le scene tranquille vengono controllate meno spesso, una persona seguita sempre a pieno ritmo.",
    "live.abtastung.ruhe_label": "Guardare comunque ogni",
    "live.abtastung.ruhe_hinweis": "Vuoto significa il tempo di «La visita finisce dopo».",
    "live.abtastung.schwelle_label": "Sensibilità al movimento",
    "live.abtastung.flaeche_label": "Area minima in movimento",
    "live.abtastung.eich_hinweis": "Vuoto significa il valore di Frigate; numeri più piccoli guardano più spesso.",
    "live.abschnitt.guete": "Valori di calibrazione",
    "live.abschnitt.last": "Misura del carico",
    "live.erkennung.det_zeile":
        "Da un punteggio di rilevamento di {wert} in su una trovata conta "
        "come volto{marke}.",
    "live.erkennung.det_vorgabe": " (valore predefinito)",
    "live.erkennung.fenster_vor": "Finestra di giudizio:",
    "live.erkennung.fenster_nach": "s — prima raccogliere i voti, poi annunciare il nome migliore",
    "live.erkennung.fenster_hinweis": "Dal primo candidato la sentinella attende questo tempo e poi annuncia il candidato con piu voti, invece del primo sopra l'asticella. 0 = annuncio immediato (comportamento fino a 0.1.0.395).",
    "live.erkennung.regel_vor": "Riconosciuto dopo",
    "live.erkennung.regel_mitte": "conferme entro",
    "live.erkennung.regel_nach": "secondi",
    "live.erkennung.regel_hinweis":
        "0 secondi significa che conta l\u2019intera comparsa, come finora. "
        "Una finestra temporale aiuta sulle telecamere dove qualcuno resta "
        "fermo per minuti e due colpi fortunati molto distanti non dovrebbero "
        "valere come un riconoscimento.",
    "live.erkennung.vorrat_zeile":
        "Campioni di calibrazione: {n} di {deckel} \u2014 un\u2019immagine "
        "per comparsa, le più vecchie escono.",
    "live.erkennung.vorrat_aus": "La raccolta è spenta (pagina di sistema, \"live_kalib_max\").",
    "live.erkennung.latte_e": "impressione dell\u2019immagine da {wert}",
    "live.erkennung.latte_t": "riconoscibilità da {wert}",
    "live.erkennung.latte_aus": "non impostato",
    "live.erkennung.latte_hinweis": "Un volto sotto uno di questi due valori non dà voto per un nome e non resta come campione di calibrazione. Si regolano nella pagina di calibrazione, dove le immagini si vedono.",
    "live.knopf_kalibrieren": "Calibra",
    "live.knopf_vorrat_leeren": "Cancella campioni",
    "live.workeraus.schalter": "Sostituisce l'analisi degli eventi",
    "live.eigenepruefen.schalter": "Ricontrollare i propri eventi Frigate",
    "live.eigenepruefen.erklaerung": "Analizzare anche gli eventi che questa sentinella crea in Frigate.",
    "live.workeraus.erklaerung": "Mentre la sentinella è attiva, l'analisi degli eventi salta gli eventi di questa telecamera, tranne quando Frigate stesso nomina una persona.",
    "live.frigate.schalter": "Crea evento in Frigate",
    "live.frigate.erklaerung": "Con un nome riconosciuto, un evento proprio con quel nome.",
    "live.frigate.abstand_label": "Intervallo per persona",
    "live.frigate.abstand_hinweis": "Vuoto significa la pausa push.",
    # --- WS2 (Bauplan analysen/bauplan_waechterseite.md): die Einstellseite eines Waechters nach der
    # Vorlage vom 07.11.2026 — Zustaende, Kopf, Abschnitte und Kopfzeilen der eingeklappten Teile.
    "live.zustand.unconfigured": "non configurata",
    "live.zustand.untested": "test necessario",
    "live.zustand.checking": "controllo sorgente",
    "live.zustand.tested": "pronta da attivare",
    "live.zustand.active": "attiva",
    "live.zustand.disturbed": "disturbata",
    "live.zustand.unsupported": "non disponibile qui",
    "live.kopf.zustand_fps": "{zustand}, {fps} frame/s",
    "live.kopf.test": "Test sorgente {wann}",
    "live.kopf.kein_test": "Ancora nessun test sorgente riuscito",
    "live.kopf.erneut": "ricontrolla",
    "live.kopf.jetzt": "prova ora",
    "live.kopf.test_fehler": "ultimo test fallito",
    "live.alter.heute": "oggi",
    "live.alter.tage.eins": "{n} giorno fa",
    "live.alter.tage.viele": "{n} giorni fa",
    "live.einheit.s": "s",
    "live.abschnitt.mqtt": "Home Assistant (MQTT)",
    "live.mqtt.zweck": "Per le automazioni di casa. Esce prima di tutti gli altri canali, sempre in inglese, senza pausa push.",
    "live.mqtt.topic": "Topic",
    "live.mqtt.nutzen": "Invia a Home Assistant",
    "live.mqtt.broker": "Broker e accesso sono nella pagina",
    "live.mqtt.meldungen": "I {n} messaggi",
    "live.abschnitt.push": "Messaggi push",
    "live.push.zweck": "Cosa ricevono Pushover e Telegram da questa telecamera.",
    "live.push.zugang": "Credenziali",
    "live.push.bekannte": "Persona riconosciuta",
    "live.push.bekannte_hinweis": "Subito con il nome, appena un volto è riconosciuto.",
    "live.push.unbekannte": "Persona sconosciuta",
    "live.push.unbekannte_hinweis": "Alla fine della visita, se nessuno è stato riconosciuto.",
    "live.push.bild": "Allega immagine",
    "live.push.bild_hinweis": "L’immagine della telecamera con il volto incorniciato.",
    "live.push.video": "Allega video",
    "live.push.video_hinweis": "Un video per ogni visita segnalata, dal primo volto.",
    "live.push.nur_telegram": "solo Telegram",
    "live.push.videolaenge": "Durata del video",
    "live.push.neben": "Segnala gli sconosciuti anche accanto ai riconosciuti",
    "live.push.neben_hinweis": "«Persona sconosciuta» arriva allora anche quando nella stessa visita qualcuno è stato riconosciuto, senza immagine.",
    "live.abschnitt.besuch": "Visita",
    "live.besuch.zweck": "Una visita inizia con il primo volto e finisce quando per questo tempo non se ne vede nessuno. Dopo, la stessa persona può essere riconosciuta di nuovo.",
    "live.besuch.global": "Uguale per tutte le telecamere: {fps} frame al secondo, {stimmen} voti minimi.",
    "live.wert.an": "attivo",
    "live.wert.aus": "spento",
    "live.erweitert.kopf": "Sorgente {quelle} · risparmio {spar} · sostituisce l'analisi degli eventi {ersetzt}",
    "live.abschnitt.zusatz": "Analisi aggiuntiva",
    "live.abschnitt.diagnose": "Diagnostica",
    "live.diagnose.kopf": "Misura del carico {messung} · campioni di calibrazione {vorrat}",
    "live.diagnose.messung_fehlt": "mancante",
    "live.diagnose.messung_fehler": "fallita",
    "live.diagnose.messung_entwertet": "annullata dal cambio di sorgente",
    "live.diagnose.vorrat": "{n} di {deckel}",
    "live.abschnitt.vorrat": "Campioni di calibrazione",
    "livekalib.titel": "Calibrazione della telecamera — {name}",
    "livekalib.erklaerung":
        "Questi sono volti veri raccolti da questa telecamera \u2014 "
        "un\u2019immagine per comparsa. Sposta i cursori finché la selezione "
        "ti convince, poi applica. I valori valgono solo per QUESTA "
        "telecamera, perché le scale di qualità cambiano da telecamera a "
        "telecamera.",
    "livekalib.regler_det": "Punteggio di rilevamento",
    "livekalib.regler_det_prosa":
        "Da qui in su una trovata conta come volto. Questo cursore guida "
        "davvero il riconoscimento: tutto ciò che sta sotto non arriva mai "
        "alla verifica del nome. Più basso tiene più materiale (misurato: "
        "un\u2019asticella alta buttava via metà del materiale utile), più "
        "alto tiene fuori siepi e riflessi.",
    "livekalib.regler_e": "Impressione dell\u2019immagine",
    "livekalib.regler_e_prosa":
        "Quanto l\u2019immagine appare pulita e luminosa all\u2019occhio. "
        "Questo NON decide chi viene riconosciuto \u2014 decide quale "
        "immagine finisce nell\u2019avviso e quali volti restano qui come "
        "campioni.",
    "livekalib.regler_t": "Riconoscibilità",
    "livekalib.regler_t_prosa":
        "Quanto bene si distingue la persona, volti mezzi coperti compresi. "
        "Come il cursore sopra: sceglie l\u2019immagine e riempie questa "
        "pagina, non esclude mai nessuno dal riconoscimento.",
    "livekalib.regler_p": "Postura della testa",
    "livekalib.regler_p_prosa":
        "Quanto chiaramente si distingue una testa nel punto della trovata. "
        "È lo stesso valore con cui il controllo della postura tiene "
        "bidoni, siepi e frontali di automobili fuori dagli avvisi. I campioni "
        "raccolti prima di questa misura non portano un valore e passano "
        "sempre. Quello che imposti qui viene salvato per questa telecamera e "
        "agisce su questa pagina; nel servizio non esclude ancora nulla.",
    "livekalib.ohne_guete":
        "I due modelli di qualità mancano in questa build, quindi i campioni "
        "non portano cifre di qualità e i due cursori in basso qui non hanno "
        "effetto. Il punteggio di rilevamento funziona.",
    "livekalib.ohne_pose":
        "Nessuno di questi campioni porta ancora un valore di postura della "
        "testa (materiale vecchio, o immagini arrivate per un’altra via), "
        "quindi qui questo cursore non cambia nulla. I campioni nuovi "
        "dall’analisi degli eventi portano il valore con sé.",
    "livekalib.katalog.regler_n":
        "Catalogo: norma delle caratteristiche",
    "livekalib.katalog.regler_n_prosa":
        "Quanto deve essere forte un volto come materiale di riconoscimento "
        "perch\u00e9 un ciclo di apprendimento lo tenga: la misura senza "
        "riferimento con cui la riserva di apprendimento lavora gi\u00e0 (un "
        "buon volto frontale sta intorno a 24). Esce di fabbrica ACCESO, a 20, "
        "regolato su materiale di raccolta reale (756 immagini, mediana "
        "20,7). Il cursore non scende sotto 18: qui l\u2019asse non si pu\u00f2 "
        "spegnere, solo regolare tra 18 e 35. \u00c8 una "
        "domanda diversa dalla linea della riserva nelle impostazioni, che "
        "decide quali immagini ti vengono PROPOSTE.",
    "livekalib.ohne_norm":
        "Nessuno di questi campioni porta un valore di norma delle "
        "caratteristiche (la riserva di calibrazione non la misura, un ciclo "
        "di apprendimento s\u00ec), quindi qui questo cursore non cambia nulla "
        "nella galleria. Imposta comunque il valore usato dal ciclo di "
        "apprendimento.",
    "livekalib.regler_k":
        "Volto pi\u00f9 piccolo (px)",
    "livekalib.regler_k_prosa":
        "Quanto pu\u00f2 essere piccolo un volto e valere "
        "comunque come voto: si misura sul lato corto del suo riquadro, in "
        "pixel. \u00c8 un fondo contro l\u2019assurdo, non una barra di qualit\u00e0: sui "
        "dati di campo i voti giusti stanno tra 30 e 49 px sulle telecamere "
        "panoramiche e i casi assurdi tra 11 e 19 px, mentre 70 px "
        "porterebbe via anche quelli giusti. Il valore di fabbrica 25 \u00e8 "
        "esattamente il numero con cui questo sistema misura ogni voto dalla "
        "0.1.0.400; il cursore lo rende solo regolabile per telecamera. 0 = "
        "spento.",
    "livekalib.katalog.regler_k":
        "Catalogo: volto pi\u00f9 piccolo (px)",
    "livekalib.katalog.regler_k_prosa":
        "La stessa misura, per l\u2019apprendimento: "
        "quanto pu\u00f2 essere piccolo un volto e un ciclo di apprendimento lo "
        "tenga lo stesso. Alzalo su una telecamera i cui volti sono "
        "semplicemente troppo lontani, e tieni presente che \u00e8 una domanda "
        "diversa da quella della scheda accanto: essere avvisati che c\u2019\u00e8 "
        "qualcuno richiede meno risoluzione che imparare com\u2019\u00e8 fatto. 0 = "
        "spento.",
    "livekalib.ohne_kante":
        "Nessuno di questi campioni porta la propria dimensione "
        "del volto (la riserva di calibrazione non la salva, un ciclo di "
        "apprendimento s\u00ec), quindi qui questo cursore non cambia nulla nella "
        "galleria. Imposta comunque il valore usato.",
    "livekalib.standard": "Valori predefiniti",
    "livekalib.fueller.laeuft": "ricerca materiale in corso",
    "livekalib.fueller.bilanz": "ultima ricerca materiale",
    "livekalib.fueller.bilder": "immagine/i",
    "livekalib.tab_erkennen": "Riconoscere",
    "livekalib.tab_lernen": "Catalogo dei volti",
    "livekalib.tab_pruefen": "Controllo del catalogo",
    "livekalib.uebernehmen": "Applica",
    "livekalib.leer": "Ancora nessun campione. Arrivano da soli — da un guardiano attivo e da ogni analisi degli eventi di questa telecamera, un volto per volta. Se non vuoi aspettare, usa sotto \"Cerca materiale fresco\".",
    "livekalib.zurueck": "torna al guardiano",
    "livekalib.js.genutzt": "{n} campioni su {gesamt} passano",
    "livekalib.js.gespeichert": "salvato",
    "livekalib.js.fehler": "errore",
    # --- Kalibrier-Zentralumbau 31.08.: Abschnitte, Katalog-Latte, Material
    "livekalib.zur_uebersicht": "torna a tutte le telecamere",
    "livekalib.abschnitt.anzeige": "Avvisi, visualizzazione e campioni",
    "livekalib.abschnitt.anzeige_prosa": "Questi tre decidono quale immagine di questa telecamera finisce in un avviso e quali volti restano qui come campioni. Non decidono chi viene riconosciuto.",
    "livekalib.abschnitt.katalog": "Soglia del catalogo",
    "livekalib.abschnitt.pruefen": "Asticella del controllo catalogo",
    "livekalib.abschnitt.material": "Materiale",
    "livekalib.katalog.prosa": "Questi quattro valori decidono che cosa questa telecamera porta all\u2019apprendimento: una sessione di apprendimento tiene solo i volti che superano tutti e quattro, e solo quel materiale pu\u00f2 diventare riferimento sulle vie AUTOMATICHE (accettare la sessione, accettare proposte o offerte della scorta). Sono gli stessi quattro cursori della scheda Riconoscere e lo stesso calcolo \u2014 solo con numeri propri, perch\u00e9 avvisare e imparare non chiedono la stessa cosa. Ci\u00f2 che spunti e nomini tu stesso li salta del tutto.",
    "livekalib.katalog.grenze": "Che cosa non fanno: non rimuovono mai riferimenti che hai gi\u00e0 e non cambiano nulla su chi viene riconosciuto. Quando un\u2019immagine entra nel catalogo, la mancanza dei punteggi di qualit\u00e0 (materiale pi\u00f9 vecchio, un\u2019immagine senza i modelli di qualit\u00e0) la lascia passare intatta. In una sessione di apprendimento vale l\u2019altra met\u00e0 della stessa regola: un volto il cui valore non si \u00e8 potuto misurare cade \u2014 il bilancio a fine sessione conta questi casi uno per uno invece di lasciarli sparire.",
    "livekalib.katalog.quelle_kamera": "In uso: i valori propri di questa telecamera.",
    "livekalib.katalog.quelle_global": "In uso: il valore globale di riserva — questa telecamera non ha ancora valori propri.",
    "livekalib.katalog.quelle_aus": "Nessuna soglia di catalogo: ogni immagine può diventare un riferimento.",
    "livekalib.katalog.regler_e": "Catalogo: impressione dell'immagine",
    "livekalib.katalog.regler_e_prosa": "Impressione minima per un riferimento di questa telecamera. Bassa di proposito: anche un'immagine mediocre porta qualcosa da imparare, e il controllo del catalogo la riguarda più tardi.",
    "livekalib.katalog.regler_t": "Catalogo: riconoscibilità",
    "livekalib.katalog.regler_t_prosa": "Riconoscibilità minima per un riferimento di questa telecamera. È quella che tiene i volti mezzi coperti fuori dal catalogo.",
    "livekalib.katalog.regler_det": "Catalogo: punteggio di rilevamento",
    "livekalib.katalog.regler_det_prosa": "Da dove il rilevatore \u00e8 abbastanza sicuro che ci sia davvero un volto. La stessa misura della scheda Riconoscere, ma per l\u2019apprendimento \u2014 e qui pu\u00f2 benissimo stare altrove: ci\u00f2 di cui vuoi essere avvisato non \u00e8 per forza ci\u00f2 da cui vuoi imparare.",
    "livekalib.katalog.regler_p": "Catalogo: posizione della testa",
    "livekalib.katalog.regler_p_prosa": "Quanto chiaramente si distingue una testa nel punto trovato. \u00c8 il cursore contro bidoni, siepi e mascherine d\u2019auto nel materiale di apprendimento \u2014 i due punteggi di qualit\u00e0 da soli non li vedono. Di nuovo la stessa misura della scheda Riconoscere.",
    "livekalib.pruefen.prosa": "Questa asticella giudica immagini che hai GIÀ. Sotto di essa il controllo del catalogo segnala un'immagine salvata di questa telecamera; insieme a una norma dei tratti debole diventa una proposta di rimozione da cliccare. Non accetta mai un'immagine e non ne toglie mai una da sola.",
    "livekalib.pruefen.grenze": "È separata di proposito dall'asticella qui sopra: accettare un'immagine e controllarla più tardi sono due domande, e spostare un cursore non deve spostare l'altro in silenzio. Le immagini senza punteggio di qualità non vengono mai segnalate.",
    "livekalib.pruefen.quelle_kamera": "In uso: il valore proprio di questa telecamera.",
    "livekalib.pruefen.quelle_global": "In uso: il valore globale di riserva — questa telecamera non ha ancora un valore proprio.",
    "livekalib.pruefen.quelle_aus": "Nessuna asticella di controllo impostata: il controllo del catalogo non giudica la qualità delle immagini.",
    "livekalib.pruefen.regler_t": "Controllo: riconoscibilità",
    "livekalib.pruefen.regler_t_prosa": "Sotto questo punteggio di riconoscibilità un'immagine salvata di questa telecamera viene segnalata. Il valore predefinito viene da un insieme di immagini di catalogo valutate a mano, non da una stima.",
    "livekalib.material.aus": "La raccolta dei campioni è disattivata (Advanced, calibration samples). Senza campioni questa pagina non ha nulla da mostrare.",
    "livekalib.material.stand": "{n} di massimo {deckel} campioni salvati",
    "livekalib.material.wann": "ultimo {wann}",
    # .507 B5: der Zeitraum, ueber den der Ring reicht — er steht auf der
    # Kamera-Seite UND auf der Uebersichts-Kachel (derselbe Satz, eine
    # Quelle). Reicht der Ring ueber genau einen Zeitpunkt, zeigen beide
    # weiter nur "wann"/"stand".
    "livekalib.material.zeitraum": "immagini dal {von} al {bis}",
    "livekalib.material.fuellen_prosa": "La ricerca di materiale scorre gli ultimi eventi persona di questa telecamera e tiene il volto migliore di ciascuno. Si ferma a {ziel} immagini oppure dopo {events} eventi, a seconda di cosa arriva prima.",
    "livekalib.material.lauf": "In più {n} immagine/i di questa telecamera dall'ultimo ciclo di apprendimento — mostrate sotto e contrassegnate.",
    "livekalib.js.katalog": "{n} di {gesamt} potrebbero entrare nel catalogo",
    "livekalib.js.pruefen": "il controllo segnalerebbe {n} su {gesamt}",
    "livekalib.js.lauf": "ciclo",
    "livekalib.js.aus": "spento",
    # ----------------------------------------------- routes/erkennung ---
    # NICHT eingezogen (bewusst, Stufe-0-Grenzen): die ek-satz-Zeile der
    # Live-Kachel (<b>moment</b> mitten im Satz), der Expert-Status
    # "status: <b>armed</b> — runs by itself" (Muster konfiguration), die
    # Expert-Zeile der Gesichts-Kachel (zwei <a>-Links mitten im Satz),
    # der k_beweis-Trained-Zweig (drei <b>-Inseln + konditionale Anhaenge,
    # §8.10-Grenzfall), der Schluss-Absatz (zwei <a>-Links im Satz) und
    # der Fuss-Satz mit <b>back</b>. Die Unteroptions-Labels "Always"/
    # "Only if no face"/"If needed" sind Anzeige==Kennung (§8.2: das JS
    # ekUnterWert vergleicht den Button-TEXT gegen 'Always', um den
    # Config-Wert abzuleiten) und bleiben literal; die JS-Statustexte
    # ('changed — Save + restart applies it' u. a.) warten auf window.T
    # (Stufe 1). p_erkl/v_erkl sind Whitelist-DATEN mit [:180]-Slice —
    # Slice-vor-Format-Stelle (§8.14), nur markiert.
    "erkennung.titel": "Riconoscimento",
    "erkennung.kopf.satz":
        "I tre modi in cui il tuo sistema può riconoscere qualcuno "
        "— ognuno ha la sua scheda: attivalo, controlla che funzioni, "
        "impostalo. L’interruttore Live agisce subito; le modifiche al "
        "corpo si applicano con Salva + riavvia.",
    "erkennung.kipp.label": "Attivo",
    "erkennung.kipp.attr_verriegelt":
        "sempre attivo — ogni altro metodo si basa sull’esito del volto",
    "erkennung.link_how": "Come funziona &#8230;",
    "erkennung.live.titel": "Sentinelle live",
    # Zaehler mit <b>-Zahl (§8.10): Split an der Markup-Grenze, Fragmente
    # duerfen klein beginnen.
    "erkennung.live.beweis_prefix": "sorveglia",
    "erkennung.live.beweis_zaehler": "{an} di {ges}",
    "erkennung.live.beweis_suffix": "telecamere impostate",
    "erkennung.live.beweis_keine_laufend":
        "telecamere impostate, nessuna in funzione",
    "erkennung.live.beweis_keiner": "nessuna sentinella ancora impostata",
    "erkennung.live.expert_schalter":
        "disattivare ferma ogni sentinella in funzione; attivare avvia "
        "tutte le sentinelle impostate (resta valido il controllo per "
        "telecamera)",
    "erkennung.live.link_prokamera": "controllo per telecamera",
    "erkennung.live.knopf_kameras": "Scegli le telecamere …",
    "erkennung.knopf_register_face": "Registra volto …",
    "erkennung.gesicht.titel": "Riconoscimento facciale",
    "erkennung.gesicht.satz":
        "Il metodo più preciso: ogni passaggio viene controllato rispetto ai volti delle persone che hai insegnato al "
        "sistema. È la spina dorsale — il corpo dipende dal suo verdetto sul passaggio, quindi non può essere "
        "disabilitato in questa versione.",
    "erkennung.gesicht.beweis_personen": "{n} persone",
    "erkennung.gesicht.beweis_bilder": "{n} immagini di riferimento",
    "erkennung.gesicht.knopf_verwalten": "Gestisci le persone …",
    "erkennung.koerper.titel": "Riconoscimento del corpo",
    "erkennung.koerper.satz": "Riconosce chi vive in casa anche quando nessun volto è visibile, dalla corporatura e dalla postura. L'apprendimento delle persone ritaglia dai tuoi video le immagini del corpo che servono.",
    "erkennung.status.kein_vorrat":
        "non in funzione (ancora nessuna immagine valida nella pagina Immagini del corpo)",
    "erkennung.status.pose_fehlt":
        "non in funzione (manca il modello della posa, quindi non si può ritagliare nessuna immagine del corpo)",
    "erkennung.status.hier_aus": "non in funzione (disattivato qui)",
    "erkennung.koerper.knopf_register": "Registra corpo …",
    "erkennung.koerper.melden.titel": "Notifica a:",
    "erkennung.koerper.melden.nur_anzeige": "solo visualizzazione",
    "erkennung.koerper.melden.leer": "Nessuna selezione: il nome viene solo mostrato.",
    "erkennung.koerper.melden.nicht_eingerichtet": "non configurato",
    "erkennung.koerper.melden.aria": "Canali di notifica del riconoscimento della persona",
    "erkennung.koerper.melden.anwesenheit": "Pagina Presenza",
    "erkennung.koerper.schwelle": "Soglia per un nome dal corpo",
    "erkennung.koerper.schwelle_satz": "Più alto è più severo. Le persone che si somigliano troppo restano disattivate fino a una soglia più alta (pagina Immagini del corpo).",
    # Stufe KW12: Labels der Unteroptionen wie in en (die Hilfe zitiert sie englisch).
    "erkennung.unter.immer": "Always",
    "erkennung.unter.nur_ohne_gesicht": "Only if no face",
    "erkennung.abschnitt_property": "Impostazione della proprietà",
    "erkennung.areas.titel": "Aree",
    "erkennung.areas.satz":
        "Quali punti della proprietà contano: disegna le aree così gli "
        "avvisi scattano solo dove ti interessa — il vialetto conta, la "
        "strada dietro la recinzione no.",
    "erkennung.areas.beweis_zahl": "aree definite",
    "erkennung.areas.beweis_keine": "ancora nessun’area — conta tutto",
    "erkennung.areas.knopf": "Gestisci aree &#8230;",
    "erkennung.knopf_speichern": "Salva + riavvia",
    "erkennung.save.sauber": "Tutto salvato",
    "erkennung.save.offen": "Non salvato, il salvataggio riavvia il servizio",
    "erkennung.save.offen_ohne_neustart": "Non salvato",
    # --------------------------------------------------- routes/faces ---
    # NICHT eingezogen (bewusst, Stufe-0-Grenzen): der dim-Einleitungs-
    # Satz traegt einen <a>-Link mitten im Satz (t_html-Weg spaeterer
    # Stufen). Das Datumsformat %d.%m. %H:%M der Stand-Zeile bleibt in
    # der Route (B19/§8.9); {wann}/{n} kommen vorformatiert (§8.8).
    "faces.titel": "Volti",
    "faces.link_how": "Come funziona &#8230;",
    "faces.bekannt.titel": "Persone conosciute",
    "faces.bekannt.knopf_verwalten": "Gestisci le persone &#8230;",
    "faces.bekannt.knopf_register": "Registra volto &#8230;",
    "faces.bekannt.leer":
        "ancora nessuna persona appresa — registra il primo volto qui "
        "sopra",
    # Zaehler mit <b>-Zahl (§8.10): Split an der Markup-Grenze.
    "faces.bekannt.beweis_personen": "{n} persone",
    "faces.bekannt.beweis_bilder": "{n} immagini di riferimento",
    "faces.lernen.titel": "Apprendimento",
    "faces.lernen.knopf_start": "Avvia apprendimento &#8230;",
    "faces.lernen.knopf_review": "Rivedi i suggerimenti &#8230;",
    "faces.lernen.beweis_offen": "suggerimenti in attesa di revisione",
    "faces.lernen.beweis_leer":
        "niente in attesa — il sistema continua a estrarre da solo",
    "faces.lernen.satz": "Rivedi ciò che le telecamere hanno estratto.",
    "faces.unbekannt.titel": "Sconosciuti",
    "faces.unbekannt.knopf": "Rivedi gli sconosciuti &#8230;",
    "faces.unbekannt.beweis_offen": "visitatori sconosciuti ricorrenti",
    "faces.unbekannt.beweis_leer": "nessun visitatore sconosciuto ricorrente",
    "faces.unbekannt.satz": "Visitatori ancora senza nome.",
    "faces.qualitaet.titel": "Qualità delle immagini",
    "faces.qualitaet.stand": "ultimo controllo {wann} &middot; {n} segnalazioni",
    # EIN Schluessel fuer Popup-Titel UND grossen Knopf (wortgleich im
    # Original — bewusste Wiederverwendung, kein Duplikat).
    "faces.qualitaet.knopf_check": "Controlla qualità foto",
    "faces.qualitaet.popup_satz":
        "Rimisura ogni immagine di riferimento (inclusa la qualità del volto) e "
        "cerca quelle deboli, i quasi-duplicati e i volti scambiati. Richiede "
        "alcuni minuti a seconda del numero di immagini e gira in background.",
    "faces.qualitaet.label_alle": "Tutte le persone",
    "faces.qualitaet.label_eine": "Una persona:",
    "faces.qualitaet.knopf_start": "Avvia controllo",
    "faces.qualitaet.knopf_abbrechen": "Annulla",
    "faces.qualitaet.knopf_ergebnisse": "Risultati precedenti",
    "faces.qualitaet.satz": "Trova immagini deboli o scambiate.",
    # ----------------------------------------------- routes/qualitaet ---
    # NICHT eingezogen (bewusst, Stufe-0-Grenzen): der Luecken-Block
    # ("no X and no Y yet …" — Satzteil-Splicing ueber " and no ".join,
    # §8.3), die filt-Zeile (showing only <b>X</b> + <a>-Link im Satz,
    # §8.1), der Ergebnis-Satz des Funde-Zweigs (", "/" and "-Join der
    # <b>-Zaehler-Fragmente, §8.3) und der JS-Text '" selected"' in
    # qgZaehl (window.T, Stufe 1). Datumsformate %d.%m. %H:%M bleiben in
    # der Route (B19/§8.9); {fehler} kommt escaped+gesliced aus der Route
    # (Slice-vor-Format-Stelle [:180], §8.14 — nur markiert).
    "qualitaet.kopf.titel": "Qualità — archivio di riferimento",
    "qualitaet.kopf.hinweis":
        "tocca una persona qui sotto per vedere tutte le sue immagini "
        "con quelle deboli contrassegnate.",
    "qualitaet.kopf.stand": "Aggiornato al: {stand} · {n} riferimenti",
    "qualitaet.kopf.knopf_neu": "Ricontrolla ora",
    "qualitaet.lauf.fehler":
        "ultimo controllo FALLITO: {fehler} &mdash; avvialo di nuovo.",
    "qualitaet.lauf.checking": "controllo dell’immagine {i} di {n} &hellip;",
    "qualitaet.lauf.reload_person":
        "poi ricarica questa pagina per il risultato aggiornato.",
    "qualitaet.lauf.abgebrochen":
        "l’ultimo controllo non è arrivato in fondo (riavvio del "
        "servizio o interruzione) &mdash; avvialo di nuovo.",
    "qualitaet.tabelle.kopf_person": "persona",
    "qualitaet.tabelle.kopf_bilder": "immagini",
    "qualitaet.tabelle.kopf_gut": "buone",
    "qualitaet.tabelle.kopf_mittel": "discrete",
    "qualitaet.tabelle.kopf_unter": "sotto soglia",
    "qualitaet.tabelle.kopf_links": "&larr; sinistra",
    "qualitaet.tabelle.kopf_front": "frontale",
    "qualitaet.tabelle.kopf_rechts": "destra &rarr;",
    "qualitaet.tabelle.kopf_doppel": "simili",
    "qualitaet.tabelle.kopf_verwechslung": "scambi",
    "qualitaet.person.funde": "{n} immagini che meritano uno sguardo",
    "qualitaet.person.verwechselt": "forse scambiata",
    "qualitaet.person.alles_gut": "tutto a posto",
    "qualitaet.person.gemischt": "il catalogo sembra misto",
    # Ergebnis-Satz "alles gut": die <b>-Grenze trennt zwei VOLLSTAENDIGE
    # Saetze — B9-sicherer Split (der Funde-Zweig dagegen bleibt literal,
    # s. Abschnittskommentar).
    "qualitaet.ergebnis.alles_gut": "Tutto a posto.",
    "qualitaet.ergebnis.alles_gut_satz":
        "Controllate {n} immagini di {np} persone &mdash; niente "
        "richiede la tua attenzione.",
    "qualitaet.wort.kein_gesicht": "nessun volto trovato",
    # {name} kommt escaped aus der Route (Muster lernanker {kamera}).
    "qualitaet.galerie.looks_like": "somiglia a {name}",
    "qualitaet.galerie.doppel": "duplicata — è coperta da quella tenuta",
    "qualitaet.galerie.gut": "buona",
    "qualitaet.galerie.gut_behalten": "buona — tenuta tra i suoi duplicati",
    "qualitaet.galerie.vorrat": "dal materiale",
    "qualitaet.galerie.norm": "qualità {norm}",
    "qualitaet.galerie.okay": "discreta",
    "qualitaet.galerie.unter_beide": "sotto l'asticella di controllo e il minimo di norma",
    "qualitaet.galerie.unter_guete": "sotto l'asticella di controllo",
    "qualitaet.galerie.unter_norm": "sotto il minimo di norma",
    "qualitaet.galerie.guete_datei": "valore misurato sul ritaglio salvato",
    "qualitaet.galerie.rang": "#{rang} di questa persona",
    "qualitaet.galerie.marge": "margine di identità {marge}",
    "qualitaet.galerie.dubl_behalten": "tieni questa",
    "qualitaet.galerie.dubl_weg": "copia identica",
    "qualitaet.galerie.dubl_hinweis": "Questi file sono identici byte per byte. Qui “Seleziona tutto” spunta ogni copia tranne la prima di ogni gruppo — guardale e togli quello che non ti serve.",
    "qualitaet.galerie.noface_hinweis": "In queste immagini non è stato trovato alcun volto, quindi non è stato possibile misurare nulla. Vale la pena guardarle: alcune contengono un volto sfuggito al rilevatore, altre nessuno.",
    "qualitaet.galerie.gemischt": "Questo catalogo sembra misto: {neg} immagini su {n} sono più vicine a {fremd} che a questa persona. Dai un'occhiata prima di impararci sopra — non viene tolto nulla senza il tuo clic.",
    "qualitaet.galerie.satz_gut": "Tutte le {n} immagini sembrano a posto.",
    "qualitaet.galerie.satz_funde":
        "{funde} immagini su {n} meritano uno sguardo — stanno nelle "
        "due schede a destra. Spunta ciò che vuoi rimuovere — senza il "
        "tuo clic non succede nulla.",
    "qualitaet.reiter.gut": "Buone ({n})",
    "qualitaet.reiter.check": "Da controllare ({n})",
    "qualitaet.reiter.weg": "Rimozione consigliata ({n})",
    "qualitaet.reiter.dubl": "Copie identiche ({n})",
    "qualitaet.reiter.noface": "Nessun volto ({n})",
    "qualitaet.galerie.knopf_alle": "Seleziona tutto",
    "qualitaet.galerie.knopf_keine": "Deseleziona tutto",
    "qualitaet.galerie.knopf_entfernen": "Rimuovi le selezionate",
    "qualitaet.galerie.leer_gruppe": "niente in questo gruppo.",
    "qualitaet.galerie.titel": "{name} — qualità delle immagini",
    "qualitaet.galerie.link_zurueck": "&larr; torna alla panoramica",
    "qualitaet.galerie.leer_person": "nessuna immagine per questa persona.",
    "qualitaet.leer.titel": "Nessun controllo ancora calcolato.",
    "qualitaet.leer.hinweis": "Fai clic su Ricontrolla ora qui sopra.",
    # ---------------------------------------------- routes/lernwizard ---
    # NICHT eingezogen (bewusst, Stufe-0-Grenzen): die drei JS-Bloecke
    # _ZW_JS/_SICHT_JS/_WIDGET_JS (\\u-Escapes, warten auf window.T,
    # Stufe 1) samt dem JS-gekoppelten Mehr-Knopf (Show all/Hide the
    # other — das JS setzt textContent zur Laufzeit, HTML-Label und
    # JS-Literal muessen wortgleich bleiben); die sicht_zeile samt
    # pruef_wort "reference check"/"picture check" (Satzteil-Splicing
    # §8.3, zugleich qs.sh-.257-Anker) und "nothing here passes the
    # {pruef_wort} …"; der fps-Erklaertext (<b>3</b>/s-Inseln mitten im
    # Satz, §8.1); der k1-Leer-Satz (<b>back</b> im Satz); die
    # Zielpersonen-Zeile und die beiden hin-Zeilen looks like <b>X</b> /
    # named <b>X</b> (Markup um Daten mitten im Satz — Muster lernanker,
    # die _bek-Halbsaetze sind Schluessel); die Statustext-Ersetzung
    # st.replace("naming ships …") mappt GESPEICHERTE Statuswerte
    # (Anzeige==Kennung, §8.2); die Fortschritts-Zaehlernamen aus
    # _PHASEN_KEYS sind fortschritt-Dict-KEYS (Kennungen); Datumsformat
    # "%a %d.%m. %H:%M" bleibt in der Route (B19/§8.9). PHASEN_TEXT
    # wurde zu _phasen_text() (§8.12: t() nie auf Modulebene).
    "lernwizard.titel": "Sessione di apprendimento",
    "lernwizard.link_how": "Come funziona &#8230;",
    "lernwizard.dauer.lang": "{m} min {s} s",
    "lernwizard.dauer.kurz": "{s} s",
    "lernwizard.phase.vorbereitung": "Preparazione",
    "lernwizard.phase.ernte": "Estrazione (dei volti)",
    "lernwizard.phase.anker": "Raggruppamento (ancore)",
    "lernwizard.phase.benennung": "Denominazione (il tuo passo)",
    "lernwizard.phase.neben_ansichten": "Viste laterali",
    "lernwizard.phase.ganzkoerper": "Archivio a figura intera",
    "lernwizard.phase.uebernahme": "Acquisizione nel master",
    "lernwizard.phase.fertig": "Fatto",
    "lernwizard.phase.aktuell": "(attuale)",
    "lernwizard.phase.link_benennen": "apri i gruppi e dai loro un nome",
    "lernwizard.wizard.titel": "Apprendimento persone — sessione guidata",
    "lernwizard.wizard.satz":
        "Pianifica una sessione di apprendimento sulle tue "
        "registrazioni. Preparazione, estrazione, raggruppamento, "
        "denominazione e acquisizione nel riconoscimento avvengono "
        "tutti per davvero.",
    "lernwizard.wizard.lage_b":
        "B — riferimenti/sconosciuti esistenti verranno ampliati",
    "lernwizard.wizard.lage_a": "A — partenza da zero, ancora nessun volto",
    "lernwizard.badge.unbekannt": "visitatori sconosciuti",
    # echter Plural schon im Original (is/are) — t_n loest .eins/.viele.
    "lernwizard.wizard.unbekannt_wartend.eins":
        "{n} visitatore sconosciuto è in attesa in",
    "lernwizard.wizard.unbekannt_wartend.viele":
        "{n} visitatori sconosciuti sono in attesa in",
    "lernwizard.link_unbekannte": "Persone &rarr; Sconosciuti",
    "lernwizard.wizard.unbekannt_hinweis":
        "Volti estratti oggi che non corrispondono a nessuna persona "
        "conosciuta — lì puoi subito dar loro un nome, unirli o "
        "silenziarli; per questo non serve una sessione di "
        "apprendimento.",
    "lernwizard.wizard.start_titel": "Punto di partenza",
    "lernwizard.wizard.start_hinweis":
        "Interruttore di pulizia per gli sconosciuti estratti in "
        "automatico: arriva con la fase di denominazione.",
    "lernwizard.wizard.knopf_letzte": "Ultimi {n}",
    "lernwizard.wizard.knopf_alle": "Tutti i raggiungibili",
    "lernwizard.wizard.attr_eigen": "N personalizzato",
    "lernwizard.wizard.knopf_go": "vai",
    "lernwizard.wizard.scope_titel": "Ambito (eventi, non giorni)",
    "lernwizard.wizard.scope_hinweis":
        "«Tutti i raggiungibili» percorre l’intera cronologia raggiungibile (limitata "
        "dalla retention di Frigate — il bilancio qui sotto mostra fino "
        "a dove).",
    "lernwizard.wizard.auswahl_titel": "La tua selezione",
    # {wann}/{clips} kommen vorformatiert aus der Route (§8.8/§8.9).
    "lernwizard.wizard.auswahl_zeile":
        "ultimi {n} eventi persona = indietro fino a {wann} · {clips} "
        "con video disponibile",
    "lernwizard.wizard.auswahl_ohne_clip":
        "{n} più vecchi senza video verranno saltati",
    "lernwizard.wizard.auswahl_hinweis":
        "Il taglio è esatto a N — il completamento della selezione a "
        "passaggi interi arriva con la fase di raggruppamento.",
    "lernwizard.wizard.auswahl_durchsucht": "{k} di questi {n} sono già stati esaminati — con \"salta gli eventi già esaminati\" la sessione prende eventi più vecchi (la scheda mostra dove arriva).",
    "lernwizard.wizard.q_teilgemessen":
        "velocità di analisi misurata su QUESTA macchina; la stima dei "
        "download usa valori predefiniti",
    "lernwizard.wizard.q_gemessen": "misurato su QUESTA macchina",
    # Konditionale Annotations-Anhaenge (§8.11): eigene Schluessel, Werte
    # duerfen mit ", " beginnen.
    "lernwizard.wizard.q_skip":
        ", misurazione saltata su questa macchina ({grund})",
    "lernwizard.wizard.q_wartet":
        ", misurazione in attesa di uno slot di analisi libero …",
    "lernwizard.wizard.q_laeuft": ", misurazione in corso …",
    "lernwizard.wizard.q_rueckfall":
        "valori di riserva — non ancora misurati qui",
    "lernwizard.wizard.dauer_titel": "Durata stimata",
    "lernwizard.wizard.dauer_zeile":
        "analisi ~{analyse} · download dei video ~{download} · "
        "riscaldamento una tantum {kalt}",
    "lernwizard.wizard.dauer_gesamt": "totale ~{gesamt}",
    "lernwizard.wizard.schwellen_titel":
        "Soglie (regolabili in Avanzate)",
    "lernwizard.wizard.frage":
        "Apprendere da tutti i {n} eventi? Durata stimata ~{gesamt} "
        "(analisi {analyse} + download {download}). La sessione si può "
        "interrompere in qualsiasi momento.",
    "lernwizard.wizard.fps_titel": "Frame al secondo per l’analisi",
    "lernwizard.wizard.knopf_start": "Crea questa sessione",
    "lernwizard.seg.vorbereiten": "Preparazione",
    "lernwizard.seg.sammeln": "Estrazione volti",
    "lernwizard.seg.sortieren": "Raggruppamento",
    "lernwizard.status.laeuft_seit": "in corso da {dauer}",
    "lernwizard.status.rest": "mancano {rest}",
    "lernwizard.status.fertig_in": "completato in {dauer}",
    "lernwizard.balken.suchen": "Ricerca dei volti",
    "lernwizard.balken.pose": "Posa della testa",
    "lernwizard.balken.erkennen": "Riconoscimento dei volti",
    "lernwizard.balken.z_frames": "immagine {f} di {s}",
    "lernwizard.balken.z_posen.eins": "{n} posa",
    "lernwizard.balken.z_posen.viele": "{n} pose",
    "lernwizard.balken.z_erkannt.eins": "{n} riconosciuto",
    "lernwizard.balken.z_erkannt.viele": "{n} riconosciuti",
    "lernwizard.balken.wartet": "in attesa",
    "lernwizard.balken.clip": "recupero della clip …",
    "lernwizard.balken.fertig": "fatto",
    "lernwizard.status.aufnahmen": "registrazioni: {n}",
    "lernwizard.status.bilder": "{n} immagini estratte finora",
    "lernwizard.status.wartet": "in attesa di {was}",
    "lernwizard.status.unterbrochen":
        "interrotto dopo {n} di {m}: {grund}",
    "lernwizard.puls.working": "al lavoro — aggiornato {s}s fa",
    "lernwizard.puls.stumm":
        "nessun aggiornamento da {s}s — un video lungo può richiedere "
        "minuti; se continua a crescere, controlla /log",
    "lernwizard.zeile.kaputt": "{n} righe illeggibili contate",
    "lernwizard.zeile.anker_link": "vedi i {n} gruppi di ancore",
    # DREI Plurale in EINEM Satz: je Plural ein t_n-Fragment, Trenner
    # bleiben literal in der Route (Zaehler, keine Prosa — §8.10).
    "lernwizard.ergebnis.bilder.eins": "estratta {n} immagine",
    "lernwizard.ergebnis.bilder.viele": "estratte {n} immagini",
    "lernwizard.ergebnis.aufnahmen.eins": "da {n} registrazione",
    "lernwizard.ergebnis.aufnahmen.viele": "da {n} registrazioni",
    "lernwizard.ergebnis.gruppen.eins": "smistate in {n} gruppo",
    "lernwizard.ergebnis.gruppen.viele": "smistate in {n} gruppi",
    "lernwizard.ergebnis.beiseite": "({n} messe da parte)",
    "lernwizard.kachel.lauf": "Sessione di apprendimento",
    "lernwizard.kachel.sammeln": "Estrai &amp; raggruppa",
    "kalib.titel": "Calibrazione delle telecamere",
    # --- zentrale Kamera-Uebersicht + globaler Rueckfall (31.08.)
    "kalib.knopf": "Calibrazione",
    "kalib.knopf_tip": "Calibrazione delle telecamere: le soglie per avvisi, campioni e catalogo dei riferimenti",
    "kalib.uebersicht.erklaerung": "Una telecamera, un insieme di valori. Le scale di qualità cambiano da telecamera a telecamera — misurato su un solo impianto, la riconoscibilità mediana di una telecamera era più del doppio di quella di un'altra. Scegli una telecamera per impostarne le soglie.",
    "kalib.uebersicht.leer": "Ancora nessuna telecamera",
    "kalib.uebersicht.leer_hinweis": "Appena Frigate segnala delle telecamere, compaiono qui.",
    "kalib.grenze.titel": "Cosa fa la calibrazione — e cosa no",
    "kalib.grenze.satz": "Decide quale immagine viene mostrata o inviata, quali volti restano come campioni e quali possono diventare un riferimento. Non decide mai chi viene riconosciuto: il controllo dei nomi vede ogni volto, senza filtri. È misurato, non supposto — filtrare prima del voto è costato conferme.",
    "kalib.kachel.eigene": "valori propri",
    "kalib.kachel.vorgabe": "valori predefiniti",
    "kalib.kachel.fremd": "non in Frigate",
    "kalib.kachel.fremd_tip": "Questa telecamera ha valori di calibrazione ma Frigate non la segnala più. I valori restano, non viene cancellato nulla.",
    "kalib.kachel.offline": "Frigate non collegato",
    "kalib.kachel.offline_tip": "Questa telecamera è nota da ciò che è salvato qui: i suoi valori e i suoi campioni. Frigate al momento non risponde, quindi non si sa se esista ancora là. Calibrarla funziona comunque.",
    "kalib.kachel.vorrat": "{n} di {deckel} campioni",
    "kalib.kachel.vorrat_aus": "La raccolta dei campioni è disattivata (Advanced, calibration samples).",
    "kalib.kachel.stand": "ultimo {wann}",
    "kalib.kachel.leer": "Ancora nessun campione",
    "kalib.kachel.leer_hinweis": "I campioni arrivano da un guardiano attivo e dalle analisi degli eventi — oppure prendine adesso.",
    "kalib.kachel.bilanz_keine": "La ricerca materiale ha controllato {ev} evento/i: nessun volto trovato su questa telecamera — una vista panoramica cosi non puo alimentare la calibrazione.",
    "kalib.kachel.bilanz_klein": "La ricerca materiale ha controllato {ev} evento/i: volti trovati, ma tutti troppo piccoli o deboli per la scorta (sotto l'asticella di raccolta).",
    "kalib.kachel.bilanz_zulauf": "La ricerca materiale ha controllato {ev} evento/i e trovato materiale utile, ma nulla ha raggiunto la qualita della scorta — riavvia la ricerca o segnalalo.",
    "kalib.kachel.werte": "rilevamento {det} · impressione {e} · riconoscibilità {tw} · posa {p}",
    "kalib.kachel.katalog": "soglia catalogo {e} / {tw}",
    "kalib.quelle.kamera": "propria",
    "kalib.quelle.global": "riserva globale",
    "kalib.quelle.aus": "disattivata",
    "kalib.knopf_kalibrieren": "Calibra",
    "kalib.knopf_fuellen": "Cerca materiale fresco",
    "kalib.knopf_leeren": "Elimina i campioni",
    "kalib.global.titel": "Riserva globale",
    "kalib.global.satz": "Valgono per le telecamere senza valori propri: sono la soglia con cui un ciclo di apprendimento decide quali volti tenere e quali di essi possono diventare un riferimento salvato.",
    "kalib.global.katalog": "soglia catalogo {e} / {tw}",
    "js.kalib.start": "cerco materiale …",
    "js.kalib.lauf": "{i} di {n} eventi · {bilder} immagine/i",
    "js.kalib.fertig": "{bilder} immagine/i da {events} evento/i",
    "js.kalib.fehler": "ricerca di materiale non riuscita",
    "lernwizard.kachel.benennen": "Assegnazione intelligente",
    "lernwizard.kachel.fertig": "Fatto &mdash; ora contano",
    "lernwizard.such.titel": "Cerca volti negli eventi",
    "lernwizard.such.klein": "ripercorre le tue registrazioni",
    "lernwizard.pop.satz":
        "Ripercorre le tue registrazioni ed estrae i volti. Giorno per "
        "giorno il sistema continua ad apprendere da solo.",
    "lernwizard.pop.label_letzte": "Ripercorri gli ultimi",
    "lernwizard.pop.wort_events": "eventi",
    "lernwizard.pop.hint_n":
        "quante registrazioni recenti controllare (fino a {max})",
    "lernwizard.pop.label_tag": "Un giorno intero:",
    "lernwizard.pop.hint_tag":
        "ogni registrazione di quel giorno, quante che siano",
    "lernwizard.pop.label_kameras": "solo queste telecamere",
    "lernwizard.pop.hint_kameras": "niente selezionato = tutte le telecamere; più di una con Ctrl/Cmd",
    "lernwizard.pop.wort_fps": "immagini al secondo",
    "lernwizard.pop.hint_fps":
        "più immagini trovano più angolazioni, ma la ricerca dura di più",
    "lernwizard.pop.label_skip": "Salta gli eventi già esaminati",
    "lernwizard.pop.hint_skip":
        "ogni ricerca prosegue più indietro nel passato &mdash; togli "
        "la spunta per cercare di nuovo negli eventi più recenti",
    "lernwizard.pop.alle_gesichter": "Tutti i volti",
    "lernwizard.pop.eine_person": "Solo una persona:",
    "lernwizard.pop.hint_person":
        "con una persona scelta, i gruppi corrispondenti sono elencati "
        "per primi &mdash; non viene nascosto nulla",
    "lernwizard.pop.knopf_start": "Avvia ricerca",
    "lernwizard.knopf_abbrechen": "Annulla",
    "lernwizard.k1.unbekannt.eins": "{n} visitatore sconosciuto di oggi:",
    "lernwizard.k1.unbekannt.viele": "{n} visitatori sconosciuti di oggi:",
    "lernwizard.k1.gestartet": "Sessione avviata {wann}",
    "lernwizard.k1.scope": "ambito {n} eventi",
    "lernwizard.k1.kameras": "solo telecamere: {kameras}",
    "lernwizard.k1.tag": "giorno {tag}",
    "lernwizard.k2.satz":
        "Procede da sola &mdash; puoi chiudere questa pagina e tornare "
        "più tardi.",
    "lernwizard.k2.knopf_abort": "Interrompi sessione",
    "lernwizard.k2.knopf_resume": "Riprendi sessione",
    "lernwizard.k3.satz_warten":
        "Chi il sistema riconosce con certezza viene nominato da solo. Tutto il resto arriva a te &mdash; dici chi è, oppure saltalo.",
    "lernwizard.k3.keine_gesichter":
        "Nessun volto nuovo questa volta &mdash; niente da nominare. Va "
        "bene così: significa solo che nelle registrazioni non c’era "
        "nessuno di nuovo.",
    "lernwizard.knopf_neuer_lauf": "Avvia una nuova sessione",
    "lernwizard.k3.gruppe_offen":
        "Il gruppo attuale è aperto qui sotto, a tutta larghezza.",
    "lernwizard.k3.alle_erledigt": "Tutti i gruppi sono stati gestiti.",
    "lernwizard.k3.altes_verfahren":
        "Questi gruppi provengono dal metodo precedente, senza il controllo di qualità. Assegnare i nomi significherebbe ordinare immagini che la sessione non accetta più. Avvia una nuova sessione.",
    "lernwizard.chip.bilder": "{n} immagini",
    # .295-Sammelzeile — Anker der qs.sh-PYAD-Stufe (Text wohnt jetzt
    # hier, die Route referenziert den Schluessel).
    "lernwizard.k3.verworfen.eins":
        "{n} gruppo eliminato da te &middot;",
    "lernwizard.k3.verworfen.viele":
        "{n} gruppi eliminati da te &middot;",
    "lernwizard.k3.link_einsehen": "vedi",
    # B9: je Zweig ein GANZER Satz-Schluessel (statt Punkt-Anhaengsel).
    "lernwizard.k3.done_weiter":
        "{erledigt} di {gesamt} completati &mdash; il prossimo è pronto.",
    "lernwizard.k3.done_punkt": "{erledigt} di {gesamt} completati.",
    "lernwizard.k3.wartend.eins": "{n} gruppo ti aspetta.",
    "lernwizard.k3.wartend.viele": "{n} gruppi ti aspettano.",
    "lernwizard.k3.auto.eins": "{n} è stato riconosciuto automaticamente &mdash; controllalo se vuoi.",
    "lernwizard.k3.auto.viele": "{n} sono stati riconosciuti automaticamente &mdash; controllali se vuoi.",
    # ZWEI Plurale in einem <b>-Zaehler: zwei t_n-Fragmente (§8.10).
    "lernwizard.k4.adopt_bilder.eins": "{n} immagine acquisita per",
    "lernwizard.k4.adopt_bilder.viele": "{n} immagini acquisite per",
    "lernwizard.k4.adopt_personen.eins": "{n} persona",
    "lernwizard.k4.adopt_personen.viele": "{n} persone",
    "lernwizard.k4.zaehlen_sofort":
        "contano subito per il riconoscimento.",
    "lernwizard.k4.link_qs": "controlla la qualità dell’archivio &#8230;",
    "lernwizard.k4.nichts":
        "questa volta nessuna nuova immagine è stata acquisita (gruppi "
        "saltati o già coperti).",
    "lernwizard.k4.wiederholen":
        "Ripeti ogni pochi giorni, oppure lascia che nel frattempo la "
        "vista del giorno integri le persone conosciute.",
    "lernwizard.k4.knopf_faces": "Torna a Volti",
    "lernwizard.k4.hinweis":
        "Le immagini nominate diventano riferimenti e contano subito "
        "per il riconoscimento.",
    "lernwizard.zw.grund_maessig": "qualità dell’immagine solo discreta",
    "lernwizard.zw.attr_clip": "apri il video",
    "lernwizard.blick.links": "Sguardo a sinistra",
    "lernwizard.blick.frontal": "Frontale",
    "lernwizard.blick.rechts": "Sguardo a destra",
    "lernwizard.blick.leer":
        "nessuna immagine utilizzabile di questa angolazione nel gruppo",
    "lernwizard.blick.legende":
        "({gut} buone, {grenz} al limite su {n} controllate)",
    "lernwizard.zw.titel": "Gruppo {pos} di {gesamt} &mdash; chi è?",
    "lernwizard.zw.titel_auto": "Gruppo {pos} di {gesamt} &mdash; è {name}?",
    "lernwizard.zw.satz":
        "Un gruppo deve essere una sola persona. Tocca un’immagine per "
        "escluderla &mdash; poi indica chi è, oppure salta il gruppo.",
    "lernwizard.bekannt.system": "già nel tuo sistema",
    "lernwizard.bekannt.anker": "nominato in un altro gruppo",
    # {name} kommt escaped aus der Route.
    "lernwizard.zw.knopf_adopt": "Acquisisci come {name}",
    "lernwizard.zw.knopf_ja": "Sì, è {name}",
    "lernwizard.zw.fehler":
        "il controllo delle immagini non è partito (vedi /log) &mdash; "
        "ricarica per riprovare; Salta ed Elimina funzionano comunque.",
    "lernwizard.zw.warte":
        "controllo delle immagini di questo gruppo rispetto alla soglia "
        "dei riferimenti &mdash; qualche secondo &hellip;",
    "lernwizard.zw.knopf_andere": "Qualcun altro &#8230;",
    "lernwizard.zw.attr_name": "nome della persona (nuovo o esistente)",
    "lernwizard.zw.knopf_save": "Salva nome",
    "lernwizard.zw.knopf_skip": "Salta questo gruppo",
    "lernwizard.zw.frage_delete":
        "Eliminare questo gruppo? Le sue immagini vengono rimosse e una denominazione in sospeso viene annullata. Non si può annullare.",
    "lernwizard.zw.knopf_delete": "Elimina questo gruppo",
    "lernwizard.zw.link_detail": "vista di dettaglio completa",
    "lernwizard.zw.detail_zusatz":
        "(tutte le immagini con i motivi, selezione per esperti)",
    "lernwizard.erfolg.titel": "Raggruppamento completato",
    "lernwizard.erfolg.cluster.eins": "{n} gruppo di volti pronto:",
    "lernwizard.erfolg.cluster.viele": "{n} gruppi di volti pronti:",
    "lernwizard.erfolg.knopf_anker": "Vedi i gruppi di ancore",
    "lernwizard.erfolg.hinweis": "apri un gruppo per dargli un nome",
    "lernwizard.expert.phasen_titel": "Fasi",
    "lernwizard.expert.phasen_hinweis":
        "Preparazione, estrazione, raggruppamento, denominazione e "
        "acquisizione nel master sono reali in questa build — le viste "
        "laterali e l’archivio a figura intera si attiveranno con i "
        "prossimi aggiornamenti.",
    "lernwizard.expert.progress_titel": "Avanzamento",
    "lernwizard.expert.anker_bisher": "ancore finora: {n}",
    "lernwizard.expert.progress_rest":
        "creata {wann} · ambito {n} eventi · sopravvive ai riavvii "
        "(ripartenza integrata)",
    "lernwizard.expert.lauf_bleibt":
        "questa sessione resta — le sue ancore rimangono disponibili",
    # --------------------------------- Stufe 1: Einhang/Skelett (webui) ---
    "nav.bereich.activity": "Attività",
    "nav.bereich.people": "Persone",
    "nav.bereich.live": "Live",
    "nav.bereich.frigate": "Frigate",
    "nav.bereich.configuration": "Configurazione",
    "nav.bereich.system": "Sistema",
    "nav.heute": "Oggi",
    "nav.durchgaenge": "Passaggi",
    "nav.ereignisse": "Eventi",
    "nav.faces": "Volti",
    "nav.gesichter": "Conosciuti",
    "nav.unbekannte": "Sconosciuti",
    "nav.qualitaet": "Qualità",
    "nav.lernlauf": "Apprendimento dei volti",
    "nav.anker": "Ancore",
    "nav.lernen": "Suggerimenti",
    "nav.person": "Immagini del corpo",
    "nav.koerpernamen": "Riconosciuti dal corpo",
    "nav.live": "Sentinelle live",
    "nav.live_alerts": "Avvisi live",
    "nav.erkennung": "Riconoscimento",
    "nav.kameras": "Telecamere",
    "nav.benachrichtigungen": "Notifiche",
    "nav.areas": "Aree",
    "nav.kette": "Catena di riconoscimento",
    "nav.konfiguration": "Avanzate",
    "nav.system": "Sistema",
    "nav.systemstat": "Statistiche di sistema",
    "nav.sync_auswahl": "Sincronizzazione Frigate",
    "nav.frigate": "Frigate",
    "ui.fuss.log": "Log del servizio",
    "ui.fuss.docs": "Documentazione",
    "ui.fuss.health": "health",
    "ui.modus.easy": "Easy",
    "ui.modus.expert": "Expert",
    "ui.modus.tooltip": "Easy mostra le pagine essenziali — Expert mostra tutto. Nulla viene cancellato, Easy nasconde soltanto.",
    "ui.live.chip": "Live",
    "ui.theme.knopf": "Tema",
    "ui.last.knopf": "Statistiche",
    "ui.last.tooltip": "Carico del sistema: CPU, RAM, disco, GPU e il riconoscimento",
    "ui.theme.tooltip": "Alterna tra chiaro e scuro",
    "ui.theme.aria": "Cambia il tema dei colori",
    "ui.sprache.tooltip": "Lingua di questa installazione — vale per tutte le pagine e le notifiche",
    "ui.upd.link": "aggiornamento {tag}",
    "ui.upd.tooltip": "Su GitHub è disponibile una versione più recente di suslik",
    "ui.upd.titel": "Aggiornamento disponibile",
    # ui.upd.satz ist der erste deklarierte t_html-Schluessel (HTML_SCHLUESSEL,
    # core/sprache.py) — Tag-Folge muss in jeder Sprache identisch sein.
    "ui.upd.satz": "Su GitHub c’è un’immagine suslik più recente (<b>{tag}</b>) — <a href=\"{url}\" target=\"_blank\" rel=\"noopener noreferrer\">note di rilascio</a>. Scarica la nuova immagine e riavvia per aggiornare; i tuoi dati e le impostazioni restano intatti.",
    "ui.wn.titel": "Novità",
    "ui.wn.x_tooltip": "Nascondi fino alla prossima versione",
    "ui.wn.x_aria": "Chiudi",
    "ui.wn.mehr": "Mostra tutto ({n})",
    "ui.wn.weniger": "Mostra meno",
    # --------------------------------- Stufe 1: Seitentitel (verifyd) ---
    "titel.setup": "Configurazione iniziale",
    "titel.anker_detail": "Dettaglio ancora",
    "titel.aehnliche": "Volti corrispondenti",
    "titel.live_kamera": "Live — {kamera}",
    "titel.video": "Video",
    "titel.event": "Evento",
    "titel.hilfe": "Come funziona",
    # --------------------------------- Stufe 1: Setup-Wizard Schritt 0 ---
    "setup.sprache.titel": "Lingua",
    "setup.sprache.satz": "Scegli la lingua di questa installazione — si applica subito e vale anche per le notifiche. Puoi cambiarla in qualsiasi momento con il selettore nell’intestazione.",
    # --------------------------------- Stufe 1: js.* (window.T, app.js) ---
    # VERTRAG: app.js liest NUR js.*-Schluessel (TT() mit EN-Fallback ==
    # diesem Wert); jede Richtung prueft die Gate-Stufe Sprach-Deckung.
    "js.status.fehler": "errore",
    "js.status.fehler_gross": "Errore",
    "js.status.ok": "ok",
    "js.status.speichern": "salvataggio …",
    "js.status.gespeichert": "salvato",
    "js.status.senden": "invio …",
    "js.status.starten": "avvio …",
    "js.status.laeuft": "in corso …",
    "js.status.laeuft_wort": "in corso",
    "js.status.pruefen": "verifica …",
    "js.status.suchen": "ricerca …",
    "js.status.lernen": "apprendimento …",
    "js.status.hinzufuegen": "aggiunta …",
    "js.status.entfernen": "rimozione …",
    "js.status.loeschen": "eliminazione …",
    "js.status.hochladen": "caricamento …",
    "js.status.wiederherstellen": "ripristino …",
    "js.status.ueberspringen": "salto …",
    "js.status.siehe_log": "vedi il log del servizio",
    "js.status.diagnose": "diagnosi",
    "js.einheit.min": "{n} min",
    "js.einheit.s": "{n} s",
    "js.einheit.klammer_s": "({n} s)",
    "js.allg.abbrechen": "Annulla",
    "js.neustart.zurueck": "Il servizio è tornato, caricamento …",
    "js.neustart.kommt": "Il servizio sta tornando …",
    "js.neustart.gespeichert": "Salvato. Il servizio si riavvia, attendi …",
    "js.neustart.warten": "Il servizio si riavvia, attendi …",
    "js.konfig.frage": "Salvare la configurazione e riavviare il servizio?",
    "js.lernlauf.fps_zeile": "≈ totale ~{dauer} a {fps}/s",
    "js.lernlauf.tag_fehlt": "scegli prima un giorno",
    "js.lernlauf.abbruch_frage": "Interrompere questa sessione di apprendimento?",
    "js.notif.frage": "Salvare le impostazioni delle notifiche e riavviare il servizio?",
    "js.frigate.ro_frage":
        "Interrompere la scrittura (sola lettura)? suslik non scriverà più nulla su Frigate: niente sub_labels, niente "
        "caricamenti di riferimenti, niente eventi delle sentinelle.",
    "js.frigate.rw_frage":
        "Attiva la scrittura? suslik scriverà nomi riconosciuti su Frigate (sub_labels + sincronizzazione dei "
        "riferimenti).",
    "js.catchup.frage": "D’ora in poi saltare il recupero degli eventi persi all’avvio? Il servizio si riavvia per applicarlo.",
    "catchup.knopf": 'Recupera',
    "catchup.knopf.tooltip": 'Eventi non elaborati in attesa',
    "catchup.dlg.titel": 'Recupera gli eventi non elaborati',
    "catchup.dlg.label_stunden": 'Torna indietro di',
    "catchup.dlg.wort_stunden": 'ore',
    "catchup.dlg.label_limit": 'Al massimo',
    "catchup.dlg.wort_events": 'eventi',
    "catchup.dlg.fuss": 'Vengono recuperati solo gli eventi mai analizzati. Le tue impostazioni restano invariate.',
    "catchup.dlg.abbrechen": 'Annulla',
    "catchup.dlg.los": 'Recupera',
    "js.catchup.spanne": 'da {von} a {bis}',
    "js.catchup.geklemmt": 'Sono possibili solo {h} h e {n} eventi. Procedere con questi valori?',
    "js.catchup.nicht_bereit": 'Prima apprendi una persona, poi questi eventi possono essere controllati.',
    "js.catchup.warten": 'Eventi non elaborati in attesa: {n}',
    "antwort.catchup_gestartet": 'Recupero delle ultime {stunden} h, al massimo {n} eventi.',
    "antwort.catchup_laeuft": 'Un recupero è già in corso.',
    "js.restore.frage": "Ripristinare la configurazione da \"{name}\"? Sovrascrive le impostazioni attuali e riavvia il servizio.",
    "js.vollrestore.frage": "Ripristinare il backup COMPLETO \"{name}\"? Sostituisce impostazioni, riferimenti e tutto il materiale appreso, poi riavvia il servizio.",
    "js.vollrestore.laeuft": "caricamento + ripristino … (i file grandi richiedono tempo)",
    "js.enroll.fehler": "Errore: {msg}",
    "js.upload.fehlt": "Scegli una persona (dal menu o nuova) e un file.",
    "js.upload.trotzdem": "{msg}\n\nAggiungere comunque?",
    "js.anlernen.frage": "Aggiungere il gruppo come \"{person}\" (le immagini migliori diventano riferimenti)?",
    "js.anlernen.name_frage": "Nome della nuova persona:",
    "js.anlernen.person_fehlt": "Scegli una persona esistente.",
    "js.auswahl.gesicht_fehlt": "Seleziona almeno un volto.",
    "js.auswahl.bild_fehlt": "Seleziona almeno un’immagine.",
    "js.vorschlag.keine": "Nessun volto consigliato.",
    "js.vorschlag.alle_frage": "Aggiungere tutti i {n} volti consigliati a {person}? Diventano subito riferimenti.",
    "js.vorschlag.frage": "Aggiungere {n} volto/i a {person}?",
    "js.vorrat.frage": "Aggiungere {n} volto/i del materiale a {person}? Diventano subito riferimenti (restano in locale, nessuna esportazione).",
    "js.qs.fortschritt": "controllo immagine {i} di {n} …",
    "js.sync.frage": "Sincronizzare: {richtung}?",
    "js.sync.modell_laedt": "caricamento del modello …",
    "js.sync.fortschritt": "{done}/{total} volti ({current}) {pct}%",
    "js.sync.fertig": "fatto: {ok} ok, {gate} saltati — la pagina si ricarica …",
    "js.sync.fehler": "sincronizzazione non riuscita: {grund}",
    "js.syncauswahl.knopf": "Invia {n} a Frigate",
    "js.syncauswahl.nichts": "Nessuna selezione",
    "js.syncauswahl.nichts_klein": "nessuna selezione",
    "js.syncauswahl.skip": "Salta",
    "js.syncauswahl.restore": "Ripristina",
    "js.syncauswahl.wieder": "Proponi di nuovo",
    "js.syncauswahl.zurueck_laeuft": "ripropongo …",
    "js.syncauswahl.frage": "Inviare {n} immagine/i di riferimento a Frigate?",
    "js.syncauswahl.fehl_knopf": "trasferimento non riuscito",
    "js.syncauswahl.fortschritt": "{done}/{total} ({current}) {pct}%",
    "js.syncauswahl.fertig": "fatto: {ok} caricate, {gate} non accettate — la pagina si ricarica …",
    "js.syncauswahl.fehler": "trasferimento non riuscito: {grund}",
    "js.vorpruef.haengt": "il controllo preliminare sembra bloccato — ricarica la pagina per riprovare",
    "js.vorpruef.laeuft": "controllo delle immagini … {fertig}/{gesamt}",
    "js.vorpruef.fehler": "controllo preliminare non riuscito: {grund}",
    "js.vorpruef.fertig": "controllo preliminare completato — la pagina si ricarica …",
    "js.import.fortschritt": "download {done}/{total} ({current}) {pct}%",
    "js.import.fertig_wiz": "✓ {n} importati — calcolo delle caratteristiche sull’acceleratore …",
    "js.import.knopf_fertig": "Importati ✓",
    "js.import.fehler": "importazione non riuscita: {grund}",
    "js.import.knopf": "Importa volti",
    "js.import.knopf_ges": "Importa volti da Frigate",
    "js.import.fertig_ges": "✓ {n} importati — calcolo delle caratteristiche, la pagina si ricarica …",
    "js.ref.frage": "Rimuovere l’immagine di riferimento di {person}?",
    "js.ref.batch_frage": "Eliminare {n} immagine/i?",
    "js.ref.batch_alle_frage":
        "Sono TUTTE le {n} immagine/i di riferimento di {person}. Senza "
        "riferimenti {person} non potrà più essere riconosciuto. I set di "
        "riferimento finiscono nell'archivio (non viene eliminato nulla). "
        "Continuare?",
    "js.dienst.nicht_erreichbar": "servizio non raggiungibile — riprova tra un momento.",
    "js.unb.tick": "{phase} … {s} s",
    "js.unb.besucher_frage": "Ignorare come estraneo conosciuto? Non attiverà più avvisi. (Riattivabile in qualsiasi momento qui sotto, in \"visitatori conosciuti\".)",
    "js.unb.merge_frage": "Unire?",
    "js.unb.name_fehlt": "Inserisci un nome (persona nuova o esistente).",
    "js.unb.benennen_frage": "Assegnare a \"{person}\"? Le immagini migliori diventano riferimenti.",
    "js.unb.teil_frage": "Assegnare le {n} immagini selezionate a «{person}»? Il resto del gruppo resta in Sconosciuti.",
    "js.unb.objekt_frage": "Segnare come «non è una persona» (un cespuglio, un riflesso, un'auto parcheggiata)? Non comparirà più come visitatore; si può annullare in «non persone».",
    "js.person.loesch_frage": "Eliminare TUTTI i riferimenti e il nome \"{person}\"?\nI set di riferimento finiscono nell'archivio (non viene eliminato nulla).\n\nDigita il nome per confermare:",
    "js.person.name_falsch": "Il nome non corrisponde — nulla è stato eliminato.",
    "js.person.umbenennen_frage":
        "Rinomina \"{person}\" — correggi il nome qui sotto.\n\n"
        "Nota bene:\n"
        "- le tue automazioni (Home Assistant / MQTT) confrontano il nome nel messaggio e vanno adeguate\n"
        "- se l'esportazione verso Frigate \u00e8 attiva, il nome vecchio resta sul lato Frigate (la sua API non sa rinominare)\n"
        "- immagini, registri e backup vecchi mantengono il nome vecchio",
    "js.person.umbenennen_lauf": "rinomina in corso — {phase} {i}/{n}",
    "js.areas.fehl": "salvataggio non riuscito — il servizio è raggiungibile?",
    "js.areas.name_fehlt": "Inserisci prima un nome per l’area.",
    "js.areas.existiert": "Quest’area esiste già.",
    # js.areas.entfernen_frage: "Default" ist zugleich Kennung der
    # Standard-Area (Anzeige==Kennung §8.2) — bleibt in jeder Sprache.
    "js.areas.entfernen_frage": "Rimuovere l’area \"{name}\"? Le sue telecamere tornano a Default — non cambia altro.",
    # js.live.phase_*: Anzeige-Woerter zu den Status-KENNUNGEN des
    # Live-Polls (Status-replace-Mapping, §8-Nachtrag).
    "js.live.phase_verbinden": "Connessione",
    "js.live.phase_messen": "Misurazione",
    "js.live.phase_auswerten": "Valutazione",
    "js.live.phase_abbruch": "Interruzione",
    "js.live.rest": " — mancano {n} s",
    "js.live.auftrag_zeile": "{art} su {kamera}: {phase}{rest}{pausiert}",
    "js.live.messung": "Misurazione del carico",
    "js.live.quelltest": "Test sorgente",
    "js.live.pausiert": " — sentinelle in pausa per la misurazione ({liste})",
    "js.live.job_laeuft": "test sorgente in corso (processo ausiliario, fino a ~2 minuti) …",
    "js.live.vorrat_leeren_frage":
        "Cancellare i campioni di calibrazione di questa telecamera? Non sono recuperabili; il guardiano ricomincia a raccoglierli da adesso.",
    "js.live.job_ok": "test sorgente completato: {text}",
    "js.live.job_fehl": "test sorgente NON RIUSCITO: {text}",
    "js.live.messung_fehl": "misurazione del carico non riuscita: {grund}",
    "js.live.test_fehl": "test sorgente non riuscito: {grund}",
    # ---- auftritte (Stufe 2, Tranche A) ----
    # Projektroot-Route /heute-Personensicht + /pass/<eid> (auftritte.py);
    # Stufe-2-Grenzen s. en.py-Abschnittskommentar.
    "auftritte.unbek.name": "Sconosciuto {nummer}",
    "auftritte.unbek.ohne_treffer.eins":
        "{n} evento con un volto senza corrispondenza",
    "auftritte.unbek.ohne_treffer.viele":
        "{n} eventi con un volto senza corrispondenza",
    "auftritte.nav.zurueck_heute": "&#8592; Oggi",
    "auftritte.unbek.titel": "Sconosciuto",
    "auftritte.unbek.leer_link": "A questo link manca il passaggio.",
    "auftritte.unbek.leer_weg":
        "Questo passaggio non è più nella vista del giorno.",
    "auftritte.unbek.leer_weg_hinweis":
        "Il giorno potrebbe essere stato raggruppato di nuovo — riaprilo "
        "da Oggi.",
    "auftritte.unbek.leer_pool":
        "Nessun volto estratto per questo passaggio.",
    "auftritte.unbek.leer_pool_hinweis":
        "I volti estratti potrebbero essere stati eliminati nel frattempo.",
    "auftritte.knopf.video": "video",
    "auftritte.karte.faces.eins": "{n} volto",
    "auftritte.karte.faces.viele": "{n} volti",
    "auftritte.karte.kameras.eins": "{n} telecamera",
    "auftritte.karte.kameras.viele": "{n} telecamere",
    "auftritte.unbek.mehr_im_lauf": "+{n} in questo passaggio",
    "auftritte.unbek.ein_lauf": "un passaggio",
    "auftritte.zuweisen.titel": "Chi è?",
    "auftritte.zuweisen.satz":
        "Questi sono i volti di QUESTO passaggio. Spunta quelli che "
        "appartengono davvero alla persona &mdash; gli scarti restano "
        "fuori. Assegna un nome (nuovo o esistente) e i volti vengono "
        "appresi; se non fai nulla, restano sconosciuti.",
    "auftritte.zuweisen.knopf_alle": "Seleziona tutto",
    "auftritte.zuweisen.knopf_keine": "Nessuno",
    "auftritte.zuweisen.attr_person": "persona (nuova o esistente)",
    "auftritte.zuweisen.knopf_zuweisen": "Aggiungi i volti selezionati",
    "auftritte.zuweisen.js_keine": "spunta almeno un volto",
    "auftritte.zuweisen.js_name": "inserisci il nome della persona",
    "auftritte.zuweisen.js_lernt": "apprendimento…",
    "auftritte.zuweisen.js_fehler": "errore",
    "auftritte.unbek.titel_lauf": "Sconosciuto {nummer} — passaggio",
    "auftritte.leer_person": "Persona sconosciuta.",
    "auftritte.leer_person_hinweis": "Scegli una persona nella pagina Oggi.",
    "auftritte.titel": "Apparizioni",
    "auftritte.nav.attr_tag": "torna al giorno",
    "auftritte.nav.attr_vortag": "giorno precedente",
    "auftritte.kopf.passzahl.eins": "{n} passaggio",
    "auftritte.kopf.passzahl.viele": "{n} passaggi",
    "auftritte.nav.attr_kein_morgen": "nessun giorno futuro",
    "auftritte.nav.attr_folgetag": "giorno successivo",
    "auftritte.titel_person": "{person} — Apparizioni",
    "auftritte.leer_passe":
        "Nessun passaggio confermato di {person} in questo giorno.",
    "auftritte.leer_passe_hinweis":
        "Usa le frecce per spostarti tra i giorni.",
    "auftritte.karte.kein_bild": "nessuna immagine",
    "auftritte.thumb.zusatz_unbestaetigt": " — senza conferma qui",
    "auftritte.thumb.zusatz_referenz": " — tra i riferimenti",
    "auftritte.thumb.ohne_gesicht.eins": "+{n} evento senza volto",
    "auftritte.thumb.ohne_gesicht.viele": "+{n} eventi senza volto",
    # .507 B3 (UX-E1/E2/E4 + E-O1): der Pruef-Knopf sitzt an der Bild-Kachel
    # (ein Ereignis, eine Person), der zweite an der Durchgangs-Karte; die
    # Bilderzeile ist auf THUMBS_JE_REIHE gedeckelt und nennt den Rest als
    # EREIGNISSE (nicht als Bilder — dort hat niemand nachgesehen); die
    # anderen Personen des Durchgangs stehen als verlinkte Zeile.
    "auftritte.knopf.ereignis":
        "cerca volti corrispondenti in questa immagine",
    "auftritte.knopf.durchgang":
        "controlla anche gli altri {n} eventi di questo passaggio",
    "auftritte.thumb.mehr_ereignisse": "+{n} altri eventi",
    "auftritte.auch_dabei": "presenti anche: {namen}",
    "auftritte.thumb.hinweis_referenz":
        "bordo verde = già tra i riferimenti",
    "auftritte.karte.best_punkt": "presenza confermata alle {zeit}",
    "auftritte.karte.best_spanne": "presenza confermata {von} &ndash; {bis}",
    "auftritte.karte.badge_laeuft": "in corso",
    "auftritte.karte.pass_nr": "Passaggio {n}",
    "auftritte.karte.events.eins": "{n} evento",
    "auftritte.karte.events.viele": "{n} eventi",
    "auftritte.karte.best_match": "miglior corrispondenza {wert}",
    "auftritte.karte.auch_dabei": "altre persone in questo passaggio: {namen}",
    "auftritte.pass.titel": "Passaggio",
    "auftritte.pass.leer_event": "Evento non trovato.",
    "auftritte.pass.leer_event_hinweis":
        "Con il tempo potrebbe essere uscito dal log.",
    "auftritte.pass.leer_gruppe":
        "Questo evento non fa parte di un passaggio raggruppato.",
    "auftritte.pass.leer_gruppe_hinweis":
        "Il raggruppamento richiede il contesto della vista del giorno.",
    "auftritte.nav.zurueck_tag": "&#8592; Giorno",
    "auftritte.pass.attr_vor": "passaggio precedente del giorno",
    "auftritte.pass.attr_nach": "passaggio successivo del giorno",
    "auftritte.pass.kopf": "Passaggio {von} &ndash; {bis}",
    "auftritte.pass.label_unbek": "Senza corrispondenza",
    "auftritte.pass.label_gt": "Etichetta",
    "auftritte.pass.badge_fremd": "estraneo confermato",
    "auftritte.pass.grund_ohne_zeile":
        "analyze.log non contiene una riga con il motivo — apri l’evento "
        "per il log completo",
    "auftritte.pass.grund_ohne_log":
        "nessun analyze.log conservato per questo evento — vedi il log "
        "del servizio",
    "auftritte.pass.label_fehler": "Errore",
    "auftritte.pass.wer": "Chi",
    "auftritte.pass.titel_zeit": "Passaggio {zeit} — {tag}",
    # ---- verifyd-Innenseiten (Stufe 2, Tranche B) ----
    # Inline-Handler in verifyd.py (_banner, Setup-Wizard, Today-Leer-
    # zustaende, /unbekannte, /live_alerts, /video, /event/<id>);
    # Stufe-2-Grenzen s. en.py-Abschnittskommentar.
    "banner.schoner":
        "Frigate non risponde — nuovi tentativi ogni pochi secondi finché "
        "non torna disponibile; l’interfaccia continua a mostrare i dati "
        "locali.",
    "banner.fehler":
        "Frigate non raggiungibile (ultimo errore {zeit}): {fehler} — "
        "l’interfaccia continua a mostrare i dati locali.",
    "banner.nachholen.eins":
        "Recupero degli eventi persi nell’ultima ora: {gesamt} accodati, "
        "{schlange} in attesa, {arbeit} in analisi",
    "banner.nachholen.viele":
        "Recupero degli eventi persi nelle ultime {n} ore: {gesamt} accodati, "
        "{schlange} in attesa, {arbeit} in analisi",
    "banner.nachholen_aus": "In futuro non recuperare all’avvio",
    "hinweis.frigate_fr_an": "Il riconoscimento facciale di Frigate e acceso. suslik non ne ha bisogno: riconosce da solo e funziona in entrambi i casi. Puoi spegnerlo in Frigate se non lo usi per altro.",
    "ui.hinweis.x_tooltip": "Non mostrare piu questo avviso",
    "ui.hinweis.x_aria": "Nascondi definitivamente l'avviso",
    "ui.leiste.ha_app": "Sto progettando suslik come add-on per Home Assistant; lì purtroppo funzionano solo la grafica Intel e la CPU. Chi vuole dare una mano mi scriva pure: {kontakt}",
    "setupwiz.frigate.status_ok":
        "✓ Connessione riuscita — telecamere trovate: {n}",
    "setupwiz.frigate.status_fehl":
        "✗ Impossibile raggiungere Frigate: {fehler}",
    "setupwiz.frigate.status_fehl_keine": "nessuna telecamera",
    "setupwiz.frigate.status_fehl_hinweis":
        "Correggi l’URL (o imposta FRIGATE_URL nel tuo .env / "
        "docker-compose) e ripeti il test.",
    "setupwiz.frigate.status_leer":
        "Inserisci l’URL di Frigate e testa la connessione.",
    "setupwiz.frigate.titel": "Connessione a Frigate",
    "setupwiz.frigate.satz":
        "suslik legge le tue telecamere direttamente dall’API di Frigate "
        "(di solito sulla porta 5000). Nessuna telecamera è fissata nel "
        "codice.",
    "setupwiz.frigate.knopf_test": "Testa la connessione",
    "setupwiz.kameras.titel": "Scegli telecamere &amp; condizioni",
    "setupwiz.kameras.satz":
        "Spunta le telecamere da sorvegliare; spunta una o più zone per "
        "analizzare solo gli eventi che vi sono entrati (ad es. persona "
        "in giardino). Nessuna spunta = tutti gli eventi. Una telecamera "
        "senza spunta è spenta del tutto: suslik non scarica né controlla "
        "nulla da essa, nemmeno i nomi assegnati da Frigate.",
    "setupwiz.kameras.satz_ohne":
        "Collegati prima a Frigate — le tue telecamere compariranno qui.",
    "setupwiz.backend.titel": "Accelerazione",
    "setupwiz.backend.verfuegbar": "Disponibili su questa macchina:",
    "setupwiz.backend.satz_wahl": "Scegline uno — la CPU funziona sempre.",
    "setupwiz.import.titel": "Importa volti da Frigate",
    # Zaehler-Split an der <b>-Grenze (§8.10): vor/mitte/nach rahmen die
    # hervorgehobenen Zahlen, Rand-Leerzeichen gehoeren zum Wert.
    "setupwiz.import.zahl_vor": "Frigate ha già ",
    "setupwiz.import.zahl_mitte": " immagine/i di riferimento di ",
    "setupwiz.import.zahl_nach": " persona/e.",
    "setupwiz.import.satz":
        "Importale: così suslik riconosce tutti fin dall’inizio. Le "
        "immagini vengono scaricate rapidamente, poi suslik calcola le "
        "proprie caratteristiche dei volti sul tuo acceleratore (GPU/NPU).",
    "setupwiz.import.knopf": "Importa {n} volti da Frigate",
    "setupwiz.import.satz_leer":
        "Ancora nessun volto in Frigate. Nota: suslik ha bisogno di "
        "almeno un volto di riferimento prima di poter riconoscere "
        "qualcuno — importa qui da Frigate, oppure carica delle foto più "
        "tardi nella pagina Conosciuti.",
    "setupwiz.import.satz_ohne":
        "Collegati prima a Frigate — poi potrai importare qui i suoi "
        "volti conosciuti.",
    "setupwiz.fertig.knopf": "Salva &amp; avvia suslik",
    "setupwiz.fertig.satz":
        "Salva le tue scelte e riavvia il servizio una sola volta.",
    "setupwiz.restore.titel": "Hai già una configurazione?",
    # Zitat-Folge Tranche C: nennt system.titel + system.backup.titel
    # wortgleich ("Sistema" / "Backup della configurazione").
    "setupwiz.restore.satz":
        "Se in passato hai esportato una configurazione di suslik "
        "(Sistema → Backup della configurazione), caricala qui per "
        "ripristinare tutte le impostazioni e saltare la procedura "
        "guidata.",
    "setupwiz.restore.knopf": "Carica il file di configurazione…",
    "setupwiz.write.titel": "Scrivere su Frigate?",
    "setupwiz.write.satz":
        "suslik può riscrivere i suoi esiti su Frigate (sub_labels) e "
        "sincronizzare i riferimenti, per farli funzionare in parallelo. "
        "La sola lettura è l’impostazione predefinita sicura.",
    "setupwiz.write.opt_ro":
        "Sola lettura (consigliata) — suslik non scrive mai su Frigate",
    "setupwiz.write.opt_rw":
        "Scrittura su Frigate (funzionamento in parallelo)",
    "setupwiz.willkommen.titel": "Ti diamo il benvenuto in suslik",
    "setupwiz.willkommen.satz":
        "Una breve procedura guidata — oppure carica una configurazione "
        "esistente per saltarla. Tutto ciò che vedi qui si può modificare "
        "più tardi nelle pagine normali.",
    # leer.*: Today-Leerzustaende + verstreute webui.leer()-Stellen.
    # "All" ist Anzeige==Kennung (§8.2, routes/areas) — bleibt woertlich.
    "leer.passe_area_heute":
        "Oggi nessun passaggio ha ancora toccato {area}.",
    "leer.passe_area_tag":
        "Nessun passaggio ha toccato {area} in questo giorno.",
    "leer.passe_area_hinweis":
        "Il chip All qui sopra mostra l’intera proprietà.",
    "leer.passe_heute": "Oggi ancora nessun passaggio con un volto.",
    "leer.passe_heute_hinweis":
        "Appena qualcuno attraversa la proprietà, il passaggio compare "
        "qui.",
    "leer.tag": "Niente con un volto in questo giorno.",
    "leer.tag_hinweis":
        "Usa le frecce per guardare un altro giorno, oppure apri Eventi "
        "per l’elenco completo.",
    "leer.frigate": "Ancora nessun Frigate collegato.",
    "leer.frigate_hinweis":
        "Imposta l’URL di Frigate nella procedura guidata "
        "(pagina Sistema) — poi i passaggi compaiono qui da soli.",
    "leer.refs":
        "Collegato — ma ancora nessun volto di riferimento, quindi "
        "nessuno può essere riconosciuto.",
    "leer.refs_hinweis":
        "Importa i volti da Frigate o carica delle foto — entrambe le "
        "cose nella pagina Conosciuti. Poi suslik continua ad apprendere "
        "da solo dalle telecamere.",
    "leer.band_heute": "Oggi ancora niente con un volto.",
    "leer.band_tag": "Niente con un volto in questo giorno.",
    "leer.band_hinweis":
        "Le persone compaiono qui appena un passaggio viene analizzato.",
    "leer.person_unbekannt": "Persona sconosciuta.",
    "leer.kamera_unbekannt": "Telecamera sconosciuta.",
    "leer.kamera_unbekannt_hinweis":
        "I riquadri provengono solo dall’elenco telecamere di Frigate e "
        "dalle sentinelle salvate.",
    "unbekannte.name": "Sconosciuto {nummer}",
    # ---- routes/unbekannte: Seite „Unbekannte“ zum Benennen (Bauplan analysen/bauplan_benennen.md, Stufe BN3) ---
    # Die alten Texte unbekannte.* (ausser unbekannte.name), ereignisliste.offen.* und nav.offen stehen mit Wortlaut
    # in archiv/unbekannte_offen_alt/texte_entfernt.json; die von Stufe FU1 (Bauplan analysen/bauplan_fix_unbekannte.md)
    # entfernten in archiv/fix_unbekannte_fu1/texte_entfernt.json.
    "benennen.titel": "Dare un nome ai volti sconosciuti",
    "benennen.satz":
        "Volti che suslik ha visto negli ultimi {tage} giorni senza riconoscerli, raggruppati come suslik li conserva. Spunta le immagini di una persona e dai loro un nome: diventano riferimenti e da quel momento suslik riconosce la persona.",
    "benennen.satz_expert":
        "Sono mostrate le immagini migliori degli ultimi {ereignisse} eventi di un gruppo, in ordine di tempo. Compaiono solo immagini la cui norma delle caratteristiche salvata raggiunge la soglia della loro telecamera (la più alta tra la soglia del catalogo e quella di riconoscimento); un gruppo senza un'immagine così viene nascosto e contato sotto le schede.",
    "benennen.reiter.aehnlich": "Somiglia a una persona nota ({n})",
    "benennen.reiter.unbekannt": "Sconosciuto ({n})",
    "benennen.reiter.nicht_lernbar": "Non abbastanza buoni per imparare ({n})",
    "benennen.blaettern.neuer": "← più recenti",
    "benennen.blaettern.aelter": "più vecchi →",
    "benennen.blaettern.stand": "Pagina {nr} di {seiten}",
    "benennen.leer": "Tutto nominato per gli ultimi {tage} giorni.",
    "benennen.leer_hinweis": "I nuovi volti sconosciuti compaiono qui dopo il prossimo passaggio.",
    "benennen.leer_reiter": "Niente in questa scheda.",
    "benennen.leer_reiter_hinweis": "Nell'altra scheda ci sono gruppi aperti.",
    "benennen.leer_ausgeblendet.eins": "Niente da nominare: {n} gruppo ha solo immagini sotto la soglia.",
    "benennen.leer_ausgeblendet.viele": "Niente da nominare: {n} gruppi hanno solo immagini sotto la soglia.",
    "benennen.teilmenge":
        "Non è stato possibile leggere tutto: in questa pagina possono mancare gruppi o immagini. Dettagli nel registro.",
    "benennen.ziel_weg":
        "Il gruppo da cui arrivi non è più aperto qui (nominato, ignorato o più vecchio di {tage} giorni).",
    "benennen.kopf.bilder.eins": "{n} immagine",
    "benennen.kopf.bilder.viele": "{n} immagini",
    "benennen.kopf.zuletzt": "visto l'ultima volta {zeit}, {kamera}",
    "benennen.vorschlag": "Suggerimento: {person}",
    "benennen.kein_vorschlag": "Nessun suggerimento: forse qualcuno che suslik non conosce ancora.",
    "benennen.nicht_lernbar.hinweis":
        "suslik ha visto questi volti, ma le loro immagini sono troppo deboli per imparare da esse.",
    "benennen.nicht_lernbar.grund": "Qualità {wert} · servono {latte}",
    "benennen.nicht_lernbar.ohne_wert": "Nessuna misura",
    "benennen.nach_zeit": "Alcune immagini sono ordinate solo per orario (manca la classifica del loro evento).",
    "benennen.knopf.alle": "Spunta tutte",
    "benennen.knopf.sind": "Le spuntate sono {person}",
    "benennen.attr_name": "nome (persona nuova o esistente)",
    "benennen.knopf.name": "Le spuntate sono questa persona",
    "benennen.knopf.nicht": "Non è {person}",
    "benennen.knopf.nicht_auswahl": "Le spuntate non sono {person}",
    "benennen.knopf.ignorieren": "Ignora gruppo",
    "benennen.knopf.objekt": "Nessun volto",
    "benennen.frage.nicht":
        "Segnare tutto questo gruppo come «non è {person}»? Riguarda tutte le sue immagini, anche quelle non mostrate.",
    "benennen.frage.ignorieren":
        "Ignorare tutto questo gruppo come estraneo noto? Riguarda tutte le sue immagini, anche quelle non mostrate, e non comparirà più qui.",
    "benennen.frage.objekt":
        "Segnare tutto questo gruppo come nessun volto (un cespuglio, un riflesso, un'auto parcheggiata)? Riguarda tutte le sue immagini, anche quelle non mostrate.",
    "benennen.reihe.gruppe": "Immagini di questo gruppo, le più recenti prima",
    "benennen.reihe.vergleich": "Così suslik conosce {person}",
    "benennen.mehr_bilder": "+{n} altre immagini in questo gruppo",
    "benennen.benannt": "nominato: {person}",
    "benennen.bild.norm": "norma {norm} · soglia {latte}",
    "benennen.js.keine": "Spunta almeno un'immagine.",
    "benennen.js.name": "Inserisci un nome.",
    "benennen.js.laeuft": "in corso…",
    "benennen.js.fehler": "errore: riprova",
    "livealerts.link_video": "&#9654; video {n}",
    "livealerts.person_unbekannt": "sconosciuto",
    # "trigger" ist im IT-Bestand etabliertes Lehnwort (live.zaehler.*),
    # im Plural unveraendert — beide t_n-Formen identisch.
    "livealerts.trigger.eins": "{n} trigger",
    "livealerts.trigger.viele": "{n} trigger",
    "livealerts.kanal_keiner": "non inviato (nessun canale)",
    "livealerts.keine_bilder": "nessuna immagine salvata",
    "livealerts.titel": "Avvisi delle sentinelle live",
    "livealerts.kopf.auftritte.eins": "{n} apparizione",
    "livealerts.kopf.auftritte.viele": "{n} apparizioni",
    "livealerts.kopf.satz":
        " il {tag} — controllo rapido, preliminare; l’esito confermato "
        "arriva dall’analisi normale.",
    "livealerts.kopf.satz_alt":
        "Le voci precedenti alla 0.1.0.190 non hanno immagine né nome "
        "registrati.",
    "livealerts.leer": "Nessun avviso live in quel giorno.",
    "video.fehl":
        "&#9888; Transcodifica non riuscita — vedi il log del servizio "
        "(/log).",
    "video.fehl_hinweis":
        "Ricarica questa pagina per riprovare, oppure apri il video "
        "originale:",
    "video.warte": "Preparazione del video per il browser (H.264)&nbsp;…",
    "video.warte_satz":
        "Questa pagina si aggiorna da sola. La copia viene creata una "
        "volta e poi resta nella cache.",
    "event.ours_zeile.eins": "{person} — {stufe} (presente in {n} finestra)",
    "event.ours_zeile.viele":
        "{person} — {stufe} (presente in {n} finestre)",
    "event.ours_keiner": "nessuna corrispondenza con nessuno",
    "event.ours_rest.eins": " · {n} altra: nessuna corrispondenza",
    "event.ours_rest.viele": " · {n} altre: nessuna corrispondenza",
    "event.grenze":
        "sotto questa linea: corrispondenze deboli (miglior punteggio "
        "&lt; {wert}) — il nome è solo un’ipotesi, potrebbe trattarsi di "
        "un’altra persona",
    "event.gruppe_ohne": "Senza attribuzione",
    "event.badge_unsicher": "incerto",
    "event.leer_crops": "Nessun ritaglio di volto salvato per questo evento.",
    "event.knopf_video": "&#9654; Video",
    "event.knopf_log": "Log dell’analisi",
    "event.attr_unvollstaendig":
        "video incompleto — letti {gelesen}/{soll} fotogrammi; esito "
        "basato sulla parte leggibile",
    "event.badge_unvollstaendig": "⚠ video incompleto",
    "event.verwurf_grund.analyse_none":
        "L'analisi non ha prodotto alcun risultato: si è interrotta o è andata in errore",
    "event.verwurf_grund.lesbarkeit_riegel":
        "Meno della metà dei fotogrammi del video era leggibile",
    "event.verwurf_grund.clip_fehlt":
        "Il video non è più in Frigate (conservazione scaduta o evento eliminato)",
    "event.verwurf_grund.cache_verloren":
        "Il video mancava due volte nella cache locale pur essendo stato preparato — nessuna analisi",
    "event.pass_zurueck": "&#8592; precedente",
    "event.pass_weiter": "successivo &#8594;",
    "event.pass_teil": "Parte di un passaggio",
    "event.pass_events.eins": "{n} evento",
    "event.pass_events.viele": "{n} eventi",
    "event.pass_knopf": "vedi passaggio",
    "event.label_grund": "Motivo dell’errore",
    "event.grund_ohne_zeile":
        "analyze.log non contiene una riga con il motivo — usa il "
        "pulsante del log qui sotto",
    "event.grund_ohne_log":
        "nessun analyze.log conservato per questo evento — vedi il log "
        "del servizio (pagina Sistema)",
    "event.zurueck": "← Oggi",
    "event.label_korrektur": "Correggi se è sbagliato",
    "event.label_wer": "Chi era?",
    "event.h_bilder": "Immagini",
    # ---- Routen-Seiten (Stufe 2, Tranche C) ----
    # routes/system.py, routes/personwizard.py, webui/bausteine.py (dazu
    # damals die drei Routen-Module des inzwischen ausgebauten KI-Bildmodells).
    # Grenzen wie en.py-Abschnittskommentar. Terminologie: begriffe_tabellen.md
    # (IT): passaggio/volto/avviso/estraneo/gruppo/esito/corrispondenza;
    # Modell-Training -> apprendimento (ML-Sperrwort der Tabelle vermieden);
    # armed -> inserito/disinserito (Alarmanlagen-Register); Lernlauf-run ->
    # sessione.
    # --- routes/system.py ---
    "system.ampel.service": "Servizio",
    # "(session)" = seit Dienststart — "dall’avvio" statt "sessione"
    # (Kollision mit sessione = Lernlauf, Muster live.zaehler.kopf).
    "system.ampel.service_info": "elaborati in totale: {n}",
    "system.ampel.backend": "Backend",
    "system.ampel.backend_ok": "{backend} — autotest OK",
    "system.ampel.backend_fail":
        "{backend} — autotest FALLITI: {n} (vedi il log del servizio)",
    "system.ampel.analyse": "Analisi",
    "system.ampel.analyse_dauer": "ultima durata {s} s",
    "system.ampel.analyse_nie": "ancora nessuna analisi",
    # Bauplan beschleuniger_lage BL3 (Reihenfolge wie en.py).
    "system.ampel.analyse_fehler": "ultima analisi fallita dopo {s} s (vedi il log del servizio)",
    "ui.lage.kopf_cpu": "{geraet} non funziona, si esegue sulla CPU",
    "ui.lage.kopf": "{geraet} non funziona",
    "ui.lage.kopf_eingeschraenkt": "La GPU funziona, ma non è monitorabile",
    "ui.lage.tooltip": "Causa e rimedio nella pagina Sistema",
    "system.lage.grund.allgemein": "Causa: il dispositivo per cui è fatta questa immagine non ha calcolato nel controllo di avvio. Rimedio: passa il dispositivo al container e verifica che l'immagine corrisponda all'hardware, oppure imposta backend su cpu se è voluto.",
    "system.lage.grund.bibliothek_fehlt": "Causa: il container è stato avviato senza il runtime per container di NVIDIA, quindi manca la libreria del driver. Rimedio: passa la scheda con capabilities: [gpu] (Compose) o --gpus all (docker run).",
    "system.lage.grund.kein_geraet": "Causa: la libreria del driver NVIDIA non segnala nessuna scheda utilizzabile (cuInit {code}). Rimedio: verifica la selezione dei dispositivi (Compose capabilities: [gpu]) e che la scheda funzioni sull'host (lì nvidia-smi).",
    "system.lage.grund.bindet_nicht": "Causa: la scheda NVIDIA è visibile, ma la sessione CUDA non si è collegata; ipotesi: il driver dell'host non corrisponde alla versione CUDA di questa immagine. Rimedio: confronta il driver dell'host con la versione CUDA di questa immagine.",
    "system.lage.grund.werkzeug_fehlt": "Causa: nvidia-smi manca in questo container (NVIDIA_DRIVER_CAPABILITIES={wert}), quindi memoria e carico della scheda non sono misurabili. Rimedio: usa capabilities: [gpu] (Compose, senza altre capacità come video) o --gpus all.",
    "system.ampel.retry": "Coda dei nuovi tentativi",
    "system.ampel.retry_info":
        "{offen} aperti / {aufgegeben} abbandonati (finestra {tage} gg)",
    "system.ampel.frigate_unkonfiguriert":
        "non ancora configurato — imposta l’URL nella procedura guidata "
        "iniziale",
    "system.ampel.frigate_ok": "raggiungibile",
    # {zeit} kommt vorformatiert (%H:%M) aus der Route (B19-Stufe).
    "system.ampel.frigate_fehler": "ultimo errore {zeit}",
    # {s} vorformatiert (:.0f) — Formatspezifika nie in Werte (§8.8).
    "system.ampel.mqtt_hb": "heartbeat {s} s fa",
    "system.ampel.mqtt_kein_hb": "ancora nessun heartbeat",
    "system.ampel.mqtt_pub_aus": "configurato, pubblicazione disattivata",
    "system.ampel.mqtt_pub_kaputt":
        "configurato, publisher non avviato — vedi il log del servizio",
    "system.ampel.mqtt_unkonfiguriert": "non configurato",
    "system.ampel.disk": "Disco",
    "system.ampel.disk_info2": "{gb} GB liberi · cache dei clip {cache} GB su {max} GB",
    "system.disk.titel": "Spazio su disco",
    "system.disk.satz": "I clip sono una cache: conservati {tage} giorni, con un tetto di {max} GB, e sfoltiti non appena restano meno di {min} GB liberi (verifica dopo ogni evento e controllo giornaliero del disco, che passa a ogni 10 minuti finché lo spazio scarseggia).",
    "system.disk.knopf": "Pulisci ora",
    "system.disk.knopf_messen": "Misura ora",
    "system.disk.warnung": "Restano solo {gb} GB liberi e la cache dei clip è già vuota — libera spazio sul volume dati, altrimenti i nuovi eventi non potranno essere salvati.",
    "js.disk.frage": "Liberare spazio adesso? Vengono eliminati definitivamente: tutti i clip in cache non in uso (anche quelli importati dai tuoi file video), tutte le sessioni di apprendimento dei volti con tutto ciò che non hai acquisito, e il cestino. In seguito i video degli eventi passati non si potranno più aprire qui.",
    "system.disk.laeuft": "Pulizia in corso dalle {zeit}. Ricarica la pagina per vedere il risultato.",
    "system.disk.letzter": "Ultima pulizia {zeit}: lo spazio libero è passato da {vor} GB a {nach} GB.",
    "system.disk.letzter_lernlauf": "Una sessione di apprendimento o un controllo del passaggio era aperto, quindi le sessioni di apprendimento non sono state pulite del tutto.",
    "system.disk.letzter_fehler": "{n} errore/i, vedi il log.",
    "system.disk.belegung": "Cosa occupa lo spazio",
    "system.disk.gemessen": "misurato {zeit}",
    "system.disk.zeile.clips": "Cache dei clip",
    "system.disk.zeile.referenzen": "Dati di riferimento con archivi",
    "system.disk.zeile.papierkorb": "Cestino",
    "system.disk.zeile.lernlaeufe": "Sessioni di apprendimento",
    "system.disk.ungemessen": "non misurato",
    "system.ampel.ok": "OK",
    "system.ampel.check": "CONTROLLA",
    "system.drift.banner":
        "CONTROLLO ANTI-DERIVA IN ROSSO dopo l’ultima aggiunta di "
        "riferimenti:",
    "system.sync.titel": "Sincronizzazione con Frigate",
    "system.sync.knopf": "Apri la sincronizzazione Frigate",
    "system.sync.satz":
        "Apri la sincronizzazione Frigate per confrontare gli archivi e "
        "rivedere i trasferimenti. Questa pagina non esegue il confronto.",
    "system.qc.titel": "Rapporto controllo qualità",
    "system.qc.stand": "(aggiornato al {stand}, {tage} giorni)",
    "system.qc.kopf_gesicht": "con volto",
    "system.qc.kopf_bestaetigt": "confermati",
    "system.qc.kopf_quote": "quota finestra",
    # WIRD ZITIERT: setupwiz.restore.satz nennt diesen Titel wortgleich.
    "system.backup.titel": "Backup della configurazione",
    "system.backup.satz":
        "Scarica le impostazioni salvate in /data/config come un unico "
        "file JSON, oppure ripristinale da un file di questo tipo. Limite "
        "onesto: oggi si tratta della SCHEDA TELECAMERE (inclusi i suoi "
        "valori salvati); le soglie e i canali impostati solo in "
        "verifyd.yaml o tramite variabili d’ambiente NON sono in questo "
        "file. Persone apprese/riferimenti: usa il backup completo qui "
        "sotto.",
    "system.backup.knopf_download": "Scarica la configurazione",
    "system.backup.knopf_restore": "Ripristina da file…",
    "system.backup.careful": "Attenzione:",
    # {hinweis} = seit Tranche D der Schluessel system.backup.hinweis
    # (Konstante VISION_EXPORT_HINWEIS ist auf die Sprachschicht umgezogen).
    "system.backup.careful_config":
        "questo file {hinweis} (canali di notifica), "
        "in modo che un ripristino su un’altra macchina funzioni davvero.",
    "system.backup.restore_satz":
        "Il ripristino sovrascrive le impostazioni attuali (le precedenti "
        "restano come .bak) e riavvia il servizio.",
    "system.voll.titel": "Backup completo",
    "system.voll.satz":
        "Un unico archivio portabile con tutto ciò che hai insegnato a "
        "questa installazione: impostazioni, l’archivio dei volti di "
        "riferimento, i risultati delle sessioni di apprendimento, tutto "
        "il materiale del riconoscimento della persona (immagini, i tuoi "
        "giudizi di revisione, i modelli appresi) e il registro degli "
        "eventi. Pensato per il trasferimento su un’altra macchina. Limite "
        "onesto: la cache dei video e gli artefatti di analisi per evento "
        "NON sono inclusi — si ricostruiscono col tempo.",
    "system.voll.knopf_download": "Scarica il backup completo",
    "system.voll.knopf_restore": "Ripristina il backup completo…",
    "system.voll.careful": "questo archivio {hinweis}.",
    "system.voll.restore_satz":
        "Il ripristino sostituisce quelle parti (le precedenti restano in "
        "state/archiv/, non viene eliminato nulla) e riavvia il "
        "servizio. Caricare qualche centinaio di MB può richiedere un "
        "po’ — lascia la pagina aperta.",
    "system.live.titel": "Sentinelle live",
    "system.live.alerts": "Avvisi inviati oggi: {kanaele}",
    "system.live.stoerungen": "Segnalazioni di anomalia oggi: {n}",
    "system.live.knopf": "Apri le sentinelle live",
    "system.live.quelle":
        "Contati dal log dei messaggi del motore stesso — solo i "
        "messaggi realmente accettati da un canale. Gli avvisi delle "
        "sentinelle live sono separati dai contatori degli avvisi "
        "dell’analisi eventi nella pagina Oggi.",
    "system.write.titel": "Scrittura su Frigate",
    "system.write.satz":
        "suslik riscrive su Frigate o si limita a leggere? La sola "
        "lettura è l’impostazione predefinita sicura; attiva la scrittura "
        "solo per il funzionamento in parallelo (riconoscimento facciale "
        "di Frigate + suslik).",
    "system.write.aktuell": "Attuale:",
    "system.write.zustand_ro":
        "SOLA LETTURA — suslik non scrive su Frigate",
    "system.write.zustand_rw": "Scrittura dei nomi riconosciuti su Frigate (sub_labels)",
    "system.write.zustand_rw_sync": " + sincronizzazione dei riferimenti",
    "system.write.knopf_rw": "Attiva la scrittura",
    "system.write.knopf_ro": "Sola lettura",
    # WIRD ZITIERT: setupwiz.restore.satz — wortgleich mit nav.system.
    "system.titel": "Sistema",
    "system.tools.titel": "Strumenti",
    "system.docs.titel": "Documentazione",
    "system.docs.link": "Documentazione su GitHub",
    # --- webui/bausteine.py ---
    # Nur die gt_leiste-ANZEIGE-Texte; Speicherwerte und KAT_LABELS/
    # KAT_FARBE bleiben literal (§8.12/§8.13, s. en.py).
    "baustein.gt.fremd": "Estraneo",
    "baustein.gt.kein_mensch": "Nessuna persona",
    "baustein.gt.add": "aggiungi persona…",
    "baustein.gt.uebernehmen": "conferma questa proposta (tutte le persone indicate erano presenti)",
    "baustein.gt.fremd_titel": "c’era uno sconosciuto (può stare accanto ai nomi)",
    "baustein.gt.unklar_titel": "non sono sicuro — lascia aperto",
    "baustein.gt.kein_mensch_titel": "nessuna persona in questo evento (falso attivatore)",
    "baustein.gt.opak_titel": "un giudizio vecchio che non corrisponde più a nessuna persona nota — scegli ? o un nome per sostituirlo",
    # ---- Route-JS + Meldungen (Stufe 2, Tranche D) ----
    # Gattungen + Grenzen wie der en.py-Abschnittskommentar. Terminologie
    # begriffe_tabellen.md (IT): volto/passaggio/avviso/estraneo/esito/
    # corrispondenza; adopt -> acquisire, Lernlauf-run -> sessione,
    # trash -> cestino (js.person.loesch_frage), borderline -> al limite,
    # fair -> discreta (fair/okay-Glaettung wie Tranche C), candidate
    # list -> lista dei candidati (Sync-Bestand), pool -> volti estratti
    # (unbekannte.hinweis_reorg). Bar-Metapher der Wortstufen -> soglia
    # (Bestandston "soglia di decisione"). Teilnehmerlose Erfolgs-Toasts
    # partizip-zuerst, invariabel maskulin ("rimosso \"{person}\"" — Muster
    # "Eliminato \"X\"", umgeht die Genus-Falle bei Personennamen).
    # Muttersprachler-QS: Namen/Kennungen stehen in GERADEN DOPPEL-
    # Anfuehrungszeichen wie der IT-Bestand (js.unb.benennen_frage
    # "Assegnare a \"{person}\"?", js.person.loesch_frage) — die
    # EN-Einfachzeichen '…' und erst recht ’…’ lesen sich im Italienischen
    # als Apostroph-Tippfehler (’ ist hier ueberall l’ancora/un’immagine);
    # DE/ES/FR haben die EN-Zeichen ebenso auf ihre Konvention gedreht.
    # EN-"(s)"-Schluessel behalten ihre
    # Numerus-Marke als Bestands-Schraegform (immagine/i) — §8.18 laesst sie offen, und ein blosser
    # Plural erzeugt bei n=1 echtes Falschitalienisch.
    # --- routes/lernwizard.py (Zuweisungs-Flaeche + Sichtung) ---
    "lernwizard.zw.js_zaehl_mitte": " su ",
    "lernwizard.zw.js_zaehl_nach": " immagini selezionate",
    "lernanker.js.uebernimmt": "acquisizione…",
    "lernanker.js.tag_frage_vor":
        "Impostazioni cambiate dopo la denominazione:\n",
    "lernanker.js.tag_frage_nach":
        "\nAcquisire comunque con la selezione denominata?",
    "lernanker.js.weiter": "salvato — prossimo gruppo…",
    "lernanker.js.speichert": "salvataggio…",
    "lernanker.js.koll_vor": "\"",
    "lernanker.js.koll_mitte": "\" coincide con la persona esistente \"",
    "lernanker.js.koll_nach": "\" — aggiungerlo invece a quella persona?",
    "lernwizard.zw.js_gespeichert_vor": "salvato come ",
    "lernwizard.zw.js_gespeichert_nach": " — controllo delle immagini …",
    "lernwizard.sicht.js_fehl": "controllo fallito — ricarica per riprovare",
    "lernwizard.zw.js_verbergen":
        "Nascondi le altre {n} immagini controllate",
    "lernwizard.zw.js_zeigen": "Mostra tutte le {n} immagini controllate",
    # --- routes/qualitaet.py ---
    "qualitaet.galerie.js_gewaehlt": " selezionate",
    # --- routes/lernanker.py (nur dort) ---
    "lernanker.js.alle_fertig":
        "Tutti i gruppi completati — le immagini denominate ora contano "
        "per il riconoscimento.",
    # --- verifyd.py POST-Antworten (antwort.*, Nutzungs-Reihenfolge) ---
    "antwort.person_entfernt":
        "rimosso \"{person}\" ({n} set di riferimento archiviati — non è "
        "stato eliminato nulla)",
    "antwort.person_name_ungueltig": "nome non valido",
    "antwort.person_unbekannt": "persona sconosciuta",
    "antwort.person_name_belegt":
        "Esiste gi\u00e0 una persona con questo nome ({person}) — unire due persone \u00e8 previsto per una versione successiva.",
    "antwort.person_name_gleich": "nome invariato — nulla da fare",
    "antwort.person_name_reserviert": "questo nome \u00e8 riservato",
    "antwort.person_umbenennen_blockiert":
        "Rinomina non possibile adesso — in background \u00e8 in esecuzione: {jobs}. Attendi e riprova.",
    "antwort.person_umbenennen_laeuft": "rinomina \u2026",
    "antwort.person_umbenennen_laeuft_schon":
        "una persona \u00e8 gi\u00e0 in fase di rinomina",
    "antwort.pruefung_gestartet": "controllo avviato",
    "antwort.pruefung_laeuft":
        "controllo in corso: ricarica questa pagina tra circa un minuto",
    "antwort.ref_batch_weg": "{n} immagine/i rimossa/e",
    "antwort.reorg_los":
        "Riorganizzazione in corso (ricontrollo dei volti estratti + "
        "ricostruzione dei gruppi, 1-2 min, poi ricarica le pagine)",
    "antwort.reorg_laeuft": "Riorganizzazione già in corso — attendi",
    "antwort.paar_notiert":
        "annotato — questa coppia non verrà più proposta",
    "antwort.unbek_objekt": "segnato come non persona",
    "antwort.unbek_weg": "Questo gruppo non esiste più (nel frattempo unito o ripulito); la scheda viene rimossa.",
    "antwort.unbek_person": "di nuovo tra i visitatori",
    "antwort.unbek_gemergt": "{n} gruppi uniti in uno",
    # §8.11-Anhang an eine Fachschicht-msg (die Basis bleibt Grenze).
    "antwort.nachpruefung_anhang":
        " — ricontrollo in background degli eventi di questo passaggio",
    "antwort.sync_wieder": "{n} di nuovo nella lista dei candidati",
    "antwort.sync_auswahl": "{ab} deselezionate, {zu} ripristinate",
    "antwort.sync_laeuft":
        "una sincronizzazione è già in corso — attendi che finisca",
    "antwort.sync_readonly":
        "modalità sola lettura: la scrittura dei riferimenti verso "
        "Frigate è disattivata (vedi l’interruttore nella pagina Sistema)",
    "antwort.sync_nichts":
        "nessuna selezione — spunta almeno un’immagine",
    "antwort.frigate_url": "URL di Frigate: {fehler}",
    "antwort.sync_transfer": "trasferimento in corso ({n} selezionate)",
    "antwort.bruecke_hinzu": "{n} immagine/i aggiunta/e",
    "antwort.modell_laedt":
        "caricamento del modello di riconoscimento — qualche secondo …",
    "antwort.aufraeumen_gestartet": "Pulizia avviata, viene eseguita in background.",
    "antwort.aufraeumen_laeuft": "Una pulizia è già in corso.",
    "antwort.messen_gestartet": "Misurazione avviata, viene eseguita in background.",
    "antwort.messen_laeuft": "Una misurazione è già in corso.",
    "antwort.bruecke_nimmt": "il controllo sceglie {n} immagine/i",
    "antwort.bruecke_grenz_zusatz": " · {n} al limite mostrate senza spunta",
    "antwort.bruecke_nur_grenz":
        "niente di chiaramente utile — {n} immagine/i al limite tenuta/e "
        "da parte (identità sicura, qualità dell’immagine solo discreta); "
        "puoi comunque prenderle",
    "antwort.bruecke_nichts":
        "niente da prendere — nessuna nuova immagine utile in questo "
        "passaggio (va bene così)",
    # BN1 (bauplan_benennen.md, O807): vedi en.py.
    "antwort.bruecke_nicht_abgeholt":
        "non è stato possibile recuperare {k} di {n} evento/i ({grund}) — "
        "clicca di nuovo per riprovare",
    "antwort.bruecke_nicht_abgeholt_zusatz":
        " · non è stato possibile recuperare {k} di {n} evento/i "
        "({grund}) — clicca di nuovo per riprovare",
    "antwort.benennen_leer":
        "nessun nome assegnato — spunta almeno un'immagine di questo gruppo",
    "antwort.benennen_keins":
        "nessun nome assegnato — nessuna delle {n} immagini spuntate può essere adottata: {gruende}",
    "antwort.benennen_abgelehnt":
        " · {n} immagine/i non adottata/e: {gruende}",
    "antwort.benennen_grund_fremd":
        "{n} non in questo gruppo",
    "antwort.benennen_grund_altformat":
        "{n} salvata/e prima della nuova memorizzazione dei volti",
    "antwort.benennen_grund_ohne_norm":
        "{n} senza feature norm salvata",
    "antwort.benennen_grund_unter_latte":
        "{n} con feature norm sotto la soglia",
    "antwort.bruecke_undo": "{n} immagine/i rimossa/e di nuovo",
    # .521 mini raccolta: non si prende nulla e l'esecuzione è effimera — le
    # sue immagini spariscono subito e il clic successivo raccoglie di nuovo.
    "antwort.passernte_verworfen":
        "verifica scartata, le immagini non ci sono più — "
        "clicca di nuovo per una nuova verifica",
    # .524 Fix 11: annullamento sulla barra di avanzamento IN CORSO.
    "antwort.passernte_abgebrochen":
        "verifica annullata — {n} evento/i su {m} scartato/i; "
        "quello che è già in corso finisce, poi le immagini vengono rimosse",
    "antwort.passernte_abbruch_leer":
        "niente da annullare — questa verifica non è più in corso",
    "antwort.events_bereich":
        "il numero di eventi deve essere compreso tra 1 e {max}",
    "antwort.lernlauf_tag_ungueltig": "giorno non valido (YYYY-MM-DD)",
    # {phase} ist die interne Phasen-Kennung (sprachneutral, §8.19).
    "antwort.lernlauf_phase":
        "una sessione è già nella fase \"{phase}\" — interrompila prima",
    "antwort.lernlauf_unterbrochen":
        "la sessione precedente è stata interrotta: riprendila o interrompila prima nella pagina della sessione",
    "antwort.lernlauf_beschaeftigt":
        "la sessione precedente sta ancora completando l’evento corrente "
        "— riprova tra un attimo",
    "antwort.lernlauf_schreibfehler":
        "impossibile scrivere lo stato della sessione: {fehler}",
    "antwort.lernlauf_angelegt": "sessione creata",
    "antwort.lernlauf_abgebrochen":
        "interrotta — un evento in corso può ancora concludersi in "
        "background",
    # .509 Review: pulsante di annullamento senza stato della serie leggibile.
    "antwort.lernlauf_abbruch_leer":
        "al momento non è leggibile nessuno stato della serie — non è stato "
        "interrotto nulla; ricarica la pagina e riprova",
    # .509 Review: risposte del pulsante Riprendi (mostrate così come sono).
    "antwort.lernlauf_resume_unlesbar":
        "stato della serie illeggibile: {fehler}",
    "antwort.lernlauf_resume_keiner": "non c'è nessuna serie da riprendere",
    "antwort.lernlauf_resume_laeuft":
        "questa serie non è interrotta — non c'è nulla da riprendere",
    "antwort.lernlauf_resume_fremd":
        "la serie interrotta ormai è un'altra",
    "antwort.lernlauf_resume_aktiv":
        "una tappa di questa serie è ancora in corso",
    "antwort.lernlauf_resume_etappe":
        "questa serie non può riprendere dal punto in cui si è fermata",
    "antwort.lernlauf_resume_weg":
        "lo stato della serie è sparito durante la ripresa",
    "antwort.lernlauf_resume_ok": "ripresa in corso",
    "antwort.live_nichts": "niente da cambiare",
    "antwort.live_nachtests": "{n} test della sorgente vengono eseguiti automaticamente uno dopo l'altro; ogni sorvegliante parte appena il suo test riesce",
    "antwort.live_an": "sentinelle avviate: {ok}/{alle}",
    "antwort.live_aus": "sentinelle fermate: {ok}/{alle}",
    "antwort.restore_upload_fehlt": "caricamento mancante o troppo grande",
    "antwort.restore_upload_kaputt": "caricamento troncato",
    "antwort.backend_unbekannt": "backend sconosciuto \"{backend}\"",
    "antwort.kameras_fehlen":
        "telecamere di Frigate non disponibili: {fehler}",
    # Muttersprachler-QS: "Setup" = die Erst-Einrichtung (titel.setup
    # "Configurazione iniziale"), NICHT die Einstellungen — "Impostazioni
    # salvate" haette nach der Settings-Seite geklungen (impostazioni ist
    # das gebundene Wort fuer settings). Linie wie ES/DE/FR.
    "antwort.setup_gespeichert":
        "Configurazione iniziale salvata — riavvio in corso",
    "antwort.kameras_gespeichert":
        "{n} telecamere salvate — riavvio in corso",
    "antwort.prio_ungueltig":
        "telecamera \"{kamera}\": priorità non valida \"{wert}\" (consentiti: {erlaubt})",
    "antwort.name_ungueltig":
        "nome persona non valido (2-40 lettere, cifre, spazio, -)",
    "antwort.anker_unbekannt": "ancora sconosciuta",
    "antwort.anker_benannt":
        "denominato \"{name}\" — {n} immagini selezionate, acquisiscilo "
        "con il pulsante Acquisisci",
    "antwort.anker_nur_unadoptiert":
        "si possono scartare solo i gruppi senza immagini acquisite",
    "antwort.anker_verworfen":
        "eliminato — {n} immagini rimosse",
    "antwort.lauf_id_ungueltig": "ID della sessione non valido",
    "antwort.lauf_aktiv":
        "questa sessione è ancora attiva — interrompila prima",
    "antwort.lauf_nichts":
        "niente trovato per la sessione {lauf} — già eliminata?",
    "antwort.lauf_nur_einer":
        "niente da eliminare — c’è solo una sessione in archivio",
    "antwort.gruppe_unbekannt": "gruppo sconosciuto o chiuso",
    "antwort.sichtung_laeuft": "controllo delle immagini — qualche secondo …",
    "antwort.anker_unbenannt": "l’ancora non è denominata (o è sconosciuta)",
    "antwort.benennen_mismatch":
        "la tua selezione non corrisponde a nessuna immagine di questo "
        "gruppo — ricarica la pagina e rispunta le immagini",
    "antwort.adopt_nichts":
        "nessuna selezione — spunta almeno un’immagine da acquisire",
    "antwort.adopt_phantom":
        "la deduplicazione ha trovato solo riferimenti che non esistono "
        "più su disco — riprova l’acquisizione; se il problema persiste, "
        "segnalalo",
    "antwort.adopt_gedeckt":
        "già coperto — tutto ciò che hai selezionato ({n}) è quasi "
        "identico ai riferimenti esistenti di {person}; gruppo "
        "contrassegnato come acquisito, niente copiato",
    # §8.10-Plural-Split: frueher {'s' if n != 1} im f-String, jetzt t_n.
    "antwort.adopt_fertig.eins": "acquisito {n} riferimento per \"{person}\"",
    "antwort.adopt_fertig.viele":
        "acquisiti {n} riferimenti per \"{person}\"",
    "antwort.adopt_skip": ", {n} saltati perché quasi identici",
    "antwort.adopt_watchdog":
        " — controllo anti-deriva in corso (pagina Sistema)",
    "antwort.areas_gespeichert.eins": "{n} area salvata",
    "antwort.areas_gespeichert.viele": "{n} aree salvate",
    # text/plain-Antwort der /video- und /clip-Routen (Tranche-B-Rest).
    "antwort.clip_weg":
        "Video non più nella cache — conservazione {tage} giorni",
    # --- Konstante->Schluessel (Kennung/Anzeige-Trennung, Paket 3) ---
    # 3a: {hinweis}-Satz — muss in BEIDE Rahmen passen ("questo file …"
    # und "questo archivio …", danach der Konjunktiv-Rahmen "in modo che
    # … funzioni"); "trattalo" statt "tratta questo file", damit der
    # voll.careful-Rahmen (archivio) nicht bricht.
    "system.backup.hinweis":
        "contiene le tue chiavi API — trattalo come una password",
    # 3c: Kategorie-ANZEIGE (bausteine.kat_wort) — Meldetexte (verifyd
    # push, Stufe 4) lesen weiter KAT_LABELS englisch. "falso
    # rilevamento" statt "falso allarme" (allarme laut Tabelle gesperrt).
    "baustein.kat.erkannt": "Riconosciuto",
    "baustein.kat.fremd_verdacht": "Estraneo?",
    "baustein.kat.unbekannt_schwach": "Sconosciuto (debole)",
    "baustein.kat.fehler": "Errore",
    "baustein.kat.no_person":
        "Nessuna persona trovata (probabile falso rilevamento)",
    "baustein.kat.uebersprungen": "Saltato all’avvio",
    "baustein.kat.deckung": "Corrispondenza",
    "baustein.kat.widerspruch": "Conflitto",
    "baustein.kat.frigate_nur": "Solo Frigate",
    "baustein.kat.wir_nur": "Solo suslik",
    "baustein.kat.beide_unknown": "Entrambi sconosciuti",
    # Bauplan Fixes FX5: Akte-Zeile des Live-Waechters (bausteine.akte_kat_wort, akte_live_name).
    "baustein.akte.live_only": "Gestito dalla sentinella live",
    "baustein.akte.quelle_live": "Sentinella live",
    # 3d: Wortstufen-ANZEIGE (bausteine.stufe_wort), klein im Satzfluss
    # (event.ours_zeile "{person} — {stufe} (presente in {n} finestre)").
    "baustein.stufe.clear": "corrispondenza netta",
    "baustein.stufe.narrow": "appena sopra la soglia",
    "baustein.stufe.below": "sotto la soglia",
    "baustein.stufe.none": "nessuna corrispondenza",
    # ---- Anleitungen /hilfe (Stufe 3) ----
    # Zitat-Kopplungen wortgleich zum IT-Bestand gesetzt: Scegli le
    # telecamere (erkennung.live.knopf_kameras ohne " …"), Notifiche
    # (benachrichtigungen.titel), Sincronizzazione Frigate
    # (nav.sync_auswahl), Gestisci le persone / Registra volto / Registra
    # corpo (erkennung.*-Knoepfe),
    # Stato del modello (nav.person_modell), Apprendimento della persona
    # (nav.personlauf), Immagini del corpo (nav.person), Configurazione &rarr; Avanzate
    # (nav.bereich.configuration + nav.konfiguration), Sistema
    # (system.titel), Riesegui la procedura guidata iniziale
    # (konfiguration.knopf_setup). NOCH ENGLISCHE UI-Elemente englisch
    # zitiert (Anzeige==Kennung §8.2): Always / Only if no face /
    # If needed (Literale in routes/erkennung.py:152/153/190).
    "hilfe.live.titel": "Le sentinelle live, spiegate",
    "hilfe.live.satz1": """<p>Le sentinelle live guardano le tue telecamere nel momento in cui qualcosa
si muove. Quando una persona mette piede nella proprietà e il sistema conosce
già il volto, ricevi entro pochi secondi un avviso con il nome. Chi non viene
riconosciuto è segnalato come «Persona sconosciuta» quando per alcuni secondi
non si è più visto alcun volto. MQTT segnala subito il primo volto in
entrambi i casi.</p>""",
    "hilfe.live.satz2": """<p>Il nome in questa fase è una prima ipotesi. Il controllo approfondito
parte subito dopo, sulla registrazione, e ha l’ultima parola.</p>""",
    "hilfe.live.satz3": """<p>Le sentinelle live non dipendono da Frigate: non vengono attivate dagli
eventi di Frigate e funzionano in modo del tutto autonomo. Guardano
direttamente lo stream video, lo stream proxy di Frigate oppure quello della
telecamera stessa; lo scegli per ogni telecamera.</p>""",
    "hilfe.live.satz4": """<p>Con <b>Scegli le telecamere</b> decidi a quali assegnare una sentinella.
Ogni telecamera sorvegliata costa potenza di calcolo giorno e notte, quindi
comincia dove le persone arrivano davvero: vialetto, porta d’ingresso,
cancello. Potrai aggiungerne altre più avanti.</p>""",
    "hilfe.live.satz5": """<p>Spegnere qui una telecamera non cambia nulla nella registrazione. Frigate
continua a registrare come prima; l’interruttore decide solo se suslik
guarda subito l’immagine o aspetta la registrazione.</p>""",
    "hilfe.gesicht.titel": "Il riconoscimento facciale, spiegato",
    "hilfe.gesicht.satz1": """<p>È il percorso di base con cui suslik riconosce e apprende i volti. Ogni
passaggio registrato viene confrontato con i volti che hai insegnato al
sistema.</p>""",
    "hilfe.gesicht.satz2": """<p>L’insegnamento parte dalle tue telecamere: suslik accumula i volti che
vede, tu guardi le immagini e gli dici chi è chi. Più situazioni e pose
diverse ha visto di una persona, più diventa bravo: luce del giorno, sera,
con il cappello, senza cappello, di lato.</p>""",
    "hilfe.gesicht.satz3": """<p>Se Frigate conosce già dei volti, puoi importarli dalla pagina
Sincronizzazione Frigate. Il consiglio resta comunque di insegnare i volti
qui: l’apprendimento di suslik mette insieme molte pose e situazioni diverse
per ogni persona, e quei riferimenti danno risultati migliori in suslik
rispetto ai volti importati da Frigate. Ciò che insegni qui può tornare a
Frigate dalla pagina di sincronizzazione, se vuoi.</p>""",
    "hilfe.gesicht.satz4": """<p>Tutto resta sulla tua macchina. Nulla viene caricato da nessuna parte, e
dietro non c’è nessun servizio cloud.</p>""",
    "hilfe.gesicht.satz5": """<p>Quando un volto viene riconosciuto, o ne compare uno sconosciuto, suslik
può avvisarti direttamente: Pushover, Telegram o MQTT per le tue automazioni
di casa. Sulla pagina Notifiche scegli che cosa viene inviato e dove. Questi
avvisi sono propri di suslik e funzionano in modo del tutto indipendente da
Frigate; Frigate non ha bisogno di alcuna configurazione di notifica.</p>""",
    "hilfe.gesicht.satz6": """<p><b>Gestisci le persone</b> mostra tutti quelli che il sistema conosce e
ti permette di fare ordine. <b>Registra volto</b> avvia una sessione di
apprendimento per qualcuno di nuovo.</p>""",
    "hilfe.koerper.titel": "Il riconoscimento del corpo, spiegato",
    "hilfe.koerper.satz1": """<p>Alcuni passaggi non mostrano mai un volto utilizzabile: la persona guarda
altrove, porta un cappuccio o è troppo lontana. Il riconoscimento del corpo
copre questi casi. Riconosce le persone di casa dalla corporatura e dalla
postura, usando immagini della persona intera.</p>""",
    "hilfe.koerper.satz2": """<p>È fatto esattamente per questo caso: nessun volto utilizzabile, vuoi
comunque sapere chi era, e non vuoi consegnare le immagini a un modello di
AI esterno per scoprirlo.</p>""",
    "hilfe.koerper.satz3": "<p>Lavora con immagini del corpo tratte dai tuoi video. <b>Registra corpo</b> apre la pagina Immagini del corpo. Lì avvii l'apprendimento delle persone: ritaglia immagini del corpo da video in cui era visibile esattamente una persona e il suo volto è stato riconosciuto con certezza. Per impostazione predefinita, le nuove immagini contano solo dopo che le hai accettate.</p>",
    "hilfe.koerper.satz4": """<p>Con l’interruttore qui sopra decidi se e quando entra in funzione. <b>Only
if no face</b> significa che resta fermo a meno che il controllo del volto
non sia rimasto a mani vuote. <b>Always</b> significa che controlla ogni
passaggio. Spento significa che non entra mai in funzione.</p>""",
    "hilfe.faces_bekannt.titel": "Persone conosciute e registrazione, spiegate",
    "hilfe.faces_bekannt.satz1": """<p>Qui vedi ogni persona che il tuo sistema conosce &mdash; tocca un volto e
vedi tutte le immagini che ci sono dietro.</p>""",
    "hilfe.faces_bekannt.satz2": """<p>Una nuova persona non si insegna caricando una foto: viene appresa dalle
normali registrazioni delle telecamere. Nel corso della giornata il sistema
mette insieme immagini da angolazioni diverse, tu confermi chi è, e solo
dopo quel controllo un’immagine viene conservata.</p>""",
    "hilfe.faces_bekannt.satz3": """<p>Così ogni persona ottiene un piccolo insieme di immagini vere di tutti i
giorni &mdash; esattamente ciò che rende forte il riconoscimento, anche
quando qualcuno guarda altrove o porta un berretto.</p>""",
    "hilfe.faces_lernen.titel": "L’apprendimento, spiegato",
    "hilfe.faces_lernen.satz1": """<p>Mentre le telecamere girano, il sistema continua ad accumulare nuove
immagini delle persone che già conosce. Qui guardi che cosa si è accumulato
&mdash; basta farlo ogni pochi giorni.</p>""",
    "hilfe.faces_lernen.satz2": """<p>Confermi, correggi o scarti con un clic; nulla viene conservato senza di
te.</p>""",
    "hilfe.faces_lernen.satz3": """<p>Più immagini buone ha una persona, più viene riconosciuta in modo
affidabile &mdash; per questo l’apprendimento non si ferma mai del tutto,
diventa solo più raro.</p>""",
    "hilfe.faces_unbekannt.titel": "I visitatori sconosciuti, spiegati",
    "hilfe.faces_unbekannt.satz1": """<p>Alcune persone continuano a comparire senza che il sistema abbia un nome
per loro &mdash; il postino, un vicino, il giardiniere. Qui il sistema
riunisce questi sconosciuti ricorrenti e ti chiede: chi è?</p>""",
    "hilfe.faces_unbekannt.satz2": """<p>Dai loro un nome e da quel momento vengono riconosciuti come tutti gli
altri. Oppure lasciali sconosciuti di proposito &mdash; anche questa è una
decisione, e il sistema non continuerà a chiedere.</p>""",
    "hilfe.faces_qualitaet.titel": "Il controllo qualità, spiegato",
    "hilfe.faces_qualitaet.satz1": """<p>Col tempo si accumulano molte immagini, e non tutte aiutano il
riconoscimento &mdash; alcune sono sfocate, altre mostrano appena la
persona, e nel caso peggiore le immagini di due persone diverse si
somigliano così tanto che gli scambi sono dietro l’angolo.</p>""",
    "hilfe.faces_qualitaet.satz2": """<p>Questo controllo trova questi punti deboli prima che ti costino un
riconoscimento. Ricevi indicazioni concrete su quali immagini guardare
&mdash; nulla viene eliminato se non lo decidi tu.</p>""",
    "hilfe.faces_lernlauf.titel": "La sessione di apprendimento, spiegata",
    "hilfe.faces_lernlauf.satz1": """<p>Avvii una sessione; il sistema rilegge le tue registrazioni recenti ed
estrae i volti da solo.</p>""",
    "hilfe.faces_lernlauf.satz2":
        "<p>Li ordina in gruppi. Un gruppo deve essere una sola persona.</p>",
    "hilfe.faces_lernlauf.satz3": """<p>Dai un nome a ogni gruppo, oppure saltalo. È l’unico passo in cui servi
tu.</p>""",
    "hilfe.faces_lernlauf.satz4": """<p>Le immagini nominate diventano riferimenti e contano subito per il
riconoscimento. Ripeti ogni pochi giorni, oppure lascia che nel frattempo la
vista del giorno integri le persone conosciute.</p>""",
    "hilfe.zurueck.erkennung": "Torna a Riconoscimento",
    "hilfe.zurueck.faces": "Torna a Volti",
    "hilfe.zurueck.lernlauf": "Torna alla sessione di apprendimento",
    # ---- §8.1-Nachzuegler (Stufe 3): Inline-Markup-Prosa der Tranchen ----
    "setupwiz.backend.system_satz":
        "Se l’acceleratore entra davvero in funzione lo vedi confermato "
        "sulla pagina <b>Sistema</b> dopo l’avvio (suslik non ripiega mai "
        "in silenzio sulla CPU senza dirlo).",
    "setupwiz.fertig.wieder_satz":
        "Puoi rieseguire questa procedura guidata in qualsiasi momento da "
        "<b>Sistema → Riesegui la procedura guidata iniziale</b>.",
    # ---- Meldetexte (Stufe 4) --------------------------------------------
    # Push-/Telegram-Texte; Reihenfolge, Platzhalter und Abschnitts-Grenzen
    # exakt wie im en.py-Abschnitt (deutsche Alt-Meldetexte, Stoerungs-
    # Diagnosen, Schnell-Urteil und MQTT-Felder bleiben dort BEWUSST
    # draussen). Produktnamen (suslik/Frigate/Pushover/Telegram) und die
    # Waechter-Kennung {wache} bleiben wortgleich (§8.6 / Invariante §6).
    #
    # IT-Entscheide dieses Abschnitts:
    # - Genus-Falle bei Personennamen (kein Geschlecht bekannt). Die Regel
    #   "Partizip zuerst, invariabel maskulin" ist nach der
    #   Muttersprachler-QS GESCHAERFT: sie traegt nur, wo das Partizip ein
    #   ETIKETT vor dem Doppelpunkt ist ("riconosciuto dal corpo: {name}",
    #   "riconosciuto (in diretta, preliminare): {name}") — dort liest es
    #   sich als Schlagzeilen-Rubrik, dasselbe Muster wie die
    #   Erfolgs-Toasts oben ("rimosso \"{person}\"", s. Abschnitts-
    #   kommentar Tranche C/D). Steht das Partizip dagegen DIREKT am Namen
    #   im laufenden Satz, erwartet das Italienische Kongruenz
    #   ("confermato Anna" ist schlicht falsch) — der eine Fall
    #   (meldung.alert.bestaetigt) bindet das Genus deshalb an ein
    #   Substantiv: "persona confermata: {name}", wortgleich zu
    #   antwort.bruecke_grund_keine_events ("come persona confermata").
    #   Zweite Substantiv-Bindung: "la corrispondenza più vicina è {name}".
    # - Keine zwei Lineette in EINER Push-Zeile (Muttersprachler-QS): wo
    #   der RAHMEN schon eine setzt ("{kamera} — {urteil}", "niente da
    #   prendere — {grund}"), traegt der eingesetzte Teil einen
    #   Doppelpunkt statt einer zweiten Lineetta. Gleiche Entscheidung wie
    #   in es.py; die EN-Bauform bleibt inhaltlich unangetastet, nur die
    #   Interpunktion folgt dem italienischen Lesefluss.
    # - Die Wortstufe {wort} kommt uebersetzt aus baustein.stufe.*
    #   (core/vertrauen.label_sprachig) — hier steht sie nie als Literal.
    # - Bestands-Kopplungen (Muttersprachler-QS): "presente in {n}
    #   finestra/e" nach event.ours_zeile · "riconoscimento della persona,
    #   non del volto" WORTGLEICH zu personwizard.modell.live_hinweis ·
    #   disturbance -> anomalia (system.live.stoerungen) · verdict ->
    #   esito · cosine -> coseno · score -> punteggio · test -> prova
    #   (Knopf "Prova Pushover") · "volto utilizzabile" wie die
    #   Kategorien-Erklaerungen · niente da prendere wie bruecke_nichts.
    # - Numerus: EN-"(s)"-Formen bleiben Bestands-Schraegform (volto/i,
    #   immagine/i, confronto/i, evento/i), echte t_n-Paare bekommen echte
    #   Formen (volto/volti). EN-Klarplurale bekommen die Schraegform NUR
    #   dort, wo n=1 im Code wirklich erreichbar ist (win3s/win_min,
    #   feuer_ab) — "rilevamenti coerenti" bleibt Plural, weil
    #   core.livewache.NAME_STIMMEN fest 2 ist.
    "meldung.titel.kategorie": "suslik: {wort}",
    # "finestra/e": {n} ist win3s und kann 1 sein (win_min ab 1 einstellbar,
    # verifyd Feld-Grenzen) — Anlehnung an event.ours_zeile, die dort mit
    # t_n echte Formen hat.
    "meldung.alert.bestaetigt":
        "persona confermata: {name} ({wort}, presente in {n} finestra/e)",
    # Doppelpunkt statt Lineetta: der Rahmen meldung.alert.satz setzt schon
    # eine ("{kamera} — {urteil}") — s. Abschnittskommentar.
    "meldung.alert.keiner_naechster":
        "nessuna conferma: la corrispondenza più vicina è {name} ({wort})",
    "meldung.alert.keiner_ohne_gesicht":
        "nessuna conferma: nessun volto utilizzabile",
    "meldung.alert.satz":
        "{kamera} — {urteil}. Frigate ha visto: {label}. {gesichter}",
    "meldung.alert.gesichter.eins": "{n} volto in questo evento.",
    "meldung.alert.gesichter.viele": "{n} volti in questo evento.",
    # Reine Zahlenzeile: "cos" ist auch im Italienischen die Kurzform von
    # coseno — nichts zu uebersetzen.
    "meldung.alert.zahl": "[Frigate {score} (= cos {cos}) | {unsere}]",
    # Push-Titel kurz und im Bau der Kategorie-Zeile oben ("suslik: …").
    # "riconoscimento persona" war eine Substantiv-Reihung nach englischem
    # Muster (Muttersprachler-QS): das Italienische baut sie nur mit Plural
    # ("riconoscimento volti/targhe"), im Singular klingt sie wie ein
    # halbuebersetztes Label. "dal corpo" sagt zugleich, WELCHER Weg
    # gefeuert hat — derselbe Wortlaut wie im Meldesatz darunter.
    "meldung.person.titel": "suslik: riconoscimento dal corpo",
    # Die Klammer-Notiz WORTGLEICH zu personwizard.modell.live_hinweis
    # ("Gli avvisi portano la nota …") — die UI verspricht genau sie.
    # "evento/i": feuer_ab ist ein freies Feld und kann 1 sein.
    "meldung.person.satz":
        "riconosciuto dal corpo: {name} (riconoscimento della persona, "
        "non del volto) — {wort}, {n} evento/i a supporto",
    "meldung.person.wort_ersatz": "corrispondenza",
    "meldung.person.zahl": "[punteggio {score}]",
    "meldung.koerper.satz": "{name} riconosciuto ({kamera}, {zeit}) – {zusatz}",
    "meldung.koerper.telegram": "{kamera}\n{name} alle {zeit}, {zusatz} (suslik)",
    "meldung.wache.titel_unbekannt": "Persona sconosciuta su {kamera}",
    "meldung.wache.titel_stoerung": "{wache} {kamera}: anomalia",
    "meldung.wache.caption": "{wache} {kamera}: {text}",
    # PW2 (Bauplan push_melden, E13): Zeilen fuer Pushover-Titel und Telegram-Beschriftung des Waechters.
    "meldung.wache.titel_erkannt": "Volto di {name} riconosciuto su {kamera}",
    "meldung.wache.titel_namen": "Volti di {erste} e {letzter} riconosciuti su {kamera}",
    "meldung.wache.nicht_erkannt": "non riconosciuta",
    # ---- Today .412 (T1) ----
    "heute.nav.gestern": "ieri",
    "heute.nav.zurueck": "giorno precedente",
    "heute.nav.vor": "giorno successivo",
    "heute.nav.keine_zukunft": "nessun giorno futuro",
    "heute.nav.heute": "torna a oggi",
    "heute.laeuft": "in corso",
    "heute.block.laeuft": "passaggio in corso — gli eventi vengono analizzati alla fine e compaiono qui",
    "heute.unbek.titel": "Sconosciuti",
    "heute.unbek.vorher": "vista {n}× prima",
    "heute.unbek.erstmals": "prima volta qui",
    "heute.unbek.fremder": "estraneo confermato",
    "heute.unbek.link_title": "Apri questo passaggio",
    "heute.akt.aendern": "Modifica",
    "heute.akt.pruefen": "Verifica",
    "heute.akt.benennen": "Assegna nome",
    "heute.akt.ansehen": "Vedi",
    "heute.kanal.satz": "Nessun canale di avviso ancora configurato — i riconoscimenti compaiono qui, ma nulla ti avviserà.",
    "heute.kanal.link": "Configurane uno in Notifiche.",
    "heute.fuss.passes.eins": "{n} passaggio in questo giorno.",
    "heute.fuss.passes.viele": "{n} passaggi in questo giorno.",
    "heute.fuss.link": "Vedi passaggi e numeri",
    "heute.neben.area": "Vista area {area}: passaggi che hanno toccato quest'area (ciascuno mostrato per intero); i conteggi degli eventi coprono solo le sue telecamere",
    "heute.neben.unbek.eins": "{n} persona sconosciuta",
    "heute.neben.unbek.viele": "{n} persone sconosciute",
    "heute.neben.aehnlich.eins": "{n} persona probabilmente riconosciuta",
    "heute.neben.aehnlich.viele": "{n} persone probabilmente riconosciute",
    "heute.neben.ohne.eins": "{n} passaggio senza nessuno riconosciuto",
    "heute.neben.ohne.viele": "{n} passaggi senza nessuno riconosciuto",
    "heute.neben.keine": "nessuno sconosciuto",
    "heute.neben.archiv.eins": "{n} in più in un gruppo archiviato",
    "heute.neben.archiv.viele": "{n} in più in gruppi archiviati",
    "heute.neben.nebenbei.eins": "{n} evento senza corrispondenza in passaggi riconosciuti",
    "heute.neben.nebenbei.viele": "{n} eventi senza corrispondenza in passaggi riconosciuti",
    "heute.liste.cnt": "prima i più recenti · un clic apre le telecamere",
    "heute.liste.cnt_laeuft": "prima i più recenti · un passaggio in corso si aggiorna da solo",
    "heute.pass.seit": "da {zeit}",
    "heute.pass.bisher.eins": "{n} evento finora",
    "heute.pass.bisher.viele": "{n} eventi finora",
    "heute.pass.events.eins": "{n} evento",
    "heute.pass.events.viele": "{n} eventi",
    "heute.pass.dauer": "{m} min · {ev}",
    "heute.pass.erkennt": "identificazione…",
    "heute.pass.kein_gesicht.eins": "nessun volto utilizzabile in questo passaggio ({n} evento)",
    "heute.pass.kein_gesicht.viele": "nessun volto utilizzabile in questo passaggio ({n} eventi)",
    "heute.pass.niemand": "nessuna persona nota",
    "heute.pass.ohne.eins": "{n} senza corrispondenza",
    "heute.pass.ohne.viele": "{n} senza corrispondenza",
    "heute.pass.plus_ohne": "+{n} senza corrispondenza",
    "heute.pass.alle": "tutti riconosciuti",
    "heute.pass.via_koerper": "tramite riconoscimento della persona, senza volto",
    "heute.pass.via_beides": "tramite volto + persona",
    "heute.pass.via_gesicht": "tramite volto",
    "heute.pass.hinweis_koerper": "indizio del riconoscimento della persona (sotto la regola dei supporti)",
    "heute.pass.kameras.eins": "{n} telecamera",
    "heute.pass.kameras.viele": "{n} telecamere",
    "heute.pass.nur_bewegung": "solo movimento, nessun volto",
    "heute.pass.video": "video",
    "heute.pass.video_title": "miglior clip di questa telecamera",
    "heute.notiz.bewegung.eins": "{n} passaggio di solo movimento senza volto è nascosto; tutti sono elencati in Eventi.",
    "heute.notiz.bewegung.viele": "{n} passaggi di solo movimento senza volto sono nascosti; tutti sono elencati in Eventi.",
    "heute.notiz.fehldetektion.eins": "{n} rilevamento filtrato come non volto (firma di oggetto statico) — giudizi invariati.",
    "heute.notiz.fehldetektion.viele": "{n} rilevamenti filtrati come non volti (firma di oggetto statico) — giudizi invariati.",
    "heute.notiz.fehltrigger.eins": "{n} evento classificato come probabile falso allarme (nessuna persona trovata): {je}.",
    "heute.notiz.fehltrigger.viele": "{n} eventi classificati come probabili falsi allarmi (nessuna persona trovata): {je}.",
    "heute.block.personen": "Riconosciuti",
    "heute.block.personen_cnt.eins": "{n} persona · per ultimo avvistamento",
    "heute.block.personen_cnt.viele": "{n} persone · per ultimo avvistamento",
    "heute.person.bestaetigt": "prima–ultima conferma {von}–{bis}",
    "heute.person.bestaetigt_einmal": "confermata {zeit}",
    "heute.person.seit": "confermata dalle {zeit}",
    "heute.person.passes.eins": "{n} passaggio",
    "heute.person.passes.viele": "{n} passaggi",
    "heute.person.auftritte.eins": "{n} comparsa",
    "heute.person.auftritte.viele": "{n} comparse",
    "heute.person.zuletzt": "vista l'ultima volta {kamera} {zeit}",
    "heute.person.live": "in diretta",
    "heute.person.live_title": "nominata solo da un osservatore in diretta (avviso con nome dopo più riscontri) — nessun passaggio confermato",
    "heute.person.live_link": "vai all'avviso in diretta {zeit} · {kamera}",
    "heute.person.mehr": "tutte le {n} persone ({m} in più)",
    "heute.unbek.cnt.eins": "{n} persona · per ultimo avvistamento",
    "heute.unbek.cnt.viele": "{n} persone · per ultimo avvistamento",
    "heute.unbek.gesehen": "vista {von}–{bis}",
    "heute.unbek.gesehen_einmal": "vista {zeit}",
    "heute.waechter.name": "Persona sconosciuta",
    "heute.waechter.live_title": "segnalata da un osservatore in diretta come persona sconosciuta — senza identità, qui non si può assegnare un nome",
    "heute.waechter.cnt.eins": "{n} avviso dell'osservatore in diretta",
    "heute.waechter.cnt.viele": "{n} avvisi dell'osservatore in diretta",
    "heute.waechter.mehr": "tutti i {n} avvisi ({m} in più)",
    "heute.anw.dauer": "presente circa {h} h",
    "heute.anw.title": "presenza per ora, tutte le telecamere — rosso: presenza confermata, chiaro con bordo rosso: tramite riconoscimento della persona, verde: sistema attivo, nessuno visto",
    "heute.anw.title_gesamt": "presenza per ora — tutte le telecamere, senza il filtro della vista per area",
    "heute.anw.zelle": "{zeit} · {zustand}",
    "heute.pass.mehr_kameras": "tutte le {n} telecamere ({m} in più)",
    "heute.pass.live": "in diretta",
    "heute.pass.live_title": "un osservatore in diretta ha segnalato un nome durante questo passaggio",
    "heute.rand.personen": "Persone riconosciute",
    "heute.rand.personen_title": "persone con almeno una conferma in questo giorno — giudizi del worker e nomi dell'osservatore in diretta",
    "heute.rand.passes": "Passaggi",
    "heute.rand.passes_title": "passaggi: eventi raggruppati per tempo e luogo; i passaggi di solo movimento non contano",
    "heute.rand.events": "Eventi analizzati",
    "heute.rand.events_title": "eventi analizzati in questo giorno, telecamere della vista attuale",
    "heute.rand.gesicht": "Tasso di rilevamento",
    "heute.rand.gesicht_title": "{n} di {m} eventi analizzati con almeno un volto verificato (rilevamenti errati filtrati), telecamere della vista attuale",
    "heute.rand.unbek_title": "identità sconosciute del pool con supporto in questo giorno; senza dati del pool: passaggi senza nessun riconoscimento",
    "heute.aehnlich.titel": "Probabilmente riconosciuti",
    "heute.aehnlich.cnt.eins": "{n} persona",
    "heute.aehnlich.cnt.viele": "{n} persone",
    "heute.aehnlich.zu": "probabilmente {person}",
    "heute.aehnlich.ident": "{uid} · mediana {median} · distacco {abstand}",
    "heute.aehnlich.fehler": "L'ultimo controllo delle persone probabilmente riconosciute non è riuscito (errore) — i gruppi mostrati qui possono essere non aggiornati. Dettagli nel log e in /health.",
    "heute.aehnlich.nein": "non {person}",
    "heute.aehnlich.nein_zurueck": "annulla",
    "heute.aehnlich.antwort_nein": "non {person} — il gruppo torna tra gli Sconosciuti",
    "heute.aehnlich.antwort_zurueck": "giudizio «non {person}» annullato — il prossimo controllo (entro un minuto) può di nuovo assegnare il gruppo",
    "heute.aehnlich.titel_lauf": "probabilmente {person} — passaggio",
    "heute.aehnlich.sammel": "simile a {person}",
    "heute.aehnlich.sammel_hinweis": "Volti raccolti simili a {person}. Spunta dei volti per assegnarli a {person} o per toglierli come non {person} (diventano un nuovo sconosciuto).",
    "heute.aehnlich.sammel_nein_teil": "Non {person} — i {n} spuntati",
    "heute.aehnlich.sammel_abgelehnt": "Non possibile per «simile a {person}» — qui si possono solo assegnare volti spuntati o toglierli come non {person}.",
    "heute.aehnlich.antwort_sammel_nein": "{n} volto/i tolto/i come {name} con il giudizio «non {person}»",
    "meldung.wache.name_satz":
        "riconosciuto (in diretta, preliminare): {name} ({wort}, {n} "
        "rilevamenti coerenti)",
    "meldung.wache.name_zahl": "[coseno {cos}]",
    "meldung.wache.funde.eins": "{n} volto in {sek} s",
    "meldung.wache.funde.viele": "{n} volti in {sek} s",
    "meldung.wache.funde_zahl": "(punteggio {score}, {ms} ms)",
    "meldung.video_ersatz.satz":
        "(video non disponibile — invio dell’immagine)",
    "meldung.test.satz": "Notifica di prova da suslik ✓",
    # ---- D1: ehrliche Begruendung der Pass-Pruefung ----------------------
    # Satzteile mit kleinem Anfangswort: sie haengen hinter "niente da
    # prendere — " (bruecke_nichts_grund) oder hinter dem Grenzfall-Satz
    # (bruecke_grund_zusatz). Zahlen und Schwellen kommen fertig aus der
    # Diagnose — hier steht KEINE Schwelle als Literal, nur ihr Platzhalter.
    # zu_klein und kein_crop numerus-fest gebaut ("…, nessuno raggiunge/ha",
    # Verb im Singular), damit die Aussage auch bei n=1 heil bleibt; die
    # uebrigen Zweige spiegeln die EN-Bauform samt ihrer n=1-Unschaerfe
    # ("1 of the checked face(s) ARE …") — Glaettung waere eine bewusste
    # EN-Textaenderung, nie eine stille Abweichung der Uebersetzung.
    # Interpunktion: die Zahlen-Nachsaetze haengen an einem DOPPELPUNKT,
    # nicht an einer zweiten Lineetta — der Rahmen "niente da prendere — "
    # bringt seine schon mit (Muttersprachler-QS, s. Abschnittskommentar).
    "antwort.bruecke_nichts_grund": "niente da prendere — {grund}",
    "antwort.bruecke_grund_zusatz": " · {grund}",
    "antwort.bruecke_grund_zu_klein":
        "{n} volto/i misurato/i in questo passaggio, nessuno raggiunge la "
        "dimensione minima: il più grande {kante} px, ne servono "
        "{min_kante} px",
    # "ne serve almeno": das blosse "ne serve {unscharf_max}" liess die
    # Schwelle in der Luft haengen (Muttersprachler-QS) — "almeno" macht
    # aus der Zahl eine Untergrenze, wie es "ne servono … px" oben schon
    # tut.
    "antwort.bruecke_grund_zu_unscharf":
        "{n} volto/i in questo passaggio troppo sfocato/i per un "
        "riferimento: nitidezza migliore {sharp}, ne serve almeno "
        "{unscharf_max}",
    "antwort.bruecke_grund_kein_gesicht":
        "nessun volto misurabile su {n} immagine/i controllata/e in questo "
        "passaggio",
    "antwort.bruecke_grund_gedeckt":
        "{n} dei volti controllati sono quasi identici ai riferimenti che "
        "{person} ha già",
    "antwort.bruecke_grund_fremd_naeher":
        "{n} dei volti controllati somigliano più a qualcun altro che a "
        "{person}",
    "antwort.bruecke_grund_id_unsicher":
        "{n} dei volti controllati non erano chiaramente {person}",
    "antwort.bruecke_grund_beides_schwach":
        "{n} dei volti controllati erano deboli su entrambi i fronti: "
        "qualità dell’immagine e identità",
    "antwort.bruecke_grund_kein_crop":
        "{n} evento/i in questo passaggio, nessuno ha un ritaglio di volto "
        "da controllare",
    "antwort.bruecke_grund_keine_events":
        "nessun evento di questo passaggio indica {person} come persona "
        "confermata o come miglior corrispondenza",
    "antwort.bruecke_grund_keine_referenzen":
        "{person} non ha ancora immagini di riferimento per il confronto",
    "antwort.einspielen.frigate_fehlt":
        "In questa installazione non è configurato nessun frigate_url",
    # --------------------------------------------- routes/systemstat ---
    "systemstat.titel": "Carico del sistema",
    "systemstat.sub":
        "Carico complessivo di questa macchina. Una nuova misura ogni "
        "{takt} secondi, conservate {stunden} ore. Qui non c\u2019è una "
        "ripartizione per processo: Frigate gira in un container proprio e "
        "da questa parte la sua quota non è nominabile. Ciò che questo "
        "hardware non riesce a misurare lo dice, invece di mostrare uno "
        "zero.",
    "systemstat.sub_live":
        "Carico complessivo di questa macchina. Live: una nuova misura ogni "
        "{takt} secondi; lo storico conserva una misura ogni {ring} secondi "
        "per {stunden} ore. Qui non c’è una ripartizione per processo: "
        "Frigate gira in un container proprio e da questa parte la sua "
        "quota non è nominabile. Ciò che questo hardware non riesce a "
        "misurare lo dice, invece di mostrare uno zero.",
    "systemstat.leer.titel": "Ancora nessuna misura.",
    "systemstat.leer.hinweis":
        "La prima riga viene scritta circa {takt} secondi dopo l\u2019avvio "
        "del servizio. I valori che richiedono due misure (CPU, NPU, GPU) "
        "arrivano un giro più tardi.",
    "systemstat.block.hardware": "Hardware",
    "systemstat.block.erkennung": "Riconoscimento",
    "systemstat.block.live": "Live",
    "systemstat.nicht_verfuegbar": "non disponibile",
    "systemstat.kein_prozent": "nessuna percentuale",
    "systemstat.verlauf.leer": "ancora nessuno storico",
    "systemstat.verlauf.aria": "l\u2019ultima ora",
    "systemstat.cpu.anzahl": "Core",
    "systemstat.cpu.kerne": "per core, adesso",
    "systemstat.kachel.platte": "Disco",
    "systemstat.ram.genutzt": "In uso",
    "systemstat.ram.grafik": "Grafica (RAM condivisa)",
    "systemstat.ram.prozesse": "Processi",
    "systemstat.ram.limit": "Limite",
    "systemstat.ram.dateicache": "Cache dei file",
    "systemstat.ram.dateicache_hinweis":
        "trattenuta dal kernel per accedere più in fretta ai clip e rilasciata "
        "appena serve memoria — non è una perdita né un errore",
    "systemstat.ram.belegt": "processi + grafica, senza cache dei file",
    "systemstat.ram.anteil": "Del limite, cache inclusa",
    "systemstat.ram.anteil_hinweis":
        "la vista di docker stats: processi + grafica + cache dei file rispetto al limite",
    "systemstat.platte.frei": "Libero",
    "systemstat.platte.gesamt": "Totale",
    "systemstat.platte.cache": "Cache dei clip / tetto",
    "systemstat.platte.frei_min": "Tenere libero",
    "systemstat.gpu.engine": "Motore più carico",
    "systemstat.gpu.speicher": "Memoria",
    "systemstat.gpu.temperatur": "Temperatura",
    "systemstat.gpu_eigen.titel": "GPU (quota di suslik)",
    "systemstat.gpu.gesamt": "Scheda intera",
    "systemstat.gpu_eigen.zeile": "quota di suslik",
    "systemstat.kachel.worker": "Processo di analisi",
    "systemstat.worker.laeuft": "in esecuzione",
    "systemstat.worker.ruht": "fermo, parte quando serve",
    "systemstat.worker.tode": "riavvii in 24 h",
    "systemstat.worker.zuletzt": "Ultima morte",
    "systemstat.worker.ursache": "Ultima causa",
    "systemstat.kachel.durchsatz": "Portata",
    "systemstat.durchsatz.tag": "Ultime 24 h",
    "systemstat.durchsatz.dauer": "Durata media",
    "systemstat.kachel.queue": "Coda eventi",
    "systemstat.queue.aeltester": "piu vecchio in attesa",
    "systemstat.queue.spur": "corsia di invio (aperti · inviati · errori)",
    "systemstat.queue.poll": "modalità polling",
    "systemstat.queue.poll_hinweis":
        "gli eventi arrivano direttamente dalla scansione, qui non attende nulla — vedi Arretrato",
    "systemstat.kachel.frigate": "Tempo di risposta di Frigate",
    "systemstat.frigate.mittel": "media ultimo minuto",
    "systemstat.frigate.max": "il più lento nell'ultimo minuto",
    "systemstat.frigate.anfragen": "richieste ultimo minuto",
    "systemstat.kachel.rueckstau": "Arretrato",
    "systemstat.rueckstau.stand": "Accodati · in attesa · in analisi",
    "systemstat.rueckstau.stand_wert": "{gesamt} · {schlange} · {arbeit}",
    "systemstat.rueckstau.fenster": "Finestra retrospettiva",
    "systemstat.rueckstau.stufe": "Arretrato {stufe}",
    "systemstat.rueckstau.stufe_wert": "{n} · più vecchio {alter} s",
    "systemstat.rueckstau.koerper_min": "{n} · più vecchio {alter} min",
    "systemstat.rueckstau.koerper_h": "{n} · più vecchio {alter} h",
    "systemstat.kachel.live": "Motore live",
    "systemstat.live.waechter": "Guardie attive",
    "systemstat.live.supervisor": "Supervisore",
    "systemstat.stand":
        "Misurato alle {zeit}. La pagina si ricarica da sola.",
    "systemstat.stand_live": "Misurato alle {zeit}. Live: una nuova misura ogni {takt} secondi.",
    "systemstat.live_knopf": "Live",
    "systemstat.live_knopf.an": "Live · {rest} min",
    "systemstat.live_knopf.tip_aus":
        "Ricarica ogni {takt} secondi per al massimo {minuten} minuti, poi torna "
        "al ritmo normale. Anche lasciare la pagina lo termina.",
    "systemstat.live_knopf.tip_an":
        "Ancora circa {rest} minuti in live. Un clic lo ferma subito.",
    "systemstat.grund.erster_lauf":
        "in attesa della seconda misura \u2014 questo numero è la "
        "differenza fra due misure",
    "systemstat.grund.kein_geraet":
        "in questa macchina non c\u2019è un dispositivo del genere",
    "systemstat.grund.kein_zaehler":
        "il dispositivo c\u2019è, ma il suo driver non pubblica alcun "
        "contatore di utilizzo",
    "systemstat.grund.gesperrt":
        "il contatore esiste, ma questo container non può leggerlo (gli "
        "eventi di prestazione del kernel richiedono permessi aggiuntivi)",
    "systemstat.grund.werkzeug_fehlt":
        "lo strumento di interrogazione di questo dispositivo non è in "
        "questa immagine",
    "systemstat.grund.werkzeug_nicht_eingebunden":
        "nvidia-smi non è stato integrato in questo container; il runtime NVIDIA lo aggiunge "
        "quando la scheda viene passata con capabilities: [gpu] o --gpus all",
    "systemstat.grund.nicht_lesbar": "questa fonte non si è potuta leggere",
    "systemstat.grund.kein_limit":
        "per questo container non è impostato alcun limite di memoria, "
        "quindi non c\u2019è una percentuale da mostrare",
    "systemstat.grund.kein_dienst":
        "questo numero lo conosce solo il servizio in esecuzione",
    "systemstat.grund.keine_anfragen":
        "dall'avvio di questo servizio non è ancora partita nessuna "
        "richiesta verso Frigate",
    # --- routes/anwesenheit.py (.409, Anwesenheitsseite) ---
    "anwesenheit.titel": "Presenza",
    "anwesenheit.knopf": "Presenza",
    "anwesenheit.knopf_tip": "Presenza: chi è stato visto sulla proprietà, quarto d'ora per quarto d'ora",
    "anwesenheit.kopf_satz": "Una riga per persona, la giornata in celle da un quarto d'ora. Rosso = presenza confermata in quel quarto d'ora (analisi degli eventi o sorvegliante live, mostrata una sola volta). Con un riconoscimento prudente solo poche celle diventano rosse: è normale, non un errore.",
    "anwesenheit.seit": "Registrazione dal {datum}.",
    "anwesenheit.fenster_auto": "Finestra diurna {von}–{bis}, calcolata automaticamente dagli avvistamenti degli ultimi {tage} giorni; le ore esterne sono una cella per ora.",
    "anwesenheit.fenster_werk": "Finestra diurna {von}–{bis} (valore di fabbrica finché non ci sono almeno {n} avvistamenti); le ore esterne sono una cella per ora.",
    "anwesenheit.fenster_fest": "Finestra diurna {von}–{bis}, impostata fissa nelle Impostazioni; le ore esterne sono una cella per ora.",
    "anwesenheit.sicht_label": "Vista",
    "anwesenheit.sicht_alle": "Tutte",
    "anwesenheit.sicht_kamera": "Telecamera",
    "anwesenheit.sicht_area": "Area",
    "anwesenheit.sicht_kamera_leer": "Nessuna telecamera è ancora stata analizzata",
    "anwesenheit.sicht_area_leer": "Nessuna area definita: creale in «Aree»",
    "anwesenheit.nacht": "notte",
    "anwesenheit.legende_da": "presenza confermata",
    "anwesenheit.legende_weg": "sistema in funzione, nessuno confermato",
    "anwesenheit.legende_leer": "il servizio non era in funzione",
    "anwesenheit.legende_teil": "in funzione, alcuni eventi non analizzati",
    "anwesenheit.legende_jetzt": "adesso",
    "anwesenheit.legende_satz":
        "Il bianco significa una cosa sola: il servizio non era in funzione in quel momento. Di notte una cella copre "
        "quattro quarti d'ora. Senza presenza registrata è bianca non appena il servizio non era in funzione in uno di "
        "essi. Una cella verde con un angolo tagliato indica che il servizio era in funzione ma alcuni eventi non sono "
        "stati analizzati: passa il mouse per vedere i numeri.",
    "anwesenheit.zaehler": "{zeilen} marcature lette, {kaputt} righe danneggiate saltate.",
    "anwesenheit.gekappt": "Il file del giorno supera il limite di lettura; è stata letta solo la parte finale.",
    "anwesenheit.nie": "Non visti in questa vista: {namen}",
    "anwesenheit.alle_leisten": "mostra tutte le persone come righe",
    "anwesenheit.leer_personen": "Ancora nessuna persona conosciuta",
    "anwesenheit.leer_personen_hinweis": "Le righe compaiono appena vengono apprese delle persone (in «Conosciuti»).",
    "anwesenheit.keine_aufzeichnung": "Nessuna registrazione per questo giorno.",
    "anwesenheit.tip_da": "{zeit} · {kameras} · {quelle}",
    "anwesenheit.tip_weg": "{zeit} · sistema in funzione, nessuno confermato",
    "anwesenheit.tip_weg_teil": "{zeit} · sistema in funzione, nessuno confermato · {gelungen} eventi analizzati, {luecken} no",
    "anwesenheit.tip_leer": "{zeit} · il servizio non era in funzione",
    "anwesenheit.tip_zukunft": "{zeit} · non ancora",
    "anwesenheit.quelle_worker": "analisi degli eventi",
    "anwesenheit.quelle_live": "sorvegliante live",
    "anwesenheit.quelle_beide": "sorvegliante live e analisi degli eventi",
    "anwesenheit.quelle_koerper": "riconoscimento della persona",
    "anwesenheit.nav.heute": "Oggi",
    "anwesenheit.nav.gestern": "ieri",
    "anwesenheit.nav.attr_vortag": "giorno precedente",
    "anwesenheit.nav.attr_folgetag": "giorno successivo",
    "anwesenheit.nav.attr_kein_morgen": "nessun giorno futuro",
    "anwesenheit.nav.attr_kein_frueher": "nessuna registrazione precedente",
    "anwesenheit.nav.zurueck_heute": "torna a oggi",
    "anwesenheit.zeile_niemand": "nessuno",

    # ------------------------------------------------------ routes/gpu ---
    "gpu.titel": "Scheda grafica",
    "gpu.speicher_gesamt": "di memoria grafica",
    "gpu.keine_karte": "Nessuna scheda grafica in uso.",
    "gpu.keine_karte_cpu": "Il riconoscimento gira sul processore. Funziona, ma è circa sei volte più lento per analisi, e un secondo thread di calcolo lì non serve: il processore usa già tutti i suoi core per uno.",
    "gpu.balken.speicher": "Memoria",
    "gpu.balken.rechenzeit": "Tempo di calcolo",
    "gpu.worker": "thread di calcolo",
    "gpu.waechter": "sentinella live",
    "gpu.dienst": "servizio",
    "gpu.frei": "libero",
    "gpu.reserve": "riserva",
    "gpu.belegt_andere": "in uso, non attribuibile",
    "gpu.worker_prozess": "processo di analisi (tutti i thread)",
    "gpu.worker_unbekannt": "processo di analisi (quota non attribuibile)",
    "gpu.q.gemessen": "misurato",
    "gpu.q.tabelle": "tabella di misura",
    "gpu.q.posten": "valore indicativo",
    "gpu.q.config": "impostazione",
    "gpu.q.formel": "formula",
    "gpu.leiste_gemessen": "La barra mostra la scheda come viene misurata adesso. I segmenti con valore indicativo derivano dai nostri valori di riferimento, perché questa scheda non li segnala per processo.",
    "gpu.rechen.erklaerung": "Le sentinelle live decodificano il loro flusso di continuo, che ci sia qualcuno o no. L'analisi degli eventi lavora a ondate e non compare qui.",
    "gpu.rechen.median": "abituale",
    "gpu.rechen.spitze": "fino a, su una telecamera trafficata",
    "gpu.rechen.bis": "fino a",
    "gpu.engpass.speicher": "Qui il limite è la memoria.",
    "gpu.engpass.rechenzeit": "Qui il limite è il tempo di calcolo, non la memoria.",
    "gpu.noch_moeglich": "Spazio per altri {n} thread di calcolo.",
    "gpu.passt_nicht": "Così non ci sta. Riduci le sentinelle o i thread di calcolo, altrimenti il sistema raggiunge il limite di memoria e il kernel decide quale processo muore.",
    "gpu.plan.passt": "Ci sta: la scheda regge i thread di calcolo previsti.",
    "gpu.plan.warten": "Il worker attende memoria della scheda: qualcosa al di fuori di questo servizio la occupa, oppure il motore live si sta avviando.",
    "gpu.plan.minimal": "Il riconoscimento funziona in modalità minima (1 thread di calcolo, 1 geometria): accanto alle sentinelle live la scheda non regge di più.",
    "gpu.plan.reduziert": "Alcune sentinelle live sono state spente per mantenere attivo il riconoscimento; il worker funziona in modalità minima (1 thread di calcolo, 1 geometria).",
    "gpu.plan.aus": "Il worker di riconoscimento non è avviato: al momento la scheda non regge nemmeno un thread di calcolo.",
    "gpu.plan.aus_messung": "Il worker di riconoscimento non è avviato: non è stato possibile misurare la memoria libera della scheda. Il log indica il motivo.",
    "gpu.plan.unmessbar": "Memoria della scheda non misurabile: il worker funziona con un thread di calcolo e un limite fisso, senza controllo della memoria libera. Il log indica il motivo.",
    "gpu.regler.titel": "Thread di calcolo",
    "gpu.regler.erklaerung": "Quanti eventi il worker di analisi può calcolare contemporaneamente. Il lavoro in background — raccolta, prelievo e tutto ciò su cui fai clic — gira accanto su un thread proprio e non toglie più il posto a un evento.",
    "gpu.regler.legacy": "La modalità legacy senza worker di analisi (worker: false) è attiva, e lì questa impostazione non comanda nulla: ogni evento viene calcolato in un processo proprio, uno dopo l'altro.",
    "gpu.auto": "automatico",
    "gpu.vorschlag_ist": "attualmente {n}",
    "gpu.speichern": "Salva",
    "gpu.neustart_noetig": "Ha effetto dal prossimo riavvio del servizio.",
    "gpu.messwerte": "Misurato sulle nostre macchine: {worker} MB per thread di calcolo, {erster} MB per la prima sentinella live (porta i modelli) e circa {weiterer} MB per ogni ulteriore. Valori approssimativi, non una promessa. Le analisi in parallelo sono risultate più veloci su {hw} con {n}; di più non è risultato più veloce nelle nostre prove.",
    "gpu.knopf": "GPU",
    "gpu.knopf_tip": "Scheda grafica: cosa regge e come dividerla tra analisi e sentinelle live",
    "gpu.gespeichert": "Salvato. Ha effetto dal prossimo riavvio.",
    "gpu.nicht_messbar": "Un acceleratore è in uso, ma la sua memoria non è leggibile dall'interno del contenitore. Il riconoscimento gira eccome su di esso, mancano solo le barre di memoria qui sotto. Sui sistemi Intel è normale: i contatori del driver non sono leggibili senza permessi aggiuntivi.",
    "gpu.abschnitt.jetzt": 'Adesso',
    "gpu.kachel.last": 'Carico',
    "gpu.kachel.last_unter": 'intera scheda, ultima ora',
    "gpu.kachel.last_eigen": 'La nostra quota',
    "gpu.kachel.last_eigen_unter": 'quanto usa suslik (il totale del driver non è leggibile in un contenitore)',
    "gpu.kachel.npu": 'NPU',
    "gpu.kachel.npu_unter": 'su Intel il riconoscimento gira qui',
    "gpu.kachel.vram": 'Memoria grafica',
    "gpu.kachel.vram_unter": 'occupata sulla scheda',
    "gpu.kachel.ram": 'La nostra memoria',
    "gpu.kachel.ram_unter": 'una GPU integrata condivide la memoria di sistema, non ne ha una propria',
    "gpu.kachel.temperatur": 'Temperatura',
    "gpu.kachel.temperatur_unter": 'le schede di solito rallentano da sole sopra gli 80 °C',
    "gpu.engine.render": 'render',
    "gpu.engine.compute": 'calcolo',
    "gpu.engine.video": 'video',
    "gpu.laeuft.titel": 'In esecuzione:',
    "gpu.laeuft.zeile": '{plaetze} thread di calcolo, {belegt} occupati{klassen} · {waechter} sentinelle live',
    "gpu.klasse.analyse": 'analisi',
    "gpu.klasse.ernte": 'raccolta (apprendimento, riempimento)',
    "gpu.klasse.bg": 'secondo piano',
    "gpu.klasse.interaktiv": 'interattivo (il tuo clic)',
    "gpu.klasse.live": 'giudizio corporeo (live)',
    "gpu.zu_live": 'Sentinelle live →',
    "gpu.noch_alt": 'Il servizio gira ancora con {laeuft} thread; ne sono impostati {gesetzt}, attivi dal prossimo riavvio.',
    "gpu.strang_ez": 'thread di calcolo',
    "gpu.strang_mz": 'thread di calcolo',
    "gpu.leiter_plaetze": 'Il servizio usa {n} {strang} dal budget della scheda; l\'impostazione è un limite superiore.',
    "gpu.leiter_plaetze_wartet": 'Il servizio passa a {n} {strang} dal budget della scheda; in uso fino al prossimo avvio: {jetzt} {strang_jetzt}. L\'impostazione è un limite superiore.',
    "gpu.passt_hoechstens": 'Con le sentinelle attuali entrano al massimo {n} thread nella memoria.',
    "gpu.vorschau": 'Lascerebbe liberi {rest}.',
    "gpu.neustart_knopf": 'Riavvia il servizio ora',
    "gpu.neustart_frage": 'Riavviare il servizio adesso? Le analisi in corso vengono interrotte e riprese dopo.',
    "gpu.nicht_erreichbar": 'Servizio non raggiungibile: probabilmente si sta riavviando. Ricarica tra poco.',
    "gpu.laeuft_wie_eingestellt": 'Attivo: il servizio calcola su {n} thread.',
    "gpu.vorschau_zu_wenig": 'Non ci sta: mancano {fehlt}. Disattiva una sentinella live o togli un thread.',
    "gpu.speichern_gesperrt": 'Memoria grafica insufficiente per questo numero di thread.',
    # Bauplan analysen/bauplan_koerperweg_neu.md, Stufe KW4: Seite „Body images“ (routes/koerperbilder.py)
    "koerperbilder.satz": "Quando il volto non si vede, suslik riconosce una persona dalle immagini del corpo che ritaglia dai tuoi video.",
    "koerperbilder.zustand.erkennen": "Riconoscimento dal corpo:",
    "koerperbilder.zustand.pruefung": "Revisione delle nuove immagini:",
    "koerperbilder.zustand.an": "attivo",
    "koerperbilder.zustand.aus": "disattivo",
    "koerperbilder.zustand.nur_ohne_gesicht": "solo senza volto",
    "koerperbilder.zustand.unbekannt": "impostazione sconosciuta",
    "koerperbilder.zustand.ohne_bilder": "ancora senza immagini",
    "koerperbilder.fuss.einstellungen": "Impostazioni:",
    "koerperbilder.teilmenge": "Una parte dei dati non è stata letta, quindi questa pagina può essere incompleta. Il motivo è nel log del servizio.",
    "koerperbilder.vorrat.titel": "Scorta",
    "koerperbilder.vorrat.zweck": "Tocca una persona per vedere le sue immagini.",
    "koerperbilder.vorrat.bilder.eins": "{n} immagine",
    "koerperbilder.vorrat.bilder.viele": "{n} immagini",
    "koerperbilder.vorrat.tage": "in {tage} degli ultimi {max_tage} giorni",
    "koerperbilder.vorrat.neuest": "la più recente {datum}",
    "koerperbilder.vorrat.aus": "Non riconosciuta: troppo simile a {person} ({wert}, soglia {schwelle}). Le immagini vengono ancora apprese. Una soglia sopra {wert} riattiva il riconoscimento, più severo per tutti.",
    "koerperbilder.vorrat.aus_bilder.eins": "Bordo rosso: {rot} di {n} immagine.",
    "koerperbilder.vorrat.aus_bilder.viele": "Bordo rosso: {rot} di {n} immagini.",
    "koerperbilder.vorrat.schwelle_link": "Imposta la soglia ›",
    "koerperbilder.vorrat.weitere.eins": "{n} altra persona non ha ancora immagini nella scorta.",
    "koerperbilder.vorrat.weitere.viele": "{n} altre persone non hanno ancora immagini nella scorta.",
    "koerperbilder.vorrat.keine_bilder": "Ancora nessuna immagine del corpo nella scorta. L'apprendimento delle persone le ritaglia dai video adatti.",
    "koerperbilder.vorrat.entfernen": "Rimuovi questa immagine",
    "koerperbilder.vorrat.leer": "Ancora nessuna immagine del corpo e nessuna persona nota.",
    "koerperbilder.vorrat.leer_hinweis": "suslik impara prima i volti. Le immagini del corpo nascono da video in cui è stato riconosciuto un volto.",
    "koerperbilder.cutter.titel": "Apprendimento delle persone",
    "koerperbilder.cutter.zweck": "Esamina i video adatti e ne ritaglia immagini del corpo.",
    "koerperbilder.cutter.weg_aus": "Il riconoscimento dal corpo è disattivato. Puoi comunque raccogliere immagini.",
    "koerperbilder.cutter.keine_titel": "Ancora nessun video adatto",
    "koerperbilder.cutter.keine_satz": "Un video è adatto quando nell'inquadratura c'è esattamente una persona e il suo volto è stato riconosciuto con certezza. Contano gli ultimi {tage} giorni. I video che suslik ha analizzato prima che esistesse questa funzione non contano. Appena ci sono video adatti, avvii qui l'apprendimento.",
    "koerperbilder.cutter.personen_waehlen": "Scegli le persone",
    "koerperbilder.cutter.personen_hilfe": "Senza una scelta sono incluse tutte le persone.",
    "koerperbilder.cutter.wartend.eins": "{n} video",
    "koerperbilder.cutter.wartend.viele": "{n} video",
    "koerperbilder.cutter.videos": "Quanti video controllare per persona",
    "koerperbilder.cutter.balken": "Avanzamento dell'apprendimento",
    "koerperbilder.cutter.start.eins": "Avvia apprendimento ({n} video disponibile)",
    "koerperbilder.cutter.start.viele": "Avvia apprendimento ({n} video disponibili)",
    "koerperbilder.cutter.start_ohne_zahl": "Avvia apprendimento",
    "koerperbilder.cutter.laeuft": "In corso: {videos} di {offen} video controllati, nuove immagini: {bilder}.",
    "koerperbilder.cutter.letzter": "Ultima esecuzione {zeit}",
    "koerperbilder.cutter.geprueft.eins": "{n} video controllato",
    "koerperbilder.cutter.geprueft.viele": "{n} video controllati",
    "koerperbilder.cutter.behalten.eins": "{n} immagine tenuta",
    "koerperbilder.cutter.behalten.viele": "{n} immagini tenute",
    "koerperbilder.cutter.ausgefallen.eins": "{n} saltato: {gruende}",
    "koerperbilder.cutter.ausgefallen.viele": "{n} saltati: {gruende}",
    "koerperbilder.cutter.fehler": "l'esecuzione non è terminata: {grund}",
    "koerperbilder.auto.lauf": "Avvia apprendimento",
    "koerperbilder.auto.hand": "a mano",
    "koerperbilder.auto.taeglich": "una volta al giorno con la manutenzione",
    "koerperbilder.auto.sofort": "subito dopo ogni video adatto",
    "koerperbilder.auto.uebernehmen": "Accetta le nuove immagini automaticamente",
    "koerperbilder.auto.fuss": "Apprendimento:",
    "koerperbilder.auto.von_auto": "automatico",
    "koerperbilder.auto.von_taeglich": "giornaliero",
    "koerperbilder.neu.titel": "Nuove immagini",
    "koerperbilder.neu.zweck": "Le nuove immagini contano solo dopo che le accetti.",
    "koerperbilder.neu.alle": "Accetta tutte",
    "koerperbilder.neu.annehmen": "Accetta",
    "koerperbilder.neu.verwerfen": "Scarta",
    "koerperbilder.neu.leer": "Le nuove immagini compaiono qui dopo un apprendimento delle persone.",
    "koerperbilder.neu.pruefung_aus": "Le nuove immagini contano subito, la revisione è disattivata.",
    "koerperbilder.js.fertig": "Salvato.",
    "koerperbilder.js.nicht": "Non eseguito: {grund}",
    "koerperbilder.js.fehler": "Nessuna risposta dal servizio. Ricarica la pagina.",
    "koerperbilder.js.zahl": "Inserisci un numero intero da 1 in su.",
    "koerperbilder.js.laeuft": "Avvio …",
    "koerperbilder.grund.anker": "nessuna corrispondenza con l'immagine del volto",
    "koerperbilder.grund.personbild": "nessuna immagine del volto per il confronto",
    "koerperbilder.grund.clip": "clip mancante",
    "koerperbilder.grund.kurz": "clip troppo breve",
    "koerperbilder.grund.person": "persona non del tutto visibile",
    "koerperbilder.grund.daten": "dati dell'evento da Frigate mancanti",
    "koerperbilder.grund.pose": "modello delle pose del corpo mancante",
    "koerperbilder.grund.speicher": "memoria insufficiente",
    "koerperbilder.grund.technik": "elaborazione non riuscita",
    "koerperbilder.grund.ablage": "impossibile salvare l'immagine",
    # Bauplan analysen/bauplan_feldnachzug_0110.md, Stufe FN3: pagina "Persone con nome" (routes/koerpernamen.py)
    "koerpernamen.satz": "A chi il riconoscimento del corpo ha dato un nome, con l'immagine che ha confrontato.",
    "koerpernamen.leer_aus": "Il riconoscimento del corpo è spento o non ha ancora immagini del corpo valide, quindi qui non c'è nessun nome.",
    "koerpernamen.leer_keine": "Negli ultimi {tage} giorni il riconoscimento del corpo non ha dato un nome a nessuno.",
    "koerpernamen.ohne_bild.eins": "{n} nome senza immagine (di prima di questa versione).",
    "koerpernamen.ohne_bild.viele": "{n} nomi senza immagine (di prima di questa versione).",
    "koerpernamen.frigate": "a Frigate",
    "koerpernamen.titel": "{kamera} · valore {wert} · soglia {schwelle} · voti {stimmen}",
    # Stufe FN4: correzione sulla pagina (x sotto la miniatura, riga "Sarebbe invece")
    "koerpernamen.falsch": "Il nome è sbagliato",
    "koerpernamen.richtig": "Sarebbe invece:",
    "koerpernamen.weiss_nicht": "non so",
    "koerpernamen.fremd": "persona estranea",
    "koerpernamen.speichern": "Salva",
    "koerpernamen.js.nicht": "Non eseguito: {grund}",
    "koerpernamen.js.fehler": "Nessuna risposta dal servizio. Ricarica la pagina.",
}
