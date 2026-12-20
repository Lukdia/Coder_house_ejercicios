#Una persona enferma, que pesa 65 kg, 
#se encuentra en reposo y desea  saber cuántas calorías consume su cuerpo 
#durante el tiempo ingresado  que realice una misma actividad. 
#Las actividades que tiene permitido  realizar son únicamente dormir o estar sentado en reposo.
#Los datos  que tiene son que estando dormido consume 1.08 calorías por minuto y  
#estando sentado en reposo consume 1.66 calorías por minuto. 

dormir_c = float(input("Ingrese la cantidad de horas que durmio: "))
sentado_c= float(input("Ingrese la cantidad de horas que paso sentado en reposo: "))

calorias_d = dormir_c * 60 * 1.08
calorias_s=sentado_c * 60 *1.66

print("Usted gasto ", calorias_d ,"durmiendo" )
print("Tambien ",calorias_s,"con el tiempo que estuvo sentado en reposo")