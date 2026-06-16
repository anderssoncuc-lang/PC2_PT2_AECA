#Andersson Cuc 
# Ejercicio 12
# Fundamentos de POO en Python
from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("Andersson Cuc")
print(Fore.BLUE + titulo + Style.RESET_ALL)
init()
print(Fore.RED + "")

# Se crea una clase llamada Perro:
class Perro:

    # Metodo sonido.
    # Devuelve el sonido caracteristico del perro,
    def sonido(self):
        # Retorna le pelabre Gue
        return "🐕 Guau 🐕"

# Se crea una clase llamada Gato.
class Gato:

    # Método sonido
    # Tiene el mismo que el método de la clase Perro
    def sonido(self):

        # Retorne la palabra miau.
        return "🐈 Miau 🐈"

# Se cres una lista llamada animales.
# Dentro de la lista se almacenan objetos de diferentes clases.
animales = [Perro(), Gato()]

# Se recorre cada objeto sinacenado en is liste.
for animal in animales:

    # Se ejecuta el metodo sonido() de cada objeto
    # Dependiendo del objets, el resultado será diferente.
    print("🔊 Sonido del animal:", animal.sonido())