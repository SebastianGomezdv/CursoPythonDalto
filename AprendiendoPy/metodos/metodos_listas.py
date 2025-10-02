#Creando una lista con list()
lista = list([34, 16, 20, 3, 5, 205, 30, 40, 50, 90, True])

#Devuelve la cantidad dde elementos de la lista
cantidad_elementos = len(lista)

#Agregando un elemento a la lista con append()
lista.append(999)

#Agregando un elemento a la lista en un indice especifico con insert()
lista.insert(2, 88)

#Agregando varios elementos a la lista con extend()
lista.extend([False, False, 2030])

#Eliminando un elemento de la lista por su indice con pop()
lista.pop(3) #-1 para eliminar el ultimo, -2 para eliminar el penultimo y asi sucesivamente

#Removiendo un elemento de la lista por su valor
lista.remove(False)

#Eliminando todos los elementos de la lista
#lista.clear()

#Ordenamos los elementos de la lista de forma ascendente con sort(), no permite cadenas de texto
lista.sort() #con el parametro reverse=True lo ordena en reversa

#Invirtiendo los elementos de una lista
lista.reverse()

print(lista)