texto=input("cuantos boletos nececsitas?")
try:
    cantidad=int(texto)
    print(f"boletos solicitados:{cantidad}")
except ValueError:
    print(f"escribe uun numero entero")
print("fin de rejistro")

            