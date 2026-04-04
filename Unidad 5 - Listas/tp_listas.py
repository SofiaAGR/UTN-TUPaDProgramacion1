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

#7)​Crear una matriz (lista anidada) de 7x2 con las temperaturas mínimas y máximas de una semana. 
    #​Calcular el promedio de las mínimas y el de las máximas. 
    #​Mostrar en qué día se registró la mayor amplitud térmica.

print("\nEJERCICIO 7\n")

#Declaracion de variables
temperaturas = []
#Carga de datos
for i in range (7):
    print(f"Dia {i+1}")
    temp_min = float(input("Temperatura minima: "))
    temp_max = float(input("Temperatura maxima: "))
    temperaturas.append([temp_min, temp_max])
#Calculo de promedio
suma_min = 0
suma_max = 0
for dia in temperaturas:
    suma_min += dia[0]
    suma_max += dia[1]
prom_min = suma_min / 7
prom_max = suma_max / 7
#Impresion de los promedios
print(f"\nPromedio de minimas: {prom_min:.2f}")
print(f"Promedio de maximas: {prom_max:.2f}")
#Calculo de mayor amplitud termica
amplitud_maxima = temperaturas[0][1] - temperaturas[0][0]
dia_mayor = 1
for i in range(7):
    amplitud = temperaturas[i][1] - temperaturas[i][0]
    if amplitud > amplitud_maxima:
        amplitud_maxima = amplitud
        dia_mayor = i + 1
print(f"Mayor amplitud termica en el dia: {dia_mayor}")
print("\n")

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

#9)​Representar un tablero de Ta-Te-Ti como una lista de listas (3x3). 
    #​Inicializarlo con guiones "-" representando casillas vacías. 
    #​Permitir que dos jugadores ingresen posiciones (fila, columna) para colocar "X" o "O". 
    #​Mostrar el tablero después de cada jugada.

print("\nEJERCICIO 9")

#Declaracion e inicializacion de variables
tablero = [["-","-","-"],["-","-","-"],["-","-","-"]] 
#Impresion del tablero actual
print("\nTablero actual\n")
for i in range (3):
    for j in range (3):
        print(f"{tablero[i][j]}", end="   ")
    print("\n")
#Logica por turno
turno = "X"
for jugada in range (9):
    print(f"JUGADOR {turno}")
    fila = input("Ingrese la fila deseada [0-2]: ")
    while not fila.isdigit() or int(fila) not in [0,1,2]:
        fila = input("Valor incorrecto. Reingrese un valor valido [0-2]: ")
    fila = int(fila)    
    col = input("Ingrese la columna deseada [0-2]: ")
    while not col.isdigit() or int(col) not in [0,1,2]:
        col = input("Valor incorrecto. Reingrese un valor valido [0-2]: ")  
    col = int(col)
    if tablero[fila][col] == "-": # si esta vacia, actualizamos la casilla
        tablero[fila][col] = turno
    else:
        print("Casilla ocupada, perdes el turno!\n")
    if turno == "X":
            turno = "O"
    else:
            turno = "X"
    #Impresion del tablero actual
    print("Tablero actual\n")
    for i in range (3):
        for j in range (3):
            print(f"{tablero[i][j]}", end="   ")
        print("\n")


#10)​Una tienda registra las ventas de 4 productos durante 7 días, en una matriz de 4x7. 
    #​Mostrar el total vendido por cada producto. 
    #​Mostrar el día con mayores ventas totales. 
    #​Indicar cuál fue el producto más vendido en la semana. 
#     L M M J V S D
# P1  x x x x x x x
# P2  x x x x x x x
# P3  x x x x x x x 
# P4  x x x x x x x

print("\nEJERCICIO 10")

#Declaracion e inicializacion de variables
lista_ventas = []
venta_x_dia = []
lista_totales = []
#Carga de datos
for i in range (4): #loop por producto
    print(f"\nPRODUCTO {i+1}")
    venta_x_dia = []
    for j in range (7): #loop por dia
        venta = int(input(f"Ingrese las ventas del dia {j+1}: "))
        venta_x_dia.append(venta)
    lista_ventas.append(venta_x_dia)
#Calculo del total vendido x producto
print("\nTotal vendido por producto")
for i in range (4):
    total = 0
    for j in range (7):
        total += lista_ventas[i][j]
    lista_totales.append(total) #lista totales por producto
    print(f"Total de ventas para el producto {i+1}: {total}")
#Calculo del dia con mayores ventas
print("\nTotal de ventas por dia")
mayor_total = 0
dia_mayor = 0
for j in range (7):
    total_x_dia=0
    for i in range(4):
        total_x_dia += lista_ventas[i][j]
    print(f"Ventas dia {j+1}: {total_x_dia}")
    if total_x_dia > mayor_total:
        mayor_total = total_x_dia
        dia_mayor = j + 1
print(f"\nDia con mayores ventas totales: Dia {dia_mayor} ({mayor_total} ventas)")
#Calculo del producto mas vendido de la semana
producto_mas_vendido = 0
max_x_producto = lista_totales[0]
for i in range (4):
    if lista_totales[i] > max_x_producto:
        max_x_producto = lista_totales[i]
        producto_mas_vendido = i + 1
print(f"\nProducto mas vendido de la semana: Producto {producto_mas_vendido} ({max_x_producto} vendidos)")
print("\n")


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