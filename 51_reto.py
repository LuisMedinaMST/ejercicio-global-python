def calcular_total(name, *args, **kwargs):

    precio = args
    total = sum(precio)

    discount = kwargs.get("discount", 0)
    if discount > total:
        return (f"El descuento no puede ser mayor que el precio del producto")
    final_price = total - discount
    return (f"Producto: {name} Precio: {total} Descuento: {discount} Total a pagar: {final_price}")
    
print(calcular_total("Computadora.", 20000, discount=2000))
print(calcular_total("Teléfono celular.", 5000))
print(calcular_total("Computadora", 20000, discount=25000))

