# Vector desordenado
vector = [5, 3, 8, 1, 2]
contador = 0
for elemento in vector:
    contador = contador + 1
print("Vector original:", vector)
i = 1
while i < contador:
    actual = vector[i]     # Guardamos el valor que vamos a insertar
    j = i - 1              # Posición anterior

    # Mientras el anterior sea mayor, lo movemos a la derecha
    while j >= 0 and vector[j] > actual:
        vector[j + 1] = vector[j]
        j = j - 1

    # Insertamos el valor actual en su posición correcta
    vector[j + 1] = actual
    i = i + 1 

print("Vector ordenado:", vector)
