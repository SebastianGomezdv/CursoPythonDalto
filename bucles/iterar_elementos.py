#Listas
animales =  ["gato", "perro", "loro", "cocodrilo"]
numeros = [52,16,14,72]

#Recorriendo la lista animales
for animal in animales:
    print(f'Ahora la variable animal es igual a: {animal}')
    
#Recorriendo la lista numeros y multiplicando cada valor por 10     
for numero in numeros:
    resultado = numero * 10
    print(resultado)
    
#Iterando 2 listas a la misma vez
for numero,animal in zip(animales,numeros):
    print(f"recorriendo lista 1 {numero}")
    print(f"recorriendo lista 2 {animal}")
    
    
#Forma no optima de recorrer una lista con su indice (no funciona en conjuntos)
for num in range(len(numeros)):
    print(numeros[num])
    
#Forma optima de recorrer una lista con su indice
for num in enumerate(numeros):
    indice = num[0]
    valor = num[1]
    print(f'el indice es: {indice} y el valor es: {valor}')
    
#Usando el for/else
for numero in numeros:
    print(f"Ejecutando el ultimo bucle, valor actual: {numero}")
else:
    print("El bucle termino")
    
#todo lo anterior funciona exactamente igual para las tuplas y conjuntos


while True:
    print("Este bucle es infinito...")
    entrada = input("Escribe salir para terminar el bucle")
    if entrada == "salir":
        break