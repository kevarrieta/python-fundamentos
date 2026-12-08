# Primero ingresa el número que deseas generar.
numero = int(input("Ingrese un número para generar su tabla de multiplicar:"))

for tabla in range (1,11):  # Se itera del 1 al 10 para generar la tabla de multiplicar.
    resultado = numero * tabla # Luego se calcula el resultado de la multiplicación del número ingresado y el número de la iteración. 

    print(f"{numero} x {tabla} = {resultado}") 
    # Finalmente obtener la tabla de multiplicar del número ingresado y se imprime en pantalla el resultado de la multiplicación en el formato "numero x tabla = resultado".
