diccionario = {
    "nombre" : "lucas",
    "apellido" : "dalto",
    "subs" : 1000000
}

#Devuelve las claves con keys() (tambien nos sirve para iterar) (nos devuelve un objeto dict_item)
claves = diccionario.keys()

#Devuelve un elemento con get() (Si no encuentra nada el programa continua)
valor_de_apellido = diccionario.get("apellido")

#Eliminando todo del diccionario
#diccionario.clear()

#Eliminando un elemento del diccionario
diccionario.pop("subs")

#Obteniendo un elemento dict_items iterable
diccionario_iterable = diccionario.items()

print(diccionario_iterable)