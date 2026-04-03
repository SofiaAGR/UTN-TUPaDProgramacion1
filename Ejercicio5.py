#Ejercicio 5 — “Escape Room:"La Arena del Gladiador" 

print("\nEJERCICIO 5")
#Ingreso y validacion de nombre
nombre_gladiador = input("Ingrese el nombre del gladiador: ")
while not nombre_gladiador.isalpha():
    nombre_gladiador = input("Error. Solo letras permitidas. Reingrese el nombre del gladiador: ")
#Variables iniciales
vida_gladiador = 100
vida_enemigo = 100 
pociones = 3
dano_ataquePesado = 15
dano_enemigo = 12
turno_gladiador = True
#ciclo de combate
while vida_gladiador > 0 and vida_enemigo > 0:
    #turno jugador
    print("\nTURNO DEL GLADIADOR")
    print(f"Vida gladiador: {vida_gladiador} | Vida enemigo: {vida_enemigo} | Pociones restantes: {pociones}")
    print("\nMENU")
    print("1) Ataque pesado")
    print("2) Rafaga veloz")
    print("3) Curar")
    opcion = input("\nIngrese la opcion deseada: ")
    while not opcion.isdigit() or int(opcion) not in [1,2,3]:
        opcion = input("Error. Ingrese la opcion deseada [1-3]: ")
    opcion = int(opcion)
    #ataque pesado
    if opcion == 1:
        if vida_enemigo < 20:
            dano_critico = dano_ataquePesado * 1.5
            vida_enemigo -= dano_critico
            print(f"¡Realizaste un golpe crítico por {dano_critico} puntos de daño!")
        else:
            vida_enemigo -= dano_ataquePesado
            print(f"¡Atacaste al enemigo por {dano_ataquePesado} puntos de daño!")
    #rafaga veloz
    elif opcion == 2:
        print("\nInicias una ráfaga de golpes!")
        for i in range (3):
            vida_enemigo -= 5
            print("Golpe conectado por 5 de daño")
    #curar
    elif opcion == 3:
        if pociones > 0:
            vida_gladiador += 30
            pociones -= 1
        elif pociones == 0:
            print("No te quedan pociones!")

    #turno enemigo
    if vida_enemigo > 0:
        print("\nTURNO DEL ENEMIGO")
        vida_gladiador -= dano_enemigo
        print(f"El enemigo te atacó por {dano_enemigo} puntos de daño!")

#fin del juego
if vida_gladiador > 0:
    print(f"\nVICTORIA! {nombre_gladiador} ha ganado la batalla.\n")
elif vida_gladiador <= 0:
    print(f"\nDERROTA. Has caído en combate.\n")
