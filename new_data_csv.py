import csv

new_product = {
    "name": "Wireless charger",
    "price": 75,
    "quantity": 100,
    "brand": "Charger Master",
    "category": "Accessories",
    "entry_date": "2024-07-01"
}
with open("products.csv", mode="a", newline=" ") as file:
    file.write("\n")
    cvs_writer = csv.DictWriter(file, fieldnames = new_product.keys())
    cvs_writer.writerow(new_product)