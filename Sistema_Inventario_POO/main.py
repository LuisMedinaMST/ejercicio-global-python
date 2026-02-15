import modelos
import gestor_archivos

lista_csv = gestor_archivos.leer_inventario()

productos_objetos = []

for row in lista_csv:
    cantidad_numero = int(row["cantidad"])
    cantidad_precio = float(row["precio"])

    if row["garantia"]: 
        nuevo_producto = modelos.Electronico(row["nombre"], cantidad_precio, cantidad_numero, row["garantia"])
    else:
        nuevo_producto = modelos.Producto(row["nombre"], cantidad_precio, cantidad_numero) 
    
    productos_objetos.append(nuevo_producto)

while True:
    print("Vea a continuación las acciones que puede hacer:")
    print("1. Ver inventario")
    print("2. Vender producto")
    print("3. Salir")

    selection = int(input("Para elegir la acción que desea ejecutar, escriba una opción del 1 al 3: "))

    if selection == 3:
        print("Usted eligió salir del sistema. Hasta luego.")
        break
    elif selection == 1:
        print("-"*70)
        print("Este es el inventario actualizado:")
        for p in productos_objetos:
            print(p)
        print("-"*70)
    elif selection == 2:
        nombre_producto = input("Escriba el nombre del producto que se venderá: ").lower()
        encontrado = False
        for p in productos_objetos:
            if nombre_producto == p.nombre.lower():
                encontrado = True
                volumen_venta = int(input("Escriba al número de artículos que se venderán de este producto: "))
                if p.cantidad_existente >= volumen_venta:
                    p.cantidad_existente -= volumen_venta
                    total = p.precio * volumen_venta
                    print(f"Venta exitosa. Total a pagar: ${total}")

                    venta = {
                        "producto": p.nombre,
                        "cantidad": volumen_venta,
                        "total": total
                    }
                    gestor_archivos.guardar_venta_json(venta)
                else:
                    print("No hay suficiente volumen en el inventario para generar esta venta.")
                break
        if not encontrado:
            print("El producto no se encontró en el inventario.")

    else:
        print("¡ERROR! Elija un número del 1 al 3.")
