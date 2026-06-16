#Andersson Cuc
# Ejercicio 9
# Fundamentos de POO en Python
from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("Andersson Cuc ")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.GREEN + "")

# Se crea una clase llamada perro
# La clase es una plantilla para crear objetos de tipo perro
class Perro:

    # Se define un método llamado ladra
    # Un método es una función que pertenece a una clase
    # self representa al objeto que ejecutará el método
    def ladra(self):

        # Muestra en pantalla el sonido que hace el perro
        print("🐕‍🦺Guau, Guau🐕‍🦺")

# Se crea un objeto llamdo mi_perro
# a partir de la clase perro
mi_perro = Perro()

# El objeto mi_perro ejecuta el método ladra()
# Al ejecutarsem se mostrará el mensaje "Guau"
mi_perro.ladra()