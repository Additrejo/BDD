class Carrito:
    def __init__(self):
        self.productos = []

    def agregar(self, nombre, precio, cantidad=1):
        # If the product already exists, its quantity should increase
        for producto in self.productos:
            if producto["nombre"] == nombre:
                producto["cantidad"] = cantidad
                return
        self.productos.append(
            {"nombre": nombre, "precio": precio, "cantidad": cantidad}
        )

    def quitar(self, nombre):
        self.productos = [p for p in self.productos if p["nombre"] != nombre]

    def cantidad_articulos(self):
        return sum(p["cantidad"] for p in self.productos)

    def total(self):
        subtotal = sum(p["precio"] * p["cantidad"] for p in self.productos)
        if subtotal >= 1000:
            return subtotal * 9 // 10  # 10% discount, integer math
        return subtotal