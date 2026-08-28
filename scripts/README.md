# Colección progresiva de Python — de "Hola Mundo" a una aplicación de escritorio

Diez programas independientes que recorren el lenguaje Python de principio a fin.
Cada archivo introduce conceptos nuevos y reutiliza los del anterior, de modo que
la colección se puede leer como un curso corto y, a la vez, mostrarse como
portafolio: el último proyecto es una aplicación de escritorio real con interfaz
gráfica, validaciones y datos persistentes.

## Objetivo educativo

- **Aprender leyendo código**: cada archivo empieza con un encabezado que indica
  qué enseña, qué deberías aprender y qué reutiliza del archivo previo.
- **Sin ruido**: los comentarios aparecen solo donde aportan algo; el código se
  mantiene limpio y con nombres descriptivos.
- **Sin dependencias externas**: todo funciona con la biblioteca estándar de
  Python 3. La interfaz gráfica usa `tkinter`.
- **Ejecutables por separado**: ningún archivo depende de otro.

## Qué aprende el estudiante en cada programa

| # | Archivo | Qué se aprende |
|---|---------|----------------|
| 01 | `01_hola_mundo.py` | Ejecutar un programa y mostrar texto en pantalla. |
| 02 | `02_variables_y_datos.py` | Guardar datos en variables, distinguir tipos y operar con ellos. |
| 03 | `03_condicionales.py` | Pedir datos al usuario y tomar decisiones según su respuesta. |
| 04 | `04_bucles.py` | Repetir tareas y controlar cuándo se detienen. |
| 05 | `05_funciones.py` | Dividir el programa en piezas reutilizables. |
| 06 | `06_listas_diccionarios.py` | Elegir la colección adecuada y estructurar datos en memoria. |
| 07 | `07_archivos_y_excepciones.py` | Guardar datos en disco y evitar que los errores cierren el programa. |
| 08 | `08_programacion_orientada_objetos.py` | Modelar el problema con clases y objetos. |
| 09 | `09_proyecto_integrador.py` | Construir una aplicación de consola completa y organizada por capas. |
| 10 | `10_aplicacion_grafica.py` | Llevar la aplicación a una interfaz gráfica de escritorio. |

## Progresión de dificultad

```
01 ─ 02 ─ 03 ─ 04 ─ 05 ─ 06 ─ 07 ─ 08 ─── 09 ────── 10
│              │              │           │          │
Sintaxis       Control de     Datos y     Proyecto   Aplicación
básica         flujo          objetos     integrado  gráfica
```

1. **Archivos 01–02 — fundamentos.** Sintaxis mínima, variables y tipos.
2. **Archivos 03–05 — control de flujo.** Condicionales, bucles y funciones:
   aquí el código deja de ser lineal.
3. **Archivos 06–08 — estructuras y diseño.** Colecciones, archivos,
   excepciones y programación orientada a objetos.
4. **Archivo 09 — integración.** Todo lo anterior en un CRUD de consola con
   persistencia en JSON.
5. **Archivo 10 — proyecto final.** La misma arquitectura, ahora con interfaz
   gráfica, tabla de datos, filtros, exportación a CSV y validación de
   formularios.

## Tabla de proyectos y conceptos demostrados

| # | Proyecto | Conceptos de Python demostrados |
|---|----------|--------------------------------|
| 01 | Hola Mundo | `print()`, comentarios, estructura mínima de un script |
| 02 | Ficha de datos | Variables, `str`/`int`/`float`/`bool`, `type()`, f-strings, aritmética, conversión de tipos |
| 03 | Taquilla de cine | `input()`, `if`/`elif`/`else`, comparadores, `and`/`or`/`not`, validación con `isdigit()`, expresión ternaria |
| 04 | Tabla de multiplicar y contadores | `for`, `range()`, `while`, acumuladores, `break`, `continue`, `else` de bucle, `enumerate()` |
| 05 | Calculadora modular | `def`, parámetros, retorno, valores por defecto, argumentos por nombre, docstrings, funciones como valores, `if __name__ == "__main__"` |
| 06 | Agenda de contactos en memoria | `list`, `tuple`, `set`, `dict`, métodos de colección, `sorted(key=...)`, `lambda`, comprensión de listas y diccionarios, desempaquetado |
| 07 | Bloc de notas en disco | `open()` con `with`, modos `w`/`a`/`r`, `encoding="utf-8"`, `pathlib`, `try`/`except`/`else`/`finally`, excepciones concretas, `raise` |
| 08 | Inventario de tienda | `class`, `__init__`, atributos de clase e instancia, `@property` (getter/setter), encapsulación, herencia, `super()`, sobrescritura, `__str__`, `__len__`, polimorfismo |
| 09 | Gestor de tareas (consola) | Arquitectura por capas, `to_dict`/`from_dict`, `@classmethod`, `json`, `datetime`, menú por diccionario de acciones, CRUD completo, persistencia, entrada robusta |
| 10 | Gestor de gastos (escritorio) | `tkinter` + `ttk`, `Treeview`, `Combobox`, `Entry`, menús, `grid`/`pack`, eventos y *bindings*, `messagebox`, `filedialog`, `StringVar`, excepción propia, validación de formularios, JSON y exportación a `csv`, herencia de `tk.Tk` |

## Requisitos

- **Python 3.10 o superior** (probado con Python 3.14).
- **tkinter**, incluido en las instalaciones estándar de Python en Windows y
  macOS. En Linux puede requerir el paquete del sistema `python3-tk`.
- No hace falta instalar ninguna librería externa ni crear un entorno virtual.

Comprueba tu instalación con:

```bash
python --version
```

## Cómo ejecutar los programas

Desde la carpeta que contiene los archivos:

```bash
python 01_hola_mundo.py
```

Sustituye el nombre por el del programa que quieras probar. Los archivos 03, 05,
07 y 09 son interactivos y piden datos por teclado; el 10 abre una ventana:

```bash
python 10_aplicacion_grafica.py
```

## Datos generados

Los programas 07, 09 y 10 crean una subcarpeta `datos/` junto a los scripts:

| Archivo | Creado por | Contenido |
|---------|-----------|-----------|
| `datos/notas.txt` | `07_archivos_y_excepciones.py` | Notas de texto de ejemplo |
| `datos/tareas.json` | `09_proyecto_integrador.py` | Tareas guardadas del gestor de consola |
| `datos/gastos.json` | `10_aplicacion_grafica.py` | Gastos registrados en la aplicación gráfica |

Se pueden borrar sin problema: los programas los vuelven a crear vacíos.

## Ruta de estudio recomendada

Lee el encabezado del archivo, ejecútalo, y después **modifícalo**: cambia un
valor, añade una opción al menú, rompe algo a propósito y observa el error. La
progresión está pensada para que cada archivo se entienda con lo aprendido en
los anteriores, así que conviene seguir el orden numérico.
