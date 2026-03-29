from servicios.tarea_servicio import TareaServicio
from ui.app_tkinter import AppTarea

if __name__ == "__main__":
    #instanciamos la logica
    servicio = TareaServicio()
    #pasamos la logica 
    #la ui inyeccion de dependencias basica
    app = AppTarea(servicio)
    app.mainloop()
