# SISTEMA DE REGISTRO DE MASCOTAS
# Programación Orientada a Objetos

# Creación de la clase Mascota
class Mascota:

    # Constructor y atributos
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Método para mostrar información
    def mostrar_informacion(self):
        print("\n===== INFORMACIÓN DE LA MASCOTA =====")
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad, "años")

    # Método para hacer sonido
    def hacer_sonido(self):
        if self.especie.lower() == "perro":
            print(self.nombre, "dice: ¡Guau guau!")
        elif self.especie.lower() == "pollo":
            print(self.nombre, "dice: ¡Pio pio!")
        else:
            print(self.nombre, "hace un sonido.")