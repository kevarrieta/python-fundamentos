nota = int(input("Ingrese una nota (0 para terminar): "))
suma = 0
contador = 0

if nota <= 0:
    print("No se ingreso ninguna nota")
else:
    while nota != 0:
        suma = suma + nota
        contador = contador + 1
        nota = int(input("Ingrese otra nota (0 para terminar): "))
    promedio = suma / contador
    print(f"Tu promedio fue de: {promedio:.2f}")
0