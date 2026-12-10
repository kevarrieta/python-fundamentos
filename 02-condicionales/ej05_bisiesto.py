año = int(input("Ingresa un año para identificar si es bisiesto o no: "))

if año % 400 == 0:
    print("El año es bisiesto")
elif año % 100 == 0:
    print("El año no es bisiesto")
elif año % 4 == 0:
    print("El año es bisiesto")
else:
    print("El año no es bisiesto")