"""
04 - Bucles
===========
Conceptos que enseña: bucle for, range(), bucle while, acumuladores,
break, continue y el bloque else de un bucle.
Qué deberías aprender: cómo repetir instrucciones sin duplicar código y cómo
controlar cuándo un bucle se detiene o salta una vuelta.
Reutiliza del archivo anterior: condicionales, comparaciones y f-strings.
"""

print("=== 1. Tabla de multiplicar con for ===")
numero = 7
for i in range(1, 11):               # range(1, 11) recorre del 1 al 10
    print(f"{numero} x {i:2} = {numero * i:3}")

print("\n=== 2. Contador con while ===")
cuenta_atras = 5
while cuenta_atras > 0:
    print(f"Faltan {cuenta_atras}...")
    cuenta_atras -= 1                # sin esta línea el bucle sería infinito
print("¡Despegue!")

print("\n=== 3. Acumular resultados ===")
suma = 0
for numero_actual in range(1, 101):
    suma += numero_actual
print(f"La suma de los números del 1 al 100 es {suma}")

print("\n=== 4. Recorrer texto y usar continue ===")
frase = "programar en python"
vocales = 0
for letra in frase:
    if letra == " ":
        continue                     # salta al siguiente ciclo, ignora el espacio
    if letra in "aeiou":
        vocales += 1
print(f"'{frase}' tiene {vocales} vocales")

print("\n=== 5. Detener un bucle con break ===")
objetivo = 13
for candidato in range(2, 100):
    if candidato * candidato > objetivo:
        print(f"{objetivo} es primo")
        break
    if objetivo % candidato == 0:
        print(f"{objetivo} no es primo, es divisible entre {candidato}")
        break

print("\n=== 6. El else de un bucle (se ejecuta si NO hubo break) ===")
for intento in range(1, 4):
    print(f"Intento {intento} de conexión...")
else:
    print("Bucle terminado sin interrupciones")

print("\n=== 7. enumerate(): índice y valor a la vez ===")
lenguajes = ["Python", "JavaScript", "C", "Rust"]
for posicion, lenguaje in enumerate(lenguajes, start=1):
    print(f"{posicion}. {lenguaje}")

print("\n=== 8. Bucle while con centinela ===")
# Simulamos una lista de respuestas para que el ejemplo no necesite teclado.
respuestas = ["seguir", "seguir", "salir", "seguir"]
indice = 0
while indice < len(respuestas):
    respuesta = respuestas[indice]
    indice += 1
    if respuesta == "salir":
        print("Se recibió 'salir': terminamos el bucle")
        break
    print(f"Procesando respuesta '{respuesta}'")
