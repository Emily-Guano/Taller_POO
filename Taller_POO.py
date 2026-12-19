class Estudiante:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

    def presentarse(self):
        print(f"Hola, soy {self.nombre}, tengo {self.edad} años y estudio {self.carrera}.")

    def cumplir_anios(self):
        self.edad = self.edad + 1
        print(f"{self.nombre} cumplió años, ahora tiene {self.edad} años.")

estudiante1 = Estudiante("Emily", 20, "Ingeniería en Tecnologías de la Información")
estudiante2 = Estudiante("Carlos", 22, "Agronomía")

estudiante1.presentarse()
estudiante2.presentarse()
estudiante1.cumplir_anios()
estudiante2.presentarse()