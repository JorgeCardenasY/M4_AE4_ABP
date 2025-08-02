from tamagotchi import Tamagotchi
class Persona:
    def __init__(self, nombre, apellido, tamagotchi: Tamagotchi):
        self.nombre = nombre
        self.apellido = apellido
        self.tamagotchi = tamagotchi
        print(f"¡Un nuevo jugador se ha unido!: {self.nombre} {self.apellido} con Tamagotchi {self.tamagotchi.nombre}\n")

    def jugar_con_tamagotchi(self):
        self.tamagotchi.jugar()

    def darle_comida(self):
        self.tamagotchi.comer()
    
    def curarlo(self):
        self.tamagotchi.curar()