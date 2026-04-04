#2)​Pedir al usuario que cargue 5 productos en una lista. 
    #​Mostrar la lista ordenada alfabéticamente. Investigue el uso del método sorted(). 
    #​Preguntar al usuario qué producto desea eliminar y actualizar la lista. 

print("\nEJERCICIO 2\n")
#Declaracion de variables
lista_productos = []
cant_productos = 5
#Inicializacion de variables
for i in range (cant_productos):
    producto = input(f"Ingrese el producto {i+1} de {cant_productos}: ")
    lista_productos.append(producto)
#Mostrar lista ordenada - uso de sorted()
lista_ordenada = sorted(lista_productos)
print(f"\nLista de productos ordenada alfabeticamente:")
for p in lista_ordenada:
    print(f"{p}")
#Eliminacion de producto
producto_aEliminar = input("\nIngrese le producto que desea eliminar: ")
while producto_aEliminar not in lista_productos:
    producto_aEliminar = input("\nEse producto no existe. Reingrese un producto valido: ")

cant = lista_productos.count(producto_aEliminar) #determina la cantidad de repeticiones para eliminar todas las coincidencias
for i in range(cant):
    lista_productos.remove(producto_aEliminar)
#Mostrar lista actualizada
print("\nLista de productos actualizada: ")
for p in lista_productos:
    print(f"{p}")