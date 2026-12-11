edad = int(input("Ingresa tu edad: "))
tarifa = int(input("Ingresa el valor actual de la tarifa: "))

descuento_100 = tarifa * 1.0
descuento_50 = tarifa * 0.5
total_descuento_1 = tarifa - descuento_100
total_descuento2 = tarifa - descuento_50

if edad < 0:
    print("Ni si quieras has nacido xD")
elif edad < 5:
    print(f"TIENES UN DESCUENTO DEL 100% : Tu valor a pagar es de {total_descuento_1}$")
elif edad <= 17:
    print(f"TIENES UN DESCUENTO DEL 50% : Tu valor a pagar es de {total_descuento2}$")
elif edad >= 65:
    print(f"TIENES UN DESCUENTO DEL 50% : Tu valor a pagar es de {total_descuento2}$")
else:
    print(f"Tienes un valor a pagar de {tarifa}$")