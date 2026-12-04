dividendo = int(input("Ingrese el dividendo: "))
divisor = int(input("Ingrese el divisor: "))
cociente = dividendo // divisor
residuo = dividendo % divisor
igualdad = divisor * cociente + residuo
print("Cociente:", cociente)
print("Residuo:", residuo)
print(f"Verificación: {divisor} * {cociente} + {residuo} = {igualdad}")
