#Creando una lista (Se pueden modificar)
lista  = ["Lucas Dalto", "Soy Dalto", True, 1.85]

#Creando una tupla (No se puede modificar)
tupla = ("Lucas Dalto", "Soy Dalto", True, 1.85)

#Esto es valido
#lista[3] = "Maquinola"

#Esto no es valido pero se puede reconstruir
#tupla[3] = "Maquinola"

#Creando un conjunto (set)
conjunto = {"Lucas Dalto", "Soy Dalto", True, 1.85}

#No es valido
#conjunto[3] = "Maquinola"

#Se puede reconstruir igual que la tupla
conjunto = {"aaaa"}

#No puedes repetir valores en el conjunto y no te deja acceder por indice y no almacena datos duplicados


#Creando un diccionario (dict) (la estructura es key : value y separamos con comas)

diccionario = {
    'nombre' : "Lucas Dalto",
    'canal' : "Soy Dalto",
    'esta_emocionado' : True,
    'estatura' : 1.82,
    'dato_duplicado' : "Soy Dalto"
}

print(diccionario['estatura'] + 2)