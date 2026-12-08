try:
    #declarando las listas
    alumnos = ["cristian", "Josafat", "geraldin", "santa", "jenifer",
               "giovanni", "michell", "maite", "yael", "shantal"]
    impares = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]

    print(alumnos[8])
    alumnos.append("jenifer")
    print(alumnos)
    alumnos[1] = "geraldin"
    print(alumnos)
    alumnos.remove("santa")
    print(alumnos)

except IndexError:
    print("indice incorrecto")
except ValueError:
    print("ese elemento no está en la lista")
except Exception as e:
    print("Ocurrió un error:", str(e))

        