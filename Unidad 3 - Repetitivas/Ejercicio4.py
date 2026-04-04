#Ejercicio 4 — “Escape Room: La Bóveda”
print("\nEJERCICIO 5")
#Variables iniciales
energia = 100 
tiempo = 12 
cerraduras_abiertas = 0 
alarma = False 
codigo_parcial = "" 
forzar_seguidas = 0

agente=input("Ingrese el nombre del agente: ")#Nombre del agente con validacion
while not agente.isalpha():
    agente=input("Error. Solo letras permitidas. Reingrese el nombre: ")

#loop principal
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not alarma:
    #bloqueo por alarma
    if alarma and tiempo <= 3:
        print("Sistema bloqueado por alarma.")
        break
    
    print("\nESTADO")
    print(f"Energia: {energia}| Tiempo: {tiempo} | Cerraduras Abiertas: {cerraduras_abiertas}")
    print("\nMENU")
    print("1) Forzar cerradura") #(costo: -20 energia, -2 tiempo)
    print("2) Hackear panel") #(costo: -10 energía, -3 tiempo)
    print("3) Descansar") #(costo: +15 energía (máx 100), -1 tiempo; si alarma ON: -10 energía extra)

    opcion=input("\nIngrese la opción deseada: ")
    while not opcion.isdigit() or int(opcion) not in [1,2,3]:
        opcion=input("Error. Solo opciones 1, 2 y 3 son válidas. Reingrese la opción deseada: ")
    opcion = int(opcion)

    if opcion == 1: #Forzar cerradura
        energia -= 20
        tiempo -= 2
        forzar_seguidas += 1
        #regla anti-spam
        if forzar_seguidas == 3:
            alarma = True
            print("Alarma activada por forzar 3 veces seguidas.")
            continue
        #riesgo baja energia  
        if energia < 40:
            riesgo = input("Riesgo de alarma. Elegí un numero [1-3]: ")
            while not riesgo.isdigit or int(riesgo) not in [1,2,3]:
                riesgo = input("Opción no válida. Elegí un numero [1-3]: ")
            if int(riesgo) == 3:
                alarma = True
                print("Alarma activada!")
                continue
        if not alarma:
            cerraduras_abiertas += 1
            print("Cerradura abierta!")

    elif opcion == 2: #Hackear panel
        energia -= 10
        tiempo -= 3
        forzar_seguidas = 0
        for i in range (4):
            codigo_parcial += "A"
            print(f"Progreso: {codigo_parcial}")
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("Hackeo exitoso! Se abrió una cerradura.")

    elif opcion == 3: #Descansar
        energia += 15
        if energia > 100:
            energia = 100
        tiempo -= 1
        forzar_seguidas = 0
        if alarma:
            energia -= 10

#Condiciones de fin
if cerraduras_abiertas == 3:
    print("\nVictoria!!\n")
elif alarma:
    print("\nDerrota (bloqueo por alarma)\n")
else:
    print("\nDerrota. Se acabó el tiempo/energía\n")
