import unittest
def suma(a, b):
    return a + b
def resta(a, b):
    return a - b
def multiplicacion(a, b):
    return a * b
def division(a, b):
    if b == 0:
        raise ZeroDivisionError("No se puede dividir entre cero")
    return a / b
class PruebasOperaciones(unittest.TestCase):
    def test_suma(self):
        self.assertEqual(suma(10.5, 5.5), 16.0)
    def test_resta(self):
        self.assertEqual(resta(10.5, 5.5), 5.0)
    def test_multiplicacion(self):
        self.assertEqual(multiplicacion(10.5, 5.5), 57.75)
    def test_division(self):
        self.assertEqual(division(10.5, 5.5), 10.5 / 5.5)
    def test_division_cero(self):
        with self.assertRaises(ZeroDivisionError):
            division(10.5, 0)
