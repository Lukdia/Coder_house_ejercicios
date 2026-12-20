#1 recorrer de 1 al 10, decir cuántos fueron negativos,
#  cuantos ceros, y cuántos positivos, y sumar los positivos.

negativos = 0
ceros = 0
positivos = 0
suma_positivos = 0

for i in range(10):
    numero = int(input("Ingrese un número: "))
    
    if numero < 0:
        negativos = negativos + 1
    elif numero == 0:
        ceros = ceros + 1
    else:
        positivos = positivos + 1
        suma_positivos = suma_positivos + numero

print("Cantidad de negativos:", negativos)
print("Cantidad de ceros:", ceros)
print("Cantidad de positivos:", positivos)
print("Suma de positivos:", suma_positivos)
