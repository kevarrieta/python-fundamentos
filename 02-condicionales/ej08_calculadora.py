# Ask the user to enter the first and second numbers
primera_cantidad = float(input("Ingresa una cantidad: "))
segunda_cantidad = float(input("Ingresa otra cantidad: "))
# Then ask the user to enter the desired operation
operacion = input("Ingresa la operación que deseas utilizar: ")

# Check the selected operation
if operacion == "+":
    print(f"El resultado de la operación es: {primera_cantidad + segunda_cantidad}")
elif operacion == "-":
    print(f"El resultado de la operación es: {primera_cantidad - segunda_cantidad}")
elif operacion == "*":
    print(f"El resultado de la operación es: {primera_cantidad * segunda_cantidad}")
elif operacion == "/" and segunda_cantidad == 0: # Check if the second number is zero
    print("Error no puedes dividir por 0")  
else:
    if operacion == "/":
        print(f"El resultado de la operación es: {primera_cantidad / segunda_cantidad}")
        # Display an error message for an invalid operation
    else:
        print("Operación no valida")