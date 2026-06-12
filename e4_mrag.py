import pyfiglet
from colorama import Fore, Style, init
titulo = pyfiglet.figlet_format("Marlon")
print(Fore.RED + titulo + Style.RESET_ALL)

# Clase base Fabrica
class Fabrica():
    def __init__(self, llantas, color, precio):
        self._llantas = llantas
        self._color = color
        self._precio = precio

class Moto(Fabrica):
    def cantidad(self):
        print("La cantidad de llantas: {}\nEl color es: {}\nEl precio es: {}".format(
                self._llantas, self._color, self._precio))

class Carro(Fabrica):
    def cantidad(self):
        print("La cantidad de llantas: {}\nEl color es {}\nEl precio es: {}".format(
                    self._llantas, self._color, self._precio))

# Crear objeto tipo Carro
print("OBJETO = carro")
moto = Moto(2, "Gris", "Q.200")
moto.cantidad()

# Crear objeto tipo Carro
print("OBJETO = carro")
carro = Carro(4, "Negro", "Q.600")
carro.cantidad()