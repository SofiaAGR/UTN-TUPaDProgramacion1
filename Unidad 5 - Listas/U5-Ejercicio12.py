#12)​Pedir al usuario que ingrese 8 números enteros y almacenarlos en una lista. 
    #​Mostrar la lista original. 
    #​Mostrar la lista ordenada de menor a mayor. 
    #​Mostrar la lista ordenada de mayor a menor. 
    #​Investigar el uso de sorted() y del parámetro reverse. 

print("\nEJERCICIO 12\n")
#Declaracion de variables
lista_numeros = []
cant_numeros = 8
#Carga de datos
for i in range (cant_numeros):
    numero = int(input(f"Ingrese el numero {i+1} de {cant_numeros}: "))
    lista_numeros.append(numero)
#Impresion de la lista original
print("\nLista original:", end=" ")
for n in lista_numeros:
    print(f"{n}", end=" ")
print()
#Impresion de la lista ordenada de menor a mayor
print(f"\nLista ordenada de menor a mayor:", end=" ")
for n in sorted(lista_numeros):
    print(f"{n}", end=" ")
print()
#Impresion de la lista ordenada de mayor a menor
print(f"\nLista ordenada de mayor a menor:", end=" ")
for n in sorted(lista_numeros, reverse=True):
    print(f"{n}", end=" ")
print("\n")