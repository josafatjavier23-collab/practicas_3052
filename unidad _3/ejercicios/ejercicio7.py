"""demuestra como crear , verificar y eliminar un archivo de prueba"""
import os
from tempfile import TemporaryDirectory
#crea una carpeta que limpia al salir del bloque with
with TemporaryDirectory() as carpeta:
    #construye la ruta del archivo dentro de la carpeta temporal
    ruta = os.path.join(carpeta, "borrador.txt")

    #el modo "x" crea un archivo nuevo y evita sobrescribir uno existente
    with open(ruta, "x", encoding="utf-8") as archivo:
        archivo.write("prueba de eliminación\n")

    #exist() comprueba si la ruta existe a isfile() si es un archivo
    print("¿Existe", os.path.exists(ruta))
    print("¿Es un archivo", os.path.isfile(ruta))

    #el bloque with de open () ya cerre el archivo, por lo que podemos eliminarlo
    os.remove(ruta)
    print("¿Existe después", os.path.exists(ruta))
     