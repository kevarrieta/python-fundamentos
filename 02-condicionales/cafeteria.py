print("Nuestro menú es el siguiente:")

print("Tinto = $2.500")
print("Empanadas = $3.500")
print("Jugo = $4.000")
print("Sándwich = $8.000")

tinto = int(input("¿Cuántos tintos quieres?: "))
empanada = int(input("¿Cuantas empanadas quieres?: "))
jugo = int(input("¿Cuantos jugos quieres?: "))
sandwich = int(input("¿Cuántos sándwiches quieres?: "))

precio_tinto = 2500
subtotal_tinto = precio_tinto * tinto
precio_empanadas = 3500
subtotal_empanadas = precio_empanadas * empanada
precio_jugo = 4000
subtotal_jugo = precio_jugo * jugo
precio_sandwich = 8000
subtotal_sandwich = precio_sandwich * sandwich

subtotal_general = subtotal_tinto + subtotal_empanadas + subtotal_jugo + subtotal_sandwich
if subtotal_general <= 20000:
    descuento = 0
    total_a_pagar = subtotal_general
    print(f"Tienes un valor a pagar de {subtotal_general}")
else:
    descuento = subtotal_general * 0.1
    descuento_total = subtotal_general - descuento
    total_a_pagar = descuento_total
    print(f"Tienes un descuento del 10%, tu valor a pagar es de {total_a_pagar}")

print("ESTE ES EL RECIBO DE TU COMPRA")

print(f"Tinto = {tinto} unidades --- ${subtotal_tinto} ")
print(f"Empanadas = {empanada} unidades --- ${subtotal_empanadas}")
print(f"Jugo = {jugo} unidades --- ${subtotal_jugo}")
print(f"Sándwich = {sandwich} unidades --- ${subtotal_sandwich}")

print(f"SUBTOTAL = ${subtotal_general}")
print(f"DESCUENTO = ${descuento}")
print(f"TOTAL A PAGAR = ${total_a_pagar}")