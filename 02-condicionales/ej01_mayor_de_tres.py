#Ask the user to enter three numbers
numero1 = int(input("Ingrese el primer número: "))
numero2 = int(input("Ingrese el segundo número: "))
numero3 = int(input("Ingrese el tercer número: "))

if numero1 >= numero2 and numero1 >= numero3: # Check if the first number is the largest
    print(f"El número mayor es: {numero1}")
elif numero2 >= numero1 and numero2 >= numero3: # Check if the second number is the largest
    print(f"El número mayor es: {numero2}")
elif numero3 >= numero1 and numero3 >= numero2: # Check if the third number is the largest
    print(f"El número mayor es: {numero3}")