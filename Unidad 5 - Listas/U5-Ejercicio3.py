#3)​Generar una lista con 15 números enteros al azar entre 1 y 100. 
    #​Crear una lista con los pares y otra con los impares. 
    #​Mostrar cuántos números tiene cada lista. 

print("\nEJERCICIO 3\n")
import random #libreria para poder usar random
#Declaracion de variables
lista_numeros = []
cant_numeros = 15
#Generacion de numeros aleatorios
for i in range (cant_numeros):
    num = random.randint(1,100) #random.randint genera numeros enteros incluyendo ambos extremos [1-100]
    lista_numeros.append(num)
#Impresion de la lista con numeros aleatorios
print(f"Lista de numeros generada: ")
for num in lista_numeros:
    print(f"{num}", end=" ")
#Creacion de listas para numeros pares e impares
lista_pares=[]
lista_impares=[]
for num in lista_numeros:
    if num % 2 == 0: #identificacion de los elementos pares
        lista_pares.append(num)
    else:
        lista_impares.append(num)
#Impresion de las sublistas con numeros pares
print(f"\n\nSub-Lista de numeros pares: ")
for par in lista_pares:
    print(f"{par}", end=" ")
print(f"\nPosee {len(lista_pares)} numeros.")
#Impresion de la lista con numeros impares
print(f"\nSub-Lista de numeros impares: ")
for impar in lista_impares:
    print(f"{impar}", end=" ")
print(f"\nPosee {len(lista_impares)} numeros.")