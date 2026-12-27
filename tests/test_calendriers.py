import unittest
from datetime import date, datetime

from calendriers import ics, saisons


class TestSaisons(unittest.TestCase):
    def test_heures_publiees(self):
        """Compare aux heures de Paris publiées d'après l'IMCCE, à 2 min près."""
        reference = {
            2026: ["03-20 15:45", "06-21 10:24", "09-23 02:05", "12-21 21:50"],
            2027: ["03-20 21:24", "06-21 16:10", "09-23 08:01", "12-22 03:42"],
            2028: ["03-20 03:17", "06-20 22:01", "09-22 13:45", "12-21 09:19"],
            2029: ["03-20 09:01", "06-21 03:48", "09-22 19:38", "12-21 15:13"],
            2030: ["03-20 14:51", "06-21 09:31", "09-23 01:26", "12-21 21:09"],
            2031: ["03-20 20:40", "06-21 15:17", "09-23 07:15", "12-22 02:55"],
        }
        for annee, attendus in reference.items():
            for calcule, attendu in zip(
                saisons.instants(annee).values(), attendus, strict=True
            ):
                with self.subTest(annee=annee, attendu=attendu):
                    heure = datetime.fromisoformat(f"{annee}-{attendu}")
                    ecart = calcule.replace(tzinfo=None) - heure
                    self.assertLess(abs(ecart.total_seconds()), 120)

    def test_uid_uniques(self):
        evenements = saisons.evenements()
        self.assertEqual(len(evenements), 4 * len(saisons.ANNEES))
        self.assertEqual(len({e.uid for e in evenements}), len(evenements))


class TestIcs(unittest.TestCase):
    def test_echappement_et_pliage(self):
        evenement = ics.Evenement("u", date(2026, 12, 31), "a, b; c", "é" * 100)
        contenu = ics.generer("Nom", "Desc", [evenement])
        self.assertIn("SUMMARY:a\\, b\\; c", contenu)
        self.assertIn("DTEND;VALUE=DATE:20270101", contenu)
        self.assertIn("é" * 100, contenu.replace("\r\n ", ""))
        for ligne in contenu.split("\r\n"):
            self.assertLessEqual(len(ligne.encode()), 75)


if __name__ == "__main__":
    unittest.main()
