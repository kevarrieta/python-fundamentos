# Calculadora de propina e IVA
# Se ingresa el monto de la cuenta y se convierte a tipo float para permitir decimales.
cuenta = float(input("Ingrese el monto de la cuenta:"))

iva = cuenta * 0.19 # Se calcula el monto del IVA aplicando el 19% al monto de la cuenta.
propina = cuenta * 0.10 # Se calcula el monto de la propina aplicando el 10% al monto de la cuenta.
total = cuenta + iva + propina # Se calcula el total sumando el monto de la cuenta, el monto del IVA y el monto de la propina.

#Finalmente, se imprime en pantalla el monto de la cuenta, el monto del IVA, el monto de la propina y el total calculado.
print(f"El monto de la cuenta es: {cuenta}$")
print(f"El monto del IVA es: {iva}$")
print(f"El monto de la propina es: {propina}$")
print(f"El total es: {total}$")