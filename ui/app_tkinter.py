import tkinter as tk
from tkinter import ttk, messagebox

class AppTarea(tk.Tk):
    def __init__(self, servicio):
        super().__init__()
        self.servicio = servicio
        self.title("Gestor de Tareas")
        self.config(bg="light blue")
        self.geometry("500x450")

        #componentes de entrada
        self.entry_tarea = ttk.Entry(self, width=40)
        self.entry_tarea.pack(pady=20)
        
        #evento de teclado: enter
        self.entry_tarea.bind("<Return>", lambda event: self.añadir_tarea())

        btn_add = ttk.Button(self, text="Añadir Tarea", command=self.añadir_tarea)
        btn_add.pack()

        #lista de tareas (Treeview)
        self.tree = ttk.Treeview(self, columns=("Estado"), show='tree')
        self.tree.pack(pady=20, fill='both', expand=True)
        
        #evento de raton: doble clic para completar
        self.tree.bind("<Double-1>", lambda event: self.completar_tarea())

        #botones de accion
        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=10)
        
        ttk.Button(btn_frame, text="Completar", command=self.completar_tarea,).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Eliminar", command=self.eliminar_tarea).pack(side=tk.LEFT, padx=5)

        self.actualizar_lista()

    def añadir_tarea(self):
        desc = self.entry_tarea.get()
        if self.servicio.agregar_tarea(desc):
            self.entry_tarea.delete(0, tk.END)
            self.actualizar_lista()
        else:
            messagebox.showwarning("Error", "La tarea no puede estar vacía")

    def completar_tarea(self):
        seleccion = self.tree.selection()
        if seleccion:
            #el ID de la fila coincide con el ID de la tarea
            item_id = int(seleccion[0]) 
            self.servicio.completar_tarea(item_id)
            self.actualizar_lista()

    def eliminar_tarea(self):
        seleccion = self.tree.selection()
        if seleccion:
            item_id = int(seleccion[0])
            self.servicio.eliminar_tarea(item_id)
            self.actualizar_lista()

    def actualizar_lista(self):
        #limpiar lista
        for i in self.tree.get_children():
            self.tree.delete(i)
        
        #para poblar lista
        for t in self.servicio.obtener_tareas():
            texto = f"{t.descripcion} {'[HECHO]' if t.completada else ''}"
            #insertamos usando el ID de la tarea como identificador 
            # del item
            self.tree.insert("", tk.END, iid=t.id, text=texto)
