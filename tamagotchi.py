# from persona import Persona
class Tamagotchi:
    def __init__(self, nombre, color, salud = 20, felicidad = 20, energia = 20):
        self.nombre = nombre
        self.color = color
        self.salud = salud
        self.felicidad = felicidad
        self.energia = energia

    def jugar(self):
        self.felicidad += 10
        self.salud -= 5
        print(f"{self.nombre} está jugando. Cuando esto sucede aumenta su felicidad en {self.felicidad}, y su salud disminuye en {self.salud}  :'( \n")
    
    def comer(self):
        self.felicidad += 5
        self.salud += 10
        print(f"{self.nombre} está comiendo. Felicidad aumentó en {self.felicidad}, y salud aumentó en {self.salud} n.n \n")

    def curar(self):
        self.salud += 20
        self.felicidad -= 5
        print(f"{self.nombre} está curado. Salud aumentó en {self.salud}, pero felicidad disminuyó en {self.felicidad} O.o\n")

class FlipperDevice(Tamagotchi):
    def __init__(self, nombre, color, salud=75, felicidad=70, energia=200, hack=5):
        
        super().__init__(nombre, color, salud, felicidad, energia)
        self.hack = hack
    
    def hack1(self):
        print(f"{self.nombre} se comió las semillas del hermitaño, y \n flipper y ahora hace JailBreak a otros tamagotchi! O.o\n")