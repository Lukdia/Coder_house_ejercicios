cont_a=0
cont_e=0
cont_i=0
cont_o=0
cont_u=0
palabra=input("Ingrese una palabra: ")
for i in  palabra:
    if i== "a":
        cont_a =cont_a +1
    elif i== "e":
        cont_e=cont_e+1
    elif i== "i":
        cont_i= cont_o+1
    elif i== "o":
        cont_o= cont_o+1
    elif i== "u":
        cont_u=cont_u+1

vocales = cont_a + cont_e + cont_i + cont_o + cont_u

print(f"Tiene {vocales} esa palabra")