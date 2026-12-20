#A partir de una variable llamada tupla, imprimir por pantalla de forma ordenada, lo siguiente:
#1. El último ítem de tupla
#2. El número de ítems de tupla
#3. La posición donde se encuentra el ítem 87 de tupla
#4. Una lista con los últimos tres ítems de tupla
#5. Un ítem que haya en la posición 8 de tupla
#6. El número de veces que el ítem 7 aparece en tupla



tupla = (8, 15, 4, 39, 5, 89, 87,  19, 7, -755, 88, 123, 2, 11, 15, 9, 355)

ultimo_item= tupla[-1:]

print(ultimo_item)

cantidad_item = len(tupla)

print(cantidad_item)

posicion_item =tupla.index(87)

print(posicion_item)

lista = [tupla[-3:]]

print(lista)

item = tupla[8]

print(item)

repetido = tupla.count(7)

print(repetido)


