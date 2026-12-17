class GroceryItem:
    def __init__(self,name,category,quantity,unit,price_per_unit):
        self.name = name
        self.category = category
        self.quantity = quantity
        self.unit = unit
        self.price_per_unit = price_per_unit

    def print_item(self):
        print(f"Item: {self.name}")
        print(f"Category: {self.category}")
        print(f"Quantity: {self.quantity} {self.unit}")
        print(f"Price per unit: ${self.price_per_unit:.2f}")
        print(f"Total amount: ${self.amount():.2f}")

    def amount(self):
        return self.price_per_unit* self.quantity

    