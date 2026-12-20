# Función para registrar una mascota
def registrar_mascota():
    print("\n--- REGISTRO DE MASCOTA ---")

    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie: ")
    edad = int(input("Ingrese la edad: "))

    return nombre, especie, edad

def mostrar_informacion(nombre, especie, edad):
    print("\n===== INFORMACIÓN DE LA MASCOTA =====")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad, "años")

mascota = registrar_mascota()

mostrar_informacion(mascota[0], mascota[1], mascota[2])