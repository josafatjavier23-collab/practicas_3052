try:
    #ejemplo 1 
    numero1=int(input("ingresa el primer numero"))
    numero2=int(input("ingresa el segundo numero"))
    resultado=numero1/numero2
    print(resultado)
except ZeroDivisionError:
    print("DIVICION ENTRE CERO FALLIDA")
except ValueError:
    print("SOLO INTRODUCE NUMEROS")
except ValueError:
    print("solo introduce numeros ")
else:
    print("el resultado es ",resultado)
finally:
    print("programa finalizado")