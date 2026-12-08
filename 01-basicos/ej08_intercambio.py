# Intercambio de valores entre dos variables
# Se pide al usuario que ingrese dos números enteros, los cuales se almacenan en las variables a y b. 
a = int(input("Ingrese el primer número: "))
b = int(input("Ingrese el segundo número: "))
# Luego, se imprime en pantalla el valor de las variables a y b antes del intercambio. 
print("El primer número es:", a)
print("El segundo número es:", b)

# A continuación, se realiza el intercambio de valores entre las variables a y b utilizando una técnica de asignación múltiple.
a, b = b, a 
# Finalmente, se imprime en pantalla el valor de las variables a y b después del intercambio.
print("El primer número ahora es:", a)
print("El segundo número ahora es:", b)