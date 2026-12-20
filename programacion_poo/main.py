# SISTEMA DE REGISTRO DE MASCOTAS
# Programa principal de POO

# Importar la clase Mascota
from mascota import Mascota

# Crear el primer objeto
print("REGISTRO DE LA PRIMERA MASCOTA")
nombre1 = input("Ingrese el nombre: ")
especie1 = input("Ingrese la especie: ")
edad1 = int(input("Ingrese la edad: "))

mascota1 = Mascota(nombre1, especie1, edad1)

# Crear el segundo objeto
print("\nREGISTRO DE LA SEGUNDA MASCOTA")
nombre2 = input("Ingrese el nombre: ")
especie2 = input("Ingrese la especie: ")
edad2 = int(input("Ingrese la edad: "))

mascota2 = Mascota(nombre2, especie2, edad2)

# Mostrar información y sonidos
print("\n===== PRIMERA MASCOTA =====")
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

print("\n===== SEGUNDA MASCOTA =====")
mascota2.mostrar_informacion()
mascota2.hacer_sonido()