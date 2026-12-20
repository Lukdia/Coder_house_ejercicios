#2. Escribí un programa que solicite al usuario ingresar la cantidad de
#kilómetros recorridos por una motocicleta y la cantidad de litros de
#combustible que consumió durante ese recorrido. Mostrar el consumo de
#combustible por kilómetro.

km = int(input("Ingrese la cántidad de kilometros recorridos: "))
combistible = 0.05
consumo = km * combistible
print("Los litros de combustibles gastados son: ",consumo,"L"," por los km recorridos que fueron: ", km)