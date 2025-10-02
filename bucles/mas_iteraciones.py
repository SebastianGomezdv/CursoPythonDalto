#Creando las listas
frutas = ["banana", "manzana", "ciruela", "pera", "naranja", "granada", "durazno"]
cadena = "Hola dalto"
numeros = [2,5,8,10]

#Evitando que se coma una granda con la sentencia continue
for fruta in frutas:
    if fruta == 'granda':
        continue
    print(f'Me voy a comer una: {fruta}')
    
#Evitando que el bucle siga ejecutandose (el else no se ejecuta tampoco)
for fruta in frutas:
    print(f'Me voy a comer una: {fruta}')
    if fruta == 'pera':
        break


#Recorrer una cadena de texto
for letra in cadena:
    print(letra)
    
#For en una sola linea de codigo(Duplicamos los numeros)
numeros_duplicados = [x * 2 for x in numeros]
print(numeros_duplicados)