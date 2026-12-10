from mascota import Mascota

print("***REGISTRO DE MASCOTA ***")

print("\nREGISTRO DE LA PRIMERA MASCOTA")
nombre1 = input("Ingrese el nombre: ")
especie1 = input("Ingrese la especie: ")
edad1 = input("Ingrese la edad: ")

mascota1 = Mascota(nombre1, especie1, edad1)


print("\n*** REGISTRO DE LA SEGUNDA MASCOTA")
nombre2 = input("Ingrese el nombre: ")
especie2 = input("Ingrese la especie: ")
edad2 = input("Ingrese la edad: ")

mascota2 = Mascota(nombre2, especie2, edad2)

print("\n*** PRIMERA MASCOTA ***")
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

print("\n*** SEGUNDA MASCOTA ***")
mascota2.mostrar_informacion()
mascota2.hacer_sonido()

