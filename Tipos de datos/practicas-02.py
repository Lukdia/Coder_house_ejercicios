#Decir cual es numero del medio

numero1 = int(input("Ingrese primer numero: "))

numero2 = int(input("Ingrese segundo  numero: "))

numero3 = int(input("Ingrese tercer numero: "))

if numero1 < numero2 < numero3 or numero3 < numero2 < numero1:
    print("El numero es del medio es: ", numero2)
elif numero2 < numero1 < numero3 or numero3 < numero1 < numero2:
    print("El numero es del medio es: ", numero1)
else:
    print("numero del medio es: ", numero3)    
