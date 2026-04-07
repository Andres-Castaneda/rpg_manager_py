from vista.personaje_vista import PersonajeVista
from servicio.personaje_servicio import PersonajeServicio

class PersonajeControlador:
    def __init__(self):
        self.vista = PersonajeVista()
        self.servicio = PersonajeServicio()

    def ejecutar(self):
        while True:
            opcion = self.vista.mostrar_menu()
            if opcion == "1":
                nombre = self.vista.pedir_nombre()
                # self.servicio.crear_personaje(nombre)
            elif opcion == "4":
                self.vista.mostrar_mensaje("Saliendo...")
                break
            else:
                self.vista.mostrar_mensaje("Opción no válida")