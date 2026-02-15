class Producto:
    def __init__(self, nombre: str, precio: float, cantidad_existente: float):
        self.nombre = nombre
        self.precio = precio
        self.cantidad_existente = cantidad_existente

    def actualizar_stock(self, cantidad_entrante: int):
        if self.cantidad_existente + cantidad_entrante < 0:
            print("No hay inventario suficiente para esta transacción")
        else:
            self.cantidad_existente += cantidad_entrante
            print("El inventario se actualizó.")

    def __str__(self):
        return f"Nombre: {self.nombre} | Precio: {self.precio} | Inventario: {self.cantidad_existente}"

class Electronico(Producto):
    def __init__(self, nombre: str, precio: float, cantidad_existente: float, garantia: str):
        super().__init__(nombre, precio, cantidad_existente)
        self.garantia = garantia

    def __str__(self):
        texto_base = super().__str__()
        return f"{texto_base} | Garantía: {self.garantia}"


   
