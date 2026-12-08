"""Ejercicio 1 - Josafat Javier"""


def convertir(texto):
    try:
        numero = int(texto)
    except ValueError:
        print("No se pudo convertir")
        return None
    return numero


print(convertir("8"))
print(convertir("ocho"))
