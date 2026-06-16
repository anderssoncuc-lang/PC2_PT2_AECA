#Andersson Cuc
# Ejercicio 3
# Fundamentos de POO en Python
from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("Andersson Cuc")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
init()
print(Fore.YELLOW + "")

# Se crea una clase llamada Perro.
# La clase es una plantilla para crear objetos de tipo Perro.
class Perro:

    # Se define el constructor de la clase.
    # Este método se ejecuta automáticamente cuando se crea un objeto.
    # self representa el objeto actual.
    # nombre recibe el nombre del perro.
    # raza recibe la raza del perro.
    def __init__(self, nombre, raza):
        # Se crea el atributo nombre dentro del objeto.
        # self.nombre pertenece al objeto.
        # Se almacena el valor recibido en el parametro nombre.
        self.nombre = nombre + "👤"

        # Se crea el atributo raza dentro del objeto.
        # self.raza pertenece al objeto.
        # Se almacena el valor recibido en el parámetro raza.
        self.raza = raza + "🫡"