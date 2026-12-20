# Un hombre desea saber cuánto dinero se genera por concepto de  intereses 
#sobre la cantidad que tiene en inversión en el banco. 
#El  decidirá reinvertir los intereses siempre y cuando estos excedan a  $7000,
#y en ese caso desea saber cuánto dinero tendrá finalmente en  su cuenta. 


dinero = float(input("Ingrese la el dinero para invertir: "))
tasa = int(input("Ingrese la tasa de interes anual: "))
tiempo = int(input("Ingrese el tieempo: "))
interes = dinero * tasa * tiempo / 100
print(f"El interes generado es de {interes}")
if interes > 7000:
    total = dinero + interes
    print("Como los intereses superan los $7000, se reinvierten.")
    print(f"El total final en la cuenta será {total}")
else:
    print("Los intereses no superan los $7000, no se reinvierten.")


