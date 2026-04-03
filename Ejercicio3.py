#Ejercicio 3 (Alta) — “Agenda de Turnos con Nombres (sin listas)”

print("\nEJERCICIO 3")
#variables
lunes1=""
lunes2=""
lunes3=""
lunes4=""
martes1=""
martes2=""
martes3=""
#logica
operador=input("Ingrese el nombre del operador: ")
while not operador.isalpha():
    print("Error. Solo letras están permitidas.")
    operador=input("Reingrese el nombre del operador: ")

while True:
    print("\nMENU\n")
    print(" 1. Reservar turno")
    print(" 2. Cancelar turno")
    print(" 3. Ver agenda del día")
    print(" 4. Ver resumen general")
    print(" 5. Cerrar sistema")

    opcion=input("\nIngrese la opción deseada: ")
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion)>5:
        print("Error. Solo números enteros del 1 al 5 permitidos.")
        opcion=input("\nReingrese la opción deseada: ")
    opcion=int(opcion)
    if opcion == 1: #Reservar turno
        dia=input("Seleccione el dia deseado (1=Lunes, 2=Martes): ")
        while not dia.isdigit() or dia not in ['1', '2']:
            print("Error. Opciones 1(Lunes) y 2(Martes) disponibles.")
            dia=input("Reingrese la opción deseada: ")
        paciente=input("Ingrese el nombre del paciente: ")
        while not paciente.isalpha():
            print("Error. Solo letras permitidas.")
            paciente=input("Reingrese el nombre del paciente: ")
        if dia == "1": #verificar repetidos
            if paciente in [lunes1, lunes2, lunes3, lunes4]:
                print("El paciente ya tiene turno el dia lunes.")
            else:
                if lunes1=="":
                    lunes1 = paciente
                elif lunes2=="":
                    lunes2 = paciente
                elif lunes3== "":
                    lunes3 = paciente
                elif lunes4 == "":
                    lunes4 = paciente
                else:
                    print("No hay turnos disponibles para ese dia.")
        else:
            if paciente in [martes1, martes2, martes3]:
                print("El paciente ya tiene turno el dia martes.")
            else:
                if martes1=="":
                    martes1 = paciente
                elif martes2 =="":
                    martes2 = paciente
                elif martes3 =="":
                    martes3 = paciente
                else:
                    print("No hay turnos disponibles para ese dia.")
    
    elif opcion == 2: #Cancelar turno (por nombre)
        dia_cancelacion=input("Ingrese el dia del turno a cancelar (1-lunes / 2-martes): ")
        while not dia_cancelacion.isdigit() or dia_cancelacion not in ['1', '2']:
            print("Error. Opciones 1(Lunes) y 2(Martes) disponibles.")
            dia_cancelacion=input("Reingrese la opción deseada: ")
        paciente_cancelar=input("Ingrese el nombre del paciente: ")
        while not paciente_cancelar.isalpha():
            print("Error. Solo letras permitidas.")
            paciente_cancelar=input("Reingrese el nombre del paciente: ")
        if dia_cancelacion =="1":
            if paciente_cancelar == lunes1:
                lunes1 = ""
            elif paciente_cancelar == lunes2:
                lunes2 = ""
            elif paciente_cancelar == lunes3:
                lunes3 = ""
            elif paciente_cancelar == lunes4:
                lunes4 = ""
            else:
                print("Paciente no encontrado.")
        else:
            if paciente_cancelar == martes1:
                martes1 = ""
            elif paciente_cancelar == martes2:
                martes2 = ""
            elif paciente_cancelar == martes3:
                martes3 = ""
            else:
                print("Paciente no encontrado.")

    elif opcion == 3: #Ver agenda
        dia_agenda=input("Ingrese el dia para ver la agenda (1-lunes / 2-martes): ")
        while not dia_agenda.isdigit() or dia_agenda not in ['1', '2']:
            print("Error. Opciones 1(Lunes) y 2(Martes) disponibles.")
            dia_agenda=input("Reingrese la opción deseada: ")
        if dia_agenda == "1":
            print("\nLUNES:")
            print("Turno 1:", lunes1 if lunes1 != "" else "Libre")
            print("Turno 2:", lunes2 if lunes2 != "" else "Libre")
            print("Turno 3:", lunes3 if lunes3 != "" else "Libre")
            print("Turno 4:", lunes4 if lunes4 != "" else "Libre")
        else:
            print("\nMARTES:")
            print("Turno 1:", martes1 if martes1 != "" else "Libre")
            print("Turno 2:", martes2 if martes2 != "" else "Libre")
            print("Turno 3:", martes3 if martes3 != "" else "Libre")
    elif opcion == 4: #Ver resumen general
        ocupados_lunes = sum([lunes1!="", lunes2!="", lunes3!="", lunes4!=""])
        ocupados_martes = sum([martes1!="", martes2!="", martes3!=""])
        print ("\nResumen")
        print(f"Lunes: {ocupados_lunes} turno/s ocupado/s, {4-ocupados_lunes} turno/s libre/s")
        print(f"Martes: {ocupados_martes} turno/s ocupado/s, {3-ocupados_martes} turno/s libre/s")
        if ocupados_lunes > ocupados_martes:
            print("Dia con mas turnos ocupados: Lunes")
        elif ocupados_lunes < ocupados_martes:
            print("Dia con mas turnos ocupados: Martes")
        else:
            print("Ambos dias tienen la misma cantidad de turnos ocupados.")
    elif opcion == 5: #Salir del sistema
        print("Saliendo del sistema...\n")
        break