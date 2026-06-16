#Andersson Enrrique 
# Ejercicio 1
# Fundamentos de POO en Python
from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("Andersson Cuc")
print(Fore.BLUE + titulo + Style.RESET_ALL)
init()
print(Fore.GREEN + "")

# Se crea una clase llamada Carro
class Carro:

    # Constructor de la clase
    # Se ejecuta automáticamente al crear un objeto
    def __init__(self, marca, modelo):

        # Se crea el atributo marca
        # y se guarda el valor recibido en el parámetro marca
        self.marca = marca

        # Se crea el atributo modelo
        # y se guarda el valor recibido en el parámetro modelo
        self.modelo = modelo

# Se crea un objeto llamado mi_carro
# La marca será Toyota y el modelo será Corolla
mi_carro = Carro("Toyota 🚗", "🏎️ Corolla")

# Se imprime el atributo marca del objeto mi_carro
print(mi_carro.marca)  # Resultado: Toyota