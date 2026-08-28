"""
05 - Funciones
==============
Conceptos que enseña: def, parámetros, valores de retorno, argumentos por
defecto, argumentos por nombre, docstrings, ámbito de las variables y el
guardián if __name__ == "__main__".
Qué deberías aprender: cómo dividir un programa en piezas pequeñas que hacen
una sola cosa y se pueden reutilizar y probar por separado.
Reutiliza del archivo anterior: bucles for/while, break, condicionales y
operaciones aritméticas.
"""


def saludar(nombre, saludo="Hola"):
    """Devuelve un saludo. 'saludo' tiene un valor por defecto."""
    return f"{saludo}, {nombre}!"


def sumar(a, b):
    return a + b


def restar(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    """Devuelve None cuando la división no es posible."""
    if b == 0:
        return None
    return a / b


def es_par(numero):
    """Una función que devuelve un booleano se suele llamar predicado."""
    return numero % 2 == 0


def estadisticas(numeros):
    """Devuelve varios valores a la vez usando una tupla."""
    return min(numeros), max(numeros), sum(numeros) / len(numeros)


def aplicar_operacion(simbolo, a, b):
    """Elige la función adecuada según el símbolo recibido."""
    operaciones = {
        "+": sumar,
        "-": restar,
        "*": multiplicar,
        "/": dividir,
    }
    if simbolo not in operaciones:
        return None
    return operaciones[simbolo](a, b)


def leer_numero(mensaje):
    """Pide un número al usuario hasta que escriba uno válido."""
    while True:
        texto = input(mensaje).strip().replace(",", ".")
        # lstrip("-") permite aceptar también números negativos.
        if texto.lstrip("-").replace(".", "", 1).isdigit():
            return float(texto)
        print("  Eso no es un número válido, inténtalo otra vez.")


def demostracion():
    print("=== Funciones básicas ===")
    print(saludar("Ana"))
    print(saludar("Luis", saludo="Buenas tardes"))   # argumento por nombre
    print(f"sumar(3, 4) = {sumar(3, 4)}")
    print(f"dividir(10, 0) = {dividir(10, 0)}  (None significa 'sin resultado')")

    print("\n=== Predicados y bucles ===")
    for numero in range(1, 6):
        etiqueta = "par" if es_par(numero) else "impar"
        print(f"{numero} es {etiqueta}")

    print("\n=== Devolver varios valores ===")
    notas = [7.5, 9.0, 4.25, 8.0]
    minimo, maximo, media = estadisticas(notas)
    print(f"Notas: {notas}")
    print(f"Mínima: {minimo} | Máxima: {maximo} | Media: {media:.2f}")


def calculadora_interactiva():
    print("\n=== Calculadora (escribe 'salir' para terminar) ===")
    while True:
        simbolo = input("Operación (+, -, *, / o salir): ").strip()
        if simbolo.lower() == "salir":
            print("Calculadora cerrada.")
            break
        if simbolo not in "+-*/" or simbolo == "":
            print("  Operación no reconocida.")
            continue

        a = leer_numero("Primer número: ")
        b = leer_numero("Segundo número: ")
        resultado = aplicar_operacion(simbolo, a, b)

        if resultado is None:
            print("  No se puede dividir entre cero.")
        else:
            print(f"  {a} {simbolo} {b} = {resultado:g}")


# Este bloque solo se ejecuta si el archivo se lanza directamente,
# no si otro archivo lo importa.
if __name__ == "__main__":
    demostracion()
    calculadora_interactiva()
