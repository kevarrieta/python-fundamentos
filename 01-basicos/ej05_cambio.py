#Calculadora de cambio de dinero
# Se solicita al usuario que ingrese la cantidad de dinero que desea cambiar.
cantidad = int(input("Ingrese la cantidad de dinero: "))

# Se calcula la cantidad de billetes y monedas necesarias para realizar el cambio, utilizando la división entera y el operador módulo para obtener el residuo.
billetes_50 = cantidad // 50000
cantidad = cantidad % 50000
billetes_20 = cantidad // 20000
cantidad = cantidad % 20000
billetes_10 = cantidad // 10000
cantidad = cantidad % 10000
billetes_5 = cantidad // 5000
cantidad = cantidad % 5000
monedas_1000 = cantidad // 1000
cantidad = cantidad % 1000

# Finalmente, se imprime en pantalla la cantidad de billetes y monedas necesarias para realizar el cambio.
print("Billetes de 50.000: ", billetes_50)
print("Billetes de 20.000: ", billetes_20)
print("Billetes de 10.000: ", billetes_10)
print("Billetes de 5.000: ", billetes_5)
print("Monedas de 1.000: ", monedas_1000)