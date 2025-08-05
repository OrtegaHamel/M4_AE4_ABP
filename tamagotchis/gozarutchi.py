from tamagotchi import Tamagotchi

class Gozarutchi(Tamagotchi):
    def __init__(self, nombre, color="black"):
        super().__init__(nombre, color, salud=150, felicidad=50)

    def entrenar(self):
        if not self.vivo:
            print(f"💔 {self.nombre} ya no puede entrenar porque ha muerto.")
            return
        print(f"{self.nombre} está entrenando. Felicidad: {self.felicidad}, Salud: {self.salud}")
        self.felicidad = min(100, self.felicidad + 20)
        self.salud = max(0, self.salud - 5)
        self._verificar_salud()