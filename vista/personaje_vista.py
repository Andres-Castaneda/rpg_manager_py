class PersonajeVista:
    def mostrar_menu(self):
        print("\n--- RPG MANAGER (PYTHON) ---")
        print("1. Crear Personaje")
        print("2. Listar Todos")
        print("3. Buscar por ID")
        print("4. Salir")
        return input("Seleccione una opción: ")

    def pedir_nombre(self):
        return input("Nombre del personaje: ")

    def mostrar_mensaje(self, msj):
        print(f">> {msj}")