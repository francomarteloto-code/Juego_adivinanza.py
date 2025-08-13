

import random

numero_secreto = random.randint(1,100)
cant_intentos = 0
cant_max_intentos = 5
adivinado = False


print("Bienvenido al juego de adivinanzas")

while not adivinado and cant_intentos < cant_max_intentos:
    entrada = input("Introduce un número entre 1 y 99:  ")
    numero = int(entrada)  # Convertir la entrada a un número entero, es un casteo
    
    if numero == numero_secreto:
        print("¡Felicidades! Has adivinado el número secreto")
        adivinado = True
    elif numero < numero_secreto:
        print("El número secreto es mayor al ingresado")
    else:
        print("El número secreto es menor al ingresado")
        
    cant_intentos += 1
        
if  cant_intentos >= cant_max_intentos:

    print(" GAME OVER: Alcanzaste el número máximo de intentos")