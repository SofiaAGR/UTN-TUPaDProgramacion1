#Ejercicio 1
#1)​Crear una lista con las notas de 10 estudiantes. 
    #​Mostrar la lista completa. 
    #​Calcular y mostrar el promedio. 
    #​Indicar la nota más alta y la más baja. 

print("\nEJERCICIO 1\n")
#Declaracion de variables
lista_notas = []
suma_notas = 0
#Inicializacion de valores
for i in range (10):
    nota = float(input(f"Ingrese la nota del estudiante {i+1}/10: "))
    lista_notas.append(nota)
#Mostrar lista
print("\nLista de notas:")
for nota in lista_notas:
    print(nota)
#Calculo de promedio
for nota in lista_notas:
    suma_notas += nota
promedio_notas = suma_notas / len(lista_notas)
print(f"\nEl promedio de notas es: {promedio_notas}")
#Identificacion de nota mas alta y mas baja (sin unsar max / min)
mayor = lista_notas[0]
menor = lista_notas[0]
for nota in lista_notas:
    if nota > mayor:
        mayor = nota
    if nota < menor:
        menor = nota
print(f"La nota mas alta es: {mayor}")
print(f"La nota mas baja es: {menor}")
