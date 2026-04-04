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
    