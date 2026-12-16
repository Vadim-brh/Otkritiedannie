class Product:
    def __init__(self, name, price, weight):
        self.name = name
        self.price = price
        self.weight = weight

    def get_cost(self, quantity=1):
        return self.price * quantity

    def __str__(self):
        return f"{self.name} (Цена: {self.price} руб.)"

class Electronics(Product):
    def __init__(self, name, price, weight, warranty_months):
        super().__init__(name, price, weight)
        self.warranty_months = warranty_months

class Clothing(Product):
    def __init__(self, name, price, weight, size):
        super().__init__(name, price, weight)
        self.size = size

class Food(Product):
    def __init__(self, name, price, weight, expiry_days):
        super().__init__(name, price, weight)
        self.expiry_days = expiry_days

class ProductGroup:
    def __init__(self, group_name):
        self.group_name = group_name
        self.items = []

    def add_product(self, product, quantity):
        self.items.append((product, quantity))

    def calculate_total_cost(self):
        total = 0
        for product, qty in self.items:
            total += product.get_cost(qty)
        return total

    def __str__(self):
        return f"Группа '{self.group_name}' | Итоговая стоимость: {self.calculate_total_cost()} руб."

laptop = Electronics("Ноутбук", 50000, 2.0, 24)
tshirt = Clothing("Футболка", 1500, 0.2, "L")
sour_cream = Food("Сметана", 80, 1.0, 7)

cart = ProductGroup("Заказ №756")
cart.add_product(laptop, 1)
cart.add_product(tshirt, 3)
cart.add_product(sour_cream, 5)

print(cart)
for product, qty in cart.items:
    print(f"  {product} x{qty} = {product.get_cost(qty)} руб.")