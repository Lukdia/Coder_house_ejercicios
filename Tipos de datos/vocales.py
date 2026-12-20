#Crear una función contar_vocales(), que reciba una palabra y cuente
#cuantas letras "a" tiene, cuantas letras "e" tiene y así hasta completar todas
#las vocales.


cadena = input("Ingrese una frase: ")
vocales = "aeiou"
cont_vocales = 0
cont_consonantes = 0

for i in cadena:
    if i in vocales:
        cont_vocales += 1
    elif i != " ":
        cont_consonantes += 1

print("Cantidad de vocales:", cont_vocales)
print("Cantidad de consonantes:", cont_consonantes)