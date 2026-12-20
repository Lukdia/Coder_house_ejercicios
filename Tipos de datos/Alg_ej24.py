contador =0
letra = input("Que letra desea buscar ")

while True:
    nombre = input("Ingrese un nombre o palabra fin ")
    if nombre == "fin":
        break
    for caracter in nombre:
        if caracter == letra:
            contador = contador +1


print(f"La {letra} se repite {contador}")                       


