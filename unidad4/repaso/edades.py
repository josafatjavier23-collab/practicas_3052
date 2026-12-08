"""Validacion de edades - Josafat Javier"""


def validar_edad(edad):
    if not 0 <= edad <= 120:
        raise ValueError("La edad debe estar entre 0 y 120")
    return edad