# Case 1: Check numbers from 2 to 10.
# Expected: 2, 3, 5, 7

# Case 2: Check numbers from 11 to 20.
# Expected: 11, 13, 17, 19

# Case 3: Check numbers from 41 to 49.
# Expected: 41, 43, 47

for numero in range(2,50):
    divisor = 0
    for i in range(1,numero + 1):
        if numero % i == 0:
            divisor += 1
    if divisor == 2:
        print(f"{numero}")