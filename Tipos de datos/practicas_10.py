#Pedir un texto y decír cuántas vocales tenia y las consonantes


cadena = input("Ingrese una frase: ")
vocales = "aeiou"
cont_c=0
for x in vocales:
    contador = 0
    for i in cadena:
        if i == x:
            contador += 1
        else:
            cont_c=cont_c+1    
    print(f"Hay {contador} {x}.")

print("Las consonantes", cont_c)    