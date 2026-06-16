#Andersson Cuc
# Ejercicio 6
# Fundamentos de POO en Python
from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("Andersson Cuc")
print(Fore.RED + titulo + Style.RESET_ALL)
init()
print(Fore.WHITE + "")

# Se crea una clase llamada Persona.
# La clase sirve como plantilla para crear objetos de tipo Persona
class Persona:

    # Se define el método constructor.
    # Este método se ejecuta automáticamente al crear un objeto.
    # self representa al objeto actual.
    # nombre y edad son datos que recibirá el objeto,
    def __init__(self, nombre, edad):
        # Se crea el atributo nombre dentro del objeto..
        # Se almacena el valor recibido en el parámetro nombre.
        self.nombre = nombre

        # Se crea el atributo edad dentro del objeto.
        # Se almacena el valor recibido en el parámetro edad.
        self.edad = edad

# Se crea un objeto llamado personal utilizando la clase Persona
# Se envian dos datos al constructor:
# nombre= "Carlos"
# edad = 30
persona1 = Persona("👨 Carlos 💼", 30)

# Se imprise el valor almacenado en el atributo nombre
# del objeto personal.
# El resultado que aparecerá en pantalla sera: Carlos
print(persona1.nombre)