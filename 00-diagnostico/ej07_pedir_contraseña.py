# Pedimos ingresar una contraseña al usuario y verificamos si cumple con los requisitos de seguridad.
contraseña = input("Ingresa tú contraseña:")

# Usamos dos variables booleanas para verificar si la contraseña tiene al menos una letra mayúscula y un número.
tiene_mayusculas = False 
tiene_numeros = False

# Recorremos cada caracter de la contraseña ingresada para verificar si cumple con los requisitos.
for caracter in contraseña:
    if caracter.isupper(): # EL metodo isupper() verifica si el caracter es una letra mayúscula. Si es así, se establece la variable tiene_mayusculas en True.
        tiene_mayusculas = True
    if caracter.isdigit(): # EL metodo isdigit() verifica si el caracter es un dígito. Si es así, se establece la variable tiene_numeros en True.
        tiene_numeros = True

# Verificamos si la contraseña cumple con los requisitos de seguridad: al menos 8 caracteres, una letra mayúscula y un número.
if len(contraseña) >= 8 and tiene_mayusculas and tiene_numeros:
    print("Contraseña válida") # Si la contraseña cumple con los requisitos, se imprime un mensaje indicando que es válida.
else:
    print("Contraseña inválida. Debe tener al menos 8 caracteres, una letra mayúscula y un número.")
    # Si la contraseña no cumple con los requisitos, se imprime un mensaje indicando que es inválida y se especifican los requisitos que debe cumplir.