#Escribí un programa que, dada una frase por el usuario, la muestre
#invertida.

#frase = input("Ingrese una frase: ")

#invertir = frase[::-1] 

#print(invertir)


palabra = input("ingrese una palabra: ")
invertida = ""  # aquí guardamos la palabra invertida

for letra in palabra:
    invertida = letra + invertida  # agregamos cada letra al inicio

print("Palabra original:", palabra)
print("Palabra invertida:", invertida)