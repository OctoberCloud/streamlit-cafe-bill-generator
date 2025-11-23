import streamlit as st

# Expanded Café menu with prices
menu = {
    "Espresso ☕": 120,
    "Cappuccino ☕": 150,
    "Latte ☕": 180,
    "Green Tea 🍵": 100,
    "Iced Coffee 🧊☕": 160,
    "Sandwich 🥪": 200,
    "Veg Burger 🍔": 220,
    "French Fries 🍟": 150,
    "Chocolate Cake 🍰": 250,
    "Cookies 🍪": 80,
    "Brownie 🍫": 180,
    "Smoothie 🥤": 200
}

st.title("☕ Local Café Bill Generator")

# Customer details
customer_name = st.text_input("Enter Customer Name")
customer_phone = st.text_input("Enter Phone Number")

# Item selection
selected_items = st.multiselect("Select items from the menu", list(menu.keys()))

bill = 0
order_summary = []

for item in selected_items:
    qty = st.number_input(f"Quantity of {item}", min_value=1, value=1, step=1)
    cost = menu[item] * qty
    bill += cost
    order_summary.append(f"{item} x {qty} = ₹{cost}")

# Tax & discount logic
tax = bill * 0.05
discount = bill * 0.1 if bill > 500 else 0
grand_total = bill + tax - discount

# Display Bill
st.subheader("🧾 Customer Bill")
if customer_name and customer_phone:
    st.write(f"👤 Name: {customer_name}")
    st.write(f"📞 Phone: {customer_phone}")

st.subheader("🍽️ Order Summary")
for line in order_summary:
    st.write(line)

st.write(f"Subtotal: ₹{bill}")
st.write(f"Tax (5%): ₹{tax}")
st.write(f"Discount: ₹{discount}")
st.success(f"Grand Total: ₹{grand_total}")