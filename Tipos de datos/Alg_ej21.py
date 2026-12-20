#Crear un programa que permita al usuario ingresar los montos de las
#compras de un cliente (se desconoce la cantidad de datos que cargará, la
#cual puede cambiar en cada ejecución), cortando el ingreso de datos
#cuando el usuario ingrese el monto 0.
#Si ingresa un monto negativo, no se debe procesar y se debe pedir que
#ingrese un nuevo monto. Al finalizar, informar el total a pagar teniendo
#que cuenta que, si las ventas superan el total de $1000, se le debe
#aplicar un 10% de descuento.
monto_total=0
sin_descuento=0
print("Ingrese el monto a comprar si ingresa cero finalizara el programa")
print("Si es negativo le volvera a pedir que ingrese el monto")
print("Si el monto supera la cantidad estimada se le aplicara un descuento")
while True:
    ingreso = int(input("Ingrse la cantidad:  "))
    if ingreso == 0:
        print("Fin del programa")
        break
    elif ingreso <0:
        print("El numero no puede ser negativo")
    elif ingreso > 1000:
        descuento = ingreso-(ingreso*10/100)
        print(f"El precio tuvo un descuento del %10 y en total abonar es de {descuento}")
    elif ingreso < 1000:
        sin_descuento =  ingreso
        print(f"El precio tuvo un descuento del %10 y en total abonar es de {sin_descuento}")
    

monto_total= sin_descuento + descuento    
print(f"El precio final es {monto_total}")