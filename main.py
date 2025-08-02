from persona import Persona
from tamagotchi import Tamagotchi, FlipperDevice


if __name__ == '__main__':
    tamagotchi1 = Tamagotchi("Python", "Azul")
    tamagotchi2 = FlipperDevice("Scala", "Naranja")
    tamagotchi3 = Tamagotchi("Hadoop!", "Verde")
    tamagotchi0 = Tamagotchi("Spark", "Rojo")
    tamagotchi4 = Tamagotchi("Kafka", "Amarillo")

    persona1 = Persona("Maria", "Martinez", tamagotchi1)
    persona2 = Persona("Cristian", "Castro", tamagotchi2)
    persona3 = Persona("Juan", "Jimenez", tamagotchi4)
    persona4 = Persona("Sofia", "Garcia", tamagotchi3)
    

persona1.jugar_con_tamagotchi()
persona2.darle_comida()
persona3.curarlo()
persona4.jugar_con_tamagotchi()
persona2.tamagotchi.hack1()
