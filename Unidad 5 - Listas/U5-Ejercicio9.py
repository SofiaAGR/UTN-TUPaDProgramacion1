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

