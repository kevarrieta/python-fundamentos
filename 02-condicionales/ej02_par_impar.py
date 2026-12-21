# Ask the user to enter a number
numero = int(input("Ingrese un número: "))

if numero % 2 == 0: # Check if the number is even
    print(f"El número {numero} es par")
else:
    print(f"El número {numero} es impar")  # If the number not is even, it is odd