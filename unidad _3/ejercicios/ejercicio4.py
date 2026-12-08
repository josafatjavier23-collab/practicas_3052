#definir texto base con {}
plantilla = "{} | edad: {} | peso: {:.2f}"
cliente = "josafat"
edad = 25
peso = 70.5

expresion = plantilla.format(cliente, edad, peso)
print(expresion)