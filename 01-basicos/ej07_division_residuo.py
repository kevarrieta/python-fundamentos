# Calculadora de división y residuo
# Se solicita al usuario que ingrese el dividendo y el divisor.
dividendo = int(input("Ingrese el dividendo: "))
divisor = int(input("Ingrese el divisor: "))

#Se calcula el cociente y el residuo utilizando la división entera y el operador módulo. 
cociente = dividendo // divisor
residuo = dividendo % divisor
igualdad = divisor * cociente + residuo # Se verifica la igualdad entre el dividendo y la suma del producto del divisor por el cociente más el residuo.

# Finalmente, se imprime en pantalla el cociente, el residuo y la verificación de la igualdad.
print("Cociente:", cociente)
print("Residuo:", residuo)
print(f"Verificación: {divisor} * {cociente} + {residuo} = {igualdad}")