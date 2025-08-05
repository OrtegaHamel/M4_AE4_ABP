
# Tamagotchi Virtual - Módulo 4 AE4 ABP

Este proyecto es un ejercicio individual del **Módulo 4** en el contexto del Aprendizaje Basado en Proyectos (ABP). El objetivo es continuar practicando la **Programación Orientada a Objetos (OOP)**, específicamente el uso de clases, atributos, métodos, composición y herencia.

---

## Objetivos del ejercicio

- Continuar practicando la **POO y la asociación entre clases**.
- Desarrollar clases `Persona` y `Tamagotchi` con atributos y métodos definidos.
- Crear interacciones entre la persona y su mascota virtual.
- Aplicar buenas prácticas de diseño de clases.
- **BONUS NINJA**: Modularizar el código.
- **BONUS SENSEI**: Usar **herencia** para extender la funcionalidad de los Tamagotchis.

---

## Especificación del proyecto

### Clase `Tamagotchi`

| Atributos       | Descripción                      |
|----------------|----------------------------------|
| `nombre`        | Nombre de la mascota             |
| `color`         | Color de la mascota              |
| `salud`         | (por defecto 100)                |
| `felicidad`     | (por defecto 50)                 |
| `energía`       | (por defecto 100)                |

#### Métodos:
- `jugar()`: +10 felicidad, -5 salud
- `comer()`: +5 felicidad, +10 salud
- `curar()`: +20 salud, -5 felicidad
- `_verificar_salud()`: Si la salud cae a 0 o menos, la mascota muere.
- `morir()`: Marca a la mascota como no viva e imprime un mensaje.

---

### Clase `Persona`

| Atributos       | Descripción                   |
|----------------|-------------------------------|
| `nombre`        | Nombre de la persona          |
| `apellido`      | Apellido de la persona        |
| `tamagotchi`    | Instancia de clase Tamagotchi |

#### Métodos:
- `jugar_con_tamagotchi()`: Llama a `jugar()` del Tamagotchi.
- `darle_comida()`: Llama a `comer()` del Tamagotchi.
- `curarlo()`: Llama a `curar()` del Tamagotchi.
- `_check_derrota()`: Verifica si la mascota ha muerto.

---

## 💎 BONUS: Herencia y Modularización

Se han creado dos subclases de `Tamagotchi`:

### `Pochitchi`
- **Salud inicial**: 120
- **Felicidad inicial**: 60
- **Método adicional**: `conducir(persona)` → +10 felicidad, -10 salud

### `Gozarutchi`
- **Salud inicial**: 150
- **Felicidad inicial**: 50
- **Método adicional**: `entrenar()` → +20 felicidad, -5 salud

---

## Estructura del proyecto

```
M4_AE4_ABP
├── main.py                    # Script principal de simulación
├── tamagotchi.py             # Clase base Tamagotchi
├── persona.py                # Clase Persona, cuidadora del Tamagotchi
└── tamagotchis/
    ├── __init__.py
    ├── pochitchi.py          # Subclase con método conducir()
    └── gozarutchi.py         # Subclase con método entrenar()
```

---

## Ejemplo de uso

```python
from persona import Persona
from tamagotchis.pochitchi import Pochitchi
from tamagotchis.gozarutchi import Gozarutchi
from tamagotchi import Tamagotchi

# Instancia 1: Ana con Pochitchi
pochitchi = Pochitchi("Pochitchi")
ana = Persona("Ana", "López", pochitchi)
ana.darle_comida()
ana.jugar_con_tamagotchi()
ana.curarlo()
pochitchi.conducir(ana)

# Instancia 2: Carlos con Gozarutchi
gozarutchi = Gozarutchi("Gozarutchi")
carlos = Persona("Carlos", "Gómez", gozarutchi)
carlos.jugar_con_tamagotchi()
gozarutchi.entrenar()

# Instancia 3: Álvaro con Tamagotchi en peligro
pichachu = Tamagotchi("Pichachu", "negro", salud=5)
alvaro = Persona("Álvaro", "Ortega", pichachu)
alvaro.jugar_con_tamagotchi()  # Aquí el Tamagotchi morirá
```

---

## 👤 Autor

**Álvaro Ortega H.**  
Proyecto desarrollado para el módulo 4 del Bootcamp FullStack Python Django.


