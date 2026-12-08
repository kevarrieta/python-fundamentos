# Evaluación programa que convierte segundos a horas, minutos y segundos

# Primer paso: Solicitar al usuario la cantidad de segundos
segundos = int(input("Ingrese la cantidad de segundos: "))

# Segundo paso: Calcular la cantidad de horas, minutos y segundos restantes utilizando operaciones aritméticas.
horas = segundos // 3600
minutos = (segundos % 3600) // 60
segundos_restantes = segundos % 60 

# Finalmente, se imprime en pantalla la cantidad de segundos ingresada y su equivalente en horas, minutos y segundos.
print(f"{segundos} segundos equivalen a {horas} horas, {minutos} minutos y {segundos_restantes} segundos")