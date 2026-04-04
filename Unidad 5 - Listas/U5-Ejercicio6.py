#6)​Dada una lista con 7 números, rotar todos los elementos una posición hacia la derecha (el último pasa a ser el primero). 

print("\nEJERCICIO 6\n")
import random
#Declaracion de variables
lista = []
cant_elementos = 7
lista_rotada = []
#Inicializacion de valores - Usaremos valores generados aleatoriamente por practicidad
for i in range (cant_elementos):
    num = random.randint(1,10)
    lista.append(num)
#Mostramos la lista original
print("Lista original (valores generados aleatoriamente): ")
for n in lista:
    print(n, end=" ")
#Logica para rotar los elementos una posicion hacia la derecha
ultimo = lista[-1] # guardo el ultimo valor de la lista
for i in range (len(lista)-1,0,-1): #recorremos de atras para adelante
    lista[i] = lista[i-1] #guardamos el valor de una posicion en la siguiente posicion a la derecha
lista[0] = ultimo
#Mostramos la lista modificada
print("\n\nLista modificada (todos los elementos rotados una posicion hacia la derecha): ")
for n in lista:
    print(n, end=" ")
print("\n")