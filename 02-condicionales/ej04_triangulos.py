# Ask the user to enter three sides
lado1 = float(input("Ingresa el primer lado: ")) 
lado2 = float(input("Ingresa el segundo lado: "))
lado3 = float(input("Ingresa el tercer lado: "))

# Check if the sides form a valid triangle
if lado1 + lado2 <= lado3:
    print("Error intenta de nuevo")
elif lado1 + lado3 <= lado2:
    print("Error intenta de nuevo")
elif lado2 + lado3 <= lado1:
    print("Error intenta de nuevo")
else:
    # Classify the triangle based on its sides
    if lado1 == lado2 and lado2 == lado3:
        print("Tu triangulo es Equilatero")
    elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
        print("Tu triangulo es Isóseles")
    else:
        print("Tu triangulo es Escaleno")