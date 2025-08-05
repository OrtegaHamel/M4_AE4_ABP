class Tamagotchi:
    def __init__(self, nombre, color, salud=100, felicidad=50, energia=100):
        self.nombre = nombre
        self.color = color
        self.salud = salud
        self.felicidad = felicidad
        self.energia = energia
        self.vivo = True

    def _verificar_salud(self):
        if self.salud <= 0 and self.vivo:
            self.morir()

    def morir(self):
        self.vivo = False
        print(f"💔 {self.nombre} ha muerto...")

    def jugar(self):
        if not self.vivo:
            print(f"💔 {self.nombre} ya no puede jugar porque ha muerto.")
            return
        self.felicidad += 10 
        self.salud -= 5
        print(f"{self.nombre} jugó. Felicidad: {self.felicidad}, Salud: {self.salud}")
        self._verificar_salud()

    def comer(self):
        if not self.vivo:
            print(f"💔 {self.nombre} ya no puede comer porque ha muerto.")
            return
        self.felicidad += 5 
        self.salud += 10
        print(f"{self.nombre} comió. Felicidad: {self.felicidad}, Salud: {self.salud}")
        self._verificar_salud()

    def curar(self):
        if not self.vivo:
            print(f"💔 {self.nombre} ya no puede curarse porque ha muerto.")
            return
        self.salud += 20
        self.felicidad -= 5
        print(f"{self.nombre} fue curado. Salud: {self.salud}, Felicidad: {self.felicidad}")
        self._verificar_salud()