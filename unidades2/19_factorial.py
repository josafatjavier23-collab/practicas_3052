def factorial(numero):
    if numero < 0:
        raise ValueError("El numero no puede ser negativo.")
    elif numero == 0:
        return 1
    else:
        return numero * factorial(numero - 1)
try:
    factorial(-3)
except ValueError as e:
    print("Ocurrio un error:")
    print(e)
print(factorial(1))
print(factorial(0))