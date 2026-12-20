#Un obrero necesita calcular su salario semanal, el cual se obtiene de la  siguiente manera: 
#a. Si trabaja 40 horas o menos se le paga $3000 por hora 
#b. Si trabaja más de 40 horas se le paga $3000 por cada una de las  primeras 40 horas y un 50% más por cada hora extra. 
hora_trabajo=float(input("Ingrese las horas trabajadas en la semana: "))
if  hora_trabajo > 40:
  hora_extra =  hora_trabajo - 40
  salario_extra =(hora_extra * 3000) + (hora_extra * 3000* 50 / 100) 
  salario = salario_extra +(40*3000) 
  print(salario)
else:
 salario = hora_trabajo * 3000
 print(salario)