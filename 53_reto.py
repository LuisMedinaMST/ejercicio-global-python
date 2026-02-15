class Product:
    def __init__(self, name: str, price: float, stock: int):
        self.name = name
        self.price = price
        self.stock = stock

    @property
    def price(self):
        return self._price
    
    @property
    def stock(self):
        return self._stock
    
    @price.setter
    def price(self, new_price):
        if new_price < 0:
            raise ValueError("The price cannot be negative")
        self._price = new_price
        print(f"Updated price: {self.price}")


    @stock.setter
    def stock(self, new_stock):
        if new_stock < 0:
            raise ValueError("The stock cannot be negative")
        self._stock = new_stock
    
    @stock.deleter
    def stock(self):
        print(f"The information for {self.name} has been deleted")
        del self._stock

try:
    product1 = Product("Computer", 25000.65, 50)
    print(f"Product: {product1.name}, Price: {product1.price}, Stock: {product1.stock}")

    product1.price = 25000.65 

    del product1.stock
    
except ValueError as e:
    print(f"Validation error: {e}")


