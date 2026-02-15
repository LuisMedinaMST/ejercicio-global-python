import csv
import json

def leer_inventario():
    inventario = []
    with open("productos.csv", mode="r") as file:
        csv_reader = csv.DictReader(file)
        for row in csv_reader:
            inventario.append(row)
    return inventario

def guardar_venta_json(venta_nueva):
    try:
        with open("ventas.json", mode="r") as file:
            ventas = json.load(file)
    
    except FileNotFoundError:
        ventas = []

    ventas.append(venta_nueva)

    with open("ventas.json", mode="w") as file:
        json.dump(ventas, file, indent=4)

