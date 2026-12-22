# Caso 1: n = 5
# Resultado esperado: 120

# Caso 2: n = 3
# Resultado esperado: 6

# Caso 3: n = 0
# Resultado esperado: 1

n = int(input("Ingresa el número que quieras: "))
factorial = 1
for i in range(1, n + 1):
    factorial = factorial * i

print(f"El factorial de {n} es: {factorial}")
