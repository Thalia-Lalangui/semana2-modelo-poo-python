class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
        self.hambre = True

    def alimentar(self):
        self.hambre = False
        print(f"{self.nombre} ({self.especie}) ha comido y ya no tiene hambre.")

    def cumplir_anos(self):
        self.edad += 1
        print(f"¡Feliz cumpleaños, {self.nombre}! Ahora tiene {self.edad} años.")


# Creación de dos objetos diferentes a partir de la clase Mascota
mascota1 = Mascota("Luna", "Perra", 3)
mascota2 = Mascota("Milo", "Gato", 1)

print(f"Mascota 1: {mascota1.nombre}, {mascota1.especie}, {mascota1.edad} años")
mascota1.alimentar()
mascota1.cumplir_anos()

print("-" * 40)

print(f"Mascota 2: {mascota2.nombre}, {mascota2.especie}, {mascota2.edad} años")
mascota2.cumplir_anos()
mascota2.alimentar()