texto = input("Ingrese un texto: ")
vocales = "aeiou"
consonantes = "bcdfghjklmnñpqrstvwxyz"
v = 0
c = 0

for letra in texto:
    for vocal in vocales:
        if letra == vocal:
            v += 1
            break
    for cons in consonantes:
        if letra == cons:
            c += 1
            break

print(f"Vocales: {v}, Consonantes: {c}")