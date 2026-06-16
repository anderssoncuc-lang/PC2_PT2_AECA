#Andersson Cuc
# Ejercicio 11
# Fundamentos de POO en Python
from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("Andersson Cuc")
print(Fore.BLACK + titulo + Style.RESET_ALL)
init()
print(Fore.MAGENTA+ "")

# Se crea una clase llamada Cuentabancaria.
# Esta clase servira como plantilla para crear objetos
# que representen cuentas bancarias.
class CuentaBancaria:

    # Constructor de la clase.
    # Se ejecuta automáticamente cuando se crea un objeto.
    # saldo es un dato que recibirá el objeto.
    def __init__(self, saldo):
        # Se crea un atributo privado llamado saldo.
        # Los dos gulones bajos indican encapsulamiento.
        # El saldo queda protegido dentro del objeto.
        self.__saldo = saldo

    # Se crea un método llamado mostrar_saldo.
    # Este método permitirá visualizar el saldo almacenado.
    def mostrar_saldo(self):

        # Muestra el valor del atributo privado __saldo.
        print(f"💰 {self.__saldo} 💰")