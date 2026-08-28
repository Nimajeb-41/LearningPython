"""
08 - Programación orientada a objetos
====================================
Conceptos que enseña: class, __init__, atributos de instancia y de clase,
métodos, encapsulación con atributos protegidos y @property, herencia,
super(), sobrescritura de métodos, __str__ y polimorfismo.
Qué deberías aprender: cómo agrupar datos y comportamiento en objetos para
que el programa crezca de forma ordenada.
Reutiliza del archivo anterior: excepciones (raise, try/except), listas,
diccionarios y funciones.
"""


class Producto:
    """Producto genérico del inventario."""

    # Atributo de clase: es compartido por todas las instancias.
    iva = 0.21
    contador = 0

    def __init__(self, codigo, nombre, precio, cantidad=0):
        self.codigo = codigo
        self.nombre = nombre
        self._precio = 0.0          # el guion bajo indica "uso interno"
        self.precio = precio        # pasa por el setter y valida el valor
        self.cantidad = cantidad
        Producto.contador += 1

    @property
    def precio(self):
        """Getter: permite leer el precio como si fuera un atributo normal."""
        return self._precio

    @precio.setter
    def precio(self, valor):
        """Setter: protege el atributo de valores inválidos."""
        if valor < 0:
            raise ValueError("El precio no puede ser negativo")
        self._precio = float(valor)

    @property
    def precio_con_iva(self):
        """Propiedad calculada: no se guarda, se deriva de otros datos."""
        return self._precio * (1 + self.iva)

    def valor_stock(self):
        return self._precio * self.cantidad

    def vender(self, unidades):
        if unidades <= 0:
            raise ValueError("Las unidades deben ser positivas")
        if unidades > self.cantidad:
            raise ValueError(f"Stock insuficiente de '{self.nombre}' "
                             f"({self.cantidad} disponibles)")
        self.cantidad -= unidades
        return unidades * self._precio

    def reponer(self, unidades):
        if unidades <= 0:
            raise ValueError("Las unidades deben ser positivas")
        self.cantidad += unidades

    def descripcion(self):
        return "producto general"

    def __str__(self):
        """Define cómo se ve el objeto al imprimirlo."""
        return (f"[{self.codigo}] {self.nombre:<18} {self._precio:7.2f} € "
                f"x{self.cantidad:<4} ({self.descripcion()})")


class ProductoPerecedero(Producto):
    """Hereda todo de Producto y añade fecha de caducidad."""

    iva = 0.10                      # sobrescribe el atributo de clase

    def __init__(self, codigo, nombre, precio, cantidad, dias_caducidad):
        super().__init__(codigo, nombre, precio, cantidad)   # reutiliza el padre
        self.dias_caducidad = dias_caducidad

    def esta_por_caducar(self, umbral=3):
        return self.dias_caducidad <= umbral

    def descripcion(self):          # sobrescribe el método del padre
        aviso = " ¡caduca pronto!" if self.esta_por_caducar() else ""
        return f"perecedero, caduca en {self.dias_caducidad} días{aviso}"


class ProductoDigital(Producto):
    """Producto sin stock físico: siempre hay unidades disponibles."""

    def __init__(self, codigo, nombre, precio, tamano_mb):
        super().__init__(codigo, nombre, precio, cantidad=0)
        self.tamano_mb = tamano_mb

    def vender(self, unidades):     # el stock no se agota
        if unidades <= 0:
            raise ValueError("Las unidades deben ser positivas")
        return unidades * self.precio

    def descripcion(self):
        return f"digital, {self.tamano_mb} MB"


class Inventario:
    """Colección de productos con operaciones de alta, baja y consulta."""

    def __init__(self, nombre_tienda):
        self.nombre_tienda = nombre_tienda
        self._productos = {}        # código -> Producto

    def agregar(self, producto):
        if producto.codigo in self._productos:
            raise ValueError(f"El código {producto.codigo} ya existe")
        self._productos[producto.codigo] = producto

    def eliminar(self, codigo):
        if codigo not in self._productos:
            raise KeyError(f"No existe el producto {codigo}")
        return self._productos.pop(codigo)

    def buscar(self, codigo):
        return self._productos.get(codigo)

    def listar(self):
        return sorted(self._productos.values(), key=lambda p: p.nombre)

    def valor_total(self):
        return sum(p.valor_stock() for p in self._productos.values())

    def bajo_stock(self, minimo=5):
        return [p for p in self._productos.values()
                if not isinstance(p, ProductoDigital) and p.cantidad < minimo]

    def __len__(self):
        return len(self._productos)


def main():
    tienda = Inventario("Mi Tienda")
    tienda.agregar(Producto("P001", "Cuaderno", 2.50, 40))
    tienda.agregar(ProductoPerecedero("P002", "Leche", 1.20, 12, dias_caducidad=2))
    tienda.agregar(ProductoPerecedero("P003", "Pan", 0.90, 3, dias_caducidad=7))
    tienda.agregar(ProductoDigital("P004", "Curso Python", 29.99, tamano_mb=850))

    print(f"=== Inventario de {tienda.nombre_tienda} ({len(tienda)} productos) ===")
    for producto in tienda.listar():
        print(producto)              # usa __str__

    print("\n=== Polimorfismo: el mismo método, comportamientos distintos ===")
    for producto in tienda.listar():
        print(f"{producto.nombre:<15} IVA {producto.iva:.0%} -> "
              f"{producto.precio_con_iva:.2f} € con impuestos")

    print("\n=== Ventas y control de errores ===")
    for codigo, unidades in [("P001", 5), ("P003", 10), ("P004", 3)]:
        producto = tienda.buscar(codigo)
        try:
            ingreso = producto.vender(unidades)
        except ValueError as error:
            print(f"No se pudo vender {unidades} de {producto.nombre}: {error}")
        else:
            print(f"Vendidas {unidades} unidades de {producto.nombre}: {ingreso:.2f} €")

    print("\n=== Consultas del inventario ===")
    print(f"Valor total del stock: {tienda.valor_total():.2f} €")
    print("Productos con menos de 5 unidades:")
    for producto in tienda.bajo_stock():
        print(f"  - {producto.nombre} ({producto.cantidad})")
    print(f"Objetos Producto creados en total: {Producto.contador}")


if __name__ == "__main__":
    main()
