# Se ingresa una frase y el programa cuenta la frecuencia de cada palabra en la frase.
frase = input("Ingrese una frase:").lower().split()

# Creamos un diccionario vacío llamado "frecuencia" para almacenar la frecuencia de cada palabra en la frase ingresada.
frecuencia = {} 

# Se recorre cada palabra en la lista de palabras obtenida al dividir la frase ingresada.
for palabra in frase: 
    if palabra in frecuencia: # Si la palabra ya está en el diccionario "frecuencia", significa que ya se ha contado antes, por lo que se incrementa su valor en 1.
        frecuencia[palabra] += 1 
    else: # Si la palabra no está en el diccionario "frecuencia", significa que es la primera vez que se encuentra, por lo que se agrega con un valor de 1.
        frecuencia[palabra] = 1
print("Frecuencia de palabras:")  # Se imprime un mensaje indicando que se mostrará la frecuencia de palabras.

# Usamos item() para obtener tanto la palabra como su cantidad de ocurrencias en el diccionario "frecuencia".
for palabra, cantidad in frecuencia.items(): 
    print(f"{palabra}: {cantidad}") # Finalmente, se imprime cada palabra junto con su cantidad de ocurrencias en la frase ingresada.