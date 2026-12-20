#Solicitar al usuario que ingrese números enteros positivos y, por cada
#uno, imprimir la suma de los dígitos que lo componen. La condición de
#corte es que se ingrese el número -1. Al finalizar, mostrar cuántos de los
#números ingresados por el usuario fueron números pares.

pares = 0  

while True:
    numero = int(input("Ingrese un número positivo (-1 para terminar): "))
    
    if numero == -1:  
        break
    
    if numero <= 0:  
        print(" Debe ingresar un número positivo")
        continue
    
    temp = numero
    suma_digitos = 0
    while temp > 0:
        suma_digitos += temp % 10
        temp //= 10
    
    print(f"La suma de los dígitos de {numero} es: {suma_digitos}")
    
    
    if numero % 2 == 0:
        pares += 1

print(f"Cantidad de números pares ingresados: {pares}")


