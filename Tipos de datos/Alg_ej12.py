#Hacer un algoritmo que calcule el total a pagar por la compra de  camisas.
#Si se compran tres camisas o más se aplica un descuento del  20% sobre el total de la compra
#y si son menos de tres camisas un descuento del 10%


camisas = int(input("¿Cuantas camisas desea comprar?: "))
precio = 20000

if camisas > 3:
    precio_d = precio - precio *20 /100 
    precio_f = precio_d * camisas
    print("El precio por la compra de",camisas ,"con un descuento del %20 es: ", precio_f)
else:
    precio_d = precio - precio *10 /100 
    precio_f = precio_d * camisas
    print("El precio por la compra de",camisas ,"con un descuento del %10 es: ", precio_f)  