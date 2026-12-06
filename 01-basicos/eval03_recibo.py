recibo = int(input("Ingrese la cantidad del recibo: "))
personas = int(input("Ingrese la cantidad de personas: "))
descuento = 0.05
total = recibo - (recibo * descuento)
pago_por_persona = total / personas
pesos_enteros_por_persona = int(pago_por_persona)
print(f"El total del recibo es: {recibo}")
print(f"La cantidad de personas es: {personas}")
print(f"El descuento es del {descuento * 100}%")
print(f"El total a pagar con descuento es: {total}")
print(f"El pago por persona es: {pago_por_persona}")
print(f"El pago por persona en pesos enteros es: {pesos_enteros_por_persona}")