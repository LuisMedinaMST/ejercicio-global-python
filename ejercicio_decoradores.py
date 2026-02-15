#El Objetivo: El sistema debe permitir crear productos, organizarlos por categorías (herencia), gestionar el stock, guardar la información en un archivo CSV para que 
# no se pierda (persistencia) y registrar operaciones importantes automáticamente (decoradores).
import csv
import datetime

def log_action(func):
     def wrapper(*args, **kwargs):
        print("Log: Operación iniciada")
        with open ("logged_actions.txt", "a") as file:
            file.write(f"Función registrada: {func.__name__}\n")
            resultado = func(*args, **kwargs)
            print(f"--- Log: Operación finalizada a las {datetime.datetime.now()} ---")
        return resultado
    return wrapper

class StockInsufficiencyError(Exception):
    def __init__(self, mensaje):
        super().__init__(mensaje)

class Producto:
    def __init__(self, nombre, precio, cantidad):
        self.nombre  = nombre
        self.precio = precio
        self.cantidad = cantidad
    
    def __str__(self):
        return f"Artículo: {self.nombre} Precio: {self.precio} Cantidad: {self.cantidad}"
