#Andersson Cuc
# Ejercicio 2
# Fundamentos de POO en Python
from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("Andersson Cuc")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.GREEN + "")

# Crear una clase llamada Perro
class Perro:

    # pass indica que la clase está vacía
    # y que por el momento no tiene atributos
    # ni métodos definidos
    pass