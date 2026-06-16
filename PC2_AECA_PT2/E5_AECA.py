#Andersson Cuc
# Ejercicio 5
# Fundamentos de POO en Python
from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("Andersson Cuc")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.GREEN + "")

# Se crea una clase.
# NombreClase debe reemplazarse por el nombre que deseamos dar a la clase.
class NombreClase:

    # Se define el método constructor.
    # _init se ejecuta automáticamente al crear un objeto.
    # self representa al objeto actual.
    # atributol y atributo2 son parámetros que recibirá el constructor.
    def __init__(self, atributo1, atributo2):

        # Se crea el atributo atributol dentro del objeto.
        # Se almacena el valor recibido en el parametro atributol.
        self.atributo1 = atributo1 + "🐺"
        
        # Se crea el atributo atributo2 dentro del objeto.
        # Se almacena el valor recibido en el parametro atributo2- 04
        self.atributo2 = atributo2 + "🐑🐑"