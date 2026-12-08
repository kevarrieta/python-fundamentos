# Calculadora de promedio de notas
#Pedimos al usuario que ingrese las tres notas y las convertimos a tipo float para permitir decimales.
nota_1 = float(input("Ingrese la primera nota: "))
nota_2 = float(input("Ingrese la segunda nota: "))
nota_3 = float(input("Ingrese la tercera nota: "))

promedio = (nota_1 + nota_2 + nota_3) / 3 #Calculamos el promedio sumando las tres notas y dividiendo entre 3.
print(f"El promedio de las notas es: {promedio:.2f}") #Luego imprimimos en pantalla el promedio calculado, formateando el promedio a dos decimales para mayor claridad.