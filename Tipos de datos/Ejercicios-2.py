#Crea un programa que tome una cadena de texto como entrada del usuario#
#Luego, muestra por pantalla los primeros tres caracteres de la cadena#
#seguidos por los tres últimos caracteres#
#Además, concatena ambos subconjuntos y muestra el resultado.#

# Tomar una cadena de texto como entrada del usuario
cadena = input("Ingresa una cadena de texto: ")

# Obtener los primeros tres caracteres
primeros_tres = cadena[:3]

# Obtener los tres últimos caracteres
ultimos_tres = cadena[-3:]

# Concatenar ambos subconjuntos
resultado = primeros_tres + ultimos_tres

# Mostrar los resultados
print("Primeros tres caracteres:", primeros_tres)
print("Tres últimos caracteres:", ultimos_tres)
print("Concatenación:", resultado)

#Una lista en Python es una estructura de datos que puede contener varios elementos.#
#Puedes definir una lista de manera sencilla utilizando corchetes [] y separando los elementos por comas.#
#Aquí tienes un ejemplo de cómo definir una lista sencilla:#

mi_lista = [1, 2, 3, "Hola", 5.0, True]


#En este ejemplo, mi_lista es una lista que contiene diferentes tipos de elementos,#
#incluyendo números enteros, una cadena de texto, un número decimal y un valor booleano.#
#Puedes acceder a elementos específicos de la lista mediante su índice.#
#Los índices en Python comienzan desde 0. Por ejemplo:#

print(mi_lista[0])  # Imprime el primer elemento: 1
print(mi_lista[3])  # Imprime el cuarto elemento: "Hola"

#Recuerda que los elementos de una lista pueden ser de cualquier tipo# 
#y pueden mezclarse libremente en una sola lista.#