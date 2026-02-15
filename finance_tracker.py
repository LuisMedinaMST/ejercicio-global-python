import csv

class Transaction:
    def __init__(self, category, description, amount):
        if isinstance(amount, (int, float)) and amount >= 0:
            self.amount = amount
        else:
            print("Advertencia: La cantidad debe ser un número positivo.")
            self.amount = 0
        self.category = category
        self.description = description

    def __str__(self):
        return f"{self.category}, {self.amount} pesos"
    
    def __repr__(self):
        return f"Transaction(category={self.category}, amount={self.amount})"
    

Transaction_list = []

try:
    with open("finanzas.csv", mode="r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            cantidad = float(row["amount"])

            nueva_transaccion = Transaction(
                category=row["category"],
                description=row["description"],
                amount=cantidad
            )
            Transaction_list.append(nueva_transaccion)

    print(f"Se cargaron {len(Transaction_list)} transacciones del archivo.")

except FileNotFoundError:
    print("Aviso: No se encontró el archivo 'finanzas.csv'. Se iniciará una lista nueva.")

while True:
    try:
        item_amount = float(input("Ingrese la cantidad de esta transacción: "))
    except ValueError:
        print("Debe escrbir un número. Vuelva a intentarlo.")
        continue
    item_category = input("Ingrese una categoría para esta transacción: ")
    item_description = input("Ingrese una descripción para esta transacción: ")
    
    new_transaction = Transaction(item_category, item_description, item_amount)
    Transaction_list.append(new_transaction)
    print("Se agregó una nueva trasacción a la lista.")
    next_step = input("A continuación, escriba 'y' si desea agregar otra transacción o'n' si desea salir: ")
    if next_step.lower() == "n":
        print("Usted eligió salir del sistema. Hasta luego.")
        break

for item in Transaction_list:
    print(item)

total_balance = 0
for item in Transaction_list:
    total_balance += item.amount
print(f"Su saldo total actualizado es de {total_balance} pesos.")

high_value_list = [item for item in Transaction_list if item.amount > 100]
print(f"Transacciones de más de $100:")
for item in high_value_list:
    print(item)

columnas = ['category', 'description', 'amount']

# Abrimos el archivo en modo escritura ('w'). Usamos newline='' para evitar líneas vacías extra [cite: 385, 400]
with open("finanzas.csv", mode='w', newline='') as file:
    # Configuramos el escritor de diccionarios con las columnas definidas 
    writer = csv.DictWriter(file, fieldnames=columnas)
    
    # Escribimos la primera fila con los títulos de las columnas [cite: 402]
    writer.writeheader()
    
    # Recorremos tu lista de objetos para guardarlos uno por uno [cite: 397]
    for item in Transaction_list:
        # Transformamos el objeto a un diccionario (Clave: Valor) [cite: 143, 397]
        # Extraemos los datos usando la notación de punto (.atributo) [cite: 109, 305]
        fila_dict = {
            'category': item.category,
            'description': item.description,
            'amount': item.amount
        }
        # Escribimos la fila en el archivo CSV 
        writer.writerow(fila_dict)

print("Datos guardados exitosamente en 'finanzas.csv'.")