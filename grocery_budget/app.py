
import streamlit as st

from gr_manager import GroceryManager
from budget import Budgetplanner
from grocery_item import GroceryItem

grocery = GroceryManager()
budget = Budgetplanner()

st.title("Grocery Budget Planner")

choice = st.selectbox(
    "Choose an option",
    ["Dashboard", "Add Grocery", "View Groceries", "Remove Grocery", "Set Budget"]
)

# Dashboard
if choice == "Dashboard":

    st.header("Dashboard")

    total = grocery.total_amount()
    amount = budget.get_budget()

    st.write("Total Expenses: ₹", total)
    st.write("Total Budget: ₹", amount)
    st.write("Remaining Balance: ₹", amount - total)

# Add Grocery
elif choice == "Add Grocery":

    st.header("Add Grocery")

    name = st.text_input("Name")
    category = st.text_input("Category")
    quantity = st.number_input("Quantity", min_value=0.0)
    unit = st.text_input("Unit")
    price = st.number_input("Price per unit", min_value=0.0)

    if st.button("Add"):

        item = GroceryItem(name, category, quantity, unit, price)
        grocery.add(item)

        st.success("Grocery added successfully!")

# View Groceries
elif choice == "View Groceries":

    st.header("Grocery List")

    items = grocery.get_items()

    if items:
        st.dataframe(items)
    else:
        st.write("No groceries found.")

# Remove Grocery
elif choice == "Remove Grocery":

    st.header("Remove Grocery")

    name = st.text_input("Enter grocery name")

    if st.button("Remove"):
        grocery.remove(name)
        st.success("Grocery removed!")

# Set Budget
elif choice == "Set Budget":

    st.header("Set Budget")

    amount = st.number_input("Enter budget", min_value=0.0)

    if st.button("Save"):
        budget.set_budget(amount)
        st.success("Budget saved successfully!")
