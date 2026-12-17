from gr_manager import GroceryManager
from budget import Budgetplanner
from grocery_item import GroceryItem

grocery=GroceryManager()
budget=Budgetplanner()

while True:
    print("Add")
    print("Remove")
    print("Print")
    print("Set Budget")
    print("Check Budget")
    print("Exit")

    choice=int(input("enter your choice:"))

    if choice==1:
        name=input("name:")
        category=input("category:")
        quantity=float(input("quantity:"))
        unit=input("unit:")
        price_per_unit=float(input("price per unit:"))

        item=GroceryItem(name, category, quantity, unit, price_per_unit)
        grocery.add(item)

    elif choice==2:
        name=input("name:")

        grocery.remove(name)

    elif choice==3:
        grocery.print_items()

    elif choice==4:
        budget.set_budget(float(input("enter your budget:")))

    elif choice==5:
        budget.check_budget(grocery.total_amount())

    elif choice==6:
        break