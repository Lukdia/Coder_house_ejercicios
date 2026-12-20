#Escribí un programa que le solicite al usuario un número entero y
#muestre todos los números correlativos entre el 1 y el número ingresado
#por el usuari


cadena = input("Ingrese una frase: ")
vocales = "aeiou"

for x in vocales:
    contador = 0
    for i in cadena:
        if i == x:
            contador += 1
    print("Hay ",contador,"vocales")
