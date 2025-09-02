cadena1 = "hola, Maquina, Como, Estas"
cadena2 = "Bienvenido Maquina"
cadena3 = "1"

#Convierte a mayusculas
mayusc = cadena1.upper()
print(mayusc)

#Convierte a minuscula
minusc = cadena2.lower()
print(minusc)

#primer letra en mayuscula
primeraLetraEnMayuscula = cadena1.capitalize()
print(primeraLetraEnMayuscula)

#buscamos una cadena en otra cadena, si no hay coincidencias devuelve -1
busquedaFind = cadena1.find("a")
print(busquedaFind)

#buscamos una cadena dentro de otra cadena
busquedaIndex = cadena2.index("i")
print(busquedaIndex)

#si es numerico, devolvemos true, sino devolvemos false
es_numerico = cadena3.isnumeric()
print(es_numerico)

#si es alfanumerico devolvemos true, sino devolvemos false
es_alfanumerico = cadena3.isalnum()
print(es_alfanumerico)

#contamos coincidencias de una cadena dentro de otra cadena, devuelve la cantidad de coincidencias
coincidencias = cadena1.count("la, Ma")
print(coincidencias)

#contamos cuantos caracteres tiene una cadena
contar_caracteres = len(cadena1)
print(contar_caracteres)

#verificamos si una cadena termina con otra cadena dada, si es asi devluelve Treu, sino false
empieza_con = cadena1.startswith("h")
print(empieza_con)

#verificamos si una cadena termina con otra cadena dada, si es asi devluelve Treu, sino false
termina_con = cadena2.endswith("a")
print(termina_con)

#reemplaza un pedazo de la cadena por otra dada
cadena_nueva = cadena1.replace("la", "lu")
print(cadena_nueva)




