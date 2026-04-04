#5)​Crear una lista con los nombres de 8 estudiantes presentes en clase. 
    #​Preguntar al usuario si quiere agregar un nuevo estudiante o eliminar uno existente. 
    #​Mostrar la lista final actualizada

print("\nEJERCICIO 5\n")

#Declaracion de variables
lista_estudiantes = []
cant_estudiantes = 8
#Ingreso de valores
for i in range (cant_estudiantes):
    estudiante = input(f"Ingrese el estudiante {i+1} de {cant_estudiantes}: ")
    lista_estudiantes.append(estudiante)
#Menu de opciones
opcion = input("\nIngrese '1' si desea agregar un nuevo estudiante, o '2' si desea eliminar uno existente: ")
while not opcion.isdigit() or int(opcion) not in [1,2]:
    opcion = input("Opcion no valida. Reingrese: ")
opcion = int(opcion)
#Opcion 1 - Agregar un nuevo estudiante
if opcion == 1:
    nuevo_estudiante = input("\nIngrese el nombre del nuevo estudiante: ")
    lista_estudiantes.append(nuevo_estudiante)
#Opcion 2 - Eliminar un estudiante existente
elif opcion == 2:
    eliminar_estudiante = input("\nIngrese el nombre del estudiante que desea eliminar: ")
    while eliminar_estudiante not in lista_estudiantes:
        eliminar_estudiante = input("Ese estudiante no esta en la lista. Ingrese un nombre valido: ")
    lista_estudiantes.remove(eliminar_estudiante)
#Imprimir lista final actualizada
print("\nLista con valores actualizados: ")
for e in lista_estudiantes:
    print(e,end=" ")
print("\n")
