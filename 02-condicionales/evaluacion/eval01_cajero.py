# Caso 1: Saldo = 100000, monto = 50000
# Resultado esperado: Retiro exitoso. Nuevo saldo = 50000.

# Caso 2: Saldo = 50000, monto = 55000
# Resultado esperado: "El monto debe ser múltiplo de 10000" (según el orden de validación).

# Caso 3: Saldo = 100000, monto = 0
# Resultado esperado: "Monto inválido".

saldo = int(input("Ingresa el saldo de tu cuenta: ")) 
if saldo <= 0: 
    print("Tu saldo es inexistente, intenta de nuevo.")
else: 
    monto = int(input("Ingresa el monto que deseas retirar: ")) 
    if monto <= 0:
        print("Monto inválido.")
    elif monto % 10000 != 0:
        print("Monto inválido: debe ser múltiplo de $10.000")
    elif monto > saldo:
        print("Saldo insuficiente.")
    else:
        nuevo_saldo = saldo - monto
        print(f"Retiraste un monto de ${monto}. Retiro exitoso :D")
        print(f"Tu nuevo saldo es de ${nuevo_saldo}.")

# Clasificación: con pista, inicialmente necesite ayuda con el operador para comprobar múltiplos.