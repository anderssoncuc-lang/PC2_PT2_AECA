#Andersson Cuc
# Ejercicio 12
# Fundamentos de POO en Python
from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("Andersson Cuc")
print(Fore.YELLOW + titulo + Style.RESET_ALL)
init()
print(Fore.GREEN + "")

# Se crea una clase llamada Arinal
# Esta sera la clase padre o superclase,
class Animal:

    # Se defina un método Llamado sonido.
    # Este método devuelve un sanido genérico
    def sonido(self):

        # Ratorna el texto "Sonido genérico
        return "🔊 Sonido genérico de un animal 🐾"

# Se cree una clase Perro
# Entre parentesis se indica que Perro hereda de Animal
# Perro se convierta en la clase nija o subclass
class Perro(Animal):

    # Se cree nuevamente el método sonido.
    # Exte método reemplaze metodo sonido neredato de Animal.
    def sonido(self):

        # Retorna el sanido especifico del perro.
        return "🐕 ¡Guau, guau! 🐕"

# se crea un objeto llamaco mi_perro
# utilizando la clase Perro
mi_perro = Perro()

# Se ejecuta el método sonido() del objeto
# Comi Perro tiene su propio método sonido(),
# se ejacuta el de la clase Perro y no el de Animal:
print("🧐El perro hace:", mi_perro.sonido())