# Conversión de unidades
# Se solicita al usuario que ingrese la distancia en kilómetros y se convierte a tipo float para permitir decimales.
kilometros = float(input("Ingrese la distancia en kilómetros:"))

millas = kilometros * 0.621371 # Luego se realiza la conversión de kilómetros a millas utilizando la fórmula: millas = kilometros * 0.621371.
print(f"{kilometros} kilómetros son {millas} millas.") 
# Finalmente, se imprime en pantalla la distancia ingresada en kilómetros y su equivalente en millas.

# Se solicita al usuario que ingrese la temperatura en grados Celsius y se convierte a tipo float para permitir decimales.
celsius = float(input("Ingrese la temperatura en grados Celsius:"))

fahrenheit = (celsius * 9/5) + 32 # Luego se realiza la conversión de grados Celsius a grados Fahrenheit utilizando la fórmula: fahrenheit = (celsius * 9/5) + 32.
print(f"{celsius} grados Celsius son {fahrenheit} grados Fahrenheit.")
# Finalmente, se imprime en pantalla la temperatura ingresada en grados Celsius y su equivalente en grados Fahrenheit.