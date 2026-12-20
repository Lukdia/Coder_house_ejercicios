ventas= int(input("Ingrese las ventas "))
maximo = ventas 
dia = 1

for i in range (2,8):
    ventas= int(input("Ingrese las ventas ")) 

    if ventas > maximo:
        maximo = ventas 
        dia = i

print("La venta maxima es: ", maximo)
print("Ocurrio en el dia: ", dia)        

