import pyfiglet
from colorama import Fore, Style, init
titulo = pyfiglet.figlet_format("Marlon")
print(Fore.RED + titulo + Style.RESET_ALL)

# Se crea la clase llamda Estudiante
class Estudiante():
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

    # Imprime los datos de nombre y nota
    def imprimir(self):
        print(f"Nombre: {self.nombre} \nNota: {self.nota}")

    # Muestra si has aprobado o no
    def resultados(self):
        if self.nota >= 60:
            print("¡Has APROBADO!")
        else:
            print("¡Has REPROBADO!")

# Crear el primer onjeto Estudiante
estudiante1 = Estudiante("Marlon", 60)
estudiante1.imprimir()
estudiante1.resultados()
