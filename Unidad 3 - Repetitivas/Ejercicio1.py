#Ejercicio 1— “Caja del Kiosco”
#Objetivo: Simular una compra con validaciones y cálculo de total. 

print("\nEJERCICIO 1\n")
#Declaracion de variables
total_sin_descuento = 0.0
total_con_descuento = 0.0
ahorro_total = 0.0
promedio_por_producto = 0.0
precio_descuento = 0.0
#Inicio de logica
nombre_del_cliente = input("Ingrese el nombre del cliente: ")
while not nombre_del_cliente.isalpha():
    print("Error. El nombre solo puede contener letras.")
    nombre_del_cliente = input("Ingrese su nombre nuevamente: ")

cantidad_productos = input("Ingrese la cantidad de productos a comprar: ")
while not cantidad_productos.isdigit() or int(cantidad_productos)==0:
    print("Error. La cantidad de productos debe ser un numero entero positivo")
    cantidad_productos = input("Ingrese la cantidad de productos nuevamente: ")
cantidad_productos=int(cantidad_productos)

for i in range (1,cantidad_productos+1):
    print(f"\n\nProducto {i} de {cantidad_productos}")
    precio_producto = input (f"Ingrese el precio: ")
    while not precio_producto.isdigit():
        print("El precio debe ser un numero entero positivo.")
        precio_producto = input("Reingrese el precio del producto: ")
    precio_producto=int(precio_producto)
    descuento = input("Posee descuento? (S/N): ").upper()
    while descuento not in ("S", "N"):
        print("Error. Solo los valores 'S' o 'N' estan permitidos.")
        descuento = input("Posee descuento? (S/N): ").upper()
    if descuento == "S":
        precio_descuento = precio_producto * 0.9
    else:
        precio_descuento = precio_producto
    total_sin_descuento = total_sin_descuento + precio_producto
    total_con_descuento = total_con_descuento + precio_descuento

ahorro_total = total_sin_descuento - total_con_descuento
promedio_por_producto = float(ahorro_total/cantidad_productos)
print("\n\nRESUMEN DE COMPRA")
print(f"Cliente: {nombre_del_cliente}")
print(f"Cantidad de productos: {cantidad_productos}")
print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento}")
print(f"Ahorro total: ${ahorro_total:.2f}")
print(f"Ahorro promedio por producto: ${promedio_por_producto:.2f}\n")