texto=input("dividor de 12:")
try:
    divisor = int(texto)
    resultado = 12 / divisor
    print(f"El resultado de 12 dividido por {divisor} es {resultado}")
except ValueError:
    print("escribe un entero")
except ZeroDivisionError:
    print("el divisor debe ser diferente a 0")

