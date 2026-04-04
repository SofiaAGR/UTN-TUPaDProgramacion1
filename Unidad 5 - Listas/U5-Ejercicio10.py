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


