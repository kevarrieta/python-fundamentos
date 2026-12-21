# Caso 1: n = 5
# Resultado esperado: 15

# Caso 2: n = 10
# Resultado esperado: 55

# Caso 3: n = 1
# Resultado esperado: 1

n = int(input("Ingresa un número: "))
suma = 0
for i in range (1,n + 1):
    suma = suma + i
print(f"{suma}")
   