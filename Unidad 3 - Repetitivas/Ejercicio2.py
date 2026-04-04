#Ejercicio 2 — “Acceso al Campus y Menú Seguro” 
#Objetivo: Login con intentos + menú de acciones con validación estricta.

print("\nEJERCICIO 2")
#Declaracion de variables
usuario_correcto = "alumno"
clave_correcta = "python123"
cant_fallos = 0
intentos = 0
acceso = False

while intentos < 3:
    print(f"\nIntento {intentos+1}/3")    
    usuario = input ("Ingrese el nombre de usuario: ")
    clave = input ("Ingrese la clave: ")
    if usuario == usuario_correcto and clave == clave_correcta:
            print("\nAcceso concedido.")
            acceso=True
            break
    else:
            print("Error. Credenciales incorrectas.")
            intentos += 1

if not acceso:
    print("\nCuenta bloqueada.")
else:
    #Menu repetitivo
    while True:
            print("\nMenu")
            print(" 1. Ver estado de inscripción")
            print(" 2. Cambiar clave")
            print(" 3. Mostrar mensaje motivacional")
            print(" 4. Salir")

            opcion = input("\nIngrese la opción deseada: ")
            
            #validacion
            while not opcion.isdigit() or int(opcion)<1 or int(opcion)>4:
                print("Error. Solo números enteros del 1 al 4 están permitidos.")
                opcion = input("Reingrese la opción deseada: ")
            opcion = int(opcion)
            #cases
            if opcion == 1:
                print("\nEstado: Inscripto")
            elif opcion == 2:
                nueva_clave=input("\nIngrese su nueva clave: ")
                while len(nueva_clave) < 6:
                    print("Error. La clave debe tener al menos 6 caracteres.")
                    nueva_clave=input("\nReingrese la nueva clave: ")
                confirmacion_clave=input("\nConfirme su nueva clave: ")
                while nueva_clave != confirmacion_clave:
                    print("\nLas claves deben coincidir.")
                    confirmacion_clave=input("\nConfirme la nueva clave: ")
                clave_correcta = nueva_clave
                print("\nClave actualizada correctamente.")

            elif opcion == 3:
                print("\nSi podés soñarlo, podés lograrlo!")
            elif opcion == 4:
                print("\nSaliendo del sistema...")
                break