import re
import unittest

LOCALES = ("en", "de", "es", "fr", "it", "fi")


def _load(code):
    import importlib.util
    spec = importlib.util.spec_from_file_location(f"texte_{code}", f"core/texte/{code}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.T


def _placeholders(s):
    return set(re.findall(r"\{[^}]+\}", s))


class TestI18n(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tables = {c: _load(c) for c in LOCALES}
        cls.keys = set(cls.tables["en"].keys())

    def test_identical_key_sets(self):
        for c in LOCALES:
            self.assertEqual(set(self.tables[c].keys()), self.keys, msg=c)

    def test_no_empty_values(self):
        for c in LOCALES:
            for k, v in self.tables[c].items():
                self.assertTrue(isinstance(v, str) and v.strip() != "", msg=f"{c}:{k}")

    def test_placeholder_sets_match(self):
        for k in self.keys:
            base = _placeholders(self.tables["en"][k])
            for c in LOCALES:
                self.assertEqual(
                    _placeholders(self.tables[c][k]),
                    base,
                    msg=f"{k} in {c}",
                )

    def test_changed_keys_present(self):
        changed = [
            "lernwizard.wizard.knopf_go",
            "syncauswahl.titel",
            "gesichter.titel",
            "systemstat.titel",
        ]
        for c in LOCALES:
            for k in changed:
                self.assertIn(k, self.tables[c], msg=f"{c}:{k}")


if __name__ == "__main__":
    unittest.main()
