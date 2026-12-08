# Calculadora de edad en días, horas y minutos
# Se solicita al usuario que ingrese su edad en años.
años = int(input("Ingrese su edad en años: "))

# Se calcula la edad en días, horas y minutos, utilizando la multiplicación para convertir los años a días, luego a horas y finalmente a minutos.
dias = años * 365
horas = dias * 24
minutos = horas * 60

# Finalmente, se imprime en pantalla la edad del usuario en días, horas y minutos.
print(f"Tu edad en días es: {dias} días")
print(f"Tu edad en horas es: {horas} horas")
print(f"Tu edad en minutos es: {minutos} minutos")