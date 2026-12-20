#Escribí un programa que permita al usuario ingresar 6 números enteros,
#que pueden ser positivos o negativos. Al finalizar, mostrar la sumatoria de
#los números negativos y el promedio de los positivos. No olvides que no
#es posible dividir por cero, por lo que es necesario evitar que el programa
#arroje un error si no se ingresaron números positivos.
positivo = 0
acu_pos = 0
negativos = 0
vector =[]

for i in range (6):
    numero = 0
    while numero ==0:
        numero= int(input("Ingrese un numero distinto de cero: "))
        if numero == 0:
            print("El numero debe ser distinto de cero")
        elif numero > 0:
            positivo +=1
            acu_pos += numero    
        elif numero < 0:
            negativos += numero    
       
    vector.append(numero)


promedio =  acu_pos / positivo  
print("Ingresaste los numeros: ",vector )
print("La suma de los negativos son: ", negativos)
print("El promedio de los positivos son: ", promedio)


#print("En orden inverso:", numeros[::-1])
