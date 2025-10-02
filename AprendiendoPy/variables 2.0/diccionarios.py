#Creando diccionarios con dict()
diccionario = dict(nombre = "lucas", apellido = "dalto")

#Las listas no pueden ser claves porque son mutables y usamos frozenset para meter conjuntos
diccionario = {frozenset["dalto", "rancio"]:"jajas"} # type: ignore

#Creando diccionario con fromkeys() valor por defecto: none
diccionario = dict.fromkeys(["nombre", "apellido"])

#Creando diccionario con fromkeys() cambiando el valor por defecto a No se
diccionario = dict.fromkeys(["nombre", "apellido"], "No se")


print(diccionario)