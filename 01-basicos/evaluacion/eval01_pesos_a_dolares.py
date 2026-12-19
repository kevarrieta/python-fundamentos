# Evaluación programa que convierte pesos a dólares
# Primer paso: Solicitar al usuario la cantidad de pesos
pesos = int(input("Ingrese la cantidad de pesos: "))

# Segundo paso: Definir la tasa de cambio de pesos a dólares
tasa_cambio = 3523 # TRM actualizada
dolares = pesos / tasa_cambio # Tercer paso: Calcular la cantidad de dólares dividiendo la cantidad de pesos entre la tasa de cambio.

# Finalmente, se imprime en pantalla la cantidad de pesos ingresada y su equivalente en dólares, formateando el resultado a dos decimales.
print(f"{pesos} pesos equivalen a {dolares:.2f} dólares")