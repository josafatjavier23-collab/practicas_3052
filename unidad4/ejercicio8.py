"""pruebas unitarias"""
import unittest
def precio (cantidad):
   if cantidad==0:
    raise ValueError("cantidad negativa")   
   return cantidad * 25
class pruebaprecio(unittest.TestCase):
    def test_cantidad_negativa(self):
        with self.assertRaises(ValueError):
            precio(-1)