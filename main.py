from persona import Persona
from tamagotchi import Tamagotchi
from tamagotchis.pochitchi import Pochitchi
from tamagotchis.gozarutchi import Gozarutchi

# Crear instancia de Tamagotchi (Dog)
nuevoTamagotchi1 = Pochitchi("Pochitchi")

# Crear instancia de Persona con el Tamagotchi
persona = Persona("Ana", "López", nuevoTamagotchi1)

persona.darle_comida()
persona.jugar_con_tamagotchi()
persona.curarlo()
nuevoTamagotchi1.conducir(persona)

# Otra Persona con otro Tamagotchi
nuevoTamagotchi2 = Gozarutchi("Gozarutchi")
persona2 = Persona("Carlos", "Gómez", nuevoTamagotchi2)
persona2.jugar_con_tamagotchi()
nuevoTamagotchi2.entrenar()

# Ejemplo muerte
nuevoTamagotchi3 = Tamagotchi("Pichachu", "negro", salud=5)
persona3 = Persona ("Alvaro", "Ortega", nuevoTamagotchi3)
persona3.jugar_con_tamagotchi()
