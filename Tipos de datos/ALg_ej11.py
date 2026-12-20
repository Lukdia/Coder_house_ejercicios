# Hacer un algoritmo que imprima el nombre de un artículo, clave,
#precio original y su precio con descuento. El descuento lo hace en base  a la clave,
#si la clave es 01 el descuento es del 10% y si la clave es 02 el  descuento es del 20% (solo existen dos claves). 

while True:
    nombre = input("Ingrese  el nombre del articulo: ")
    precio = int(input("Ingrese el precio: "))
    clave = str(input("Ingrese la clave: "))
    if clave == "01":
        precio =precio -  precio *10 /100
        print(nombre)
        print(precio)
    elif clave == "02":
        precio =precio -  precio *20 /100
        print(nombre)
        print(precio)
    else:    
        print(nombre)
        print(precio)
    respuesta = input("¿Desea continuar? si o no: ")
    if respuesta == "no":
        break 