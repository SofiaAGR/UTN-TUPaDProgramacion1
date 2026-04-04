#11)​Crear una lista con los nombres de 10 estudiantes. 
    #​Solicitar al usuario que ingrese un nombre a buscar. 
    #Indicar si el nombre se encuentra en la lista. 
    #Mostrar la posición en la que aparece. 
    #​Si no se encuentra, informar que no está en la lista. 

print("\nEJERCICIO 11\n")
#Declaracion de variables
lista_estudiantes = []
cant_estudiantes = 10
#Carga de datos
for i in range (cant_estudiantes):
    estudiante = input(f"Ingrese el nombre del estudiante {i+1}: ")
    lista_estudiantes.append(estudiante)
print("\nDatos cargados correctamente.\n")
#Logica para busqueda de coincidencia
estudiante_a_buscar = input("Ingrese un nombre a buscar: ")
if estudiante_a_buscar not in lista_estudiantes: #si no esta en la lista, se muestra mensaje
    print("\nEl estudiante no esta en la lista.")
else: #si el dato ingresado se encuentra en la lista, se busca su posicion
    for e in range(len(lista_estudiantes)):
        if estudiante_a_buscar == lista_estudiantes[e]:
            posicion = e+1
            break
    print(f"\nEl estudiante se encuentra en la posicion: {posicion}")
print()