class Mascota:

    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        print("\n*** INFORMACION DE LA MASCOTA ***")
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad)

    def hacer_sonido(self):
        if self.especie.lower() == "perro":
            print(self.nombre, "dice: ¡Guau guau!")
        elif self.especie.lower() == "gato":
            print(self.nombre, "dice: ¡Miau miau!")
        else:
            print(self.nombre, "hace un sonido característico.")


