#Crea un programa que inicie con una lista de números enteros.#
#Luego, solicita al usuario un número entero #
#y un índice para reemplazar un elemento en la lista#
#por el nuevo número ingresado en el índice ingresado.# 
#Imprime la lista resultante#

# Iniciar con una lista de números enteros
lista_numeros = [10, 20, 30, 40, 50]

# Solicitar al usuario un número entero y un índice
nuevo_numero = int(input("Ingresa un nuevo número entero: "))
indice_reemplazo = int(input("Ingresa un índice para reemplazar: "))

# Verificar si el índice está dentro de los límites de la lista
if 0 <= indice_reemplazo < len(lista_numeros):
    # Reemplazar el elemento en el índice dado con el nuevo número
    lista_numeros[indice_reemplazo] = nuevo_numero

    # Imprimir la lista resultante
    print("Lista resultante:", lista_numeros)
else:
    print("El índice ingresado está fuera de los límites de la lista.")


#METODO DE BURBUJEO DE UNA LISTA#
# Crear una lista de números
mi_lista = [15, 3, 7, 1, 21, 9, 11]

# Imprimir la lista antes de ordenar
print("Lista antes de ordenar:", mi_lista)

# Aplicar el método de burbujeo para ordenar la lista
n = len(mi_lista)
for i in range(n):
    for j in range(0, n-i-1):
        # Intercambiar si el elemento encontrado es mayor que el siguiente elemento
        if mi_lista[j] > mi_lista[j+1]:
            mi_lista[j], mi_lista[j+1] = mi_lista[j+1], mi_lista[j]

# Imprimir la lista después de ordenar de menor a mayor
print("Lista después de ordenar de menor a mayor:", mi_lista)


#1. n = len(mi_lista): Calcula la longitud de la lista, es decir, cuántos elementos tiene.#

#2.for i in range(n): Inicia un bucle externo que se ejecutará tantas veces como la longitud de la lista#
#Este bucle es responsable de una "paseada" completa a través de la lista.#

#3.for j in range(0, n-i-1): Inicia un bucle interno que se ejecutará para cada elemento de la lista#
#hasta el elemento que ya está en su posición final después de los pases anteriores.#
#El índice j recorre los elementos de la lista.#

#4.if mi_lista[j] > mi_lista[j+1]:: Compara el elemento actual# 
#(mi_lista[j]) con el siguiente elemento (mi_lista[j+1]).#

#5.mi_lista[j], mi_lista[j+1] = mi_lista[j+1], mi_lista[j]:#
#Si el elemento actual es mayor que el siguiente, intercambia sus posiciones.#
#Esto se hace mediante una asignación múltiple en Python.#

#En resumen, el código realiza pases a través de la lista,#
#comparando elementos adyacentes y moviendo los elementos más grandes hacia el final de la lista.#
#Esto se repite hasta que la lista esté completamente ordenada.#
#La variable i en el bucle externo controla cuántos elementos#
#ya están en su posición final después de cada pase,#
#y el bucle interno (j) compara y mueve los elementos en consecuencia.#