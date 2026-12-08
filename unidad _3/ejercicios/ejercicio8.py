"""eliminar el borrado y avisar si no existe"""
import os #pertiminar in archivo con os.remove()
try:
    #buscar en la carpeta de trabajpo e intentar eliminar 
    os.remove("grupo_nuevo.txt")
except FileNotFoundError:
    #si python no encuentra el archivo, muestra este aviso
    print("El archivo ya no existe.")
