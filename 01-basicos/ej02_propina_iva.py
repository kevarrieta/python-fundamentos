cuenta = float(input("Ingrese el monto de la cuenta:"))
iva = cuenta * 0.19
propina = cuenta * 0.10
total = cuenta + iva + propina
print(f"El monto de la cuenta es: {cuenta}$")
print(f"El monto del IVA es: {iva}$")
print(f"El monto de la propina es: {propina}$")
print(f"El total es: {total}$")