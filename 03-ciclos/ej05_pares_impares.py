a = int(input("Ingresa un número: "))
b = int(input("Ingresa otro número: "))
pares = 0
impares = 0
for i in range(a, b + 1):
    if i % 2 == 0:
        pares = pares + 1
    else:
        impares = impares + 1
print(f"La cantidad de números pares es de: {pares}")
print(f"La cantidad de números impares es de: {impares}")