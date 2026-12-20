"""""Crea un programa que solicite al usuario dos
números enteros.

Realiza las siguientes operaciones: suma,
resta, multiplicación, y módulo.

Muestra el resultado de cada operación en un
formato claro y amigable.

Asegúrate de incluir mensajes personalizados que
expliquen cada resultado, por ejemplo: "La suma
de tus números es: X"."""

numero1 = float(input("Ingrese el primer numero: "))

numero2 = float(input("Ingrese el segundo numero: "))

suma = numero1 + numero2

resta = numero1 - numero2

multiplicar = numero1 * numero2

division = numero1 / numero2

print("La suma es: ",suma)

print("La resta es: ", resta)

print("La multiplicacion es: ", multiplicar)

print("La division es: ", division)


""""Escribe un programa en Python que calcule la
propina que se debe dejar en un restaurante.

El script debe solicitar al usuario el monto total de
la cuenta y el porcentaje de propina que desea
dejar.

Utilizando operadores aritméticos, calcula la
cantidad de propina y el total a pagar (incluyendo
la propina).

Finalmente, muestra los resultados en la pantalla."""


cuenta = float (input("Imgrese el monto de la cuenta a paagr: "))

porcentaje =float(input("ingrese el porcentaje de propina a dejar: "))

propina =  cuenta * (porcentaje/100)

total = cuenta + propina

print(f"\nMonto de la cuenta: ${cuenta:.2f}")
print(f"Porcentaje de la propina: {porcentaje}%")
print(f"Propina: ${propina:.2f}")
print(f"Total a pagar: ${total:.2f}")


 
