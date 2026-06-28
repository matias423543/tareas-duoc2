chaleco=1
jugador="Isaac Aurelio"
import random
daño_arma=12
daño_mele=8
import os
enemigo="Juan Gutierrez Montenegro"
daño_enemigo=15
vida_jugador=100
vida_enemigo=100
#lo que se encuentra arriba son variables

def limpio():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

def ataque_arma():
    tirada=random.randint(1,10)
    global vida_enemigo

    if tirada >= 0 and tirada <=6:
        daño_arma
        print(f"has dañado exitosamente a: {enemigo}")
        vida_enemigo -= daño_arma 
    else:
        print(f"has fallado el a: {enemigo}")
def ataque_mele():
    global vida_enemigo
    tirada=random.randint(1,10)
    if tirada >= 0 and tirada <=8:
        daño_mele
        print(f"has dañado exitosamente a: {enemigo}")
        global vida_enemigo
        vida_enemigo -= daño_mele
    else:
        print(f"has fallado el a: {enemigo}")

def ataque_enemigo():
    tirada=random.randint(1,10)
    if tirada >=0 and tirada <=4:
        daño_enemigo
        print(f"el enemigo te a acertado :c \ndaño recibido: {daño_enemigo}")
        global vida_jugador
        vida_jugador-=daño_enemigo
        input("presiona enter")
        limpio()
    else:
        print(f"has esquivado a!: {enemigo}")
        input("presiona enter")
        limpio()

def stats_jugador():
    print(f"tu vida es: {vida_jugador}")

def stats_enemigo():
    print(f"la vida del enemigo es: {vida_enemigo}")

def cura():
    global vida_jugador
    global chaleco
    if chaleco <= 0:
        print("no te quedan chalecos, no puedes curarte :C")
        input("presiona enter")
        limpio()
        return
    opcion=int(input("te quieres colocar el chaleco?: \n1-si\n2-no\nelije una: "))
    if opcion == 1:
        chaleco-=1
        vida_jugador+=25
        print("te has colocado el chaleco :D")
        input("presiona enter")
        limpio()
    elif opcion == 2:
        print("regresando.....")
        input("presiona enter")
        limpio()
    elif opcion <=0 or opcion >= 3:
        print ("elige una opcion valida!")





while True:
    print("elige una opcion:\n1-ataque\n2-revisar vida\n3-recuperar vida")
    try:
    
     
        opcion=int(input("seleciona una opcion: "))
        if opcion == 1:
            opcion= int(input("elige un arma: \n1-arma\n2-mele\nselecciona una: "))
            if opcion == 1:
                ataque_arma()
                ataque_enemigo()
                limpio()
            elif opcion == 2:
                ataque_mele()
                ataque_enemigo()
                input("presiona enter")
                limpio()
            else:
                print ("elige una opcion valida!")
                input("presiona enter")
                limpio()
        elif opcion == 2:
            opcion=int(input("que vida quieres ver\n1-vida jugadorn\n2-vida del enemigo\nselecciona una: "))  
            if opcion == 1:
                stats_jugador()
                print("regresando.....")
                input("presiona enter")
                limpio()
            elif opcion == 2:
                stats_enemigo()
                print("regresando.....")
                input("presiona enter")
                limpio()
            else:
                print ("elige una opcion valida!")
                input("presiona enter")
                limpio()
        elif opcion == 3:
            cura()
        

        if vida_jugador <=0:
            print("I: Dime, donde se encuentra ''el'' \n\nJ: jajajaja, enserio crees que te dire donde esta #el#?! Que ingenuo \n\n I: hijo de p- ''suspiro'', sabes que? te llevare a un lugar para que sueltes donde esta ese cabron \n\n CONTINUARA.....")
            input("enter para terminar")
            break
        elif vida_enemigo <=0:
            print("J: que lastima... que nunca lo encontraras, parece que tus esfuerzos fueron en vano ''disparo'' \n\n GAME OVER")
            input("enter para terminar")
            break
    except ValueError:
        print("elige una opcion valida calajo!!")
        input("presiona enter")
        limpio()
    