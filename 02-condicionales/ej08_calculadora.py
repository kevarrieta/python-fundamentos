primera_cantidad = float(input("Ingresa una cantidad: "))
segunda_cantidad = float(input("Ingresa otra cantidad: "))
operacion = input("Ingresa la operación que deseas utilizar: ")

if operacion == "+":
    print(f"El resultado de la operación es: {primera_cantidad + segunda_cantidad}")
elif operacion == "-":
    print(f"El resultado de la operación es: {primera_cantidad - segunda_cantidad}")
elif operacion == "*":
    print(f"El resultado de la operación es: {primera_cantidad * segunda_cantidad}")
elif operacion == "/" and segunda_cantidad == 0:
    print("Error no puedes dividir por 0") 
else:
    if operacion == "/":
        print(f"El resultado de la operación es: {primera_cantidad / segunda_cantidad}")
    else:
        print("Operación no valida")