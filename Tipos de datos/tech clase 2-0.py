
print("Lista de compra\n")
print("Verduras")
print("lacteos")
print("limpieza")





print("")
enero = 1450
febrero = 1740
marzo = 110
abril = 1990
mayo = 350
junio = 987


promedio = (enero + febrero + marzo + abril + mayo + junio) / 6


print(f"El ingreso promedio en el semestre es de {promedio:.2f}")



# Lista de ingresos de cada mes
ingresos = [1000, 1200, 1100, 1300, 1400, 1500]

# Nombres de los meses
meses = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio"]

# Imprimir el ingreso de cada mes
print("Ingresos por mes:")
for i in range(len(meses)):
    print(f"{meses[i]}: {ingresos[i]}")

# Calcular el promedio
promedio = sum(ingresos) / len(ingresos)

# Mostrar el resultado
print("El ingreso promedio en el semestre es de", promedio)