#Andersson Cuc
# Ejercicio 14
# Fundamentos de POO en Python
from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("Andersson Cuc")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
init()
print(Fore.CYAN + "")

# Se cres una clase jlanade Cuentabancaria
class CuentaBancaria:

    # Constructor la clase
    def __init__(self, saldo):

        # Atributo privada
        # El usuario to dene modificario directamente
        self.__saldo = saldo

    # Método publice para depositar dinero
    def depositar(self, cantidad):

        # Proceso interno oculto al usuario
        self.__saldo += cantidad
        print("✅ Depósito realizado correctamente 🎉")

    # Metodo publica para consultar saldo actual
    def consultar_saldo(self):

        # Devuelve el actual
        return self.__saldo

# Crear objeto
cuenta = CuentaBancaria(1000)

# Depositar dinero
cuenta.depositar(500)

# Consultar saldo
print("💵 Saldo actual de la cuenta:", cuenta.consultar_saldo(), "💵")