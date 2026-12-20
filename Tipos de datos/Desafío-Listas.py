
numeros = [10, 4, 2, 15, 8, 6, 3, 12, 7, 1, 20, 9]
print("Lista original:", numeros)

contador = 0
for n in numeros:
    contador = contador + 1

i = 0
while i < contador - 1:
    j = 0
    while j < contador - 1 - i:
        if numeros[j] > numeros[j + 1]:
            aux = numeros[j]
            numeros[j] = numeros[j + 1]
            numeros[j + 1] = aux
        j = j + 1
    i = i + 1

print("Lista ordenada:", numeros)
