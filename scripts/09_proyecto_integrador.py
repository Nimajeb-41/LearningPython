"""
09 - Proyecto integrador: gestor de tareas por consola
=====================================================
Conceptos que enseña: cómo combinar todo lo anterior en una aplicación real:
clases con serialización (to_dict / from_dict), persistencia en JSON, capa de
repositorio, menú interactivo, validación de entradas y manejo de errores.
Qué deberías aprender: cómo separar responsabilidades (modelo, almacenamiento
e interfaz) para que el programa sea fácil de mantener y ampliar.
Reutiliza del archivo anterior: clases, herencia conceptual, propiedades,
excepciones, archivos, colecciones, funciones y bucles.
"""

import json
from datetime import date
from pathlib import Path

CARPETA_DATOS = Path(__file__).parent / "datos"
ARCHIVO_TAREAS = CARPETA_DATOS / "tareas.json"

PRIORIDADES = ("alta", "media", "baja")
ESTADOS = ("pendiente", "en progreso", "completada")


# ---------------------------------------------------------------------------
# Modelo
# ---------------------------------------------------------------------------

class Tarea:
    def __init__(self, id_tarea, titulo, prioridad="media",
                 estado="pendiente", fecha_creacion=None):
        self.id = id_tarea
        self.titulo = titulo
        self.prioridad = prioridad
        self.estado = estado
        self.fecha_creacion = fecha_creacion or date.today().isoformat()

    def to_dict(self):
        """Convierte el objeto en un diccionario para poder guardarlo en JSON."""
        return {
            "id": self.id,
            "titulo": self.titulo,
            "prioridad": self.prioridad,
            "estado": self.estado,
            "fecha_creacion": self.fecha_creacion,
        }

    @classmethod
    def from_dict(cls, datos):
        """Constructor alternativo: crea una Tarea a partir de un diccionario."""
        return cls(
            id_tarea=datos["id"],
            titulo=datos["titulo"],
            prioridad=datos.get("prioridad", "media"),
            estado=datos.get("estado", "pendiente"),
            fecha_creacion=datos.get("fecha_creacion"),
        )

    def __str__(self):
        marca = "X" if self.estado == "completada" else " "
        return (f"[{marca}] #{self.id:<3} {self.titulo:<32} "
                f"{self.prioridad:<6} {self.estado:<12} {self.fecha_creacion}")


# ---------------------------------------------------------------------------
# Almacenamiento
# ---------------------------------------------------------------------------

class RepositorioTareas:
    """Guarda y recupera las tareas de un archivo JSON."""

    def __init__(self, ruta=ARCHIVO_TAREAS):
        self.ruta = Path(ruta)
        self.tareas = []
        self.cargar()

    def cargar(self):
        if not self.ruta.exists():
            self.tareas = []
            return
        try:
            with open(self.ruta, "r", encoding="utf-8") as archivo:
                datos = json.load(archivo)
            self.tareas = [Tarea.from_dict(d) for d in datos]
        except (json.JSONDecodeError, KeyError, TypeError) as error:
            print(f"Aviso: el archivo de datos está dañado ({error}). "
                  "Se empieza con una lista vacía.")
            self.tareas = []

    def guardar(self):
        self.ruta.parent.mkdir(exist_ok=True)
        with open(self.ruta, "w", encoding="utf-8") as archivo:
            json.dump([t.to_dict() for t in self.tareas], archivo,
                      indent=2, ensure_ascii=False)

    def siguiente_id(self):
        return max((t.id for t in self.tareas), default=0) + 1

    def agregar(self, titulo, prioridad):
        tarea = Tarea(self.siguiente_id(), titulo, prioridad)
        self.tareas.append(tarea)
        self.guardar()
        return tarea

    def buscar_por_id(self, id_tarea):
        for tarea in self.tareas:
            if tarea.id == id_tarea:
                return tarea
        return None

    def buscar_por_texto(self, texto):
        texto = texto.lower()
        return [t for t in self.tareas if texto in t.titulo.lower()]

    def actualizar(self, id_tarea, titulo=None, prioridad=None, estado=None):
        tarea = self.buscar_por_id(id_tarea)
        if tarea is None:
            return None
        if titulo:
            tarea.titulo = titulo
        if prioridad:
            tarea.prioridad = prioridad
        if estado:
            tarea.estado = estado
        self.guardar()
        return tarea

    def eliminar(self, id_tarea):
        tarea = self.buscar_por_id(id_tarea)
        if tarea is None:
            return None
        self.tareas.remove(tarea)
        self.guardar()
        return tarea

    def ordenadas(self):
        orden = {p: i for i, p in enumerate(PRIORIDADES)}
        return sorted(self.tareas, key=lambda t: (orden.get(t.prioridad, 9), t.id))

    def resumen(self):
        return {estado: sum(1 for t in self.tareas if t.estado == estado)
                for estado in ESTADOS}


# ---------------------------------------------------------------------------
# Interfaz de consola
# ---------------------------------------------------------------------------

def preguntar(mensaje, obligatorio=True):
    """Lee texto del usuario y controla el cierre de la entrada (Ctrl+Z / Ctrl+D)."""
    while True:
        try:
            respuesta = input(mensaje).strip()
        except (EOFError, KeyboardInterrupt):
            print("\nEntrada cancelada.")
            return ""
        if respuesta or not obligatorio:
            return respuesta
        print("  Este campo no puede quedar vacío.")


def preguntar_opcion(mensaje, opciones, por_defecto=None):
    while True:
        respuesta = preguntar(f"{mensaje} {list(opciones)}: ", obligatorio=False).lower()
        if respuesta == "" and por_defecto is not None:
            return por_defecto
        if respuesta in opciones:
            return respuesta
        print(f"  Opción no válida. Elige una de {list(opciones)}.")


def preguntar_id(mensaje):
    respuesta = preguntar(mensaje)
    if not respuesta.isdigit():
        print("  El identificador debe ser un número entero.")
        return None
    return int(respuesta)


def mostrar_tareas(tareas):
    if not tareas:
        print("\n(No hay tareas que mostrar)")
        return
    print(f"\n    {'ID':<4} {'TÍTULO':<32} {'PRIOR.':<6} {'ESTADO':<12} FECHA")
    print("-" * 76)
    for tarea in tareas:
        print(tarea)


def accion_listar(repo):
    mostrar_tareas(repo.ordenadas())
    resumen = repo.resumen()
    print(f"\nTotal: {len(repo.tareas)} | " +
          " | ".join(f"{estado}: {n}" for estado, n in resumen.items()))


def accion_agregar(repo):
    titulo = preguntar("Título de la tarea: ")
    if not titulo:
        return
    prioridad = preguntar_opcion("Prioridad", PRIORIDADES, por_defecto="media")
    tarea = repo.agregar(titulo, prioridad)
    print(f"Tarea #{tarea.id} creada correctamente.")


def accion_buscar(repo):
    texto = preguntar("Texto a buscar: ")
    if not texto:
        return
    mostrar_tareas(repo.buscar_por_texto(texto))


def accion_modificar(repo):
    id_tarea = preguntar_id("ID de la tarea a modificar: ")
    if id_tarea is None:
        return
    tarea = repo.buscar_por_id(id_tarea)
    if tarea is None:
        print(f"No existe la tarea #{id_tarea}.")
        return

    print(f"Editando: {tarea}")
    print("(deja un campo vacío para conservar el valor actual)")
    titulo = preguntar("Nuevo título: ", obligatorio=False)
    prioridad = preguntar_opcion("Nueva prioridad", PRIORIDADES, por_defecto="")
    estado = preguntar_opcion("Nuevo estado", ESTADOS, por_defecto="")
    repo.actualizar(id_tarea, titulo or None, prioridad or None, estado or None)
    print(f"Tarea #{id_tarea} actualizada.")


def accion_completar(repo):
    id_tarea = preguntar_id("ID de la tarea completada: ")
    if id_tarea is None:
        return
    tarea = repo.actualizar(id_tarea, estado="completada")
    if tarea is None:
        print(f"No existe la tarea #{id_tarea}.")
    else:
        print(f"¡Bien hecho! '{tarea.titulo}' marcada como completada.")


def accion_eliminar(repo):
    id_tarea = preguntar_id("ID de la tarea a eliminar: ")
    if id_tarea is None:
        return
    tarea = repo.buscar_por_id(id_tarea)
    if tarea is None:
        print(f"No existe la tarea #{id_tarea}.")
        return
    confirmacion = preguntar(f"¿Eliminar '{tarea.titulo}'? (s/n): ", obligatorio=False)
    if confirmacion.lower() == "s":
        repo.eliminar(id_tarea)
        print("Tarea eliminada.")
    else:
        print("Operación cancelada.")


MENU = {
    "1": ("Listar tareas", accion_listar),
    "2": ("Agregar tarea", accion_agregar),
    "3": ("Buscar tareas", accion_buscar),
    "4": ("Modificar tarea", accion_modificar),
    "5": ("Marcar como completada", accion_completar),
    "6": ("Eliminar tarea", accion_eliminar),
}


def mostrar_menu():
    print("\n" + "=" * 40)
    print("      GESTOR DE TAREAS")
    print("=" * 40)
    for clave, (titulo, _) in MENU.items():
        print(f"  {clave}. {titulo}")
    print("  0. Salir")


def main():
    repo = RepositorioTareas()
    print(f"Datos guardados en: {repo.ruta}")

    while True:
        mostrar_menu()
        opcion = preguntar("Elige una opción: ", obligatorio=False)

        if opcion in ("0", ""):
            print("Hasta luego. Tus tareas quedan guardadas.")
            break

        accion = MENU.get(opcion)
        if accion is None:
            print("Opción no válida.")
            continue

        try:
            accion[1](repo)
        except OSError as error:
            print(f"Error de acceso al archivo de datos: {error}")


if __name__ == "__main__":
    main()
