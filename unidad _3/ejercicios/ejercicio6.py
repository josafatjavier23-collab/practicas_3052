with open("asistentes.txt", "r", encoding="utf-8") as archivo:
    primera = archivo.readline()
    print("Primera línea:", repr(primera))
    resto = archivo.read()
    print("Texto restante:", repr(resto))
    print("Lectura final:", repr(archivo.read()))
    archivo.seek(0)
    for linea in archivo:
        print("Línea:", repr(linea))