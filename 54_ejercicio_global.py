import statistics

def log_price_update(func):
        def wrapper(*args, **kwargs):
            item = args[0] # Recuperamos el objeto (self)
            new_value = args[1] #Recuperamos el nuevo precio(new_price)
            with open("log.txt", "a") as file:
                file.write(f"Log: Item: {item.name} | Updated price: {new_value}\n")
                return func(*args, **kwargs)
        return wrapper

class Product:
    def __init__(self, name: str, price: float, amount: int):
        self.name = name
        self.price = price
        self.amount = amount

    @property
    def price(self):
        return self._price
    
    @price.setter
    @log_price_update
    def price(self, new_price):
        if new_price < 0:
            raise ValueError("The price cannot be negative")
        self._price = new_price

    def __str__(self):
        return f"Item: {self.name} | Price: {self.price}"

class Laptop(Product):
    def __init__(self, name, price, amount, storage):
        super().__init__(name, price, amount)
        self.storage = storage

class Phone(Product):
    def __init__(self, name, price, amount, camera_mp):
        super().__init__(name, price, amount)
        self.camera_mp = camera_mp

class Inventory:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def show_inventory(self):
        for product in self.products:
            print(product)

    def get_average_price(self):
        prices = [p.price for p in self.products] #Obtenemos los precios de los productos con una list comprehension
        if not prices:
            return 0.0
        return statistics.mean(prices)
    
store1 = Inventory()
laptop1 = Laptop("MacBook Pro", 2500.00, 3, "1TB")
phone1 = Phone("iPhone 15", 1200.00, 10, "48MP")

store1.add_product(laptop1)
store1.add_product(phone1)

print("---INVENTORY---")
store1.show_inventory()

print(f"Average price at the store: {store1.get_average_price()}")

    