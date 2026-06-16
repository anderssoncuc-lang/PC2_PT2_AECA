# Andersson Cuc
# Ejercicio 16
# Fundamentos de POO en Python
from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("Andersson Cuc")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
init()
print(Fore.CYAN + "")

# Se cree une clase llamada cuentamonetaria.
# Esta clase servirà come plantilla pare crear cuentas bancarias,
class CuentaBancaria:

    # Constructor de la clase.
    # titule recibe el nombre del propietario de la cuenta
    # salove intica se envía in saldo,
    # automaticamente iniciará con coro
    def __init__(self, titular, saldo=0):

        # Atrisuto publico que sinacesa el compre del titular.
        self.titular = titular
        # Atributo arivado que almacena el saldo.
        # Les dos gotines sajes laticon encapsulastento..
        self.__saldo = saldo

    # metodo para depositar dinero.
    def depositar(self, cantidad):
        # Sane la cantined recibido al saldo actual.
        self.__saldo += cantidad
        # Nestra in mesaje confirmande el
        print(f"💰 Depósito de {cantidad} realizado con éxito 👍")

    # metodo рага retirar dinero.
    def retirar(self, cantidad):
        # verifica si existe saldu suficients.
        if cantidad <= self.__saldo:
            # reste la cantided salos atmontale.
            self.__saldo -= cantidad
            # muestra memuage de retiro exitose.
            print(f"💸 Retiro de {cantidad} realizado. ¡Gracias! 🏧")
        else:
            # vuestra encaje el sales inouficiente.
            print("⚠️ Saldo insuficiente en la cuenta ⚠️")

    # Método para autre el saldo actual.
    def mostrar_saldo(self):
        # mestra el saldo disponible.
        print(f"🏦 Saldo disponible actual: ${self.__saldo} 🏦")

# Se crea un objeto do cuenta.
# titular carlos
# Saldo inicial - 100
cuenta = CuentaBancaria("Carlos", 100)
# Se deposita 50 al saldo.
cuenta.depositar(50)
# Se retirat oralno.
cuenta.retirar(30)
# se mestre el saldo Finel.
cuenta.mostrar_saldo()