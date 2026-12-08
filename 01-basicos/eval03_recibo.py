# Evaluación programa que calcula el total de un recibo con descuento y el pago por persona

# Primer paso: Solicitar al usuario la cantidad del recibo y la cantidad de personas
recibo = int(input("Ingrese la cantidad del recibo: "))
personas = int(input("Ingrese la cantidad de personas: "))

# Segundo paso: Calcular el total del recibo con descuento y el pago por persona
descuento = 0.05 # El descuento es del 5%

total = recibo - (recibo * descuento) # Para calcular el total con descuento, se multiplica el recibo por el descuento y se resta del recibo original.
pago_por_persona = total / personas # Para calcular el pago por persona, se divide el total con descuento entre la cantidad de personas.
pesos_enteros_por_persona = int(pago_por_persona) # Para calcular el pago por persona en pesos enteros, se convierte el pago por persona a un número entero utilizando la función int().

# Finalmente, se imprime en pantalla el total del recibo, la cantidad de personas, el descuento aplicado, el total a pagar con descuento, el pago por persona y el pago por persona en pesos enteros.
print(f"El total del recibo es: {recibo}")
print(f"La cantidad de personas es: {personas}")
print(f"El descuento es del {descuento * 100}%")
print(f"El total a pagar con descuento es: {total}")
print(f"El pago por persona es: {pago_por_persona}")
print(f"El pago por persona en pesos enteros es: {pesos_enteros_por_persona}")