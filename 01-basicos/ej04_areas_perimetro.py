import math
print("Cálculo de área y perímetro de un rectángulo y un círculo")

base = float(input("Ingrese la base del rectángulo: "))
altura = float(input("Ingrese la altura del rectángulo: "))

area = base * altura
perimetro = 2 * (base + altura)
print(f"El área del rectángulo es: {area:.2f}")
print(f"El perímetro del rectángulo es: {perimetro:.2f}")

radio = float(input("Ingrese el radio del círculo: "))
area_circulo = math.pi * radio ** 2
perimetro_circulo = 2 * math.pi * radio
print(f"El área del círculo es: {area_circulo:.2f}")
print(f"El perímetro del círculo es: {perimetro_circulo:.2f}")
