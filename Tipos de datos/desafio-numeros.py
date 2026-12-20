#En nuestro trabajo, nos solicitan desarrollar un programa que permita calcular 
#el promedio final de los equipos de futbol en un torneo. 
#Para ello, debemos considerar tres aspectos: 

#jugaron 20 partidos durante el torneo, 
#los partidos poseen diferente puntaje según el resultado
#los partidos ganados 3 puntos, partido empatado 1 punto, partido perdido 0 puntos,
#el promedio final resulta de la cantidad de puntos totales divididos la cantidad de partidos


Equipo = input("ingrese el nombre del equipo: ")
Victorias = int(input("Ingrese la cantidad de Victorias: "))
Derrotas = int(input("Ingrese la cantidad de Derrotas: "))
Empates = int(input("Ingrese la cantidad de Empates: "))

partidos_ganados = Victorias *3
partidos_perdidos = Derrotas *0
partidos_empatados = Empates *1

puntaje = partidos_ganados + partidos_empatados + partidos_perdidos

promedio = puntaje /20 

print("Se gano:",Victorias, "partidos")
print("Se perdio:",Derrotas, "partidos")
print("Se Empato:",Empates, "partidos")
print("Los puntos conseguidos son: ", puntaje)
print("El promedio es: ", promedio)
