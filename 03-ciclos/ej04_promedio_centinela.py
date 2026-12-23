# Caso 1: Notas = 4, 3, 5, 0
# Resultado esperado: Promedio = 4.0

# Caso 2: Notas = 5, 5, 0
# Resultado esperado: Promedio = 5.0

# Caso 3: Nota = 0
# Resultado esperado: No se ingresaron notas.

nota = int(input("Ingrese una nota (0 para terminar): "))
suma = 0
contador = 0

if nota == 0:
    print("No se ingreso ninguna nota")
else:
    while nota != 0:
        suma = suma + nota
        contador = contador + 1
        nota = int(input("Ingrese otra nota (0 para terminar): "))
    promedio = suma / contador
    print(f"Tu promedio fue de: {promedio:.2f}")