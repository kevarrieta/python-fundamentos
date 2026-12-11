valor = int(input("Ingresa el valor total de tu compra: "))
descuento_5 = valor * 0.05
descuento_10 = valor * 0.10
total_1 = valor - descuento_5
total_2 = valor - descuento_10
if valor >= 100000:
    print(f"Tienes un descuento del 10%, el total de tu compra es de {total_2}$")
elif valor >= 50000:
    print(f"Tienes un descuento del 5%, el total de tu compra es de {total_1}$ ")
elif valor <= 49999:
    print(f"Sin descuento.")