#Leer números enteros positivos de teclado, hasta que el usuario ingrese
#el 0. Informar cuál fue el mayor número ingresado.


mayor = 0 
numero = -1 

while numero != 0:
    numero = int(input("Ingrese un número positivo: "))
    if numero > mayor:
        mayor = numero  

print("El mayor número ingresado fue:", mayor)