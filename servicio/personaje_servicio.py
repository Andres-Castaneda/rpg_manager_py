from modelo.personaje import Personaje

class PersonajeServicio:
    def crear_personaje(self, nombre: str) -> Personaje:
        # TODO: implementar lógica de base de datos
        pass

    def listar_personajes(self) -> list:
        # TODO: implementar SELECT * FROM personajes
        pass

    def buscar_por_id(self, id: int) -> Personaje:
        # TODO: implementar búsqueda por ID
        pass