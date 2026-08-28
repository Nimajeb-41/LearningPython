"""
02 - Variables y tipos de datos
===============================
Conceptos que enseña: variables, str, int, float, bool, la función type(),
f-strings y operaciones aritméticas básicas.
Qué deberías aprender: cómo guardar información en variables, cómo saber de
qué tipo es cada valor y cómo operar con números.
Reutiliza del archivo anterior: print() para mostrar resultados.
"""

nombre = "Ana"           # str  -> texto
edad = 25                # int  -> número entero
altura = 1.68            # float -> número con decimales
es_estudiante = True     # bool -> verdadero o falso

# Las f-strings permiten insertar variables dentro de un texto.
print(f"Nombre: {nombre}  -> tipo {type(nombre)}")
print(f"Edad: {edad}  -> tipo {type(edad)}")
print(f"Altura: {altura}  -> tipo {type(altura)}")
print(f"¿Es estudiante?: {es_estudiante}  -> tipo {type(es_estudiante)}")

print("\n--- Operaciones matemáticas ---")
a = 17
b = 5

print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b}")        # división real, siempre devuelve float
print(f"{a} // {b} = {a // b}")      # división entera, descarta los decimales
print(f"{a} % {b} = {a % b}")        # resto de la división
print(f"{a} ** 2 = {a ** 2}")        # potencia

print("\n--- Conversión entre tipos ---")
texto_numero = "42"
numero = int(texto_numero)           # convierte el texto a entero
print(f"'{texto_numero}' es {type(texto_numero)} y {numero} es {type(numero)}")
print(f"El doble de {numero} es {numero * 2}")

print("\n--- Operaciones con texto ---")
saludo = "Hola"
print(saludo + ", " + nombre)        # concatenación
print(saludo * 3)                    # repetición
print(f"'{nombre}' tiene {len(nombre)} letras y en mayúsculas es {nombre.upper()}")

print("\n--- Los booleanos nacen de las comparaciones ---")
print(f"¿edad es mayor que 18? {edad > 18}")
print(f"¿altura es exactamente 1.68? {altura == 1.68}")
print(f"Un bool también es un número: True + True = {True + True}")
