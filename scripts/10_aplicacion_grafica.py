"""
10 - Aplicación gráfica: gestor de gastos personales (tkinter)
=============================================================
Conceptos que enseña: interfaces gráficas con tkinter y ttk, diseño por
capas (modelo / almacén / interfaz), widgets (Entry, Combobox, Treeview,
Button, Label), menús, layout con grid y pack, eventos, cuadros de diálogo,
validación de formularios, persistencia en JSON y exportación a CSV.
Qué deberías aprender: cómo convertir una aplicación de consola en una
aplicación de escritorio real, con estado, validaciones y datos que
sobreviven al cierre de la ventana.
Reutiliza del archivo anterior: clases, serialización to_dict/from_dict,
repositorio sobre JSON, excepciones, colecciones y validación de entradas.

Ejecución:  python 10_aplicacion_grafica.py
"""

import csv
import json
import tkinter as tk
from datetime import date, datetime
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

CARPETA_DATOS = Path(__file__).parent / "datos"
ARCHIVO_GASTOS = CARPETA_DATOS / "gastos.json"

CATEGORIAS = ["Alimentación", "Transporte", "Vivienda", "Ocio", "Salud", "Otros"]
FORMATO_FECHA = "%Y-%m-%d"


# ---------------------------------------------------------------------------
# Modelo y almacenamiento
# ---------------------------------------------------------------------------

class Gasto:
    def __init__(self, id_gasto, fecha, concepto, categoria, importe):
        self.id = id_gasto
        self.fecha = fecha
        self.concepto = concepto
        self.categoria = categoria
        self.importe = float(importe)

    def to_dict(self):
        return {
            "id": self.id,
            "fecha": self.fecha,
            "concepto": self.concepto,
            "categoria": self.categoria,
            "importe": self.importe,
        }

    @classmethod
    def from_dict(cls, datos):
        return cls(datos["id"], datos["fecha"], datos["concepto"],
                   datos["categoria"], datos["importe"])


class AlmacenGastos:
    """Persistencia de los gastos en un archivo JSON."""

    def __init__(self, ruta=ARCHIVO_GASTOS):
        self.ruta = Path(ruta)
        self.gastos = []
        self.cargar()

    def cargar(self):
        if not self.ruta.exists():
            self.gastos = []
            return
        try:
            with open(self.ruta, "r", encoding="utf-8") as archivo:
                self.gastos = [Gasto.from_dict(d) for d in json.load(archivo)]
        except (json.JSONDecodeError, KeyError, TypeError, OSError):
            self.gastos = []

    def guardar(self):
        self.ruta.parent.mkdir(exist_ok=True)
        with open(self.ruta, "w", encoding="utf-8") as archivo:
            json.dump([g.to_dict() for g in self.gastos], archivo,
                      indent=2, ensure_ascii=False)

    def siguiente_id(self):
        return max((g.id for g in self.gastos), default=0) + 1

    def agregar(self, fecha, concepto, categoria, importe):
        gasto = Gasto(self.siguiente_id(), fecha, concepto, categoria, importe)
        self.gastos.append(gasto)
        self.guardar()
        return gasto

    def buscar(self, id_gasto):
        for gasto in self.gastos:
            if gasto.id == id_gasto:
                return gasto
        return None

    def actualizar(self, id_gasto, fecha, concepto, categoria, importe):
        gasto = self.buscar(id_gasto)
        if gasto is None:
            return None
        gasto.fecha, gasto.concepto = fecha, concepto
        gasto.categoria, gasto.importe = categoria, float(importe)
        self.guardar()
        return gasto

    def eliminar(self, id_gasto):
        gasto = self.buscar(id_gasto)
        if gasto is None:
            return None
        self.gastos.remove(gasto)
        self.guardar()
        return gasto

    def filtrar(self, categoria=None, texto=""):
        texto = texto.strip().lower()
        resultado = []
        for gasto in self.gastos:
            if categoria and categoria != "Todas" and gasto.categoria != categoria:
                continue
            if texto and texto not in gasto.concepto.lower():
                continue
            resultado.append(gasto)
        return sorted(resultado, key=lambda g: (g.fecha, g.id), reverse=True)

    def total_por_categoria(self):
        totales = {}
        for gasto in self.gastos:
            totales[gasto.categoria] = totales.get(gasto.categoria, 0) + gasto.importe
        return dict(sorted(totales.items(), key=lambda par: par[1], reverse=True))


# ---------------------------------------------------------------------------
# Validación del formulario
# ---------------------------------------------------------------------------

class ErrorDeValidacion(Exception):
    """Excepción propia para separar los errores de datos de los del sistema."""


def validar_formulario(fecha, concepto, categoria, importe):
    """Devuelve los datos ya limpios o lanza ErrorDeValidacion."""
    fecha = fecha.strip()
    concepto = concepto.strip()

    try:
        datetime.strptime(fecha, FORMATO_FECHA)
    except ValueError:
        raise ErrorDeValidacion("La fecha debe tener el formato AAAA-MM-DD.")

    if len(concepto) < 3:
        raise ErrorDeValidacion("El concepto debe tener al menos 3 caracteres.")
    if categoria not in CATEGORIAS:
        raise ErrorDeValidacion("Selecciona una categoría de la lista.")

    try:
        importe_numerico = float(importe.replace(",", ".").strip())
    except ValueError:
        raise ErrorDeValidacion("El importe debe ser un número (por ejemplo 12.50).")
    if importe_numerico <= 0:
        raise ErrorDeValidacion("El importe debe ser mayor que cero.")

    return fecha, concepto, categoria, round(importe_numerico, 2)


# ---------------------------------------------------------------------------
# Interfaz gráfica
# ---------------------------------------------------------------------------

class AplicacionGastos(tk.Tk):
    def __init__(self, almacen=None):
        super().__init__()
        self.almacen = almacen or AlmacenGastos()
        self.id_seleccionado = None

        self.title("Gestor de Gastos Personales")
        self.geometry("880x560")
        self.minsize(760, 480)

        self._crear_menu()
        self._crear_formulario()
        self._crear_barra_filtros()
        self._crear_tabla()
        self._crear_pie()
        self.refrescar_tabla()

    # --- construcción de la interfaz ---------------------------------------

    def _crear_menu(self):
        barra = tk.Menu(self)

        menu_archivo = tk.Menu(barra, tearoff=0)
        menu_archivo.add_command(label="Exportar a CSV...", command=self.exportar_csv)
        menu_archivo.add_separator()
        menu_archivo.add_command(label="Salir", command=self.destroy)
        barra.add_cascade(label="Archivo", menu=menu_archivo)

        menu_ver = tk.Menu(barra, tearoff=0)
        menu_ver.add_command(label="Resumen por categoría", command=self.mostrar_resumen)
        barra.add_cascade(label="Ver", menu=menu_ver)

        menu_ayuda = tk.Menu(barra, tearoff=0)
        menu_ayuda.add_command(label="Acerca de", command=self.mostrar_acerca_de)
        barra.add_cascade(label="Ayuda", menu=menu_ayuda)

        self.config(menu=barra)

    def _crear_formulario(self):
        marco = ttk.LabelFrame(self, text="Datos del gasto", padding=10)
        marco.pack(fill="x", padx=12, pady=(12, 6))

        self.var_fecha = tk.StringVar(value=date.today().isoformat())
        self.var_concepto = tk.StringVar()
        self.var_categoria = tk.StringVar(value=CATEGORIAS[0])
        self.var_importe = tk.StringVar()

        ttk.Label(marco, text="Fecha (AAAA-MM-DD)").grid(row=0, column=0, sticky="w")
        ttk.Entry(marco, textvariable=self.var_fecha, width=14).grid(row=1, column=0, padx=(0, 10))

        ttk.Label(marco, text="Concepto").grid(row=0, column=1, sticky="w")
        ttk.Entry(marco, textvariable=self.var_concepto, width=34).grid(row=1, column=1, padx=(0, 10))

        ttk.Label(marco, text="Categoría").grid(row=0, column=2, sticky="w")
        ttk.Combobox(marco, textvariable=self.var_categoria, values=CATEGORIAS,
                     state="readonly", width=16).grid(row=1, column=2, padx=(0, 10))

        ttk.Label(marco, text="Importe (€)").grid(row=0, column=3, sticky="w")
        entrada_importe = ttk.Entry(marco, textvariable=self.var_importe, width=12)
        entrada_importe.grid(row=1, column=3, padx=(0, 10))
        entrada_importe.bind("<Return>", lambda evento: self.guardar_gasto())

        botones = ttk.Frame(marco)
        botones.grid(row=1, column=4, sticky="e")
        self.boton_guardar = ttk.Button(botones, text="Agregar", command=self.guardar_gasto)
        self.boton_guardar.pack(side="left", padx=3)
        ttk.Button(botones, text="Limpiar", command=self.limpiar_formulario).pack(side="left", padx=3)

        marco.columnconfigure(4, weight=1)

    def _crear_barra_filtros(self):
        marco = ttk.Frame(self, padding=(12, 0))
        marco.pack(fill="x")

        self.var_filtro_categoria = tk.StringVar(value="Todas")
        self.var_busqueda = tk.StringVar()

        ttk.Label(marco, text="Categoría:").pack(side="left")
        combo = ttk.Combobox(marco, textvariable=self.var_filtro_categoria,
                             values=["Todas"] + CATEGORIAS, state="readonly", width=16)
        combo.pack(side="left", padx=(4, 12))
        combo.bind("<<ComboboxSelected>>", lambda evento: self.refrescar_tabla())

        ttk.Label(marco, text="Buscar:").pack(side="left")
        entrada = ttk.Entry(marco, textvariable=self.var_busqueda, width=26)
        entrada.pack(side="left", padx=4)
        entrada.bind("<KeyRelease>", lambda evento: self.refrescar_tabla())

        ttk.Button(marco, text="Editar selección",
                   command=self.cargar_seleccion).pack(side="right", padx=3)
        ttk.Button(marco, text="Eliminar selección",
                   command=self.eliminar_gasto).pack(side="right", padx=3)

    def _crear_tabla(self):
        marco = ttk.Frame(self, padding=12)
        marco.pack(fill="both", expand=True)

        columnas = ("id", "fecha", "concepto", "categoria", "importe")
        self.tabla = ttk.Treeview(marco, columns=columnas, show="headings", selectmode="browse")
        encabezados = {
            "id": ("ID", 50, "center"),
            "fecha": ("Fecha", 100, "center"),
            "concepto": ("Concepto", 320, "w"),
            "categoria": ("Categoría", 140, "w"),
            "importe": ("Importe (€)", 110, "e"),
        }
        for columna, (texto, ancho, alineacion) in encabezados.items():
            self.tabla.heading(columna, text=texto)
            self.tabla.column(columna, width=ancho, anchor=alineacion)

        scroll = ttk.Scrollbar(marco, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scroll.set)
        self.tabla.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

        self.tabla.bind("<Double-1>", lambda evento: self.cargar_seleccion())
        self.tabla.tag_configure("par", background="#f2f4f7")

    def _crear_pie(self):
        marco = ttk.Frame(self, padding=(12, 0, 12, 12))
        marco.pack(fill="x")
        self.var_estado = tk.StringVar(value="Listo")
        self.var_total = tk.StringVar(value="Total: 0.00 €")
        ttk.Label(marco, textvariable=self.var_estado).pack(side="left")
        ttk.Label(marco, textvariable=self.var_total,
                  font=("Segoe UI", 10, "bold")).pack(side="right")

    # --- lógica de la interfaz ---------------------------------------------

    def gastos_visibles(self):
        return self.almacen.filtrar(self.var_filtro_categoria.get(),
                                    self.var_busqueda.get())

    def refrescar_tabla(self):
        self.tabla.delete(*self.tabla.get_children())
        visibles = self.gastos_visibles()
        for posicion, gasto in enumerate(visibles):
            etiqueta = ("par",) if posicion % 2 == 0 else ()
            self.tabla.insert("", "end", iid=str(gasto.id), tags=etiqueta,
                              values=(gasto.id, gasto.fecha, gasto.concepto,
                                      gasto.categoria, f"{gasto.importe:.2f}"))
        total = sum(g.importe for g in visibles)
        plural = "gasto" if len(visibles) == 1 else "gastos"
        self.var_total.set(f"Total: {total:.2f} €  ({len(visibles)} {plural})")

    def limpiar_formulario(self):
        self.id_seleccionado = None
        self.var_fecha.set(date.today().isoformat())
        self.var_concepto.set("")
        self.var_categoria.set(CATEGORIAS[0])
        self.var_importe.set("")
        self.boton_guardar.config(text="Agregar")
        self.var_estado.set("Formulario limpio")

    def guardar_gasto(self):
        try:
            datos = validar_formulario(self.var_fecha.get(), self.var_concepto.get(),
                                       self.var_categoria.get(), self.var_importe.get())
        except ErrorDeValidacion as error:
            messagebox.showwarning("Datos incorrectos", str(error), parent=self)
            return

        try:
            if self.id_seleccionado is None:
                self.almacen.agregar(*datos)
                self.var_estado.set(f"Gasto '{datos[1]}' agregado")
            else:
                self.almacen.actualizar(self.id_seleccionado, *datos)
                self.var_estado.set(f"Gasto #{self.id_seleccionado} actualizado")
        except OSError as error:
            messagebox.showerror("Error al guardar", str(error), parent=self)
            return

        self.limpiar_formulario()
        self.refrescar_tabla()

    def cargar_seleccion(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showinfo("Sin selección", "Selecciona un gasto de la tabla.",
                                parent=self)
            return
        gasto = self.almacen.buscar(int(seleccion[0]))
        if gasto is None:
            return
        self.id_seleccionado = gasto.id
        self.var_fecha.set(gasto.fecha)
        self.var_concepto.set(gasto.concepto)
        self.var_categoria.set(gasto.categoria)
        self.var_importe.set(f"{gasto.importe:.2f}")
        self.boton_guardar.config(text="Actualizar")
        self.var_estado.set(f"Editando el gasto #{gasto.id}")

    def eliminar_gasto(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showinfo("Sin selección", "Selecciona un gasto de la tabla.",
                                parent=self)
            return
        gasto = self.almacen.buscar(int(seleccion[0]))
        if gasto is None:
            return
        if not messagebox.askyesno("Confirmar",
                                   f"¿Eliminar '{gasto.concepto}' ({gasto.importe:.2f} €)?",
                                   parent=self):
            return
        self.almacen.eliminar(gasto.id)
        if self.id_seleccionado == gasto.id:
            self.limpiar_formulario()
        self.refrescar_tabla()
        self.var_estado.set("Gasto eliminado")

    def mostrar_resumen(self):
        totales = self.almacen.total_por_categoria()
        if not totales:
            messagebox.showinfo("Resumen", "Todavía no hay gastos registrados.",
                                parent=self)
            return
        total_general = sum(totales.values())
        lineas = [f"{categoria:<16}{importe:8.2f} €  ({importe / total_general:.0%})"
                  for categoria, importe in totales.items()]
        lineas.append("-" * 34)
        lineas.append(f"{'TOTAL':<16}{total_general:8.2f} €")
        messagebox.showinfo("Resumen por categoría", "\n".join(lineas), parent=self)

    def exportar_csv(self):
        if not self.almacen.gastos:
            messagebox.showinfo("Exportar", "No hay datos que exportar.", parent=self)
            return
        ruta = filedialog.asksaveasfilename(
            parent=self, defaultextension=".csv",
            filetypes=[("Archivo CSV", "*.csv")], initialfile="gastos.csv")
        if not ruta:
            return
        try:
            with open(ruta, "w", encoding="utf-8", newline="") as archivo:
                escritor = csv.writer(archivo, delimiter=";")
                escritor.writerow(["ID", "Fecha", "Concepto", "Categoría", "Importe"])
                for gasto in self.almacen.filtrar():
                    escritor.writerow([gasto.id, gasto.fecha, gasto.concepto,
                                       gasto.categoria, f"{gasto.importe:.2f}"])
        except OSError as error:
            messagebox.showerror("Error al exportar", str(error), parent=self)
            return
        self.var_estado.set(f"Exportado a {ruta}")
        messagebox.showinfo("Exportar", "Exportación completada.", parent=self)

    def mostrar_acerca_de(self):
        messagebox.showinfo(
            "Acerca de",
            "Gestor de Gastos Personales\n"
            "Proyecto final de la colección de aprendizaje de Python.\n"
            "Interfaz: tkinter/ttk · Datos: JSON · Sin dependencias externas.",
            parent=self)


def main():
    aplicacion = AplicacionGastos()
    aplicacion.mainloop()


if __name__ == "__main__":
    main()
