from tamagotchi import Tamagotchi

class Persona:
    def __init__(self, nombre, apellido, tamagotchi: Tamagotchi):
        self.nombre = nombre
        self.apellido = apellido
        self.tamagotchi = tamagotchi

    def _check_derrota(self):
        if not self.tamagotchi.vivo:
            print(f"\n💀 ¡{self.nombre} ha perdido! Su Tamagotchi {self.tamagotchi.nombre} ha muerto.")
            print("El juego ha terminado. Hasta la próxima")

    def jugar_con_tamagotchi(self):
        if not self.tamagotchi.vivo:
            print(f"💔 {self.tamagotchi.nombre} ya no puede jugar porque ha muerto.")
            return
        print(f"{self.nombre} está jugando con {self.tamagotchi.nombre}.")
        self.tamagotchi.jugar()
        self._check_derrota()

    def darle_comida(self):
        if not self.tamagotchi.vivo:
            print(f"💔 {self.tamagotchi.nombre} ya no puede comer porque ha muerto.")
            return
        print(f"{self.nombre} le está dando de comer a {self.tamagotchi.nombre}.")
        self.tamagotchi.comer()
        self._check_derrota()

    def curarlo(self):
        if not self.tamagotchi.vivo:
            print(f"💔 {self.tamagotchi.nombre} ya no puede curarse porque ha muerto.")
            return 
        print(f"{self.nombre} está curando a {self.tamagotchi.nombre}.")
        self.tamagotchi.curar()
        self._check_derrota()