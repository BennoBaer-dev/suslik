import re
import unittest

LOCALES = ("en", "de", "es", "fr", "it", "fi")

CHANGED_BUTTONS = {
    "lernwizard.wizard.knopf_go": "Search events",
    "lernwizard.wizard.knopf_alle": "All reachable",
    "lernwizard.wizard.knopf_letzte": "Last {n}",
    "js.syncauswahl.skip": "Skip",
    "js.syncauswahl.restore": "Restore",
    "js.syncauswahl.wieder": "Offer again",
    "lernanker.detail.knopf_ja": "Confirm {name}",
    "lernanker.detail.knopf_andere": "Choose another person",
    "lernanker.detail.knopf_benennen_easy": "Name this group",
    "gesichter.galerie.knopf_qs": "Check quality",
    "live.knopf_enable": "Enable watcher",
    "live.knopf_disable": "Disable watcher",
    "catchup.dlg.label_stunden": "Lookback hours",
    "gesichter.kopf.knopf_lernen": "Run a session",
    "syncauswahl.link_system": "Back to System",
    "faces.qualitaet.knopf_check": "Check photo quality",
    "faces.qualitaet.knopf_ergebnisse": "Previous results",
    "syncauswahl.geloescht.knopf_respekt": "Keep deleted",
    "syncauswahl.knopf_anbieten": "Offer again",
    "live.warnung.bleiben": "Keep editing",
    "aehnliche.vorschlaege.knopf_neu": "Search again",
    "gesichter.galerie.knopf_entfernen": "Remove photo",
    "gesichter.galerie.knopf_aehnliche": "Find matches",
    "gesichter.galerie.knopf_loeschen": "Delete person",
    "gesichter.galerie.knopf_umbenennen": "Rename person",
    "aehnliche.vorschlaege.knopf_alle": "Add recommended ({n})",
    "aehnliche.vorschlaege.knopf_gewaehlt": "Add selected",
    "syncauswahl.knopf_transfer": "Send {n} to Frigate",
    "js.syncauswahl.knopf": "Send {n} to Frigate",
    "lernanker.liste.knopf_alte": "Delete old runs",
    "lernwizard.k4.knopf_faces": "Back to People",
    "syncauswahl.titel": "Reference sync",
}

CHANGED_HEADINGS = {
    "gesichter.titel": "Face library",
    "lernwizard.titel": "Run a session",
    "lernanker.titel": "Review clusters",
    "vision.titel": "Vision checks",
    "live.titel": "Watcher setup",
    "livealerts.titel": "Watcher findings",
    "ereignisliste.titel": "Camera events",
    "anwesenheit.titel": "Presence timeline",
    "systemstat.titel": "Hardware & load",
    "benachrichtigungen.titel": "Notification channels",
    "system.titel": "Status & backups",
    "erkennung.titel": "Recognition setup",
    "konfiguration.kette.titel": "When each path runs",
    "lernen.titel": "Faces to add",
    "faces.titel": "Overview",
    "frigate.titel": "Frigate connection",
}

EXCEPTION_OVER_32 = set()

ARIA_KEYS = ["gesichter.galerie.knopf_entfernen_aria"]

FIRST_PERSON = {"i", "me", "my", "mine", "we", "us", "our", "ours", "myself", "ourselves"}


def _load(code):
    import importlib.util
    spec = importlib.util.spec_from_file_location(f"texte_{code}", f"core/texte/{code}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.T


def _placeholders(s):
    return set(re.findall(r"\{[^}]+\}", s))


class TestUICopy(unittest.TestCase):
    def test_exact_english_map(self):
        T = _load("en")
        for key, val in CHANGED_BUTTONS.items():
            self.assertEqual(T.get(key), val, msg=f"{key}")

    def test_button_labels_style(self):
        for key, val in CHANGED_BUTTONS.items():
            low = val.lower()
            # no ellipses
            self.assertNotIn("…", val, msg=key)
            self.assertNotIn("...", val, msg=key)
            # no exclamation marks
            self.assertNotIn("!", val, msg=key)
            # no first-person words
            words = re.findall(r"[A-Za-z']+", val)
            for w in words:
                self.assertNotIn(w.lower(), FIRST_PERSON, msg=f"{key}: {w}")
            # no ALL-CAPS words (>=2 letters)
            for w in re.findall(r"\b[A-Z]{2,}\b", val):
                self.fail(f"{key}: ALL-CAPS word {w}")

    def test_button_label_length(self):
        for key, val in CHANGED_BUTTONS.items():
            if "{" in val and "}" in val:
                continue
            if key in EXCEPTION_OVER_32:
                continue
            self.assertLessEqual(len(val), 32, msg=f"{key}: {val!r} ({len(val)})")

    def test_headings(self):
        T = _load("en")
        for key, val in CHANGED_HEADINGS.items():
            self.assertEqual(T.get(key), val, msg=f"{key}")

    def test_placeholder_sets_all_locales(self):
        tables = {c: _load(c) for c in LOCALES}
        for key in list(CHANGED_BUTTONS) + list(CHANGED_HEADINGS):
            base = _placeholders(tables["en"].get(key, ""))
            for c in LOCALES:
                self.assertEqual(
                    _placeholders(tables[c].get(key, "")),
                    base,
                    msg=f"{key} placeholders differ in {c}",
                )



    def test_aria_accessible_name_placeholders(self):
        tables = {c: _load(c) for c in LOCALES}
        for key in ARIA_KEYS:
            for c in LOCALES:
                val = tables[c].get(key, "")
                self.assertIn("{ref}", val, msg=f"{key} in {c}")
                self.assertIn("{person}", val, msg=f"{key} in {c}")

    def test_aria_route_uses_both_identifiers(self):
        src = open("routes/gesichter.py", encoding="utf-8").read()
        self.assertIn("knopf_entfernen_aria", src)
        self.assertIn("ref=b, person=pp", src)

if __name__ == "__main__":
    unittest.main()
