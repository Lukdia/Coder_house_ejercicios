#Tuplas (8,9,10,5,4,8)
#Tupla_de_unico_valor(4,)


#Concatenar tuplas las tuplas no tiene .append

numeros = (1,2,3,4,5)
numeros +=(6,7,8,9)
print(numeros)

#Las tuplas son inmutables

#las tuplas pueden usar la funcion LEN

numeros = (1,2,3,4,5)
print(len(numeros))

#puede usar la funcion count

numeros = (1,2,3,4,5,5,5,)
print(numeros.count(5))

#puede usar la funcion index

numeros = (1,2,3,4,5,5,5,)
print(numeros.index(4))

#Datos anidados
a = [1,2,3]
b = [4,5,6]
c = [7,8,9]

resultado = [a,b,c]
print(resultado)

print(resultado[0])

print(resultado[0][1])

#En Python, podemos convertir una lista a una tupla haciendo uso de la función tuple()
#y a su vez, podemos hacer lo mismo, pero a la inversa, es decir,
#convertir una tupla a lista usando la función list().

numeros =  (1,2,3,4)
numeros = list (numeros)
print(numeros)
datos = [1, -5, 123,34, "Una cadena", "Otra cadena"]
datos= tuple(datos)
print(datos)

