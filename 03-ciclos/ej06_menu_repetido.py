# Case 1: Select option 1, then option 3.
# Expected: Display the greeting and exit the program.

# Case 2: Select option 2, enter 5 and 8, then option 3.
# Expected: Display the result 13 and exit.

# Case 3: Select option 7, then option 3.
# Expected: Display an invalid option message and allow the user to exit.

opcion = 0

while opcion != 3:
    print("===== MENÚ PRINCIPAL =====")
    print("1. Saludar")
    print("2. Sumar dos números")
    print("3. Salir")

    opcion = int(input("Selecciona una opción: "))
    if opcion == 1:
        print("¡Hola! Bienvenido al programa.")
    elif opcion == 2:
        a = int(input("Ingresa un número: "))
        b = int(input("Ingresa otro número: "))
        suma = a + b 
        print(f"{a} + {b} = {suma}")
    elif opcion == 3:
        print("Gracias por utilizar el programa. ¡Hasta pronto!")
    else:
        print("Opción inválida. Intenta nuevamente.")