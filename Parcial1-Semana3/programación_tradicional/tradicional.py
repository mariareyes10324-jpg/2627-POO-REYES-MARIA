# Programacion tradicional
# Funcion para registrar una mascota
def registrar_mascota(numero):
    print(f"\n***REGISTRO DE LA MASCOTA {numero} ***")

    nombre = input("Ingrese el nombre de la mascota")
    especie = input("Ingrese la especie de la mascota")
    edad = input("Ingrese la edad de la mascota")

    return nombre, especie, edad

# Funcion para mostrar la informacion
def mostrar_informacion(nombre, especie, edad):
    print("\n***INFORMACION DE LA MASCOTA***")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad, "años")

# Programa principal
# Registro de la primera mascota
nombre1, especie1, edad1 = registrar_mascota(1)

# Registro de la segunda mascota
nombre2, especie2, edad2 = registrar_mascota(2)

# Mostrar informacion de las mascotas
print("\n*** PRIMERA MASCOTA ***")
mostrar_informacion(nombre1, especie1, edad1)

print("\n*** SEGUNDA MASCOTA ***")
mostrar_informacion(nombre2, especie2, edad2)

