from modelos.tarea import Tarea

class TareaServicio:
    def __init__(self):
        self.tareas = []
        self.contador_id = 1

    def agregar_tarea(self, descripcion):
        if descripcion.strip():
            nueva_tarea = Tarea(self.contador_id, descripcion)
            self.tareas.append(nueva_tarea)
            self.contador_id += 1
            return nueva_tarea
        return None

    def obtener_tareas(self):
        return self.tareas

    def eliminar_tarea(self, id_tarea):
        self.tareas = [t for t in self.tareas if t.id != id_tarea]

    def completar_tarea(self, id_tarea):
        for t in self.tareas:
            if t.id == id_tarea:
                t.marcar_completada()
                break
