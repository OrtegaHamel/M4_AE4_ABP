from tamagotchi import Tamagotchi
from persona import Persona

class Pochitchi(Tamagotchi):
    def __init__(self, nombre, color="brown"):
        super().__init__(nombre, color, salud=120, felicidad=60)

    def conducir(self, persona: Persona):
        if not self.vivo:
            print(f"💔 {self.nombre} ya no puede conducir porque ha muerto.")
            return
        print(f"{persona.nombre} está haciendo conducir a {self.nombre}. Felicidad: {self.felicidad}, Salud: {self.salud}")
        self.felicidad = min(100, self.felicidad + 10)
        self.salud = max(0, self.salud - 10)
        self._verificar_salud()