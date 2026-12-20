"""Descripción de la actividad. 

Trabajaremos con el notebook de la sesión, específicamente sobre la temática de Sets. 
Crear un conjunto en Python que posea los siguientes elementos: 

Colores: Rojo, Blanco, Azul.
Posteriormente, agrega nuestro set de colores, los valores de: Violeta y Dorado
Elimina a los colores: Celeste, Blanco y Dorado

Pregunta: ¿Qué pasa si queremos eliminar el color Celeste utilizando el método discard?"""
#El método discard no generará un error si el elemento que intentas eliminar no está presente en el conjunto.
#En este caso, si intentas eliminar "Celeste"
#con discard, simplemente no ocurrirá nada y el conjunto permanecerá igual

Colores ={"Rojo","Blanco","Azul"}
Colores.update(["Violeta","Dorado"])
Colores.add ("Violeta")
Colores.add("Dorado")

print(Colores)

Colores.discard("Celeste")
Colores.discard("Blanco")
Colores.discard("Dorado")

print(Colores)


#DICCIONARIO
#Compuesto por una dupla de valores
# usuario = {llave:valor,llave:valor}