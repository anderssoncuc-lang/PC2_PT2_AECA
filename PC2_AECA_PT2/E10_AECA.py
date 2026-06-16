#Andersson Cuc
# Ejercicio 10
# Fundamentos de POO en Python
from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("Andersson Cuc")
print(Fore.RED + titulo + Style.RESET_ALL)
init()
print(Fore.YELLOW + "")

# Se crea una clase llamada Persona.
# La clase sirve como plantilla para crear objetos.
class Persona:

    # self representa al objeto que ejecuta el método.
    # nombre es un parámetro que recibirá información cuando el método sea llamado.
    # Se define un método llamado saludar.
    def saludar(self, nombre):

        # Se muestra un mensaje en pantalla.
        # La f antes de las comillas indica una f-string.
        # Permite insertar el valor de la variable nombre dentro del texto.
        print(f"👋 ¡Hola, {nombre}! 😊")

# Se crea un objeto llamado pa partir de la clase Persona.
p = Persona()

# El objeto p ejecuta el método saludar().
# Se envia el valor "Ana" como argumento al parámetro nombre.
p.saludar("Ana 👩‍🦰")