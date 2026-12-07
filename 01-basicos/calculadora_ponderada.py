nota1 = float(input("Digite la primera nota: "))
nota2 = float(input("Digite la segunda nota: "))
nota3 = float(input("Digite la tercera nota: "))
porcentaje1 = float(input("Digite el porcentaje de la primera nota: "))
porcentaje2 = float(input("Digite el porcentaje de la segunda nota: "))
porcentaje3 = float(input("Digite el porcentaje de la tercera nota: "))
total_porcentaje = porcentaje1 + porcentaje2 + porcentaje3
promedio_ponderado = (nota1 * porcentaje1 + nota2 * porcentaje2 + nota3 * porcentaje3) / total_porcentaje
print(f"El total de los porcentajes es: {total_porcentaje}%")
print(f"El promedio ponderado es: {promedio_ponderado:.2f}")
