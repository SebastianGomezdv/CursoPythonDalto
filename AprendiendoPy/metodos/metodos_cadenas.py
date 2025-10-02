cadena1 = "Hola,Maquina,Como,Estas"
cadena2 = "Bienvenido maquinola"

#Convierte todo a mayusculas
mayusc = cadena1.upper()

#Convierte todo a minusculas
minus = cadena2.lower()

#Primera letra en mayuscula
primera_letra_mayuscula = cadena1.capitalize()

#Buscamos una cadena en otra cadena, si no hay coincidencias devuelve -1 
busqueda_find = cadena1.find("D")

#Buscamos una cadena en otra cadena, si no hay coincidencias lanza una excepcion
busqueda_index = cadena1.index("a")

#Si es numerico, devuelve True, sino devuelve False
es_numerico = cadena1.isnumeric()

#Si es alfanumerico, devuelve True, sino Devuelve False
es_alfanumerico = cadena1.isalpha()

#Cuenta las coincidencias de una cadena, dentro de otra cadena, devuelve la cantidad de coincidencias
contar_coincidencias = cadena1.count("la ma")

#Cuenta cuantos caracteres tiene una cadena
contar_caracteres = len(cadena1)

#Verifica si una cadena empieza con otra cadena dada, si es asi devuelve True
empieza_con = cadena1.startswith("o")

#Verifica si una cadena termina con otra cadena dada, si es asi devuelve True
termina_con = cadena1.endswith("a")

#si el valor 1, se encuentra en la cadena original, reemplaza el valor de la misma, por el valor 2
cadena_nueva = cadena1.replace(",", " ")

#Separa cadenas con la cadena que le pasemos
cadena_separada = cadena1.split(",")

print(cadena_separada[0])
