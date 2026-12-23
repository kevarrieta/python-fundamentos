#? Case 1: Number = 5
#* Expected result: The multiplication table of 5, from 5 x 1 to 5 x 10.

#? Case 2: Number = 8
#* Expected result: The multiplication table of 8, from 8 x 1 to 8 x 10.

#? Case 3: Number = 0
#* Expected result: All results must be 0.

# Ask the user to enter a number
numero = int(input("Ingrese un número para generar su tabla de multiplicar:"))

# Generate the multiplication table
for tabla in range (1,11):  #Repeat the loop from 1 to 10
    resultado = numero * tabla 
    print(f"{numero} x {tabla} = {resultado}")  