# La función open() se utiliza para abrir el archivo de texto en modo lectura ("r"). El archivo se cierra automáticamente al salir del bloque with.
with open ("00-diagnostico/texto.txt", "r") as archivo: 
    lineas = archivo.readlines() # La función readlines() lee todas las líneas del archivo y las almacena en una lista llamada "lineas". Cada elemento de la lista representa una línea del archivo.
    print(f"El archivo tiene {len(lineas)} líneas") # Finalmente, se imprime el número de líneas del archivo.