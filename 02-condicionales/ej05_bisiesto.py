# Ask the user to enter the year
año = int(input("Ingresa un año para identificar si es bisiesto o no: "))

if año % 400 == 0: # Check if the year is a multiple of 400
    print("El año es bisiesto")
elif año % 100 == 0: # Check if the year is a multiple of 100
    print("El año no es bisiesto")
elif año % 4 == 0:
    print("El año es bisiesto") # Check if the year is a multiple of 4
    
    # If none of the previous conditions are true
else: 
    print("El año no es bisiesto")