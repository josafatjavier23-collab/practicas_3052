#creando un diccionario en python
persona={"nombre":"juan",
         "edad":30,
         "profesion":"ingeniero",
         "estudiante":False
}
print(persona)
#accediendo un valor en especifico
print(persona["estudiante"])
#se puede usar el metodo .get()
#es util por que noda error si la clave no existe
print(persona.get("edad"))
persona["ciudad"]="aguas negras"
print(persona)
for clave,valor in persona.items():
    print(f"{clave}:{valor}")
