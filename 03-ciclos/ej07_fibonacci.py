# Case 1: n = 5
# Expected: 0, 1, 1, 2, 3

# Case 2: n = 8
# Expected: 0, 1, 1, 2, 3, 5, 8, 13

# Case 3: n = 1
# Expected: 0

n = int(input("Ingresa un número: "))
valor_1 = 0
valor_2 = 1

for i in range(n):
    print(valor_1)
    siguiente = valor_1 + valor_2
    valor_1 = valor_2
    valor_2 = siguiente 