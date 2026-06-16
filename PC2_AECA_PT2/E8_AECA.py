#Andersson Cuc
# Ejercicio 8
# Fundamentos de POO en Python
from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("Andersson Cuc")
print(Fore.GREEN + titulo + Style.RESET_ALL)
init()
print(Fore.RED + "")

# Se crea una clase llamada Carro.
# La clase servirá como plantilla para crear objetos.
class Carro:

    # Se crea un atributo de clase llamado ruedas.
    # Este atributo pertenece a la clase Carro.
    # Todos los objetos creados a partir de esta clase
    # compartirán este mismo valor.
    ruedas = 4
# Se muestra el valor del atributo de clase ruedas.
# No es necesario crear un objeto para acceder a él.
# Se acceso directamente utilizando el nombre de la clase.
print("⚙️", Carro.ruedas, "⚙️")