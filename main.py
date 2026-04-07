from servicio.personaje_servicio import PersonajeServicio
from vista.personaje_vista import PersonajeVista
from controlador.personaje_ctrl import PersonajeControlador

def main():
    # Instanciamos las capas
    servicio = PersonajeServicio()
    vista = PersonajeVista()
    
    # Inyectamos dependencias en el controlador
    controlador = PersonajeControlador(servicio, vista)
    
    # Arrancamos la aplicación
    controlador.ejecutar()

if __name__ == "__main__":
    main()