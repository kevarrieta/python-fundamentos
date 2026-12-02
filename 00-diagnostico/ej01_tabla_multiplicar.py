# Primero ingresa el número que deseas generar.
numero = int(input("Ingrese un número para generar su tabla de multiplicar:"))

# Luego, se genera la tabla de multiplicar del número ingresado por el usuario. 

for tabla in range (1,11):  # Se itera del 1 al 10 para generar la tabla de multiplicar.
    resultado = numero * tabla # Luego se calcula el resultado de la multiplicación del número ingresado y el número de la iteración. 

    print(f"{numero} x {tabla} = {resultado}") # Resultado final.
