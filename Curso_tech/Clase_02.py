#Hacer una lista de compra usando print#


print("Lista de compras")
print("Verduras")
print("Carne")
print("Fideos")
print("Harinas")
print("Lacteos")
print("Jugos")
print("Limpieza")



"""Escribir un programa que guarde en variables el
monto del ingreso de cada uno de los primeros 6
meses del año.

Luego, calcular y guardar en otra variable el
promedio de esos valores.

Por último, mostrar una leyenda que diga “El
ingreso promedio en el semestre es de xxxxx”
donde “xxxxx” es el valor calculado."""

enero = 1450
febrero = 1740
marzo = 110
abril = 1990
mayo = 350
junio = 987


promedio = (enero + febrero + marzo + abril + mayo + junio) / 6


print(f"El ingreso promedio en el semestre es de {promedio:.2f}")
