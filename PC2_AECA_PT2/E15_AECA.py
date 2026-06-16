# Andersson Cuc
# Ejercicio 15
# Fundamentos de POO en Python
from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("Andersson Cuc")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
init()
print(Fore.CYAN + "")

# Clase Alumno
class Alumno:

    # Constructor
    def __init__(self, nombre, nota1, nota2):
        self.nombre = nombre
        self.nota1 = nota1
        self.nota2 = nota2

    # Método para calcular promedio
    def mostrar_promedio(self):
        promedio = (self.nota1 + self.nota2) / 2
        return promedio

# Crear objeto
alumno1 = Alumno("Carlos", 80, 90)

# Mostrar promedio
print("📊 Promedio final del estudiante:", alumno1.mostrar_promedio(), "🎓")