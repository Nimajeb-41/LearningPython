"""
03 - Condicionales
==================
Conceptos que enseña: input(), if / elif / else, operadores de comparación,
operadores lógicos (and, or, not) y validación básica de datos.
Qué deberías aprender: cómo pedir datos al usuario y hacer que el programa
tome caminos distintos según lo que recibe.
Reutiliza del archivo anterior: variables, tipos de datos, conversión con
int() y f-strings.
"""

print("=== Clasificador de entradas al cine ===\n")

# input() SIEMPRE devuelve texto, aunque el usuario escriba un número.
nombre = input("¿Cómo te llamas?: ").strip()

if nombre == "":
    nombre = "Invitado"
    print("No escribiste un nombre, te llamaré Invitado.")

edad_texto = input(f"Hola {nombre}, ¿cuántos años tienes?: ").strip()

# Validación mínima: comprobamos que el texto solo contenga dígitos
# antes de intentar convertirlo a número.
if not edad_texto.isdigit():
    print("Eso no parece una edad válida. Usaré 0 por defecto.")
    edad = 0
else:
    edad = int(edad_texto)

if edad >= 65:
    categoria = "adulto mayor"
    precio = 4.0
elif edad >= 18:
    categoria = "adulto"
    precio = 8.5
elif edad >= 13:
    categoria = "adolescente"
    precio = 6.0
elif edad >= 3:
    categoria = "niño"
    precio = 5.0
else:
    categoria = "bebé"
    precio = 0.0

print(f"\nCategoría: {categoria}")
print(f"Precio de la entrada: {precio:.2f} €")

# Los operadores lógicos combinan varias condiciones en una sola.
dia = input("\n¿Qué día vas al cine? (lunes, martes, ...): ").strip().lower()
dia_de_oferta = dia == "miercoles" or dia == "miércoles"

if dia_de_oferta and precio > 0:
    precio_final = precio / 2
    print(f"¡Miércoles de descuento! Pagas {precio_final:.2f} € en vez de {precio:.2f} €")
elif not dia_de_oferta:
    print(f"Sin descuento hoy. Pagas {precio:.2f} €")
else:
    print("Los bebés siempre entran gratis.")

# Un condicional también puede escribirse en una sola línea (expresión ternaria).
mensaje = "Disfruta la película" if precio == 0 or edad > 0 else "Nos vemos pronto"
print(f"\n{mensaje}, {nombre}.")
