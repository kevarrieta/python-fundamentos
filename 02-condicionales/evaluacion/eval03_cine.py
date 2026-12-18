# Caso 1: Edad = 4
# Resultado esperado: Entrada gratuita.

# Caso 2: Edad = 20, estudiante = "s", día = "miercoles"
# Resultado esperado: Descuento del 50%. Paga $7.000.

# Caso 3: Edad = 70, estudiante = "n", día = "lunes"
# Resultado esperado: Descuento del 30%. Paga $9.800.

entrada = 14000
edad = int(input("Ingresa tu edad: "))
if edad < 5:
    print("Entras gratis")
else:
    dia = input("Escribe el día de la función: ").lower()
    if dia == "miercoles":
        descuento = 0.50 * entrada
        valor_final = entrada - descuento
        print("Tienes un descuento del 50%")
        print(f"Tu valor a pagar es de ${valor_final}")
    else:
        estudiante = input("¿Eres estudiante? Escribe s <<para si>> o n <<para no>>: ")
        if estudiante == "s":
            descuento = 0.20 * entrada
            valor_final = entrada - descuento
            print("Tienes un descuento del 20%")
            print(f"Tu valor a pagar es de ${valor_final}")
        else:
            if edad >= 65:
                descuento = 0.30 * entrada
                valor_final = entrada - descuento
                print("Tienes un descuento del 30%")
                print(f"Tu valor a pagar es de ${valor_final}")
            else:
                print(f"El valor a pagar es de ${entrada}")

# Clasifición: Solo.
# Nota: Aplicar mejoras de validación.