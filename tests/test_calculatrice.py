# tests/test_calculatrice.py
import unittest

from src.calculatrice import division, puissance, moyenne


class TestDivision(unittest.TestCase):
    def test_division_simple(self):
        self.assertEqual(division(10, 2), 5.0)

    def test_division_decimales(self):
        self.assertEqual(division(5, 2), 2.5)

    def test_division_par_zero(self):
        with self.assertRaises(ZeroDivisionError):
            division(10, 0)

    def test_division_negative(self):
        self.assertEqual(division(-10, 2), -5.0)


class TestPuissance(unittest.TestCase):
    def test_puissance_2_3(self):
        self.assertEqual(puissance(2, 3), 8.0)

    def test_puissance_exposant_zero(self):
        self.assertEqual(puissance(7, 0), 1.0)

    def test_puissance_exposant_negatif(self):
        with self.assertRaises(ValueError):
            puissance(2, -1)

    def test_puissance_base_decimale(self):
        self.assertEqual(puissance(2.5, 2), 6.25)


class TestMoyenne(unittest.TestCase):
    def test_moyenne_plusieurs_valeurs(self):
        self.assertEqual(moyenne([10.0, 20.0, 30.0]), 20.0)

    def test_moyenne_une_valeur(self):
        self.assertEqual(moyenne([12.0]), 12.0)

    def test_moyenne_liste_vide(self):
        with self.assertRaises(ValueError):
            moyenne([])


if __name__ == "__main__":
    unittest.main()