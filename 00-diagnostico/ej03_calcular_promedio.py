# Primero se solicita al usuario que ingrese las notas separadas por comas para calcular el promedio.
Nota = (input("Ingrese las notas separadas por comas:"))
Nota = Nota.split(",") # Se utiliza el método split() para separar las notas ingresadas por el usuario en una lista, utilizando la coma como delimitador.

notas = [] # Se crea una lista vacía llamada "notas" para almacenar las notas convertidas a tipo float.
for nota in Nota:
    notas.append(float(nota)) # Se itera por cada nota en la lista "Nota" y se convierte a tipo float antes de agregarla a la lista "notas".

suma = sum(notas) # Se calcula la suma de todas las notas utilizando la función sum() y se almacena en la variable "suma".

cantidad = len(notas) # Se calcula la cantidad de notas utilizando la función len() y se almacena en la variable "cantidad".

promedio = suma / cantidad # Se calcula el promedio dividiendo la suma de las notas entre la cantidad de notas.
print("El promedio de las notas es:", promedio) 
# Finalmente se imprime el resultado final indicando el promedio calculado.