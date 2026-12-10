nota1 = float(input("Ingrese la primera nota: "))
nota2 = float(input("Ingrese la segunda nota: "))
nota3 = float(input("Ingrese la tercera nota: "))

 
if nota1 < 0 or nota1 > 5:
    print("Error. Ingresa tus notas en un rango del 0 al 5")
elif nota2 < 0 or nota2 > 5:
    print("Error. Ingresa tus notas en un rango del 0 al 5")
elif nota3 < 0 or nota3 > 5:
    print("Error. Ingresa tus notas en un rango del 0 al 5")
else:
    promedio = (nota1 + nota2 + nota3) / 3
    if promedio >= 4.5:
        print(f"Excelente, tu puntaje fue de {promedio:.2f}")
    elif promedio >= 4.0:
        print(f"Bueno, tu puntaje fue de {promedio:.2f}")
    elif promedio >= 3.0:
        print(f"Aceptable, tu puntaje fue de {promedio:.2f}")
    else:
        print(f"Reprobado, tu puntaje fue de {promedio:.2f}")