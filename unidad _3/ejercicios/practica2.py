import sys

if len(sys.argv) != 3:
    sys.exit("error: debes ingresar dos numeros. Ejemplo: python practica2.py 10 20")

numero1 = float(sys.argv[1])
numero2 = float(sys.argv[2])
resultado = numero1 + numero2
print(f"El primer numero es {numero1}, el segundo numero es {numero2} y el resultado es {resultado}")