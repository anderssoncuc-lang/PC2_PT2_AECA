#Andersson Cuc
# Ejercicio 4
# Fundamentos de POO en Python
from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("Andersson Cuc")
print(Fore.BLACK + titulo + Style.RESET_ALL)
init()
print(Fore.BLUE+ "")

# Se crea una clase llamada Perro.
# La clase es una plantilla para crear objetos.
class Perro:

    # Un método es una función que está dentro de una clase.
    # self representa al objeto que ejecutará el método.
    def ladrar(self):

        # Se crea un método llamado ladrar.
        # Esta instrucción muestra un mensaje en pantalla.
        # En este caso, representa el sonido que hace el perro.
        print("🦮 ¡Guau, guau! 🐕")