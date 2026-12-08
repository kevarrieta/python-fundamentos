#El usuario ingresa una palabra y el programa verifica si es un palíndromo o no.
palabra = str(input("Ingrese una palabra: ")).lower()

invertida = palabra[::-1] # Se invierte la palabra ingresada utilizando slicing y se almacena en la variable "invertida".

if palabra == invertida: # Se compara la palabra original con la palabra invertida. Si son iguales, significa que la palabra es un palíndromo.
    print("La palabra es un palíndromo")
else: #Si la palabra original y la palabra invertida no son iguales, significa que la palabra no es un palíndromo.
    print("La palabra no es un palíndromo") 
    