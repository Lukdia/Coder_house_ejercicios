#Crear un programa que solicite el ingreso de números enteros positivos,
#hasta que el usuario ingrese el 0. Por cada número,
#informar cuántos dígitos pares y cuántos impares tiene.
#Al finalizar, informar la cantidad de dígitos pares y de dígitos impares leídos en total.
total_par = 0
total_impar = 0
while True:
    numero = int(input("Ingrese un número entero positivo 0 para salir: "))
    if numero == 0:
        break  
    pares = 0
    impares = 0
    for digito in str(numero):
        digito = int(digito)
        if digito % 2 == 0:
            pares = pares + 1
            total_par = total_par + 1
        else:
            impares = impares + 1
            total_impar = total_impar+ 1

    print(f"El número {numero} tiene {pares} dígitos pares y {impares} impares.")

print("En total se ingresaron:")
print("Dígitos pares:", total_par)
print("Dígitos impares:", total_impar)
