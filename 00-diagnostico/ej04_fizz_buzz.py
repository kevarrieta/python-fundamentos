# Generamos un bucle que recorra los números del 1 al 30
for Numeros in range(1, 31):
    if Numeros % 3 == 0 and Numeros % 5 == 0: # Se verifica si el número es divisible entre 3 y 5, en cuyo caso se imprime "FizzBuzz".
        print("FizzBuzz")
    elif Numeros % 3 == 0: # Se verifica si el número es divisible entre 3, en cuyo caso se imprime "Fizz".
        print("Fizz")
    elif Numeros % 5 == 0: # Se verifica si el número es divisible entre 5, en cuyo caso se imprime "Buzz".
        print("Buzz")
    else:
        print(Numeros) # Si el número no es divisible entre 3 ni entre 5, se imprime el número tal cual.