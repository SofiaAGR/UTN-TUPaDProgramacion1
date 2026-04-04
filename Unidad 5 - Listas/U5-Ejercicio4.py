#4)​Dada una lista con valores repetidos: 
    #datos = [1,3,5,3,7,1,9,5,3]
    #​Crear una nueva lista sin elementos repetidos. 
    # ​Mostrar el resultado. 

print("\nEJERCICIO 4\n")

#Declaracion de variables
datos = [1,3,5,3,7,1,9,5,3]
datos_unicos = []
#Impresion de la lista original
print(f"Lista original: ")
for d in datos:
    print(d,end=" ")
#Identificacion de elementos no repetidos
for dato in datos:
    if dato not in datos_unicos:
        datos_unicos.append(dato)
#Impresion de la lista sin elementos repetidos
print(f"\n\nLista sin elementos repetidos: ")
for n in datos_unicos:
    print(n,end=" ")
print("\n")