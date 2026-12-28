
import streamlit as st

from gr_manager import GroceryManager
from budget import Budgetplanner
from grocery_item import GroceryItem

grocery = GroceryManager()
budget = Budgetplanner()

st.title("Grocery Budget Planner")

choice = st.selectbox(
    "Choose an option",
    [
        "Dashboard",
        "Add Grocery",
        "View Groceries",
        "Remove Grocery",
        "Set Budget"
    ]
)


if choice == "Dashboard":

    st.header("Dashboard")

    categories = budget.get_category_status()

    if categories:

        total_budget = 0
        total_expenses = 0

        for row in categories:
            total_budget += float(row["budget_amount"])
            total_expenses += float(row["spent"])

        st.metric("Total Budget", f"₹{total_budget:.2f}")
        st.metric("Total Expenses", f"₹{total_expenses:.2f}")
        st.metric(
            "Remaining Balance",
            f"₹{total_budget - total_expenses:.2f}"
        )

        st.divider()
        st.subheader("Category-wise Budget")

        for row in categories:

            category = row["category"]
            limit = float(row["budget_amount"])
            spent = float(row["spent"])
            remaining = limit - spent

            st.write(f"### {category}")

            st.write(f"Budget: ₹{limit:.2f}")
            st.write(f"Spent: ₹{spent:.2f}")
            st.write(f"Remaining: ₹{remaining:.2f}")

            if spent > limit:
                st.error(
                    f"Budget exceeded by ₹{spent - limit:.2f}!"
                )
            else:
                st.success("Within budget!")

            st.divider()

    else:
        st.info("Set your category budgets to view the dashboard.")


elif choice == "Add Grocery":

    st.header("Add Grocery")

    name = st.text_input("Name")
    category = st.text_input("Category")
    quantity = st.number_input("Quantity", min_value=0.0)
    unit = st.text_input("Unit")
    price = st.number_input("Price per unit", min_value=0.0)

    if st.button("Add"):

        if name.strip() and category.strip() and unit.strip() and quantity > 0:

            item = GroceryItem(
                name,
                category,
                quantity,
                unit,
                price
            )

            grocery.add(item)

            st.success("Grocery added successfully!")

        else:
            st.warning("Please enter valid grocery details.")


elif choice == "View Groceries":

    st.header("Grocery List")

    items = grocery.get_items()

    if items:
        st.dataframe(items)
    else:
        st.info("No groceries found.")


elif choice == "Remove Grocery":

    st.header("Remove Grocery")

    name = st.text_input("Enter grocery name")

    if st.button("Remove"):

        if name.strip():
            grocery.remove(name)
            st.success("Grocery removed successfully!")
        else:
            st.warning("Enter a grocery name.")


elif choice == "Set Budget":

    st.header("Set Category-wise Budget")

    category = st.text_input("Enter Category")

    amount = st.number_input(
        "Enter Budget Amount",
        min_value=0.0
    )

    if st.button("Save Budget"):

        if category.strip() and amount > 0:

            budget.set_budget(category.strip(), amount)

            st.success(
                f"Budget for {category} saved successfully!"
            )

        else:
            st.warning("Enter a valid category and budget amount.")
