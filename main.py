import tkinter as tk
from tkinter import messagebox
from classes import DataAdmin, Tarea, TareaUrgente


class AppTareas:

    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Gestor de Tareas")
        self.ventana.geometry("450x500")

        self.gestor = DataAdmin()

        tk.Label(ventana, text="Título de la Tarea:").pack(pady=2)
        self.txt_titulo = tk.Entry(ventana, width=40)
        self.txt_titulo.pack()

        tk.Label(ventana, text="Descripción:").pack(pady=2)
        self.txt_desc = tk.Entry(ventana, width=40)
        self.txt_desc.pack()

        self.es_urgente = tk.BooleanVar()
        self.chk_urgente = tk.Checkbutton(
            ventana, text="¿Es urgente?", variable=self.es_urgente
        )
        self.chk_urgente.pack(pady=5)

        btn_agregar = tk.Button(
            ventana, text="Agregar Tarea", command=self.agregar_tarea
        )
        btn_agregar.pack(pady=5)

        tk.Label(ventana, text="Tareas pendientes y completadas:").pack()
        self.listbox = tk.Listbox(ventana, width=50, height=15)
        self.listbox.pack(pady=5)

        btn_completar = tk.Button(
            ventana, text="Marcar como Completada", command=self.completar_tarea
        )
        btn_completar.pack(pady=2)

        btn_eliminar = tk.Button(
            ventana, text="Eliminar Tarea", command=self.eliminar_tarea
        )
        btn_eliminar.pack(pady=2)

        self.refrescar_lista()

    def refrescar_lista(self):
        self.listbox.delete(0, tk.END)
        try:
            tareas = self.gestor.cargar_tareas()
            for tarea in tareas:
                self.listbox.insert(tk.END, tarea.mostrar_info())
        except Exception as e:
            messagebox.showerror("Error de Archivo", f"No se pudo leer: {e}")

    def agregar_tarea(self):
        try:
            titulo = self.txt_titulo.get()
            descripcion = self.txt_desc.get()

            if self.es_urgente.get():
                nueva_tarea = TareaUrgente(titulo, descripcion)
            else:
                nueva_tarea = Tarea(titulo, descripcion)

            self.gestor.agregar_tarea(nueva_tarea)
            self.refrescar_lista()

            self.txt_titulo.delete(0, tk.END)
            self.txt_desc.delete(0, tk.END)
            self.es_urgente.set(False)

        except ValueError as e:
            messagebox.showwarning("Error de Validación", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un problema: {e}")

    def completar_tarea(self):
        try:
            seleccion = self.listbox.curselection()
            if not seleccion:
                raise IndexError(
                    "Debe seleccionar una tarea de la lista para completarla."
                )

            indice = seleccion[0]
            tarea = self.gestor.lista_tareas[indice]
            tarea.set_estado("Completada")

            self.gestor.guardar_todo()
            self.refrescar_lista()

        except IndexError as e:
            messagebox.showwarning("Advertencia", str(e))

    def eliminar_tarea(self):
        try:
            seleccion = self.listbox.curselection()
            if not seleccion:
                raise IndexError(
                    "Debe seleccionar una tarea de la lista para eliminarla."
                )

            indice = seleccion[0]
            self.gestor.eliminar_tarea(indice)
            self.refrescar_lista()

        except IndexError as e:
            messagebox.showwarning("Advertencia", str(e))


if __name__ == "__main__":
    root = tk.Tk()
    app = AppTareas(root)
    root.mainloop()