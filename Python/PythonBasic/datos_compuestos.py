#La lista se puede modificar
lista = ["Hola soy Cesar", "Dafne me avento a la calle como perro porque le daba problemas", True, 1.85]
print(lista[1])
print(lista[0])

#La tupla no se puede modificar
tupla = ("Hola soy Cesar", "Dafne me avento a la calle como perro porque le daba problemas", True, 1.85)

#Se modifica el codigo de lista
lista[0] = "Hola soy Giovas y voy a empezar una nueva vida"
print(lista)

#Este no se puede modificar
#tupla[1] = "A dafne no le tengo rencor pero si me dolio lo que hizo"
#print(tupla)

#Creacion de conjunto (set)
#No se puede modificar pero se puede crear una nueva varuable dentro de los corchetes
#Tampoco te deja imprimir una parte dentro de el conjunto
#No se puede repetir un conjunto
conjunto = {"Hola soy Cesar", "Dafne me avento a la calle como perro porque le daba problemas", True, 1.85}

#Esto no se puede modificar es incorrecto
#conjunto[1] = "Espero que le vaya bien y no le deseo nada malo en vdd, pero si fue fria"

conjunto = {"Poco a poco me siento mas tranquilo"}
print(conjunto)

#esto no se puede hacer
#print(conjunto[1])

#Creando un diccionario
diccionario = {
    'nombre': "Cesar",
    'apellido': "Hernandez",
    'Esta emocionado': True,
    'altura': 1.70,
    'duplicado': "Henrnadez"
}
print(diccionario['nombre'])