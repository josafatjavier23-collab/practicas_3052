import sys
import math
numero=10
if len (sys.argv) != 2:
    sys.exit("uso: python ejercicio9.py  NUMERO")
numero= float(sys.argv[1])
resultado=math.sqrt(numero)
print(f"la raiz cuadrada {numero} es {resultado}")




