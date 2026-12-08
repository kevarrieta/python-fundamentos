# Calculadora de promedio ponderado
# Primero se solicitan las tres notas al usuario y se convierten a tipo float para permitir decimales.
nota1 = float(input("Digite la primera nota: ")) 
nota2 = float(input("Digite la segunda nota: "))
nota3 = float(input("Digite la tercera nota: "))

# Luego se solicitan los porcentajes correspondientes a cada nota y se convierten a tipo int para trabajar con números enteros.
porcentaje1 = int(input("Digite el porcentaje de la primera nota: ")) 
porcentaje2 = int(input("Digite el porcentaje de la segunda nota: "))
porcentaje3 = int(input("Digite el porcentaje de la tercera nota: "))

# Se calcula el total de los porcentajes sumando los tres porcentajes ingresados por el usuario.
total_porcentaje = porcentaje1 + porcentaje2 + porcentaje3 

#Se calcula el promedio ponderado utilizando la fórmula: (nota1 * porcentaje1 + nota2 * porcentaje2 + nota3 * porcentaje3) / total_porcentaje.
promedio_ponderado = (nota1 * porcentaje1 + nota2 * porcentaje2 + nota3 * porcentaje3) / total_porcentaje
print(f"El total de los porcentajes es: {total_porcentaje}%")
print(f"El promedio ponderado es: {promedio_ponderado:.2f}")
# Finalmente, se imprime en pantalla el total de los porcentajes y el promedio ponderado calculado, formateando el promedio a dos decimales para mayor claridad.