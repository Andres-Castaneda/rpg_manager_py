class Personaje:
    def __init__(self, id, nombre, nivel, puntos_salud):
        self.id = id
        self.nombre = nombre
        self.nivel = nivel
        self.puntos_salud = puntos_salud

    def __str__(self):
        return f"ID: {self.id} | {self.nombre} (Nivel {self.nivel}) | HP: {self.puntos_salud}"