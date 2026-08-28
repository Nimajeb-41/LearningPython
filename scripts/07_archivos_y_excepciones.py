"""
07 - Archivos y excepciones
===========================
Conceptos que enseña: open() con with, modos de apertura ("w", "a", "r"),
codificación UTF-8, pathlib, try / except / else / finally, excepciones
concretas (ValueError, FileNotFoundError, ZeroDivisionError) y raise.
Qué deberías aprender: cómo guardar información que sobreviva al cierre del
programa y cómo evitar que un error inesperado tumbe la aplicación.
Reutiliza del archivo anterior: listas, diccionarios, funciones y bucles.
"""

from pathlib import Path

# Los datos se guardan junto al script, en una subcarpeta 'datos'.
CARPETA_DATOS = Path(__file__).parent / "datos"
ARCHIVO_NOTAS = CARPETA_DATOS / "notas.txt"


def preparar_carpeta():
    CARPETA_DATOS.mkdir(exist_ok=True)


def escribir_notas(lineas):
    """El modo 'w' crea el archivo o borra su contenido anterior."""
    with open(ARCHIVO_NOTAS, "w", encoding="utf-8") as archivo:
        for linea in lineas:
            archivo.write(linea + "\n")
    # Al salir del 'with' el archivo se cierra solo, incluso si hay un error.


def anadir_nota(texto):
    """El modo 'a' añade al final sin borrar lo anterior."""
    with open(ARCHIVO_NOTAS, "a", encoding="utf-8") as archivo:
        archivo.write(texto + "\n")


def leer_notas():
    """Devuelve la lista de notas; lista vacía si el archivo no existe."""
    try:
        with open(ARCHIVO_NOTAS, "r", encoding="utf-8") as archivo:
            contenido = archivo.read()
    except FileNotFoundError:
        print("  Aviso: todavía no hay archivo de notas.")
        return []
    else:
        # 'else' se ejecuta solo si NO hubo excepción.
        return [linea.strip() for linea in contenido.splitlines() if linea.strip()]
    finally:
        # 'finally' se ejecuta siempre, haya error o no.
        print("  (intento de lectura finalizado)")


def dividir_seguro(a, b):
    """Ejemplo de captura de varias excepciones distintas."""
    try:
        resultado = a / b
    except ZeroDivisionError:
        return "no se puede dividir entre cero"
    except TypeError:
        return "los valores deben ser números"
    else:
        return f"{resultado:g}"


def convertir_a_entero(texto):
    """int() lanza ValueError si el texto no es un número."""
    try:
        return int(texto)
    except ValueError:
        return None


def validar_edad(edad):
    """raise permite lanzar nuestros propios errores."""
    if not isinstance(edad, int):
        raise TypeError("La edad debe ser un número entero")
    if edad < 0 or edad > 130:
        raise ValueError(f"Edad fuera de rango: {edad}")
    return edad


def demostrar_archivos():
    print("=== Escritura y lectura de archivos ===")
    preparar_carpeta()
    escribir_notas(["Comprar pan", "Estudiar Python"])
    anadir_nota("Repasar el archivo 06")

    notas = leer_notas()
    print(f"Archivo: {ARCHIVO_NOTAS}")
    for numero, nota in enumerate(notas, start=1):
        print(f"  {numero}. {nota}")


def demostrar_excepciones():
    print("\n=== Manejo de excepciones ===")
    print(f"10 / 2  -> {dividir_seguro(10, 2)}")
    print(f"10 / 0  -> {dividir_seguro(10, 0)}")
    print(f"10 / 'a'-> {dividir_seguro(10, 'a')}")

    for entrada in ["42", "3.5", "hola"]:
        numero = convertir_a_entero(entrada)
        estado = numero if numero is not None else "no convertible"
        print(f"convertir_a_entero({entrada!r}) -> {estado}")

    print("\n=== Lanzar errores propios con raise ===")
    for candidata in [30, -5, "veinte"]:
        try:
            print(f"Edad válida: {validar_edad(candidata)}")
        except (ValueError, TypeError) as error:
            # 'as error' guarda el objeto de la excepción para poder leer su mensaje.
            print(f"Error controlado -> {type(error).__name__}: {error}")


def bloc_de_notas_interactivo():
    print("\n=== Bloc de notas (enter vacío para terminar) ===")
    while True:
        try:
            texto = input("Nueva nota: ").strip()
        except EOFError:
            # Ocurre si no hay teclado disponible (por ejemplo, en pruebas).
            print("\nEntrada cerrada.")
            break

        if texto == "":
            break
        anadir_nota(texto)
        print("  Nota guardada.")

    print(f"\nNotas guardadas ({len(leer_notas())}):")
    for numero, nota in enumerate(leer_notas(), start=1):
        print(f"  {numero}. {nota}")


if __name__ == "__main__":
    demostrar_archivos()
    demostrar_excepciones()
    bloc_de_notas_interactivo()
