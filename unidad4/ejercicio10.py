"""convertir grados Celsius a Fahrenheit"""
import unittest
def celsius_a_fahrenheit(celsius):
    return celsius * 9 / 5 + 32
class pruebatemperatura(unittest.TestCase):
    def test_cero_grados(self):
        self.assertEqual(celsius_a_fahrenheit(0), 32)
    def test_temperatura_decimal(self):
        self.assertEqual(celsius_a_fahrenheit(37.2),98.96)
  