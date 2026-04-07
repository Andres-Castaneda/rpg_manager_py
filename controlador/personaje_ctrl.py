class PersonajeControlador:
    def __init__(self, servicio, vista):
        self.servicio = servicio
        self.vista = vista
        # Patrón Command: Diccionario que mapea opciones a métodos
        self.comandos = {
            "1": self._crear,
            "2": self._listar,
            "3": self._buscar,
            "4": self._salir
        }

    def ejecutar(self):
        while True:
            self.vista.mostrar_menu_principal()
            opcion = self.vista.pedir_opcion()
            
            accion = self.comandos.get(opcion)
            if accion:
                if accion(): # Ejecuta la función y verifica si debe romper el bucle
                    break
            else:
                print("Opción no válida.")

    def _crear(self):
        # TODO: conectar con servicio para crear_personaje
        pass

    def _listar(self):
        # TODO: conectar con servicio para listar_personajes
        pass

    def _buscar(self):
        # TODO: conectar con servicio para buscar_por_id
        pass

    def _salir(self):
        print("Saliendo del programa...")
        return True # Retorna True para romper el while en ejecutar()