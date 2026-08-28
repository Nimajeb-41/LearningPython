"""
06 - Colecciones: listas, tuplas, conjuntos y diccionarios
=========================================================
Conceptos que enseña: list, tuple, set, dict, recorrido de colecciones,
métodos para añadir/eliminar/modificar, ordenación con sorted(key=...) y
comprensión de listas y diccionarios.
Qué deberías aprender: qué colección conviene en cada situación y cómo
organizar datos estructurados en memoria.
Reutiliza del archivo anterior: funciones con parámetros y retorno, bucles y
condicionales.
"""


def demostrar_listas():
    print("=== Listas: ordenadas y modificables ===")
    lenguajes = ["Python", "C", "Java"]
    lenguajes.append("Rust")            # añadir al final
    lenguajes.insert(1, "Go")           # añadir en una posición
    lenguajes[0] = "Python 3"           # modificar por índice
    lenguajes.remove("Java")            # eliminar por valor
    print(lenguajes)
    print(f"Primero: {lenguajes[0]} | Último: {lenguajes[-1]} | Total: {len(lenguajes)}")
    print(f"Porción [1:3]: {lenguajes[1:3]}")
    print(f"Ordenada alfabéticamente: {sorted(lenguajes)}")


def demostrar_tuplas():
    print("\n=== Tuplas: ordenadas e INMUTABLES ===")
    coordenada = (40.4168, -3.7038)
    latitud, longitud = coordenada       # desempaquetado
    print(f"Madrid está en latitud {latitud} y longitud {longitud}")
    print("Se usan para datos que no deben cambiar, como un punto o un color RGB.")


def demostrar_conjuntos():
    print("\n=== Conjuntos: sin duplicados y sin orden ===")
    curso_a = {"Ana", "Luis", "Marta", "Ana"}
    curso_b = {"Marta", "Pedro"}
    print(f"curso_a (los duplicados desaparecen): {curso_a}")
    print(f"En ambos cursos: {curso_a & curso_b}")
    print(f"En cualquiera de los dos: {curso_a | curso_b}")
    print(f"Solo en el curso A: {curso_a - curso_b}")


def demostrar_comprensiones():
    print("\n=== Comprensión de listas y diccionarios ===")
    cuadrados = [n ** 2 for n in range(1, 11)]
    pares = [n for n in range(1, 21) if n % 2 == 0]
    longitudes = {palabra: len(palabra) for palabra in ["sol", "luna", "estrella"]}
    print(f"Cuadrados: {cuadrados}")
    print(f"Pares: {pares}")
    print(f"Longitudes: {longitudes}")


# ---------------------------------------------------------------------------
# Mini proyecto: agenda de contactos en memoria
# Cada contacto es un diccionario y la agenda es una lista de diccionarios.
# ---------------------------------------------------------------------------

def crear_contacto(nombre, telefono, email, etiquetas=()):
    return {
        "nombre": nombre,
        "telefono": telefono,
        "email": email,
        "etiquetas": set(etiquetas),
    }


def agregar_contacto(agenda, contacto):
    agenda.append(contacto)
    return contacto


def buscar_contacto(agenda, nombre):
    """Devuelve el primer contacto cuyo nombre coincida, o None."""
    for contacto in agenda:
        if contacto["nombre"].lower() == nombre.lower():
            return contacto
    return None


def actualizar_telefono(agenda, nombre, nuevo_telefono):
    contacto = buscar_contacto(agenda, nombre)
    if contacto is None:
        return False
    contacto["telefono"] = nuevo_telefono
    return True


def eliminar_contacto(agenda, nombre):
    contacto = buscar_contacto(agenda, nombre)
    if contacto is None:
        return False
    agenda.remove(contacto)
    return True


def contactos_por_etiqueta(agenda, etiqueta):
    return [c["nombre"] for c in agenda if etiqueta in c["etiquetas"]]


def mostrar_agenda(agenda):
    print(f"{'NOMBRE':<12}{'TELÉFONO':<14}{'EMAIL':<24}ETIQUETAS")
    print("-" * 66)
    for contacto in sorted(agenda, key=lambda c: c["nombre"]):
        etiquetas = ", ".join(sorted(contacto["etiquetas"])) or "-"
        print(f"{contacto['nombre']:<12}{contacto['telefono']:<14}"
              f"{contacto['email']:<24}{etiquetas}")


def demostrar_agenda():
    print("\n=== Mini proyecto: agenda de contactos ===")
    agenda = []
    agregar_contacto(agenda, crear_contacto("Ana", "600111222", "ana@mail.com", ["trabajo"]))
    agregar_contacto(agenda, crear_contacto("Luis", "600333444", "luis@mail.com", ["familia"]))
    agregar_contacto(agenda, crear_contacto("Marta", "600555666", "marta@mail.com",
                                            ["trabajo", "gimnasio"]))
    mostrar_agenda(agenda)

    print("\nActualizamos el teléfono de Luis y eliminamos a Ana:")
    actualizar_telefono(agenda, "Luis", "699000111")
    eliminar_contacto(agenda, "Ana")
    mostrar_agenda(agenda)

    print(f"\nContactos con la etiqueta 'trabajo': {contactos_por_etiqueta(agenda, 'trabajo')}")
    print(f"¿Existe 'Pedro' en la agenda? {buscar_contacto(agenda, 'Pedro') is not None}")


if __name__ == "__main__":
    demostrar_listas()
    demostrar_tuplas()
    demostrar_conjuntos()
    demostrar_comprensiones()
    demostrar_agenda()
