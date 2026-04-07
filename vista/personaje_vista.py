class PersonajeVista:
    def mostrar_menu_principal(self):
        """
        Muestra las opciones del menú actualizadas.
        """
        print("\n--- RPG MANAGER (PYTHON) ---")
        print("1. Crear Personaje")
        print("2. Listar Personajes")
        print("3. Buscar por ID")
        print("4. Salir")

    def mostrar_personaje(self, personaje):
        if personaje:
            print(f"Detalles: {personaje}")
        else:
            print("Error: Personaje no encontrado.")

    def pedir_nombre_personaje(self) -> str:
        """
        Obtiene el nombre del personaje asegurando que sea un texto válido.
        """
        return self.leer_texto_no_vacio("Ingrese el nombre del nuevo personaje: ")

    def mostrar_lista(self, lista: list):
        print("\n--- LISTA DE PERSONAJES ---")
        if not lista:
            print("No hay personajes registrados.")
        else:
            for p in lista:
                print(p)
                
    def pedir_opcion(self) -> str:
        return input("Seleccione una opción: ")
    
    def leer_entero_valido(self, mensaje: str, minimo: int, maximo: int) -> int:
        """
        Solicita un número entero y repite la petición hasta que esté 
        dentro del rango [minimo, maximo] y sea un formato válido.
        """
        while True:
            try:
                valor = int(input(mensaje))
                if minimo <= valor <= maximo:
                    return valor
                print(f"Error: El número debe estar entre {minimo} y {maximo}.")
            except ValueError:
                print("Error: Ingrese un número entero válido.")

    def leer_texto_no_vacio(self, mensaje: str) -> str:
        """
        Solicita una cadena de texto y asegura que no contenga solo espacios 
        en blanco o esté vacía.
        """
        while True:
            texto = input(mensaje).strip()
            if texto:
                return texto
            print("Error: El texto no puede estar vacío.")

    

    