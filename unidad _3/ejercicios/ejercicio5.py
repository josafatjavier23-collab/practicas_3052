# Ejemplo con "x": crea el archivo solo si todavía no existe.
try:
    with open("asistentes.txt", "x", encoding="utf-8") as archivo:
        archivo.write("hola queridos alumnos del 305\n")
        archivo.write("es un placer programar con ustedes\n")
        print("Archivo creado.")

except FileExistsError:
    print("El archivo ya existe.")