#Resuelva los siguientes ejercicios aplicando la estrategia de solución que considere más adecuada usando las estructuras de programación vistas, en el modelo de algoritmo que se sienta más seguro (pseudocódigo o diagrama de fujo).
#Una compañía de venta de pasajes desea registrar las ventas del mes y generar datos para sus estadísticas. Por cada venta conoce:
#Nombre del cliente
#DNI
#Destino (Cataratas, Bariloche, Salta o Ushuaia)
#Tipo de alojamiento (Hostel, hotel o cabaña)
#Cantidad de días
#Cantidad de pasajeros
#Servicios (Sólo desayuno, pensión completa)
#Generar un programa que, ingresando nombre del cliente, destino y Servicios, cuente cuántos eligieron sólo desayuno en cada lugar de destino.
#Generar otro programa que, ingresando DNI del cliente, tipo de alojamiento, cantidad de días y cantidad de pasajeros informe cuántos pasajeros se alojaron en hotel por más de tres días.
desayuno_b=0
desayuno_s=0
desayuno_u=0
total_d_b=0
total_d_s=0
total_d_u=0
while True:
    print("Ingrese nombre del cliente, DNI, Destino que desea ir, Bariloche, Salta, Ushuaia: ")   
    nombre= input("Ingrese su nombre :")
    dni=int(input("Ingrese su dni: "))
    destino=input("Ingrese uno de los destinos marcados, Bariloche, Salta, Ushuaia: ")
    servicios=input("cual servicio desea elegir, Desayuno, Completo: ")

    if destino =="Bariloche":
        if servicios =="Desayuno":
            desayuno_b= desayuno_b+1
            total_d_b = desayuno_b
    elif destino == "Salta":
       if servicios=="Desayuno":
          total_d_s= desayuno_s
          desayuno_s= desayuno_s+1
    elif desayuno_u =="Ushuaia":
        if servicios == "Desayuno":
            desayuno_u=desayuno_u+1
            total_d_u=desayuno_u
    
    print(f"El cliente {nombre}, se fue a {destino} y ordeno un {servicios}")
    fin=input("Desea continuo o finalizar, Si o no: ")
    if fin =="si":
       break
print(f"En bariloche se pidieron un total de {total_d_b} desayunos")
print(f"En Salta se pidieron un total de {total_d_s} desayunos")
print(f"En Ushuaia se pidieron un totl de {total_d_u} desayunos")







#Tipo de alojamiento (Hostel, hotel o cabaña)
#Cantidad de días
#Cantidad de pasajeros
#Generar otro programa que, ingresando DNI del cliente, tipo de alojamiento,
# cantidad de días y cantidad de pasajeros informe cuántos pasajeros se alojaron en hotel por más de tres días.
#Tipo de alojamiento (Hostel, hotel o cabaña)
#cant_pas=0
#while True:
#    print("Ingrese los dias que se piensa hospedar, cuantos pasajeros son y tipo de alojamiento ")
#    alojamiento=input("Tipo de alojamiento, Hostel, Hotel, Cabaña: ")
#    dias = int(input("Cantidad de dias que se piensan quedar: "))
#    pasajeros= int(input("Ingrese la cantidad de pasajeros: "))
#    if alojamiento == "Hotel":
#        if dias>3:
#            cant_pas=cant_pas + pasajeros
#    fin=input("Si desea seguir ingresando poner si, no para finalizar: ")        
#    if fin =="si":
#        break

#    print(f"Se van a quedar {dias} en el {alojamiento} y son {pasajeros} pasajeros")    

#print(f"La cantidad de que se alojaron por mas de 3 dias en el hotel fueron de {cant_pas} pasajeros")