# Caso 1: Jugador 1 = piedra, Jugador 2 = tijera
# Resultado esperado: Gana jugador 1.

# Caso 2: Jugador 1 = papel, Jugador 2 = papel
# Resultado esperado: Empate.

# Caso 3: Jugador 1 = lagarto, Jugador 2 = piedra
# Resultado esperado: Opción inválida.

jugador_1 = input("Jugador 1 escribe tu opción: ").lower()
jugador_2 = input("Jugador 2 escribe tu opción: ").lower()

if jugador_1 == "piedra" and jugador_2 == "papel":
    print(f"Jugador 1 = {jugador_1}")
    print(f"Jugador 2 = {jugador_2}")
    print("Ganador jugador 2")
elif jugador_1 == "piedra" and jugador_2 == "tijeras":
    print(f"Jugador 1 = {jugador_1}")
    print(f"Jugador 2 = {jugador_2}")
    print("Ganador jugador 1")
elif jugador_1 == "papel" and jugador_2 == "piedra":
    print(f"Jugador 1 = {jugador_1}")
    print(f"Jugador 2 = {jugador_2}")
    print("Ganador jugador 1")
elif jugador_1 == "papel" and jugador_2 == "tijeras":
    print(f"Jugador 1 = {jugador_1}")
    print(f"Jugador 2 = {jugador_2}")
    print("Ganador jugador 2")
elif jugador_1 == "tijeras" and jugador_2 == "papel":
     print(f"Jugador 1 = {jugador_1}")
     print(f"Jugador 2 = {jugador_2}")
     print("Ganador jugador 1")
elif jugador_1 == "tijeras" and jugador_2 == "piedra":
    print(f"Jugador 1 = {jugador_1}")
    print(f"Jugador 2 = {jugador_2}")
    print("Ganador jugador 2")
elif jugador_1 == "tijeras" and jugador_2 == "tijeras" or jugador_1 == "papel" and jugador_2 == "papel" or jugador_1 == "piedra" and jugador_2 == "piedra":
    print(f"Jugador 1 = {jugador_1}")
    print(f"Jugador 2 = {jugador_2}")
    print("Empate")
else:
    print("Opción inválida.")

# Clasificación = Solo.