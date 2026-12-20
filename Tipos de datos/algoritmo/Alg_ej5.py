#Escribí un programa que le solicite al usuario su edad y la guarde en una
#variable. Que luego solicite la cantidad de artículos comprados en una
#tienda y la guarde en otra variable. Finalmente, mostrar en pantalla un
#valor de verdad (True o False) que indique si el usuario es mayor de 18
#años de edad y además compró más de 1 artículo.

edad= int(input("Ingrese su edad: "))
art= int(input("Ingrese la cántidad de articulos comprado: "))

if edad > 18:
    print("Es mayor de 18 años")
else:
    print("Es menor de edad")

if art > 1:
    print("Articulos comprados:",art)
else:
    print("No compro ningun articulo:",art)