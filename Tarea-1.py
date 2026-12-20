#Trabajas en Coderhouse y te piden crear un programa que calcule la nota final# 
#de estudiantes del curso de Python. #
#La nota final se calcula en base a tres notas previas de las cuales,#
#cada una corresponde un porcentaje distinto de la nota final#
#Los porcentajes se detallan a continuación:#
#nota_1 cuenta como el 20% de la nota final
#nota_2 cuenta con el 30% de la nota final#
#nota_3 cuenta con el 50% de la nota final#

nota_1 = float(input("Ingrese su primera nota: "))
porcentaje_1 = nota_1 *0.2 

nota_2 = int(input("Ingrese su segunda nota: "))
porcentaje_2 = nota_2 * 0.3

nota_3 = int(input("Ingrese su tercera nota: "))
porcentaje_3 = nota_3 *0.5


promedio_final= (nota_1*porcentaje_1) + (nota_2* porcentaje_2) + (nota_3* porcentaje_3)

print(f"el promedio final es: {promedio_final}")





