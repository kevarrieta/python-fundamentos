#Cálculo de área y perímetro de un rectángulo y un círculo
# Importamos la librería math para poder utilizar el valor de pi en los cálculos del círculo.
import math
print("Cálculo de área y perímetro de un rectángulo y un círculo") # Dejamos un mensaje de bienvenida para el usuario indicando que se realizará el cálculo de área y perímetro de un rectángulo y un círculo.

# Solicitamos al usuario que ingrese la base y la altura del rectángulo, convirtiendo los valores a tipo float para permitir decimales.
base = float(input("Ingrese la base del rectángulo: "))
altura = float(input("Ingrese la altura del rectángulo: "))
area = base * altura # Calculamos el área del rectángulo utilizando la fórmula: área = base * altura.
perimetro = 2 * (base + altura) # Calculamos el perímetro del rectángulo utilizando la fórmula: perímetro = 2 * (base + altura).

# Finalmente, imprimimos en pantalla el área y el perímetro del rectángulo.
print(f"El área del rectángulo es: {area:.2f}")
print(f"El perímetro del rectángulo es: {perimetro:.2f}")

# Solicitamos al usuario que ingrese el radio del círculo, convirtiendo el valor a tipo float para permitir decimales.
radio = float(input("Ingrese el radio del círculo: "))
area_circulo = math.pi * radio ** 2 # Calculamos el área del círculo utilizando la fórmula: área = π * radio².
perimetro_circulo = 2 * math.pi * radio # Calculamos el perímetro del círculo utilizando la fórmula: perímetro = 2 * π * radio.

# Finalmente, imprimimos en pantalla el área y el perímetro del círculo.
print(f"El área del círculo es: {area_circulo:.2f}")
print(f"El perímetro del círculo es: {perimetro_circulo:.2f}")
