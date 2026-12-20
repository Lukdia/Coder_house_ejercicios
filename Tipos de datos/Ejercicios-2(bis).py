lista = [1,2,3,4]  

lista2 = lista[:3] #Slicing  puede recortar los elementos de una lista tanto por su string o int

print (lista2)

lista = [1,2,3,4]

lista2 = lista[-3:] 

print (lista2)
#La primera función de las listas de la que estaremos hablando es APPEND. Esta función permite agregar un nuevo ítem al final 
#de una lista. La misma se escribe mi_lista.append(ítem_a_agregar)#

lista3 = [7,8,9,10,11]
lista3.append(12)
print (lista3)

lista4 =[5,7,3,2,1]
longitud= len(lista4)
print(longitud)

#Si append permite agregar un ítem al final de una lista, pop hace todo lo contrario, extrae el último ítem de una lista, sin modificar el resto de la lista. 
#Se escribe como mi_lista.pop().
#se puede especificar el elemento a eliminar

lista5 = [1,"comer",7,8,9,"Hola","Comunidad"]
lista6 =lista5.pop()
lista7 =[0,1,2,3,4,5,6,7,8,9]
lista7.pop(5)
numeros = [1,2,3,1,5,1,7,1,9,1]


print(lista6)
print(lista5)
print(lista7)

#Count cuenta el elemento repetido en la lista
numeros = [1,2,3,1,5,1,7,1,9]

print(numeros.count(1))

#index Busca un elemento y nos dice en que indice se encuentra

numeros2 = [1,2,3,1,5,1,7,1,9]

print(numeros2.index(9))


lista_1 =[0,1,2,3,4]

lista_2 = ["Hola","como","estas","Pedro"]

lista_1 .append(456789)
lista_1.append("Hola mundo")
print(lista_1)

lista_2 .append("Hola y adios")
lista_2.append(5555)
print(lista_2)

lista_1.pop(6)
lista_3 = lista_1
print(lista_3)

lista_4 = lista_2[1:-1]
print(lista_4)

lista_5 = lista_3 + lista_4
print(lista_5)


