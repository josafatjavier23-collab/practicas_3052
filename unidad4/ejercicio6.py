archivo=open("registro.txt","w",encoding="utf-8")
try:
    archivo.write("inicio de la secion\n")
except ValueError:
    print("Error al escribir en el archivo")
