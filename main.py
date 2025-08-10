from character import Character
import random

def curacion(self, _):
    self.hp += 30
    print(f"{self.nombre} se curó 30 HP. HP actual: {self.hp}")

def daño_x_turnos(self, objetivo):
    objetivo.hp -= 15
    print(f"{objetivo.nombre} recibió 15 de daño por habilidad especial.")

def parry_extra(self, _):
    self.parry_prob += 0.2
    print(f"{self.nombre} aumenta su probabilidad de parry temporalmente.")

personajes = {
    "rogue": {"hp": 80, "damage": 25, "defense": 5, "parry": 0.2, "crit": 0.4, "habilidades": [
        {"nombre": "Curación", "accion": curacion, "usos": 1},
        {"nombre": "Daño x Turnos", "accion": daño_x_turnos, "usos": 2}
    ]},
    "tank": {"hp": 150, "damage": 10, "defense": 15, "parry": 0.3, "crit": 0.1, "habilidades": [
        {"nombre": "Parry Extra", "accion": parry_extra, "usos": 2},
        {"nombre": "Curación", "accion": curacion, "usos": 1}
    ]},
    "wizard": {"hp": 90, "damage": 30, "defense": 3, "parry": 0.1, "crit": 0.5, "habilidades": [
        {"nombre": "Daño x Turnos", "accion": daño_x_turnos, "usos": 3},
        {"nombre": "Curación", "accion": curacion, "usos": 1}
    ]},
    "paladin": {"hp": 120, "damage": 15, "defense": 10, "parry": 0.25, "crit": 0.2, "habilidades": [
        {"nombre": "Parry Extra", "accion": parry_extra, "usos": 2},
        {"nombre": "Curación", "accion": curacion, "usos": 2}
    ]}
}

print("Bienvenido al juego de combate!")
jugadores = []
num_jugadores = int(input("Número de jugadores (2-4): "))
num_turnos = int(input("Número de turnos: "))

for i in range(num_jugadores):
    nombre = input(f"Nombre del jugador {i+1}: ")
    print("Elige personaje: ", list(personajes.keys()))
    tipo = input(">> ").lower()
    if tipo not in personajes:
        print("Personaje inválido, se asignará 'rogue'")
        tipo = "rogue"
    datos = personajes[tipo]
    jugadores.append(Character(nombre, datos["hp"], datos["damage"], datos["defense"], datos["parry"], datos["crit"], datos["habilidades"]))

for _ in range(num_turnos):
    turno = random.randint(0, num_jugadores-1)
    jugador = jugadores[turno]
    print(f"\nTurno de {jugador.nombre}")
    accion = input("¿Atacar (a) o usar habilidad (h)?: ").lower()
    if accion == "a":
        objetivo_idx = int(input(f"Elige a quién atacar (1-{num_jugadores}): ")) - 1
        if objetivo_idx != turno:
            jugador.atacar(jugadores[objetivo_idx])
    elif accion == "h":
        for idx, hab in enumerate(jugador.habilidades):
            print(f"{idx+1}. {hab['nombre']} (Usos restantes: {jugador.usos_habilidad[hab['nombre']]})")
        eleccion = int(input("Elige habilidad: ")) - 1
        objetivo_idx = int(input(f"Elige objetivo (1-{num_jugadores}, 0 para ti mismo): ")) - 1
        objetivo = jugador if objetivo_idx == -1 else jugadores[objetivo_idx]
        jugador.usar_habilidad(eleccion, objetivo)

ganador = max(jugadores, key=lambda j: j.hp)
print(f"\n¡El ganador es {ganador.nombre} con {ganador.hp} HP!")
