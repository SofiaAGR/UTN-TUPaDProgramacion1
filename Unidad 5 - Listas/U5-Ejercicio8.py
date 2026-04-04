#8)​Crear una matriz con las notas de 5 estudiantes en 3 materias. 
    #​Mostrar el promedio de cada estudiante. 
    #​Mostrar el promedio de cada materia

print("\nEJERCICIO 8\n")

#Declaracion de variables
notas_estudiantes = []
#Carga de datos
for i in range (5):
    print(f"Estudiante {i+1}")
    notas_materias = []
    for j in range (3):
        nota = float(input(f"Ingrese la nota de la materia {j+1}: "))
        notas_materias.append(nota)
    notas_estudiantes.append(notas_materias)
#Impresion de las notas ingresadas
print("\nNotas ingresadas por estudiante")
for n in range (5):
    print(f"Estudiante {n+1}: ", end=" ")
    for m in range (3):
        print (f"{notas_estudiantes[n][m]}",end=" ")
    print()
#Calculo de promedio x estudiante
print("\nPromedio por estudiante")
for n in range (5):
    sum_notas = 0
    print(f"Promedio estudiante {n+1}: ", end=" ")
    for m in range (3):
        sum_notas += notas_estudiantes[n][m]
    prom = sum_notas/3
    print(f"{prom:.2f}")
print()
#Calculo de promedio x materia
print("Promedio por materia")
for n in range (3):
    sum_notas = 0
    print(f"Promedio materia {n+1}: ", end=" ")
    for m in range (5):
        sum_notas += notas_estudiantes[m][n]
    prom = sum_notas/5
    print(f"{prom:.2f}")
print("\n")