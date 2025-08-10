import random

class Character:
    def __init__(self, nombre: str, hp: int, damage: int, defense: int, parry_prob: float, crit_prob: float, habilidades: list):
        self.nombre = nombre
        self.hp = hp
        self.damage = damage
        self.defense = defense
        self.parry_prob = parry_prob
        self.crit_prob = crit_prob
        self.habilidades = habilidades 
        self.usos_habilidad = {hab["nombre"]: hab["usos"] for hab in habilidades}

    def atacar(self, otro):
        daño_final = self.damage * 2 if random.random() <= self.crit_prob else self.damage
        print(f"{self.nombre} ataca a {otro.nombre} causando {daño_final} de daño.")
        otro.recibir_daño(daño_final)

    def recibir_daño(self, daño):
        if random.random() <= self.parry_prob:
            print(f"{self.nombre} hizo un parry y no recibió daño.")
            return
        daño_recibido = max(0, daño - self.defense)
        self.hp -= daño_recibido
        print(f"{self.nombre} recibió {daño_recibido} de daño. HP restante: {self.hp}")

    def usar_habilidad(self, indice, objetivo):
        if indice < 0 or indice >= len(self.habilidades):
            print("Habilidad inválida.")
            return
        habilidad = self.habilidades[indice]
        if self.usos_habilidad[habilidad["nombre"]] <= 0:
            print(f"No quedan usos de {habilidad['nombre']}")
            return
        
        habilidad["accion"](self, objetivo)
        self.usos_habilidad[habilidad["nombre"]] -= 1

