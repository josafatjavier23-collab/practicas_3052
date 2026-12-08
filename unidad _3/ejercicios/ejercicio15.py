import random

nombres = ["Ana", "Luis", "Marta", "Pablo"]

elegidos = random.sample(nombres, 2)
mezclados = nombres.copy()

random.shuffle(mezclados)

assert len(set(elegidos)) == 2
assert sorted(mezclados) == sorted(nombres)

print(len(elegidos), "seleccionados")
print(len(mezclados), "nombres conservados")
print("Nombres seleccionados:", ", ".join(elegidos))
print("Nombres mezclados:", ", ".join(mezclados))