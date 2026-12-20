#Identificación: Crea las siguientes variables
#dentificación: Crea las siguientes variables:
#Una lista de tus 3 películas favoritas.
#Una tupla con las coordenadas (latitud, longitud) de tu ciudad.
#Un conjunto de 3 lenguajes de programación que quieras aprender (incluye uno repetido al crear el conjunto para ver qué pasa).
#Un diccionario que represente un libro (con claves: titulo, autor, año).
#[] -> Listas (Corchetes)
#() -> Tuplas (Paréntesis)
#{} -> Diccionarios y Conjuntos (Llaves)

pelicula = ["terminator","volver al futuro","indiana jones"]
cordenadas = (10.3, -5)
lenguajes = {"c#", "javascript","phyton","javascript"}
libros = {"titulo": "los juegos del hambre",
          "autor":"Suzanne Collins",
          "año":"2008"}
print(type(pelicula))
print(type(cordenadas))
print(type(lenguajes))
print(type(libros))

print(pelicula[0])
cordenadas[0] = 10.2