from grocery_item import GroceryItem

class GroceryManager:

    def __init__(self):
        self.items=[]

    def add(self,item):
        self.items.append(item)
        print("added product")

    def remove(self,name):
        for item in self.items:
            if item.name.lower() == name.lower():
                self.items.remove(item)
                print("removed")
                return
        print("no product")

    def print_items(self):
        if not self.items:
            print("No items in the grocery list.")
            return
        for item in self.items:
            item.print_item()
        

    def total_amount(self):
        total = 0
        for item in self.items:
            total += item.amount()
        return total