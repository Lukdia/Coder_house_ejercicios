#Se tiene una cadena de texto, pero al revés. 
#Al parecer contiene el nombre de un alumno, la nota de un examen y la materia. 
#De forma individual, realiza lo siguiente: 

#Dar vuelta la cadena y asignarla a una variable llamada cadena_volteada. 
#Para devolver una cadena dada vuelta se usa el tercer índice negativo con slicing: cadena[::-1]. 
#Extraer nombre y apellido, almacenarlo en una variable llamada nombre_alumno 
#Extraer la nota y almacenarla en una variable llamada nota.
#Extraer la materia y almacenarla en una variable llamada materia. 
#Mostrar por pantalla la siguiente estructura: 

#NOMBRE APELLIDO ha sacado un NOTA en MATERIA

nombre_alumno = "Jose"
nota = "7"
materia = "Programacion"

cadena =  nombre_alumno +" " + nota +" "+ materia
 
cadena_volteada = cadena[::-1]

print(cadena_volteada)

cadena = cadena_volteada[::-1]

print(cadena)