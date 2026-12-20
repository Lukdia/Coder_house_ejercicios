#Leer números enteros de teclado, hasta que el usuario ingrese el 0.
#Finalmente, mostrar la sumatoria de todos los números ingresados.

suma= 0
while True:
    numero = int(input("Ingrese un número positivo: "))
    if numero == 0:
        break

    suma +=numero

print("LA suma de los numeros son: ", suma)

