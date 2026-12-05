a = int(input("Ingrese el primer número: "))
b = int(input("Ingrese el segundo número: "))
print("El primer número es:", a)
print("El segundo número es:", b)
a, b = b, a
print("El primer número ahora es:", a)
print("El segundo número ahora es:", b)