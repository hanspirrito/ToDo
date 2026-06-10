import datetime as dt
import json
import os


class Tarea:

    def __init__(self, titulo, descripcion, fecha_guardada=None):
        if not titulo.strip():
            raise ValueError("El título de la tarea no puede estar vacío.")

        self.__titulo = titulo
        self.__descripcion = descripcion
        self.__estado = "Pendiente"

        if fecha_guardada:
            self.__fecha_creacion = fecha_guardada
        else:
            self.__fecha_creacion = dt.datetime.now().strftime("%d/%m/%Y")

    def get_titulo(self):
        return self.__titulo

    def get_descripcion(self):
        return self.__descripcion

    def get_estado(self):
        return self.__estado

    def set_estado(self, nuevo_estado):
        self.__estado = nuevo_estado

    def get_fecha(self):
        return self.__fecha_creacion

    def mostrar_info(self):
        return f"[Normal] {self.__titulo} - {self.__estado} ({self.__fecha_creacion})"

    def __str__(self):
        estructura = {
            "tipo": "Normal",
            "titulo": self.__titulo,
            "descripcion": self.__descripcion,
            "estado": self.__estado,
            "fecha": self.__fecha_creacion,
        }
        return json.dumps(estructura)


class TareaUrgente(Tarea):

    def __init__(self, titulo, descripcion, fecha_guardada=None):
        super().__init__(titulo, descripcion, fecha_guardada)

    def mostrar_info(self):
        return f"⚠️ [URGENTE] {self.get_titulo()} - {self.get_estado()} ({self.get_fecha()})"

    def __str__(self):
        estructura = {
            "tipo": "Urgente",
            "titulo": self.get_titulo(),
            "descripcion": self.get_descripcion(),
            "estado": self.get_estado(),
            "fecha": self.get_fecha(),
        }
        return json.dumps(estructura)


class DataAdmin:

    def __init__(self, archivo="tareas.txt"):
        self.archivo = archivo
        self.lista_tareas = []

    def agregar_tarea(self, nueva_tarea):
        self.lista_tareas.append(nueva_tarea)
        with open(self.archivo, "a", encoding="utf-8") as f:
            f.write(str(nueva_tarea) + "\n")

    def eliminar_tarea(self, indice):
        self.lista_tareas.pop(indice)
        self.guardar_todo()

    def guardar_todo(self):
        with open(self.archivo, "w", encoding="utf-8") as f:
            for tarea in self.lista_tareas:
                f.write(str(tarea) + "\n")

    def cargar_tareas(self):
        self.lista_tareas = []
        if not os.path.exists(self.archivo):
            return self.lista_tareas

        with open(self.archivo, "r", encoding="utf-8") as f:
            contenido = f.read()

        for linea in contenido.splitlines():
            if not linea.strip():
                continue

            try:
                datos = json.loads(linea)
            except json.JSONDecodeError:
                continue

            if datos["tipo"] == "Urgente":
                tarea = TareaUrgente(
                    datos["titulo"], datos["descripcion"], datos["fecha"]
                )
            else:
                tarea = Tarea(
                    datos["titulo"], datos["descripcion"], datos["fecha"]
                )

            tarea.set_estado(datos["estado"])
            self.lista_tareas.append(tarea)

        return self.lista_tareas