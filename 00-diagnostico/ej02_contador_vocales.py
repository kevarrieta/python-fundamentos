# Primero se solicita al usuario que ingrese un texto para contar las vocales.
texto = input("Ingrese un texto para contar las vocales:").lower()

contador = 0  # El contador se inicializa en 0 para luego ir sumando las vocales encontradas en el texto ingresado por el usuario.

for letra in texto: # Se itera por cada letra del texto ingresado por el usuario.
    if letra in "aeiou":  # Si la letra es una vocal, se incrementa el contador en 1.
        contador += 1
print(f"El texto ingresado tiene {contador} vocales.") 
# Finalmente, se imprime el resultado final indicando la cantidad de vocales encontradas en el texto ingresado por el usuario.