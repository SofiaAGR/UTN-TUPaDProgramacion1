#​Dada la siguiente lista de puntajes de un videojuego: 
    #puntajes = [450, 1200, 875, 990, 300, 1500, 640] 
    #​Mostrar el puntaje más alto y el más bajo. 
    #​Mostrar la lista ordenada de mayor a menor (ranking). 
    #​Indicar en qué posición del ranking se encuentra el puntaje 990. 

print("\nEJERCICIO 13\n")
#Declaracion de variables
puntajes = [450, 1200, 875, 990, 300, 1500, 640] 
#Impresion de la lista original
print("Lista de puntajes original:", end=" ")
for p in puntajes:
    print(p,end=" ")
print()
#Busqueda de maximo y minimo (sin usar sorted para elegir los extremos)
maximo = puntajes[0]
minimo = puntajes[0]

for p in puntajes:
    if p > maximo:
        maximo = p
    if p < minimo:
        minimo = p
print(f"\nEl puntaje maximo es: {maximo}")
print(f"El puntaje minimo es: {minimo}")
#Ranking
print("Ranking:", end=" ")
ranking = sorted(puntajes, reverse=True) #ordenamiento de menor a mayor
for p in ranking:
    print(p, end=" ")
print()
#Identificacion de posicion para el valor 990
posicion = 0
for i in range(len(ranking)):
    if ranking[i] == 990:
        posicion = i + 1
        break
print(f"El puntaje 990 se encuentra en la posicion: {posicion}")
print("\n")